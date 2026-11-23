/* arXiv Check checkmark-and-status mockup: just enough behavior to demo the
   checkmark. Opens and closes the editor, presses the checkmark, chooses a
   status, opens and closes panels. Nothing is saved anywhere.
   It keeps the status beside each checkmark up to date and shows a toast
   when the checkmark is pressed. */
(function () {
  'use strict';

  var STATUS = {
    'scheduled':         { css: 'scheduled',  icon: 'status-scheduled', span: 'status-scheduled-auto',
                           rich: 'Scheduled for announcement', name: 'Scheduled for announcement' },
    'held-mod':          { css: 'held-mod',   icon: 'status-held-mod',  span: 'status-held-mod-discussion',
                           rich: 'Held for <b>Moderation</b>', name: 'Held for Moderation' },
    'held-admin-reject': { css: 'held-admin', icon: 'status-held-admin', span: 'status-held-admin-reject',
                           rich: 'Held for <b>Editor rejection</b>', name: 'Held for Editor rejection' },
    'held-admin-other':  { css: 'held-admin', icon: 'status-held-admin', span: 'status-held-admin-other',
                           rich: 'Held for <b>Editor - other issue</b>', name: 'Held for Editor - other issue' }
  };
  // The same lines as MEANING in build.py.
  var MEANING = {
    'scheduled': 'Will be in the next announcement',
    'held-mod': 'Will not be announced until the hold is released',
    'held-admin-reject': 'Will not be announced while the editors have it',
    'held-admin-other': 'Will not be announced while the editors have it'
  };
  var NO_PRIMARY = 'Cannot be announced without a primary category';
  var SHORT = { 'scheduled': 'Will be<br>announced' };  // every other status: 'Will not be<br>announced'

  var modal = document.querySelector('.modal');
  var backdrop = document.querySelector('.modal-backdrop');
  var root = document.getElementById('root');
  var rows = Array.prototype.slice.call(document.querySelectorAll('li.submission'));
  var order = rows.map(function (r) { return r.dataset.sub; });
  var state = {};
  var current = null;

  rows.forEach(function (r) {
    var badge = r.querySelector('.checkoff .badge');
    state[r.dataset.sub] = {
      mine: r.querySelector('.checkoff input').checked,
      count: Number(badge.textContent),
      saved: r.dataset.status,
      chosen: r.dataset.status,
      primary: r.dataset.primary === '1',
      title: r.querySelector('.submission-title').textContent
    };
  });

  function meaning(id, st) {
    return (st === 'held-mod' && !state[id].primary) ? NO_PRIMARY : MEANING[st];
  }
  function short(t) { return t.length <= 25 ? t : t.substring(0, 25) + '…'; }
  function setIcon(svg, name) {
    svg.querySelector('use').setAttribute('href', '#ic-' + name);
    svg.setAttribute('viewBox', document.getElementById('ic-' + name).getAttribute('viewBox'));
  }
  function statusIcon(svg, st) {
    setIcon(svg, STATUS[st].icon);
    svg.setAttribute('class', 'statusicon status-' + STATUS[st].css + ' ');
    svg.setAttribute('aria-label', STATUS[st].css === 'held-admin' ? 'Held for the Editors' : STATUS[st].name);
  }

  /* ── The checkmark ─────────────────────────────────────────────── */
  function renderCheck(id) {
    var s = state[id];
    document.querySelectorAll('[data-check="' + id + '"]').forEach(function (box) {
      var input = box.querySelector('input');
      var label = box.querySelector('label');
      var badge = label.querySelector('.badge');
      input.checked = s.mine;
      label.className = s.mine ? 'checked' : '';
      label.querySelector('.sr-only').textContent = (s.mine ? 'Uncheckmark "' : 'Checkmark "') + short(s.title) + '"';
      badge.textContent = s.count;
      badge.setAttribute('aria-label', s.count === 0 ? 'No one has checkmarked' : s.count + ' checkmarked');
      badge.classList.toggle('zero', s.count === 0);
      setIcon(label.querySelector('.checkoff-icon'), s.mine ? 'check-circle' : 'circle');
    });
  }

  /* ── The status ────────────────────────────────────────────────── */
  function renderNote(note, id, st) {
    if (!note) return;
    note.className = note.className.replace(/status-[a-z-]+$/, '') + 'status-' + STATUS[st].css;
    statusIcon(note.querySelector('svg'), st);
    var name = note.querySelector('.status-note-name');
    if (name) {
      // In the editor: the status, then what it means for the next announcement.
      var svg = name.querySelector('svg');
      name.textContent = '';
      name.appendChild(svg);
      name.insertAdjacentHTML('beforeend', ' ' + STATUS[st].rich);
      note.querySelector('.status-note-meaning').textContent = meaning(id, st);
    } else {
      // In a queue row: whether it will be announced.
      note.querySelector('.status-note-meaning').innerHTML = SHORT[st] || 'Will not be<br>announced';
    }
  }

  function renderRowStatus(id) {
    var r = document.querySelector('li.submission[data-sub="' + id + '"]');
    var st = state[id].saved;
    r.dataset.status = st;
    var head = r.querySelector('.card-header');
    head.className = 'has-edge status-' + STATUS[st].css + ' card-header';
    statusIcon(r.querySelector('.header-buttons .statusicon'), st);
    renderNote(r.querySelector('.status-note'), id, st);
  }

  function renderEditorStatus() {
    if (!current) return;
    var st = state[current].chosen;
    modal.querySelectorAll('#status-summary').forEach(function (sum) {
      var span = sum.querySelector('span');
      span.innerHTML = '';
      var tmp = document.createElement('div');
      tmp.innerHTML = '<svg stroke="currentColor" fill="currentColor" stroke-width="0" viewBox="0 0 448 512" height="1em" width="1em"><use></use></svg>' +
        '<span id="' + STATUS[st].span + '">' + STATUS[st].rich + '</span>';
      statusIcon(tmp.querySelector('svg'), st);
      while (tmp.firstChild) span.appendChild(tmp.firstChild);
    });
    modal.querySelectorAll('input[name="sub-status"]').forEach(function (r) {
      r.checked = r.value === st;
      r.closest('label').classList.toggle('active', r.checked);
    });
    renderNote(modal.querySelector('.status-note'), current, st);
  }

  /* ── The toast ─────────────────────────────────────────────────── */
  function toast(id) {
    var s = state[id];
    var st = s.chosen;
    var msg, variant;
    if (!s.mine) {
      msg = 'You removed your checkmark. The status has not changed.';
      variant = 'secondary';
    } else if (st !== s.saved) {
      msg = 'You checkmarked this submission. Its status changes to ' + STATUS[st].name + ' when you save.';
      variant = 'secondary';
    } else if (st === 'scheduled') {
      msg = 'You checkmarked this submission. It is Scheduled for announcement, so it will be in the next announcement.';
      variant = 'success';
    } else {
      msg = 'You checkmarked this submission. The status has not changed: it is ' + STATUS[st].name +
        ', so it ' + meaning(id, st).toLowerCase() + '.';
      variant = 'warning';
    }
    var area = document.getElementById('toastarea');
    area.textContent = '';
    var t = document.createElement('div');
    t.className = 'toast toast-' + variant + ' fade show';
    t.setAttribute('role', 'status');
    t.innerHTML = '<div class="toast-header"><strong class="mr-auto">Checkmark</strong>' +
      '<button type="button" class="ml-2 mb-1 close" aria-label="Close"><span aria-hidden="true">×</span></button></div>' +
      '<div class="toast-body"></div>';
    t.querySelector('.toast-body').textContent = msg;
    t.querySelector('.close').addEventListener('click', function () { t.remove(); });
    // While the editor is open the rest of the page is hidden from screen
    // readers, so the toast goes where they can reach it.
    (current ? modal : document.body).appendChild(area);
    area.appendChild(t);
    clearTimeout(toast.timer);
    toast.timer = setTimeout(function () { t.remove(); }, 8000);
  }

  /* ── Opening and closing the editor ────────────────────────────── */
  function open(id) {
    var tpl = document.getElementById('editor-' + id);
    if (!tpl) return;
    var dlg = modal.querySelector('.modal-dialog');
    dlg.replaceWith(tpl.content.cloneNode(true));
    current = id;
    state[id].chosen = state[id].saved;
    modal.style.display = 'block';
    modal.classList.add('show');
    backdrop.hidden = false;
    document.body.classList.add('modal-open');
    document.body.style.overflow = 'hidden';
    root.setAttribute('aria-hidden', 'true');
    rows.forEach(function (r) {
      var on = r.dataset.sub === id;
      r.classList.toggle('selected', on);
      r.querySelector('.lock-slot').innerHTML = on ? lockHTML('d-none d-md-block') : '';
      r.querySelector('.lock-slot-sm').innerHTML = on ? lockHTML('mr-2 d-md-none') : '';
    });
    renderCheck(id);
    renderEditorStatus();
    history.replaceState(null, '', '?id=' + id);
    modal.focus();
  }

  function close() {
    modal.style.display = 'none';
    modal.classList.remove('show');
    backdrop.hidden = true;
    document.body.classList.remove('modal-open');
    document.body.style.overflow = '';
    root.removeAttribute('aria-hidden');
    document.body.appendChild(document.getElementById('toastarea'));
    rows.forEach(function (r) {
      r.querySelector('.lock-slot').innerHTML = '';
      r.querySelector('.lock-slot-sm').innerHTML = '';
    });
    var was = current;
    current = null;
    history.replaceState(null, '', location.pathname);
    var link = document.querySelector('li.submission[data-sub="' + was + '"] .edit-submission');
    if (link) link.focus();
  }

  var lockTpl = document.querySelector('.locks-display');
  var lockMarkup = lockTpl ? lockTpl.outerHTML : '';
  function lockHTML(cls) {
    return lockMarkup.replace(/class="locks-display [^"]*"/, 'class="locks-display ' + cls + '"');
  }

  /* ── Events ────────────────────────────────────────────────────── */
  document.addEventListener('change', function (e) {
    var t = e.target;
    var box = t.closest('[data-check]');
    if (box && t.type === 'checkbox') {
      var id = box.dataset.check;
      var s = state[id];
      s.mine = t.checked;
      s.count += s.mine ? 1 : -1;
      renderCheck(id);
      toast(id);
      return;
    }
    if (t.name === 'sub-status' && current) {
      state[current].chosen = t.value;
      renderEditorStatus();
    }
  });

  document.addEventListener('click', function (e) {
    var t = e.target;
    var openLink = t.closest('[data-open]');
    if (openLink) { e.preventDefault(); open(openLink.dataset.open); return; }

    var action = t.closest('[data-action]');
    if (action && current) {
      var id = current;
      if (action.dataset.action === 'cancel') {
        state[id].chosen = state[id].saved;
        close();
        return;
      }
      state[id].saved = state[id].chosen;
      renderRowStatus(id);
      if (action.dataset.action === 'next') {
        var next = order[order.indexOf(id) + 1];
        if (next) open(next); else close();
      } else {
        close();
      }
      return;
    }

    // Panels: the main panels and the sidebar panels.
    var toggle = t.closest('.panel-toggle-btn, .sidebar-header .btn');
    if (toggle) {
      var target = document.getElementById(toggle.getAttribute('aria-controls'));
      var openNow = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', openNow ? 'true' : 'false');
      if (target) target.classList.toggle('show', openNow);
      var caret = toggle.querySelector('svg');
      if (caret) setIcon(caret, openNow ? 'caret-down' : 'caret-right');
      return;
    }

    // The abstract.
    if (t.closest('.corner-expand')) {
      t.closest('.abstract').classList.add('expanded');
      return;
    }
    var absBtn = t.closest('#panel-submission .btn-link[aria-expanded]');
    if (absBtn) {
      var abs = modal.querySelector('.abstract');
      var on = absBtn.getAttribute('aria-expanded') !== 'true';
      absBtn.setAttribute('aria-expanded', on ? 'true' : 'false');
      abs.classList.toggle('expanded', on);
      setIcon(absBtn.querySelector('svg'), on ? 'caret-down' : 'caret-right');
    }
  });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && current) {
      state[current].chosen = state[current].saved;
      close();
    }
  });

  /* ── Start ─────────────────────────────────────────────────────── */
  var want = new URLSearchParams(location.search).get('id');
  if (want && state[want]) open(want);
  else current = order[0];
  if (current) { renderCheck(current); renderEditorStatus(); }
})();
