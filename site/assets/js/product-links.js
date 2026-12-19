// Keep bookmarks from the original single-product homepage working.
function followProductLink() {
  const destinations = ['#accounts', '#budget', '#reports', '#backups',
    '#whats-next', '#questions', '#faq-title', '#pricing-title', '#software'];
  if (destinations.includes(location.hash)) {
    location.replace('money-manager/index.html' + location.hash);
  }
}
followProductLink();
window.addEventListener('hashchange', followProductLink);
