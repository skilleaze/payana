(function(){
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var html = document.documentElement;
  html.classList.add('js');

  /* language */
  var saved = null; try { saved = localStorage.getItem('payana-lang'); } catch(e) {}
  if (saved === 'kn' || saved === 'en') html.setAttribute('data-lang', saved);
  document.querySelectorAll('[data-toggle-lang]').forEach(function(btn){
    btn.addEventListener('click', function(){
      var next = html.getAttribute('data-lang') === 'en' ? 'kn' : 'en';
      html.setAttribute('data-lang', next);
      try { localStorage.setItem('payana-lang', next); } catch(e) {}
    });
  });

  /* mobile menu */
  var burger = document.querySelector('.burger'), menu = document.querySelector('.menu');
  if (burger && menu) burger.addEventListener('click', function(){
    var open = menu.classList.toggle('open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  /* logo intro, home only */
  var intro = document.querySelector('.intro');
  if (intro) {
    var hold = reduce ? 0 : 2300;
    setTimeout(function(){ intro.classList.add('done'); }, hold);
    setTimeout(function(){ intro.classList.add('gone'); }, hold + 1000);
  }

  /* highlight current page in nav */
  var path = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav a[data-page]').forEach(function(a){
    if (a.getAttribute('data-page') === path) a.classList.add('on');
  });

  /* scroll-lit poem words */
  var poem = document.querySelector('[data-words]');
  var words = [];
  if (poem) {
    poem.querySelectorAll('.en, .kn').forEach(function(span){
      var parts = span.textContent.split(' ');
      span.textContent = '';
      parts.forEach(function(p){
        if (!p) return;
        var w = document.createElement('span'); w.className = 'w'; w.textContent = p;
        span.appendChild(w); span.appendChild(document.createTextNode(' '));
        words.push(w);
      });
    });
    words.forEach(function(w){ if (w.textContent === 'first' || w.textContent === 'ಮೊದಲ') w.classList.add('sun'); });
  }

  /* pinned gallery */
  var pin = document.getElementById('pin');
  var track = document.getElementById('track');
  var prog = document.getElementById('prog');
  var count = document.getElementById('count');
  var panels = track ? track.children.length : 0;

  var ticking = false;
  function onScroll(){ if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  function update(){
    ticking = false;
    var vh = window.innerHeight;
    if (pin && track) {
      var r = pin.getBoundingClientRect();
      var total = pin.offsetHeight - (vh - 78);
      var p = Math.min(1, Math.max(0, -(r.top - 78) / total));
      track.style.transform = 'translate3d(' + (-p * (panels - 1) * 100) + 'vw,0,0)';
      prog.style.width = (p * 100) + '%';
      var idx = Math.min(panels, Math.floor(p * panels * 0.999) + 1);
      count.textContent = '0' + idx + ' / 0' + panels;
    }
    if (poem && words.length) {
      var pr = poem.getBoundingClientRect();
      var pp = Math.min(1, Math.max(0, (vh * 0.8 - pr.top) / (pr.height * 0.9)));
      var lit = Math.round(pp * words.length);
      words.forEach(function(w, i){ w.classList.toggle('on', i < lit); });
    }
  }
  if (pin || poem) { window.addEventListener('scroll', onScroll, { passive: true }); window.addEventListener('resize', onScroll); update(); }

  /* reveal */
  var rv = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(e){ if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    rv.forEach(function(el){ io.observe(el); });
  } else { rv.forEach(function(el){ el.classList.add('in'); }); }

  /* videos play only while visible */
  if ('IntersectionObserver' in window) {
    var vio = new IntersectionObserver(function(entries){
      entries.forEach(function(e){
        var v = e.target;
        if (e.isIntersecting) { var pr2 = v.play(); if (pr2 && pr2.catch) pr2.catch(function(){}); }
        else { v.pause(); }
      });
    }, { threshold: 0.05 });
    document.querySelectorAll('video').forEach(function(v){ vio.observe(v); });
  }

  /* package filters */
  var chips = document.querySelectorAll('[data-filter]');
  if (chips.length) {
    chips.forEach(function(chip){
      chip.addEventListener('click', function(){
        chips.forEach(function(c){ c.classList.remove('on'); });
        chip.classList.add('on');
        var f = chip.getAttribute('data-filter');
        document.querySelectorAll('.pkg').forEach(function(card){
          var t = card.getAttribute('data-cat') || '';
          card.classList.toggle('hidden', !(f === 'all' || t.split(' ').indexOf(f) > -1));
        });
      });
    });
  }

  /* enquiry forms: open the mail app with the details filled in */
  document.querySelectorAll('form.enq').forEach(function(form){
    form.addEventListener('submit', function(ev){
      ev.preventDefault();
      var d = new FormData(form), lines = [];
      d.forEach(function(v, k){ if (String(v).trim()) lines.push(k + ': ' + v); });
      var subject = 'Payana enquiry' + (d.get('trip') ? ' - ' + d.get('trip') : '');
      var mail = 'mailto:hello@payana.travel?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
      window.location.href = mail;
    });
  });

  /* prefill trip from ?package= */
  var qp = new URLSearchParams(location.search).get('package');
  var pkgField = document.querySelector('form.enq [name="trip"]');
  if (qp && pkgField) { pkgField.value = qp; }
})();
