/**
 * Alira Digital — Interactive Services Divisions Micro-Interactions
 * Lightweight, zero-dependency, respects prefers-reduced-motion.
 */
(function () {
  var reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // 1. Division 02: Interactive channel tabs (Meta / Google / Funnel)
  var dash = document.querySelector('.division-visual--analytics');
  if (dash) {
    var tabs = dash.querySelectorAll('.dv-dash__tabs span');
    var bars = dash.querySelectorAll('.dv-metric__bar i');
    var presets = {
      Meta: ['82%', '68%'],
      Google: ['88%', '76%'],
      Funnel: ['74%', '91%']
    };

    tabs.forEach(function (tab) {
      tab.addEventListener('click', function () {
        tabs.forEach(function (t) { t.classList.remove('is-active'); });
        tab.classList.add('is-active');
        var vals = presets[tab.textContent.trim()] || ['82%', '68%'];
        if (bars[0]) bars[0].style.setProperty('--w', vals[0]);
        if (bars[1]) bars[1].style.setProperty('--w', vals[1]);
      });
    });
  }

  // 2. Division 03: Sequential node activation when visible
  var flow = document.querySelector('.division-visual--workflow');
  if (flow && !reduced) {
    var nodes = flow.querySelectorAll('.dv-node');
    var idx = 0;
    var timer = null;

    function tick() {
      nodes.forEach(function (n) { n.classList.remove('is-active'); });
      if (nodes[idx]) nodes[idx].classList.add('is-active');
      idx = (idx + 1) % nodes.length;
    }

    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            if (!timer) {
              tick();
              timer = window.setInterval(tick, 1400);
            }
          } else if (timer) {
            window.clearInterval(timer);
            timer = null;
          }
        });
      }, { threshold: 0.2 });
      io.observe(flow);
    }
  }

  // 3. Global Coverage / Markets timeline + map route progression
  var marketsGrid = document.querySelector('[data-markets-grid]');
  var showcase = document.querySelector('[data-markets-showcase]');
  if (marketsGrid) {
    var mCards = marketsGrid.querySelectorAll('.market-card');
    var mPins = showcase ? showcase.querySelectorAll('[data-pin]') : [];
    var mArcs = showcase ? showcase.querySelectorAll('[data-arc]') : [];
    var mSteps = showcase ? showcase.querySelectorAll('[data-step]') : [];
    var mFill = showcase ? showcase.querySelector('[data-timeline-fill]') : null;
    var mLabel = showcase ? showcase.querySelector('[data-map-active-label]') : null;
    var mIdx = 0;
    var mTimer = null;
    var mPaused = false;

    function setActiveMarket(idx) {
      mIdx = idx;
      mCards.forEach(function (c, i) { c.classList.toggle('is-active', i === idx); });
      mPins.forEach(function (p) { p.classList.toggle('is-active', Number(p.getAttribute('data-pin')) === idx); });
      mArcs.forEach(function (a) { a.classList.toggle('is-active', Number(a.getAttribute('data-arc')) === idx); });
      mSteps.forEach(function (s) { s.classList.toggle('is-active', Number(s.getAttribute('data-step')) === idx); });
      if (mFill) {
        mFill.style.width = ((idx + 1) * 20) + '%';
      }
      if (mLabel && mCards[idx]) {
        mLabel.textContent = mCards[idx].getAttribute('data-route-label') || '';
      }
    }

    mCards.forEach(function (card, idx) {
      card.addEventListener('mouseenter', function () {
        mPaused = true;
        setActiveMarket(idx);
      });
      card.addEventListener('focus', function () {
        mPaused = true;
        setActiveMarket(idx);
      });
      card.addEventListener('mouseleave', function () {
        mPaused = false;
      });
    });

    mSteps.forEach(function (step) {
      step.addEventListener('click', function () {
        setActiveMarket(Number(step.getAttribute('data-step')) || 0);
      });
    });

    if (reduced || !('IntersectionObserver' in window)) {
      marketsGrid.classList.add('is-visible');
      setActiveMarket(0);
    } else {
      var mio = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            marketsGrid.classList.add('is-visible');
            if (!mTimer) {
              setActiveMarket(0);
              mTimer = window.setInterval(function () {
                if (!mPaused) {
                  setActiveMarket((mIdx + 1) % mCards.length);
                }
              }, 2400);
            }
          } else if (mTimer) {
            window.clearInterval(mTimer);
            mTimer = null;
          }
        });
      }, { threshold: 0.12 });
      mio.observe(marketsGrid);
    }
  }

  // 4. Industries Segment Cards staggered reveal (per-card on mobile/desktop)
  var segmentGrid = document.querySelector('[data-segment-grid]');
  if (segmentGrid) {
    var segCards = segmentGrid.querySelectorAll('.segment-card');
    if (reduced || !('IntersectionObserver' in window)) {
      segmentGrid.classList.add('is-visible');
      segCards.forEach(function (c) { c.classList.add('is-visible'); });
    } else {
      var sio = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            segmentGrid.classList.add('is-visible');
            sio.unobserve(entry.target);
          }
        });
      }, { rootMargin: '80px 0px', threshold: 0.01 });
      segCards.forEach(function (c) { sio.observe(c); });
    }
  }

  // 5. Interactive Process Stages (hover/click + auto-cycle)
  var procWrap = document.querySelector('[data-process-interactive]');
  if (procWrap) {
    var pSteps = procWrap.querySelectorAll('[data-process-step]');
    var pPanels = procWrap.querySelectorAll('[data-process-panel]');
    var pIdx = 0;
    var pTimer = null;
    var pPaused = false;

    function setProcessStage(idx) {
      pIdx = idx;
      pSteps.forEach(function (btn, i) {
        var active = i === idx;
        btn.classList.toggle('is-active', active);
        btn.setAttribute('aria-selected', active ? 'true' : 'false');
      });
      pPanels.forEach(function (panel, i) {
        var active = i === idx;
        panel.hidden = !active;
        panel.classList.toggle('is-active', active);
      });
    }

    pSteps.forEach(function (btn, idx) {
      btn.addEventListener('click', function () {
        pPaused = true;
        setProcessStage(idx);
      });
      btn.addEventListener('mouseenter', function () {
        pPaused = true;
        setProcessStage(idx);
      });
      btn.addEventListener('focus', function () {
        pPaused = true;
        setProcessStage(idx);
      });
    });

    procWrap.addEventListener('mouseleave', function () {
      pPaused = false;
    });

    if (!reduced && 'IntersectionObserver' in window) {
      var pio = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            if (!pTimer) {
              pTimer = window.setInterval(function () {
                if (!pPaused) {
                  setProcessStage((pIdx + 1) % pSteps.length);
                }
              }, 3500);
            }
          } else if (pTimer) {
            window.clearInterval(pTimer);
            pTimer = null;
          }
        });
      }, { threshold: 0.2 });
      pio.observe(procWrap);
    }
  }

  // 6. About Us / Founder section scroll reveal
  var aboutSec = document.getElementById('about');
  if (aboutSec) {
    if (reduced || !('IntersectionObserver' in window)) {
      aboutSec.classList.add('is-visible');
    } else {
      var aio = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            aboutSec.classList.add('is-visible');
            aio.disconnect();
          }
        });
      }, { threshold: 0.14 });
      aio.observe(aboutSec);
    }
  }

  // 7. Why Choose ALIRA DIGITAL (#trust-value): click any pillar to unify/spotlight
  var trustSec = document.getElementById('trust-value');
  var trustWrap = document.querySelector('[data-trust-interactive]');
  if (trustSec && trustWrap) {
    var tItems = trustWrap.querySelectorAll('[data-trust-idx]');
    var tPanel = trustWrap.querySelector('[data-trust-unified]');
    var tBadge = trustWrap.querySelector('[data-trust-badge]');
    var tTitle = trustWrap.querySelector('[data-trust-title]');
    var tDesc = trustWrap.querySelector('[data-trust-desc]');
    var tReset = trustWrap.querySelector('[data-trust-reset]');
    var tNodes = trustWrap.querySelectorAll('[data-tu-node]');

    var tTimer = null;
    var tPaused = false;
    var tIdx = 0;
    var tClickedIdx = -1;

    function resetTrust() {
      tClickedIdx = -1;
      tItems.forEach(function (item) {
        item.classList.remove('is-active', 'is-dimmed');
        item.setAttribute('aria-selected', 'false');
      });
      tNodes.forEach(function (n) {
        n.classList.add('is-lit');
        n.classList.remove('is-focused');
      });
      if (tBadge) tBadge.textContent = 'All 6 Pillars · Unified Standard';
      if (tTitle) tTitle.textContent = 'Six Pillars. One Growth Standard.';
      if (tDesc) tDesc.textContent = 'Click any pillar on the left to inspect how quality, commercial strategy, transparent scope, and scalable architecture come together in every ALIRA DIGITAL build.';
      if (tReset) tReset.hidden = true;
    }

    function selectTrust(idx, fromAuto) {
      var activeItem = tItems[idx];
      if (!activeItem) return;
      if (!fromAuto && tClickedIdx === idx) {
        resetTrust();
        return;
      }
      if (!fromAuto) {
        tClickedIdx = idx;
      }
      tIdx = idx;

      tItems.forEach(function (item, i) {
        var isThis = i === idx;
        item.classList.toggle('is-active', isThis);
        item.classList.toggle('is-dimmed', !isThis);
        item.setAttribute('aria-selected', isThis ? 'true' : 'false');
      });
      tNodes.forEach(function (n, i) {
        n.classList.toggle('is-lit', i === idx);
        n.classList.toggle('is-focused', i === idx);
      });

      var badgeTxt = activeItem.querySelector('.n') ? activeItem.querySelector('.n').textContent : '';
      var titleTxt = activeItem.querySelector('h3') ? activeItem.querySelector('h3').textContent : '';
      var descTxt = activeItem.querySelector('p') ? activeItem.querySelector('p').textContent : '';

      if (tBadge) tBadge.textContent = badgeTxt;
      if (tTitle) tTitle.textContent = titleTxt;
      if (tDesc) tDesc.textContent = descTxt;
      if (tReset) tReset.hidden = false;

      if (tPanel && !reduced) {
        tPanel.classList.remove('is-switching');
        void tPanel.offsetWidth;
        tPanel.classList.add('is-switching');
      }
    }

    tItems.forEach(function (item, idx) {
      item.addEventListener('click', function () {
        tPaused = true;
        selectTrust(idx, false);
      });
      item.addEventListener('mouseenter', function () {
        tPaused = true;
        selectTrust(idx, true);
      });
    });

    trustWrap.addEventListener('mouseleave', function () {
      tPaused = false;
    });

    if (tReset) {
      tReset.addEventListener('click', function () {
        tPaused = false;
        resetTrust();
      });
    }

    if (reduced || !('IntersectionObserver' in window)) {
      trustSec.classList.add('is-visible');
    } else {
      var tio = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            trustSec.classList.add('is-visible');
            if (!tTimer) {
              selectTrust(0, true);
              tTimer = window.setInterval(function () {
                if (!tPaused) {
                  selectTrust((tIdx + 1) % tItems.length, true);
                }
              }, 2800);
            }
          } else if (tTimer) {
            window.clearInterval(tTimer);
            tTimer = null;
          }
        });
      }, { threshold: 0.14 });
      tio.observe(trustSec);
    }
  }
})();
