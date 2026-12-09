/* Steps on a narrow screen — proposed for the design system's subnav.js (navigation.html, "Steps").
 *
 * A steps bar keeps every step on one row while they fit. When they do not, it sets
 * .is-steps-compact on the bar, which hides the list and shows a pager built from it
 * (pager.html), on one row at every width: the position ("Step 8 of 9") on the left, Previous and
 * Next on the right. It goes compact by fit, as the header and the View menu fold, not at a
 * screen width. Without the script the steps wrap onto more lines.
 *
 * Previous and Next follow the list: each is a link only when the step it leads to is a link
 * there, so a reader can go back to a complete step and never ahead to one not available yet.
 * Otherwise it is a disabled button, in its place, as at the ends of any pager.
 */
(function () {
  var ARROWS = {
    previous: 'm15 18-6-6 6-6',
    next: 'm9 18 6-6-6-6'
  };

  function arrow(way) {
    var svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('viewBox', '0 0 24 24');
    svg.setAttribute('fill', 'none');
    svg.setAttribute('stroke', 'currentColor');
    svg.setAttribute('stroke-width', '2');
    svg.setAttribute('stroke-linecap', 'round');
    svg.setAttribute('stroke-linejoin', 'round');
    svg.setAttribute('aria-hidden', 'true');
    var path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
    path.setAttribute('d', ARROWS[way]);
    svg.append(path);
    return svg;
  }

  function span(className, text) {
    var el = document.createElement('span');
    el.className = className;
    el.textContent = text;
    return el;
  }

  // Previous or Next: a link to the step's own address, or a disabled button when it has none.
  function end(way, li) {
    var link = li && li.querySelector(':scope > a');
    var el = document.createElement(link ? 'a' : 'button');
    el.className = 'ds-btn ds-btn-text';
    if (link) el.href = link.getAttribute('href');
    else { el.type = 'button'; el.disabled = true; }
    var parts = [span('ds-pagination-label', way === 'previous' ? 'Previous' : 'Next')];
    var name = li && li.querySelector('.ds-step-label');
    if (name) parts.push(span('is-sr-only', ': ' + name.textContent));   // where it goes, for screen readers
    if (way === 'previous') el.append(arrow(way), ' ', ...parts);
    else el.append(...parts, ' ', arrow(way));
    return el;
  }

  function setUp(bar) {
    var list = bar.querySelector(':scope > ol');
    var current = list && list.querySelector('[aria-current="step"]');
    if (!current || bar.querySelector(':scope > .ds-pagination')) return;
    var items = Array.prototype.slice.call(list.children);
    var at = items.indexOf(current.closest('li'));

    var position = span('ds-pagination-position', ' of ' + items.length);
    var here = document.createElement('b');   // "Step 8" in the text color, "of 9" muted
    here.textContent = 'Step ' + (at + 1);
    position.prepend(here);

    var pager = document.createElement('div');
    pager.className = 'ds-pagination';
    pager.append(
      position,
      end('previous', items[at - 1]),
      end('next', items[at + 1])
    );
    bar.append(pager);

    function top(el) { return el.getBoundingClientRect().top; }
    function fit() {
      bar.classList.remove('is-steps-compact');
      if (top(items[items.length - 1]) - top(items[0]) >= 12) bar.classList.add('is-steps-compact');
    }
    new ResizeObserver(fit).observe(bar);
    if (document.fonts) document.fonts.ready.then(fit);   // the names' width changes when the font arrives
  }

  function start() { document.querySelectorAll('.ds-subnav--steps').forEach(setUp); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
