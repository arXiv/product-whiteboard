// MOCKUP ONLY. The dismiss control is written hidden; this shows it and makes it work.
// On arxiv.org chrome/banner.js draws the band and remembers the dismissal; this page forgets
// it on reload. After a dismiss, focus moves to the site header's first item (messages.html).
(function () {
  var band = document.getElementById('ds-announcement');
  var close = band && band.querySelector('.ds-close');
  if (!close) return;
  close.hidden = false;
  close.addEventListener('click', function () {
    band.remove();
    var first = document.querySelector('.ds-site-header a, .ds-site-header button');
    if (first) first.focus();
  });
})();
