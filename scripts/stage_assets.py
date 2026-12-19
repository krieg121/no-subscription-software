"""Build a versioned release archive or check its public dependencies before HTML goes live."""
import argparse
from hashlib import sha256
from html.parser import HTMLParser
from io import BytesIO
from pathlib import Path
import posixpath
import re
import subprocess
import tarfile
from urllib.parse import urlsplit, unquote
from urllib.request import Request, urlopen

ORIGIN = "https://staging.softwaretokeep.com"
PRODUCTION = "https://softwaretokeep.com"


class Assets(HTMLParser):
    def __init__(self, page, files, urls):
        super().__init__(convert_charrefs=False)
        self.page, self.files, self.urls = page, files, urls
        self.edits = []

    def handle_starttag(self, tag, attrs):
        key = {"script": "src", "link": "href"}.get(tag)
        raw = dict(attrs).get(key)
        if not key or not raw:
            return
        url = urlsplit(raw)
        if url.scheme or url.netloc or not url.path.lower().endswith((".css", ".js")):
            return
        name = posixpath.normpath(posixpath.join(posixpath.dirname(self.page), unquote(url.path))).lstrip("/")
        if name not in self.files:
            raise ValueError(f"{self.page}: missing asset {name}")
        digest = sha256(self.files[name]).hexdigest()
        params = [p for p in url.query.split("&") if p and p.split("=")[0] != "v"]
        query = "&".join(params + ["v=" + digest[:12]])
        updated = url._replace(query=query).geturl().replace("&", "&amp;")
        self.urls["/" + name + "?" + query] = digest
        start = self.get_starttag_text()
        match = re.search(rf"""\s{key}\s*=\s*(["'])(.*?)\1""", start, re.I | re.S)
        if not match:
            raise ValueError(f"{self.page}: use quoted {key} for {raw}")
        row, col = self.getpos()
        offset = self.lines[row-1] + col
        self.edits.append((offset + match.start(2), offset + match.end(2), updated))

    def render(self):
        html = self.files[self.page].decode()
        self.lines = [0] + [m.end() for m in re.finditer("\n", html)]
        self.feed(html)
        self.close()
        for start, end, replacement in reversed(self.edits):
            html = html[:start] + replacement + html[end:]
        return html.encode()


def build(commit):
    if not re.fullmatch("[a-f0-9]{40}", commit):
        raise ValueError("Supply the full reviewed commit SHA")
    data = subprocess.check_output(["git", "archive", "--format=tar", commit, "site"])
    files, urls = {}, {}
    with tarfile.open(fileobj=BytesIO(data)) as archive:
        for member in archive:
            if member.isdir():
                continue
            name = member.name.removeprefix("site/")
            if not member.isfile() or name == member.name or name.startswith("/") or ".." in name.split("/"):
                raise ValueError(member.name)
            files[name] = archive.extractfile(member).read()
            timestamp = member.mtime
    if 'index.html' not in files:
        raise ValueError("Missing homepage")
    for page in files:
        if page.endswith(".html"):
            files[page] = Assets(page, files, urls).render()
    if not urls:
        raise ValueError("No CSS or JS dependencies found")
    output = BytesIO()
    with tarfile.open(fileobj=output, mode="w") as archive:
        for name, body in sorted(files.items()):
            entry = tarfile.TarInfo(name)
            entry.size, entry.mtime = len(body), timestamp
            archive.addfile(entry, BytesIO(body))
    return output.getvalue(), urls


def check_asset(path, digest, method, origin=ORIGIN):
    req = Request(origin + path, method=method)
    with urlopen(req, timeout=15) as response:
        if response.status != 200 or response.url != req.full_url:
            raise ValueError("unexpected status or redirect")
        if method == "GET" and sha256(response.read()).hexdigest() != digest:
            raise ValueError("asset differs from release")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("commit")
    parser.add_argument("--verify-assets", action="store_true")
    parser.add_argument("--production", action="store_true",
                        help="Use the production archive directory and public HTTPS origin")
    args = parser.parse_args()
    origin = PRODUCTION if args.production else ORIGIN
    package, urls = build(args.commit)
    root = (Path("releases/production") if args.production else Path("releases")) / args.commit
    print(origin, "archive SHA-256:", sha256(package).hexdigest())
    if not args.verify_assets:
        root.mkdir(parents=True, exist_ok=True)
        (root / "site.tar").write_bytes(package)
        (root / "asset-urls.txt").write_text("".join(path + "\n" for path in sorted(urls)), encoding="utf-8")
        print(root, len(urls), "versioned URLs")
        return
    if (root / "site.tar").read_bytes() != package:
        raise SystemExit("Release archive differs from the selected commit")
    errors = []
    for path, digest in sorted(urls.items()):
        for method in ("GET", "HEAD"):
            try:
                check_asset(path, digest, method, origin)
            except (OSError, ValueError) as exc:
                errors.append(f"{method} {path}: {exc}")
    if errors:
        raise SystemExit("Do not publish HTML.\n" + "\n".join(errors))
    print("All anonymous asset checks passed.")


if __name__ == "__main__":
    main()
