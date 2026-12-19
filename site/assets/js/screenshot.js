// Preserve the full-size image link when scripting or dialog support is absent.
(() => {
  const link = document.querySelector('.folio-plate-link');
  if (!link || typeof HTMLDialogElement === 'undefined') return;
  const dialog = document.createElement('dialog');
  dialog.className = 'screenshot-dialog';
  dialog.setAttribute('aria-labelledby', 'screenshot-title');
  const header = document.createElement('header');
  const title = document.createElement('strong');
  title.id = 'screenshot-title';
  title.textContent = 'Money Manager Overview — fictional financial data';
  const close = document.createElement('button');
  close.type = 'button';
  close.textContent = 'Close screenshot';
  const image = document.createElement('img');
  image.src = link.href;
  image.alt = document.querySelector('.folio-plate-screen').alt;
  header.append(title, close);
  dialog.append(header, image);
  document.body.append(dialog);
  link.addEventListener('click', event => { event.preventDefault(); dialog.showModal(); });
  close.addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => link.focus());
})();
