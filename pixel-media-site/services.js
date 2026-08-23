/* Services dropdown — pointer, keyboard and touch.
   Loaded on every page, including the homepage. */

'use strict';

(function () {
  var drop = document.querySelector('.drop');
  if (!drop) { return; }

  var btn  = drop.querySelector('.drop__t');
  var menu = drop.querySelector('.drop__m');
  var hold;
  /* hover already opened it, so the next click should keep it open rather
     than toggle it straight back shut */
  var viaHover = false;

  function open(on) {
    drop.classList.toggle('is-open', on);
    btn.setAttribute('aria-expanded', on ? 'true' : 'false');
  }

  /* pointer: open on enter, close on leave with a short grace period so the
     diagonal trip from button to menu doesn't dismiss it */
  drop.addEventListener('mouseenter', function () {
    clearTimeout(hold);
    if (!window.matchMedia('(hover: hover)').matches) { return; }
    if (!drop.classList.contains('is-open')) { viaHover = true; }
    open(true);
  });
  drop.addEventListener('mouseleave', function () {
    if (!window.matchMedia('(hover: hover)').matches) { return; }
    hold = setTimeout(function () { viaHover = false; open(false); }, 180);
  });

  /* click works on touch, and for anyone who prefers it */
  btn.addEventListener('click', function (e) {
    e.preventDefault();
    if (viaHover) { viaHover = false; open(true); return; }
    open(!drop.classList.contains('is-open'));
  });

  /* keyboard: Escape closes and returns focus, arrows walk the list */
  drop.addEventListener('keydown', function (e) {
    var links = Array.prototype.slice.call(menu.querySelectorAll('a'));
    var at = links.indexOf(document.activeElement);

    if (e.key === 'Escape') {
      open(false);
      btn.focus();
      return;
    }
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      if (!drop.classList.contains('is-open')) { open(true); }
      (links[at + 1] || links[0]).focus();
      return;
    }
    if (e.key === 'ArrowUp') {
      e.preventDefault();
      (links[at - 1] || links[links.length - 1]).focus();
    }
  });

  /* focus leaving the whole group closes it */
  drop.addEventListener('focusout', function (e) {
    if (!drop.contains(e.relatedTarget)) { open(false); }
  });

  document.addEventListener('click', function (e) {
    if (!drop.contains(e.target)) { open(false); }
  });
})();
