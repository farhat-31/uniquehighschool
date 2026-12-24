(function () {
  // (intro splash lives in js/splash.js)
  // mobile menu
  var burger = document.querySelector('.burger'), nav = document.querySelector('nav.main');
  if (burger) burger.addEventListener('click', function () {
    var o = nav.classList.toggle('open'); burger.setAttribute('aria-expanded', o);
  });
  var mores = document.querySelectorAll('.more');
  mores.forEach(function (more) {
    more.querySelector('button').addEventListener('click', function (e) {
      e.stopPropagation();
      mores.forEach(function (m) { if (m !== more) m.classList.remove('open'); });
      var o = more.classList.toggle('open'); this.setAttribute('aria-expanded', o);
    });
  });
  document.addEventListener('click', function () { mores.forEach(function (m) { m.classList.remove('open'); }); });

  // back to top + header shadow once scrolled
  var top = document.querySelector('.totop'), header = document.querySelector('header.site');
  addEventListener('scroll', function () {
    top.classList.toggle('show', scrollY > 600);
    if (header) header.classList.toggle('scrolled', scrollY > 10);
  }, { passive: true });

  // gentle fade-up of sections as they scroll into view
  var reduceMotion = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var io = false && ('IntersectionObserver' in window && !reduceMotion) ? new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 }) : null;
  window.uhsReveal = function (root) {
    if (!io) return;
    (root || document).querySelectorAll('main > section.wrap, #section > section, .cards > .card, .stats .wrap > div, footer .cols > div').forEach(function (el, i) {
      if (el.classList.contains('reveal')) return;
      el.classList.add('reveal');
      el.style.transitionDelay = (el.matches('.card, .stats .wrap > div, footer .cols > div') ? (i % 4) * 90 : 0) + 'ms';
      io.observe(el);
    });
  };
  window.uhsReveal(document);
  top.addEventListener('click', function () { scrollTo({ top: 0, behavior: 'smooth' }); });

  // hero slider
  var slides = document.querySelectorAll('.slide');
  if (slides.length) {
    var dots = document.querySelectorAll('.dots button'), i = 0, t;
    var go = function (n) {
      slides[i].classList.remove('on'); dots[i].classList.remove('on');
      i = (n + slides.length) % slides.length;
      slides[i].classList.add('on'); dots[i].classList.add('on');
      clearInterval(t); t = setInterval(function () { go(i + 1); }, 5000);
    };
    dots.forEach(function (d, k) { d.addEventListener('click', function () { go(k); }); });
    document.querySelector('.sl.prev').addEventListener('click', function () { go(i - 1); });
    document.querySelector('.sl.next').addEventListener('click', function () { go(i + 1); });
    go(0);
  }

  // gallery filter
  var tabs = document.querySelectorAll('.tabs button');
  tabs.forEach(function (b) {
    b.addEventListener('click', function () {
      tabs.forEach(function (x) { x.classList.remove('on'); }); b.classList.add('on');
      var f = b.dataset.f;
      document.querySelectorAll('.grid figure').forEach(function (fg) {
        fg.classList.toggle('hide', f !== 'all' && fg.dataset.c !== f);
      });
    });
  });

  // lightbox
  var lb = document.createElement('div');
  lb.className = 'lb';
  lb.innerHTML = '<img alt=""><button class="x" aria-label="Close">×</button><button class="p" aria-label="Previous">‹</button><button class="n" aria-label="Next">›</button><div class="cnt"></div>';
  document.body.appendChild(lb);
  var img = lb.querySelector('img'), cnt = lb.querySelector('.cnt'), list = [], idx = 0;
  var visible = function () {
    return Array.prototype.filter.call(document.querySelectorAll('img.zoom'), function (el) { return el.offsetParent !== null; });
  };
  var show = function (k) {
    idx = (k + list.length) % list.length;
    var el = list[idx]; img.src = el.dataset.full || el.src; img.alt = el.alt;
    cnt.textContent = (idx + 1) + ' / ' + list.length;
  };
  document.addEventListener('click', function (e) {
    var el = e.target.closest && e.target.closest('img.zoom');
    if (!el) return;
    list = visible(); show(list.indexOf(el)); lb.classList.add('open');
  });
  var close = function () { lb.classList.remove('open'); img.src = ''; };
  lb.querySelector('.x').onclick = close;
  lb.querySelector('.p').onclick = function () { show(idx - 1); };
  lb.querySelector('.n').onclick = function () { show(idx + 1); };
  lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
  addEventListener('keydown', function (e) {
    if (!lb.classList.contains('open')) return;
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowLeft') show(idx - 1);
    if (e.key === 'ArrowRight') show(idx + 1);
  });

  // contact form -> mailto
  var form = document.getElementById('cform');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var d = new FormData(form);
    var body = 'Name: ' + d.get('name') + '\nPhone: ' + d.get('phone') + '\n\n' + d.get('msg');
    location.href = 'mailto:uniquehighschool100@gmail.com?subject=' + encodeURIComponent('Website enquiry from ' + d.get('name')) + '&body=' + encodeURIComponent(body);
  });
})();
