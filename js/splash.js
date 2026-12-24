// Intro splash: logo, school name, "Since 1989", then the screen lifts away. Plays once per visit.
(function () {
  var splash = document.getElementById('splash');
  if (!splash) return;
  if (document.documentElement.classList.contains('nosplash')) { splash.remove(); return; }

  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var done = false, timer;
  function finish() {
    if (done) return; done = true; clearTimeout(timer);
    try { sessionStorage.setItem('uhs_intro', '1'); } catch (e) {}
    splash.classList.add('leaving');
    setTimeout(function () { splash.classList.add('out'); }, reduce ? 0 : 450);
    setTimeout(function () {
      document.documentElement.classList.add('nosplash');
      splash.remove();
    }, reduce ? 600 : 1650);
  }
  splash.addEventListener('click', finish);
  addEventListener('keydown', function (e) { if (!done && /^(Escape|Enter| )$/.test(e.key)) finish(); });
  timer = setTimeout(finish, reduce ? 1800 : 6600);
})();
