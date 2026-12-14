/* Google Analytics 4 for DryRestorians.
   Runs only on the live domain (not on *.pages.dev copies or local test servers) and loads Google's
   script after the page has finished loading, so it never slows the first view.
   Lead events: click_to_call (any tel: link) and generate_lead (contact form sent, fired from site.js). */
(function () {
  var s = document.currentScript;
  var id = s && s.getAttribute('data-ga');
  var host = s && s.getAttribute('data-host');
  if (!id || location.hostname !== host) return;
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag('js', new Date());
  gtag('config', id);
  function load() {
    var g = document.createElement('script');
    g.async = true;
    g.src = 'https://www.googletagmanager.com/gtag/js?id=' + id;
    document.head.appendChild(g);
  }
  if (document.readyState === 'complete') load(); else window.addEventListener('load', load);
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href^="tel:"]') : null;
    if (!a) return;
    gtag('event', 'click_to_call', {
      link_url: a.getAttribute('href'),
      link_text: (a.textContent || '').trim().slice(0, 60),
      page_path: location.pathname
    });
  });
})();
