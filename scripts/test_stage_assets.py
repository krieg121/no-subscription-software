import unittest
from unittest.mock import patch
from stage_assets import Assets, ORIGIN, check_asset


class StagingTests(unittest.TestCase):
    def test_urls(self):
        page = 'child/index.html'
        files = {page: b'''<link rel="stylesheet" href="../a.css?v=old">
<script src="/s.js?lang=en&amp;v=x#frag"></script>
<script src="https://example.org/s.js"></script><img src="x.png">''',
                 'a.css': b'a', 's.js': b'b'}
        urls = {}
        result = Assets(page, files, urls).render()
        self.assertEqual(len(urls), 2)
        self.assertIn(b'../a.css?v=ca978112ca1b', result)
        self.assertIn(b'/s.js?lang=en&amp;v=3e23e8160039#frag', result)
        self.assertTrue(result.endswith(b'<script src="https://example.org/s.js"></script><img src="x.png">'))
        files[page] = result
        self.assertEqual(Assets(page, files, {}).render(), result)
        files['a.css'] = b'c'
        self.assertEqual(Assets(page, files, {}).render(), result.replace(b'ca978112ca1b', b'2e7d2c03a950'))

    @patch('stage_assets.urlopen')
    def test_preflight(self, fetch):
        response = fetch.return_value.__enter__.return_value
        path = '/style.css?v=123'
        response.url = ORIGIN + path
        response.status = 401
        with self.assertRaises(ValueError):
            check_asset(path, 'wrong', 'HEAD')
        response.status = 200
        response.read.return_value = b'stale'
        with self.assertRaises(ValueError):
            check_asset(path, 'wrong', 'GET')
        check_asset(path, 'ignored', 'HEAD')

    @patch('stage_assets.urlopen')
    def test_production(self, fetch):
        from stage_assets import PRODUCTION
        from hashlib import sha256
        path = "/style.css?v=abc"
        response = fetch.return_value.__enter__.return_value
        response.status = 200
        response.url = "https://softwaretokeep.com" + path
        response.read.return_value = b"css"
        digest = sha256(b"css").hexdigest()
        check_asset(path, digest, "GET", PRODUCTION)
        self.assertEqual(fetch.call_args.args[0].full_url, response.url)
        response.url = ORIGIN + path
        with self.assertRaises(ValueError):
            check_asset(path, digest, "HEAD", PRODUCTION)

    def test_missing(self):
        with self.assertRaises(ValueError):
            Assets('index.html', {'index.html': b'<script src="missing.js"></script>'}, {}).render()


if __name__ == '__main__':
    unittest.main()
