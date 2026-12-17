/* Home v3 draft: hero "Try it" audio, Hear the difference (trade + robot/Revo voice), trade showcase,
   sample-call player (reuses HEAR_SAMPLE_CONFIG from js/hear-sample-config.js) and the card info tips. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var mobileQ = window.matchMedia('(max-width: 640px)');

  /* Closed pill + option list. The trigger is hidden above 640px; desktop keeps the list. */
  function mountMobileSelect(host, panel, itemSel, labelOf, iconOf, onToggle) {
    var trigger = document.createElement('button');
    trigger.type = 'button';
    trigger.className = 'hv3-mselect';
    trigger.setAttribute('aria-haspopup', 'listbox');
    trigger.setAttribute('aria-expanded', 'false');
    trigger.innerHTML = '<span class="hv3-mselect__icon"></span><span class="hv3-mselect__label"></span><span class="hv3-mselect__chev" aria-hidden="true"></span>';
    panel.classList.add('hv3-mselect__list');
    panel.setAttribute('role', 'listbox');
    host.insertBefore(trigger, panel);

    function selected() {
      return panel.querySelector(itemSel + '[aria-pressed="true"]') || panel.querySelector(itemSel);
    }
    function sync() {
      var b = selected();
      if (!b) return;
      trigger.querySelector('.hv3-mselect__label').textContent = labelOf(b);
      var src = iconOf(b);
      trigger.querySelector('.hv3-mselect__icon').innerHTML = src ? '<img src="' + src + '" alt="">' : '';
    }
    function setOpen(open) {
      if (open && !mobileQ.matches) return;
      host.classList.toggle('is-open', open);
      trigger.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (onToggle) onToggle(open);
    }
    trigger.addEventListener('click', function () {
      if (!mobileQ.matches) return;
      setOpen(!host.classList.contains('is-open'));
    });
    panel.addEventListener('click', function (e) {
      if (!e.target.closest(itemSel)) return;
      setTimeout(function () { sync(); setOpen(false); }, 0);
    });
    document.addEventListener('click', function (e) {
      if (!host.contains(e.target)) setOpen(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') setOpen(false);
    });
    if (window.MutationObserver) {
      var mo = new MutationObserver(sync);
      panel.querySelectorAll(itemSel).forEach(function (b) {
        mo.observe(b, { attributes: true, attributeFilter: ['aria-pressed'] });
      });
    }
    sync();
  }
  function fmt(t) { t = Math.max(0, Math.floor(t || 0)); return Math.floor(t / 60) + ':' + ('0' + (t % 60)).slice(-2); }

  // One audio element at a time across the page
  var current = null;
  function claim(audio, stopFn) { if (current && current.audio !== audio) current.stop(); current = { audio: audio, stop: stopFn }; }

  /* ---------- Hero nav: mobile menu + hide on scroll down / show on scroll up ---------- */
  var nav = $('.hv3-nav');
  var navMenuBtn = nav && $('.hv3-nav__menu', nav);
  var navLinks = nav && $('#hv3-nav-links');
  var navSlot = null;
  if (nav) {
    navSlot = document.createElement('div');
    navSlot.className = 'hv3-nav-slot';
    navSlot.setAttribute('aria-hidden', 'true');
    nav.parentNode.insertBefore(navSlot, nav);

    var setNavOpen = function (open) {
      nav.classList.toggle('is-open', open);
      if (navMenuBtn) {
        navMenuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
        navMenuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      }
    };
    if (navMenuBtn && navLinks) {
      navMenuBtn.addEventListener('click', function (e) {
        e.stopPropagation();
        setNavOpen(!nav.classList.contains('is-open'));
      });
      navLinks.querySelectorAll('a').forEach(function (a) {
        a.addEventListener('click', function () { setNavOpen(false); });
      });
      document.addEventListener('click', function (e) {
        if (!nav.contains(e.target)) setNavOpen(false);
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') setNavOpen(false);
      });
    }

    var lastScrollY = window.scrollY || 0;
    var navPinned = false;
    var heroTitle = $('.hv3-hero__title');
    /* Sheet uses overflow:clip, which traps position:fixed — park pinned nav on body. */
    var navHomeParent = nav.parentNode;
    var isMobileNav = function () {
      return window.matchMedia('(max-width: 640px)').matches;
    };
    /* Mobile: wait until the hero title is off-screen before hiding. Desktop keeps a short offset. */
    var canHideNav = function (y) {
      if (isMobileNav() && heroTitle) {
        return heroTitle.getBoundingClientRect().bottom <= 0;
      }
      return y > 80;
    };
    var syncNavSlot = function () {
      if (!navSlot) return;
      navSlot.style.height = navPinned ? nav.offsetHeight + 'px' : '0px';
    };
    var pinNav = function () {
      if (navPinned) return;
      navSlot.style.height = nav.offsetHeight + 'px';
      navPinned = true;
      nav.classList.add('is-pinned');
      document.body.appendChild(nav);
    };
    var unpinNav = function () {
      if (!navPinned) return;
      navPinned = false;
      nav.classList.remove('is-pinned', 'is-hidden');
      navHomeParent.insertBefore(nav, navSlot.nextSibling);
      navSlot.style.height = '0px';
    };
    var onScrollNav = function () {
      var y = window.scrollY || document.documentElement.scrollTop || 0;
      var goingDown = y > lastScrollY + 2;
      var goingUp = y < lastScrollY - 2;
      if (y > 24) {
        pinNav();
        if (goingDown && canHideNav(y)) {
          nav.classList.add('is-hidden');
          setNavOpen(false);
        } else if (goingUp) {
          nav.classList.remove('is-hidden');
        }
      } else {
        unpinNav();
      }
      lastScrollY = y;
    };
    window.addEventListener('scroll', onScrollNav, { passive: true });
    window.addEventListener('resize', syncNavSlot);
    syncNavSlot();
  }

  /* ---------- Hero "Try it" ---------- */
  var tryBtn = $('.hv3-try');
  if (tryBtn) {
    var tryAudio = new Audio(); tryAudio.preload = 'none'; tryAudio.src = tryBtn.getAttribute('data-audio');
    var tryTime = $('.hv3-try__time', tryBtn);
    var stopTry = function () { tryAudio.pause(); tryBtn.classList.remove('is-playing'); };
    tryBtn.addEventListener('click', function () {
      if (tryAudio.paused) { claim(tryAudio, stopTry); tryAudio.play(); tryBtn.classList.add('is-playing'); tryTime.hidden = false; }
      else stopTry();
    });
    tryAudio.addEventListener('timeupdate', function () { tryTime.textContent = fmt(tryAudio.currentTime) + ' / ' + fmt(tryAudio.duration); });
    tryAudio.addEventListener('ended', function () { stopTry(); tryAudio.currentTime = 0; });
  }

  /* ---------- Hear the difference ---------- */
  var voice = $('.hv3-voice');
  if (voice) {
    var vAudio = new Audio(); vAudio.preload = 'metadata';
    var which = 'revo';
    vAudio.src = voice.getAttribute('data-revo');
    var fill = $('.hv3-progress__fill', voice), knob = $('.hv3-progress__knob', voice), bar = $('.hv3-progress', voice);
    var cur = $('.cur', voice), dur = $('.dur', voice);
    var stopV = function () { vAudio.pause(); voice.classList.remove('is-playing'); };
    var draw = function () {
      var p = vAudio.duration ? vAudio.currentTime / vAudio.duration * 100 : 0;
      fill.style.width = p + '%'; knob.style.left = p + '%'; bar.setAttribute('aria-valuenow', Math.round(p));
      cur.textContent = fmt(vAudio.currentTime);
    };
    vAudio.addEventListener('loadedmetadata', function () { dur.textContent = fmt(vAudio.duration); draw(); });
    vAudio.addEventListener('timeupdate', draw);
    vAudio.addEventListener('ended', function () { stopV(); vAudio.currentTime = 0; draw(); });
    $('.hv3-voice__play', voice).addEventListener('click', function () {
      if (vAudio.paused) { claim(vAudio, stopV); vAudio.play(); voice.classList.add('is-playing'); } else stopV();
    });
    $$('[data-skip]', voice).forEach(function (b) {
      b.addEventListener('click', function () { vAudio.currentTime = Math.max(0, Math.min((vAudio.duration || 0), vAudio.currentTime + Number(b.getAttribute('data-skip')))); });
    });
    var seek = function (e) { var r = bar.getBoundingClientRect(); if (vAudio.duration) vAudio.currentTime = Math.min(1, Math.max(0, (e.clientX - r.left) / r.width)) * vAudio.duration; };
    bar.addEventListener('click', seek);
    bar.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') vAudio.currentTime += 5; if (e.key === 'ArrowLeft') vAudio.currentTime -= 5; });
    var loadVoice = function (keepTime, resume) {
      var t = keepTime ? vAudio.currentTime : 0;
      var playing = resume && !vAudio.paused;
      if (!resume) stopV();
      vAudio.src = voice.getAttribute('data-' + which);
      vAudio.addEventListener('loadedmetadata', function once() {
        vAudio.removeEventListener('loadedmetadata', once);
        if (keepTime) vAudio.currentTime = Math.min(t, vAudio.duration || t);
        draw();
        if (playing) { claim(vAudio, stopV); vAudio.play(); voice.classList.add('is-playing'); }
      });
    };
    var toggle = $('.hv3-voice__toggle', voice);
    toggle.addEventListener('click', function () {
      which = which === 'revo' ? 'robot' : 'revo';
      voice.setAttribute('data-voice', which);
      toggle.setAttribute('aria-pressed', which === 'revo' ? 'true' : 'false');
      toggle.setAttribute('aria-label', which === 'revo' ? 'Revo voice on. Switch to the robot voice' : 'Robot voice on. Switch to the Revo voice');
      loadVoice(true, true);
    });
    var bannerHost = $('.hv3-voice__banner', voice);
    var banner = $('.hv3-voice__banner img.bg', voice);
    var title = $('.hv3-voice__title', voice);
    var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var swapTimer = null;
    var CROSS_MS = 480;

    function clearSwapTimer() {
      if (swapTimer) { clearTimeout(swapTimer); swapTimer = null; }
    }

    function settleTitle(name) {
      $$('.hv3-voice__title', bannerHost).forEach(function (el, i, all) {
        if (i === all.length - 1) {
          el.classList.remove('is-exit', 'is-enter-from');
          el.textContent = name;
          title = el;
        } else {
          el.remove();
        }
      });
    }

    function settleBanner(src) {
      $$('.hv3-voice__banner img.bg', bannerHost).forEach(function (el, i, all) {
        if (i === all.length - 1) {
          el.classList.remove('is-exit', 'is-enter-from');
          el.src = src;
          banner = el;
        } else {
          el.remove();
        }
      });
    }

    function crossTitle(name) {
      if (!title || title.textContent === name) return;
      if (reduceMotion) { settleTitle(name); return; }

      var outgoing = title;
      var incoming = outgoing.cloneNode(false);
      incoming.className = 'hv3-voice__title is-enter-from';
      incoming.textContent = name;
      bannerHost.appendChild(incoming);
      // Force the "from left" state before enabling the enter transition.
      void incoming.offsetWidth;
      outgoing.classList.add('is-exit');
      incoming.classList.remove('is-enter-from');
      title = incoming;

      window.setTimeout(function () {
        if (outgoing.parentNode) outgoing.remove();
      }, CROSS_MS);
    }

    function crossBanner(src) {
      if (!banner || banner.getAttribute('src') === src) return;
      if (reduceMotion) { settleBanner(src); return; }

      var outgoing = banner;
      var incoming = outgoing.cloneNode(false);
      incoming.className = 'bg is-enter-from';
      incoming.alt = '';
      incoming.loading = 'eager';
      incoming.src = src;
      outgoing.after(incoming);
      void incoming.offsetWidth;
      outgoing.classList.add('is-exit');
      incoming.classList.remove('is-enter-from');
      banner = incoming;

      window.setTimeout(function () {
        if (outgoing.parentNode) outgoing.remove();
      }, CROSS_MS);
    }

    function swapTrade(btn) {
      var name = btn.getAttribute('data-name');
      var src = btn.getAttribute('data-banner');
      clearSwapTimer();
      // If a previous crossfade is mid-flight, snap to the newest pair cleanly.
      settleTitle(title ? title.textContent : name);
      settleBanner(banner ? banner.getAttribute('src') : src);
      crossBanner(src);
      crossTitle(name);
      swapTimer = setTimeout(function () {
        settleTitle(name);
        settleBanner(src);
        swapTimer = null;
      }, CROSS_MS + 40);
    }

    $$('.hv3-hear__menu .hv3-trade-btn').forEach(function (b, i, all) {
      b.addEventListener('click', function () {
        if (b.getAttribute('aria-pressed') === 'true') return;
        all.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        swapTrade(b);
        voice.setAttribute('data-revo', b.getAttribute('data-revo'));
        voice.setAttribute('data-robot', b.getAttribute('data-robot'));
        loadVoice(false, false);
      });
    });

    var hearMenu = $('.hv3-hear__menu');
    if (hearMenu && hearMenu.parentNode) {
      var hearSelect = document.createElement('div');
      hearSelect.className = 'hv3-hear__select';
      hearMenu.parentNode.insertBefore(hearSelect, hearMenu);
      hearSelect.appendChild(hearMenu);
      mountMobileSelect(hearSelect, hearMenu, '.hv3-trade-btn', function (b) {
        return b.getAttribute('data-name') || '';
      }, function (b) {
        var img = $('img.off', b);
        return img ? img.getAttribute('src') : '';
      });
    }
  }

  /* ---------- Built for home services: trade showcase ---------- */
  var show = $('.hv3-showcase');
  if (show) {
    var photo = $('.hv3-showcase__photo img.bg', show);
    var quote = $('[data-quote]', show);
    var steps = $('[data-steps]', show);
    var buttons = $$('.hv3-pick__btn', show);
    /* 3 steps × 3.2s = 9.6s per trade; fade matches CSS .35s so the handoff doesn’t hitch */
    var STEP_MS = 3200;
    var TRADE_MS = 9600;
    var FADE_MS = 350;
    var TICK_MS = 100;
    var tradeIndex = Math.max(0, buttons.findIndex(function (b) { return b.getAttribute('aria-pressed') === 'true'; }));
    var stepIndex = 0;
    var stepCount = Math.max(1, $$('li', steps).length);
    var cycleStartedAt = 0;
    var tickTimer = null;
    var fadeTimer = null;
    var isVisible = false;
    var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    function clearFade() {
      if (fadeTimer) { clearTimeout(fadeTimer); fadeTimer = null; }
    }

    function paintSteps() {
      var items = $$('li', steps);
      stepCount = items.length || stepCount;
      items.forEach(function (li, i) {
        li.classList.toggle('is-active', i === stepIndex);
        li.classList.toggle('is-done', i < stepIndex);
      });
    }

    function renderSteps(list, active) {
      stepIndex = typeof active === 'number' ? active : 0;
      steps.innerHTML = list.map(function (s, n) {
        var cls = n === stepIndex ? ' class="is-active"' : (n < stepIndex ? ' class="is-done"' : '');
        return '<li' + cls + '><b>' + (n + 1) + '</b>' + s.replace(/</g, '&lt;') + '</li>';
      }).join('');
      stepCount = list.length;
    }

    function applyTrade(index, animate) {
      var b = buttons[index];
      if (!b) return;
      tradeIndex = index;
      buttons.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });

      var nextPhoto = b.getAttribute('data-photo');
      var nextQuote = b.getAttribute('data-quote');
      var nextSteps = JSON.parse(b.getAttribute('data-steps'));

      function commit() {
        photo.src = nextPhoto;
        quote.textContent = nextQuote;
        renderSteps(nextSteps, 0);
        /* Clock starts when the new trade is visible — avoids mid-fade step jumps */
        cycleStartedAt = Date.now();
      }

      if (!animate || reduceMotion) {
        photo.classList.remove('is-fading');
        quote.classList.remove('is-fading');
        steps.classList.remove('is-fading');
        commit();
        return;
      }

      photo.classList.add('is-fading');
      quote.classList.add('is-fading');
      steps.classList.add('is-fading');
      clearFade();
      fadeTimer = setTimeout(function () {
        commit();
        photo.classList.remove('is-fading');
        quote.classList.remove('is-fading');
        steps.classList.remove('is-fading');
        fadeTimer = null;
      }, FADE_MS);
    }

    function stopAutoplay() {
      if (tickTimer) { clearInterval(tickTimer); tickTimer = null; }
    }

    function tick() {
      if (reduceMotion || !isVisible || document.hidden || buttons.length < 2) return;
      /* Hold during crossfade so steps don’t snap to 1 under a half-faded list */
      if (fadeTimer) return;
      var elapsed = Date.now() - cycleStartedAt;
      if (elapsed >= TRADE_MS) {
        applyTrade((tradeIndex + 1) % buttons.length, true);
        return;
      }
      var nextStep = Math.min(stepCount - 1, Math.floor(elapsed / STEP_MS));
      if (nextStep !== stepIndex) {
        stepIndex = nextStep;
        paintSteps();
      }
    }

    /* resetCycle: true on trade pick / fresh start; false when only re-entering view */
    function startAutoplay(resetCycle) {
      if (reduceMotion || !isVisible || document.hidden || buttons.length < 2) {
        stopAutoplay();
        return;
      }
      if (resetCycle || !tickTimer) cycleStartedAt = Date.now();
      if (!tickTimer) tickTimer = setInterval(tick, TICK_MS);
    }

    function selectTrade(index) {
      applyTrade(index, true);
      startAutoplay(true);
    }

    buttons.forEach(function (b, i) {
      b.addEventListener('click', function () { selectTrade(i); });
    });

    var pick = $('.hv3-pick', show);
    if (pick && buttons.length) {
      var pickList = document.createElement('div');
      buttons.forEach(function (b) { pickList.appendChild(b); });
      pick.appendChild(pickList);
      mountMobileSelect(pick, pickList, '.hv3-pick__btn', function (b) {
        var label = $('.l', b);
        return label ? label.textContent : '';
      }, function (b) {
        var img = $('img.off', b);
        return img ? img.getAttribute('src') : '';
      }, function (open) {
        if (open) stopAutoplay();
        else if (isVisible) startAutoplay(false);
      });
    }

    paintSteps();

    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        var wasVisible = isVisible;
        isVisible = entries[0].isIntersecting;
        if (isVisible) startAutoplay(!wasVisible);
        else stopAutoplay();
      }, { threshold: 0.25, rootMargin: '0px' });
      io.observe(show);
    } else {
      isVisible = true;
      startAutoplay(true);
    }

    document.addEventListener('visibilitychange', function () {
      if (document.hidden) stopAutoplay();
      else if (isVisible) startAutoplay(false);
    });
  }

  /* ---------- Explore the app: examples dropdown on mobile ---------- */
  var exploreExamples = $('.hv3-explore__examples');
  if (exploreExamples) {
    var explorePills = $('.hv3-pills', exploreExamples);
    var exploreBtns = $$('.hv3-pill', explorePills);
    if (explorePills && exploreBtns.length) {
      exploreBtns[0].setAttribute('aria-pressed', 'true');
      exploreBtns.slice(1).forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
      exploreBtns.forEach(function (b) {
        b.addEventListener('click', function () {
          exploreBtns.forEach(function (x) {
            x.setAttribute('aria-pressed', x === b ? 'true' : 'false');
          });
        });
      });
      mountMobileSelect(exploreExamples, explorePills, '.hv3-pill', function (b) {
        return (b.textContent || '').trim();
      }, function (b) {
        var img = $('img', b);
        return img ? img.getAttribute('src') : '';
      });
    }
  }

  /* Hear a sample call: legacy .hear-sample-* markup + js/hear-sample.js */

  /* ---------- Footer mark: subtle letter-by-letter rise when the sticky footer peels open ---------- */
  var foot = $('.hv3-foot');
  var sheet = $('.hv3-sheet');
  var stage = foot && $('.hv3-foot__stage', foot);
  if (foot && sheet && stage && $('.hv3-foot__letter', foot)) {
    var markShown = false;
    var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    function atPageEnd() {
      var maxY = Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
      return window.scrollY >= maxY - 16;
    }

    /* Fire as soon as the sheet edge lifts off the stage (first peek of the mark). */
    function markVisible() {
      if (atPageEnd()) return true;
      var sheetBottom = sheet.getBoundingClientRect().bottom;
      var stageRect = stage.getBoundingClientRect();
      return sheetBottom < stageRect.bottom - 8;
    }

    function markHidden() {
      var sheetBottom = sheet.getBoundingClientRect().bottom;
      var stageRect = stage.getBoundingClientRect();
      return sheetBottom > stageRect.bottom + 32;
    }

    function syncMark() {
      if (reduceMotion) {
        foot.classList.add('is-mark-in');
        markShown = true;
        return;
      }
      if (markVisible()) {
        if (!markShown) {
          markShown = true;
          /* Restart transition so the first arrival always plays */
          foot.classList.remove('is-mark-in');
          void foot.offsetWidth;
          foot.classList.add('is-mark-in');
        }
      } else if (markHidden() && markShown) {
        markShown = false;
        foot.classList.remove('is-mark-in');
      }
    }

    window.addEventListener('scroll', syncMark, { passive: true });
    window.addEventListener('resize', syncMark);
    syncMark();
  }

  /* v3 trade pages and /hear-a-sample-call still use the .hv3-sample player. */
  /* ---------- Hear a sample call ---------- */
  var sample = $('.hv3-sample');
  var cfg = (typeof HEAR_SAMPLE_CONFIG !== 'undefined') ? HEAR_SAMPLE_CONFIG : null;
  if (sample && cfg) {
    var sAudio = new Audio(); sAudio.preload = 'metadata'; sAudio.volume = 0.7;
    var list = $('.hv3-transcript', sample), titleEl = $('[data-title]', sample), photoEl = $('.hv3-sample__photo img', sample);
    var sCur = $('.hv3-player .cur', sample), sDur = $('.hv3-player .dur', sample), track = $('.hv3-player__track', sample), trackFill = $('i', track);
    var defaultPhoto = photoEl.getAttribute('src');
    var msgs = [];
    var stopS = function () { sAudio.pause(); sample.classList.remove('is-playing'); };
    var render = function (key) {
      var c = cfg[key]; if (!c) return;
      stopS();
      titleEl.textContent = c.title;
      photoEl.src = (key === 'home' || sample.hasAttribute('data-keep-photo')) ? defaultPhoto : c.image;
      list.innerHTML = '';
      msgs = c.messages.map(function (m) {
        var el = document.createElement('div');
        var agent = m.type === 'agent';
        el.className = 'hv3-msg ' + (agent ? 'hv3-msg--agent' : 'hv3-msg--client');
        el.innerHTML = '<div class="hv3-msg__who"><img src="/images/home-v3/sample-avatar-' + (agent ? 'agent' : 'customer') + '.png" alt="">' + (agent ? 'Revo Agent' : 'Customer') + '</div><div class="hv3-msg__text"></div>';
        el.querySelector('.hv3-msg__text').textContent = m.text;
        list.appendChild(el);
        return { t: m.time, el: el };
      });
      sAudio.src = c.audio.replace(/^\.\//, '/');
      sync();
    };
    var sync = function () {
      var t = sAudio.currentTime, started = t > 0 || !sAudio.paused, last = null;
      msgs.forEach(function (m, i) {
        var show = !started ? i < 3 : m.t <= t + 0.2;
        m.el.classList.toggle('is-future', !show);
        if (show) last = m.el;
      });
      if (started && last) list.scrollTop = last.offsetTop - list.offsetTop - 40;
      sCur.textContent = fmt(t);
      trackFill.style.width = (sAudio.duration ? t / sAudio.duration * 100 : 0) + '%';
    };
    sAudio.addEventListener('loadedmetadata', function () { sDur.textContent = fmt(sAudio.duration); });
    sAudio.addEventListener('timeupdate', sync);
    sAudio.addEventListener('ended', function () { stopS(); });
    sAudio.addEventListener('error', function () { sDur.textContent = 'audio not available'; });
    $('.hv3-player__play', sample).addEventListener('click', function () {
      if (sAudio.paused) { claim(sAudio, stopS); sAudio.play(); sample.classList.add('is-playing'); } else stopS();
    });
    track.addEventListener('click', function (e) { var r = track.getBoundingClientRect(); if (sAudio.duration) { sAudio.currentTime = (e.clientX - r.left) / r.width * sAudio.duration; sync(); } });
    $('.hv3-player__vol input', sample).addEventListener('input', function (e) { sAudio.volume = Number(e.target.value); });
    var tabs = $$('.hv3-sample__tab', sample);
    tabs.forEach(function (b) {
      b.addEventListener('click', function () {
        tabs.forEach(function (x) { x.setAttribute('aria-selected', x === b ? 'true' : 'false'); });
        render(b.getAttribute('data-key'));
      });
    });
    render(sample.getAttribute('data-default') || 'home');
  }

  /* ---------- Info tips on the app cards (tap on touch screens) ---------- */
  $$('.hv3-info').forEach(function (b) {
    b.addEventListener('click', function (e) { e.preventDefault(); b.setAttribute('aria-expanded', b.getAttribute('aria-expanded') === 'true' ? 'false' : 'true'); });
    b.addEventListener('blur', function () { b.setAttribute('aria-expanded', 'false'); });
  });
})();

