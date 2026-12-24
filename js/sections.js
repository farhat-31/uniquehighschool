(function () {
  var esc = function (s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  };
  var thumb = function (p) { return /^images\/(?!uploads\/)/.test(p) ? p.replace(/^images\//, 'thumbs/') : p; };
  var check = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 5 5L20 7"/></svg>';
  var fmtDate = function (d) {
    var t = new Date(d + 'T00:00:00');
    return isNaN(t) ? esc(d) : t.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
  };

  fetch('data/sections.json', { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (data) {
    // home page cards
    var home = document.getElementById('home-sections');
    if (home) {
      home.innerHTML = ['pre-primary', 'primary', 'high-school'].map(function (k) {
        var s = data[k];
        return '<a class="card" href="' + k + '.html"><img src="' + esc(thumb(s.image)) + '" alt="" loading="lazy"><div><h3>' +
          esc(s.name) + '</h3><p><b>' + esc(s.grades) + '</b><br>' + esc(s.tagline) + '</p></div></a>';
      }).join('');
    }

    // section page
    var root = document.getElementById('section');
    if (!root) return;
    var s = data[root.dataset.key];
    if (!s) return;
    var head = document.querySelector('.pagehead');
    // header background is set per page in the HTML (not taken from the cover photo)
    if (head) { head.querySelector('h1').textContent = s.name; head.querySelector('p').textContent = s.grades; }

    var html = '<section class="wrap split top"><div class="prose">' +
      '<p class="eyebrow">' + esc(s.grades) + '</p><h2>' + esc(s.tagline) + '</h2>' +
      esc(s.description).split(/\n+/).map(function (p) { return '<p>' + p + '</p>'; }).join('') +
      '<div class="classchips">' + (s.classes || []).map(function (c) { return '<span>' + esc(c) + '</span>'; }).join('') + '</div>' +
      (s.timings ? '<p class="note"><strong>Timings:</strong> ' + esc(s.timings) + '</p>' : '') +
      '</div><div>' + (s.image ? '<img class="round zoom" src="' + esc(s.image) + '" alt="' + esc(s.name) + '">' : '') + '</div></section>';

    if (s.highlights && s.highlights.length) {
      html += '<section class="wrap"><div class="panel"><h2>Highlights</h2><ul class="ticks two-col">' +
        s.highlights.map(function (h) { return '<li>' + check + '<span>' + esc(h) + '</span></li>'; }).join('') + '</ul></div></section>';
    }

    var ups = (s.updates || []).slice().sort(function (a, b) { return (b.date || '').localeCompare(a.date || ''); });
    if (ups.length) {
      html += '<section class="wrap"><div class="sechead"><div><p class="eyebrow">News &amp; notices</p><h2>Latest updates</h2></div></div><div class="updates">' +
        ups.map(function (u) {
          return '<article class="update">' + (u.image ? '<img class="zoom" src="' + esc(thumb(u.image)) + '" data-full="' + esc(u.image) + '" alt="" loading="lazy">' : '') +
            '<div><time>' + fmtDate(u.date) + '</time><h3>' + esc(u.title) + '</h3><p>' + esc(u.text).replace(/\n/g, '<br>') + '</p></div></article>';
        }).join('') + '</div></section>';
    }

    if (s.photos && s.photos.length) {
      html += '<section class="wrap"><div class="sechead"><div><p class="eyebrow">Photos</p><h2>' + esc(s.name) + ' moments</h2></div><a class="more-link" href="gallery.html">Full gallery →</a></div><div class="mosaic">' +
        s.photos.map(function (p) { return '<img class="zoom" src="' + esc(thumb(p)) + '" data-full="' + esc(p) + '" alt="" loading="lazy">'; }).join('') + '</div></section>';
    }
    root.innerHTML = html;
    if (window.uhsReveal) window.uhsReveal(root);
  }).catch(function () {
    var root = document.getElementById('section');
    if (root) root.innerHTML = '<section class="wrap"><p class="muted">Could not load section details. Open the site through the server (python server.py).</p></section>';
  });
})();
