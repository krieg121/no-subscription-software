(() => {
  const measurementId = 'G-2Y99SENQLD';
  const pages = {
    '/': '/',
    '/index.html': '/',
    '/privacy.html': '/privacy.html'
  };
  const page = pages[location.pathname];
  if (location.origin !== 'https://softwaretokeep.com' || !page || !/^G-[A-Z0-9]+$/.test(measurementId)) return;

  const preference = 'stk-website-analytics';
  const button = document.getElementById('analytics-choice');
  const status = document.getElementById('analytics-status');
  let allowed;
  try {
    allowed = localStorage.getItem(preference) === 'allow';
  } catch {
    return;
  }

  function updateControl() {
    if (!button) return;
    button.hidden = false;
    button.textContent = allowed ? 'Turn off Google Analytics' : 'Allow Google Analytics';
    status.textContent = allowed ? 'Optional website analytics are on.' : 'Optional website analytics are off.';
  }

  function loadTag() {
    window.dataLayer = window.dataLayer || [];
    function gtag() { window.dataLayer.push(arguments); }
    gtag('consent', 'default', {
      analytics_storage: 'granted',
      ad_storage: 'denied',
      ad_user_data: 'denied',
      ad_personalization: 'denied'
    });
    gtag('js', new Date());
    gtag('config', measurementId, {
      page_location: location.origin + page,
      page_referrer: '',
      allow_google_signals: false,
      allow_ad_personalization_signals: false
    });
    const script = document.createElement('script');
    script.async = true;
    script.referrerPolicy = 'no-referrer';
    script.src = 'https://www.googletagmanager.com/gtag/js?id=' + measurementId;
    document.head.append(script);
  }

  function stopCollection() {
    window['ga-disable-' + measurementId] = true;
    for (const cookie of document.cookie.split(';')) {
      const name = cookie.trim().split('=')[0];
      if (name === '_ga' || name === '_ga_' + measurementId.slice(2)) {
        document.cookie = name + '=; Max-Age=0; Path=/; Secure';
        document.cookie = name + '=; Max-Age=0; Path=/; Domain=softwaretokeep.com; Secure';
      }
    }
  }

  if (button) button.addEventListener('click', () => {
    try {
      localStorage.setItem(preference, allowed ? 'off' : 'allow');
    } catch {
      status.textContent = 'Your browser could not save this choice.';
      return;
    }
    if (allowed) stopCollection();
    location.reload();
  });
  window.addEventListener('storage', event => {
    if (event.key === preference || event.key === null) {
      if (localStorage.getItem(preference) !== 'allow') stopCollection();
      location.reload();
    }
  });
  updateControl();
  if (allowed) loadTag();
})();