/* Explainer video: one click to play.
   The privacy-enhanced YouTube player is preloaded behind the poster when the section
   gets close to the viewport, so the visitor's click starts it directly (browsers such as
   Brave and iOS Safari block a player that is only created after the click from autoplaying).
   Visitors who opted out of ad tracking (GPC / revo_ad_optout) get the player only on click. */
(function () {
  var btn = document.querySelector('.hv3-video__poster');
  if (!btn) return;
  var frame = btn.parentNode;
  var id = btn.getAttribute('data-yt');
  var iframe = null, ready = false, wantPlay = false;
  var base = 'https://www.youtube-nocookie.com/embed/' + id + '?enablejsapi=1&rel=0&modestbranding=1&playsinline=1&origin=' + encodeURIComponent(location.origin);

  function send(func) {
    if (iframe && iframe.contentWindow) iframe.contentWindow.postMessage(JSON.stringify({ event: 'command', func: func, args: [] }), '*');
  }
  function build(autoplay) {
    if (iframe) return;
    iframe = document.createElement('iframe');
    iframe.src = base + (autoplay ? '&autoplay=1' : '');
    iframe.title = 'Meet Revo: the AI revenue agent that answers when you can’t';
    iframe.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    iframe.allowFullscreen = true;
    iframe.addEventListener('load', function () {
      ready = true;
      /* Subscribe to player events so YouTube answers our commands. */
      iframe.contentWindow.postMessage(JSON.stringify({ event: 'listening', id: 'hv3-explainer' }), '*');
      if (wantPlay) setTimeout(function () { send('playVideo'); }, 150);
    });
    frame.insertBefore(iframe, btn);
  }

  if (!window.revoAdOptOut && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      if (entries.some(function (e) { return e.isIntersecting; })) { io.disconnect(); build(false); }
    }, { rootMargin: '800px 0px' });
    io.observe(frame);
  }

  btn.addEventListener('click', function () {
    wantPlay = true;
    if (!iframe) build(true);
    else if (ready) send('playVideo');
    btn.remove();
    try { (window.dataLayer = window.dataLayer || []).push({ event: 'video_play', video_id: id, video_location: 'home_explainer' }); } catch (e) {}
  });
})();

/* Footer reveal on short screens (e.g. a browser with a bookmarks bar).
   The footer is pinned with `position: sticky; bottom: 0`. When it is taller than the window,
   that pins its bottom edge and its top (logo, columns) never scrolls into view. A negative
   `bottom` of (footer height - window height + 24px breathing room) pins its top edge instead,
   so the whole footer is reachable; the mark at the bottom shows as the page ends. */
(function () {
  var pin = document.querySelector('.hv3-foot-pin');
  if (!pin) return;
  var GAP = 24;
  function sync() {
    if (getComputedStyle(pin).position !== 'sticky') { pin.style.bottom = ''; return; }
    var over = pin.offsetHeight - window.innerHeight;
    pin.style.bottom = over > -GAP ? -(over + GAP) + 'px' : '';
  }
  sync();
  window.addEventListener('resize', sync);
  window.addEventListener('load', sync);
  if ('ResizeObserver' in window) new ResizeObserver(sync).observe(pin);
})();
