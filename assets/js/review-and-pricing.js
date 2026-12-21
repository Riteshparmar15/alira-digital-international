/**
 * Alira Digital — Market Pricing Toggle, Free Website Growth Review Form & Loader Safeguard
 */
(function () {
  var WA_NUMBER = '919313512434';
  var SMS_NUMBER = '+919313512434';
  var EMAIL_TO = 'info.aliradigital@gmail.com';

  /* ---------- 1. Loader Safeguard (Issue 8) ---------- */
  function hideLoaderSafely() {
    var r = document.documentElement;
    if (!r.classList.contains('no-loader')) {
      r.classList.add('no-loader');
    }
    var loader = document.querySelector('.loader');
    if (loader) {
      loader.style.opacity = '0';
      loader.style.pointerEvents = 'none';
      loader.style.visibility = 'hidden';
    }
    try {
      sessionStorage.setItem('pd-seen', '1');
    } catch (e) {}
  }

  try {
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      hideLoaderSafely();
    } else {
      setTimeout(hideLoaderSafely, 3200);
    }
  } catch (e) {}

  /* ---------- 2. Market Pricing Toggle (Issue 3) ---------- */
  var PRICING_CONFIG = {
    usd: {
      note: 'Indicative starting benchmarks in USD for international clients. Final written quotations depend on scope.',
      packages: {
        starter: { amount: '$349', unit: 'USD starting', cta: 'Book Call for Starter' },
        business: { amount: '$449', unit: 'USD starting', cta: 'Book Call for Business' },
        premium: { amount: '$699', unit: 'USD starting', cta: 'Book Call for Premium' }
      }
    },
    inr: {
      note: 'Domestic INR pricing is quoted per scope after a brief discovery call so you only pay for what your business needs.',
      packages: {
        starter: { amount: 'Custom INR', unit: 'on request · Starter scope', cta: 'Request INR Quote (Starter)' },
        business: { amount: 'Custom INR', unit: 'on request · Business scope', cta: 'Request INR Quote (Business)' },
        premium: { amount: 'Custom INR', unit: 'on request · Premium scope', cta: 'Request INR Quote (Premium)' }
      }
    }
  };

  var toggleBtns = document.querySelectorAll('[data-pricing-market]');
  var marketNoteEl = document.getElementById('pricing-market-note');
  var marketSelectEl = document.getElementById('dc-market');

  function setPricingMarket(market) {
    var cfg = PRICING_CONFIG[market] || PRICING_CONFIG.usd;
    toggleBtns.forEach(function (btn) {
      var active = btn.getAttribute('data-pricing-market') === market;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-pressed', active ? 'true' : 'false');
    });

    if (marketNoteEl) marketNoteEl.textContent = cfg.note;

    Object.keys(cfg.packages).forEach(function (key) {
      var card = document.querySelector('[data-package-card="' + key + '"]');
      if (!card) return;
      var amtEl = card.querySelector('.amount-val');
      var unitEl = card.querySelector('.amount-unit');
      var ctaEl = card.querySelector('[data-select-package]');
      if (amtEl) amtEl.textContent = cfg.packages[key].amount;
      if (unitEl) unitEl.textContent = cfg.packages[key].unit;
      if (ctaEl) ctaEl.textContent = cfg.packages[key].cta;
    });

    if (market === 'inr' && marketSelectEl) {
      for (var i = 0; i < marketSelectEl.options.length; i++) {
        if (marketSelectEl.options[i].value.indexOf('India') !== -1) {
          marketSelectEl.selectedIndex = i;
          break;
        }
      }
    }
  }

  toggleBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      setPricingMarket(btn.getAttribute('data-pricing-market'));
    });
  });

  /* ---------- 3. Unified Contact & Lead Hub Tabs ---------- */
  var leadTabBtns = document.querySelectorAll('[data-lead-tab]');
  var leadTabPanels = document.querySelectorAll('[data-lead-panel]');

  function setLeadTab(tabName) {
    if (!leadTabBtns.length) return;
    leadTabBtns.forEach(function (btn) {
      var active = btn.getAttribute('data-lead-tab') === tabName;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-selected', active ? 'true' : 'false');
    });
    leadTabPanels.forEach(function (panel) {
      var active = panel.getAttribute('data-lead-panel') === tabName;
      panel.classList.toggle('is-active', active);
      panel.hidden = !active;
    });
  }

  leadTabBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      setLeadTab(btn.getAttribute('data-lead-tab'));
    });
  });

  window.addEventListener('click', function (e) {
    var el = e.target && e.target.closest ? e.target.closest('a[href], [data-select-package], [data-industry]') : null;
    if (!el) return;
    if (el.hasAttribute('data-select-package') || el.hasAttribute('data-industry')) {
      setLeadTab('call');
      return;
    }
    var href = el.getAttribute('href') || '';
    if (href === '#website-review') {
      setLeadTab('review');
    } else if (href === '#book-call') {
      setLeadTab('call');
    }
  }, true);

  function syncLeadTabFromHash() {
    if (window.location.hash === '#book-call') {
      setLeadTab('call');
    } else if (window.location.hash === '#website-review') {
      setLeadTab('review');
    }
  }

  syncLeadTabFromHash();
  window.addEventListener('hashchange', syncLeadTabFromHash);

  /* ---------- 4. Free Website Growth Review Form (Issue 7) ---------- */
  var reviewForm = document.getElementById('reviewForm');
  if (!reviewForm) return;

  var rName = document.getElementById('wr-name');
  var rBiz = document.getElementById('wr-business');
  var rEmail = document.getElementById('wr-email');
  var rUrl = document.getElementById('wr-url');
  var rIndustry = document.getElementById('wr-industry');
  var rMarket = document.getElementById('wr-market');
  var rChallenge = document.getElementById('wr-challenge');
  var rNotes = document.getElementById('wr-notes');

  var rStatus = document.getElementById('wr-status');
  var rPreview = document.getElementById('wr-preview');
  var rPreviewText = document.getElementById('wr-preview-text');
  var rWaOpen = document.getElementById('wr-open-wa');
  var rSmsOpen = document.getElementById('wr-open-sms');
  var rMailOpen = document.getElementById('wr-open-email');
  var rCopy = document.getElementById('wr-copy');
  var rBtnWa = document.getElementById('wr-btn-wa');
  var rBtnEmail = document.getElementById('wr-btn-email');

  var lastSubmittedKey = '';
  var lastSubmittedAt = 0;

  function showReviewStatus(msg, isError) {
    if (!rStatus) return;
    rStatus.textContent = msg;
    rStatus.className = 'booking-status is-visible ' + (isError ? 'is-error' : 'is-ready');
  }

  function isValidEmail(val) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(val);
  }

  function normalizeUrl(val) {
    var trimmed = val.trim();
    if (!trimmed) return '';
    if (!/^https?:\/\//i.test(trimmed)) {
      trimmed = 'https://' + trimmed;
    }
    try {
      var u = new URL(trimmed);
      if (u.hostname.indexOf('.') === -1) return '';
      return u.href;
    } catch (e) {
      return '';
    }
  }

  function buildReviewMessage(normalizedUrl) {
    return [
      'Hi Alira Digital, I would like to request a Free Website Growth Review.',
      '',
      'Name: ' + rName.value.trim(),
      'Business Name: ' + rBiz.value.trim(),
      'Email: ' + rEmail.value.trim(),
      'Website URL: ' + normalizedUrl,
      'Industry: ' + (rIndustry ? rIndustry.value : ''),
      'Target Market: ' + (rMarket ? rMarket.value : ''),
      'Primary Website Challenge: ' + rChallenge.value.trim(),
      'Additional Requirements: ' + (rNotes && rNotes.value.trim() ? rNotes.value.trim() : 'None specified')
    ].join('\n');
  }

  var isReviewSubmitting = false;

  function handleReviewSubmit() {
    if (isReviewSubmitting) return;
    var name = rName ? rName.value.trim() : '';
    var biz = rBiz ? rBiz.value.trim() : '';
    var email = rEmail ? rEmail.value.trim() : '';
    var rawUrl = rUrl ? rUrl.value.trim() : '';
    var challenge = rChallenge ? rChallenge.value.trim() : '';

    var industry = rIndustry ? rIndustry.value.trim() : '';
    var market = rMarket ? rMarket.value.trim() : '';
    var notes = rNotes ? rNotes.value.trim() : '';
    var botEl = document.getElementById('wr-botcheck');

    if (!name) {
      showReviewStatus('Please enter your name.', true);
      if (rName) rName.focus();
      return;
    }
    if (!biz) {
      showReviewStatus('Please enter your business name.', true);
      if (rBiz) rBiz.focus();
      return;
    }
    if (!email || !isValidEmail(email)) {
      showReviewStatus('Please enter a valid email address so we can send your review.', true);
      if (rEmail) rEmail.focus();
      return;
    }
    var validUrl = normalizeUrl(rawUrl);
    if (!validUrl) {
      showReviewStatus('Please enter a valid website URL (e.g. yourbusiness.com).', true);
      if (rUrl) rUrl.focus();
      return;
    }
    if (!industry || !market) {
      showReviewStatus('Please select both your industry and target market.', true);
      return;
    }
    if (!challenge) {
      showReviewStatus('Please describe your primary website challenge.', true);
      if (rChallenge) rChallenge.focus();
      return;
    }

    var dedupeKey = [name, email, validUrl].join('|').toLowerCase();
    var now = Date.now();
    if (dedupeKey === lastSubmittedKey && now - lastSubmittedAt < 10000) {
      showReviewStatus('Your website review request was already submitted.', false);
      return;
    }

    isReviewSubmitting = true;
    var origHtml = rBtnEmail ? rBtnEmail.innerHTML : '';
    if (rBtnEmail) {
      rBtnEmail.disabled = true;
      rBtnEmail.textContent = 'Sending...';
    }
    showReviewStatus('Sending your website review request...', false);

    if (botEl && botEl.checked) {
      isReviewSubmitting = false;
      if (rBtnEmail) {
        rBtnEmail.disabled = false;
        if (origHtml) rBtnEmail.innerHTML = origHtml;
      }
      showReviewStatus(
        'Thank you for contacting ALIRA DIGITAL. Your request has been received successfully. Our team will review your information and get back to you within 1–2 business days.',
        false
      );
      reviewForm.reset();
      return;
    }

    fetch('/api/config', { headers: { Accept: 'application/json' } })
      .then(function (res) { return res.json().catch(function () { return {}; }); })
      .then(function (cfg) {
        if (!cfg || !cfg.ok || !cfg.key) {
          throw new Error((cfg && cfg.message) || 'Email service is not configured.');
        }
        var fd = new FormData();
        fd.append('access_key', cfg.key);
        fd.append('subject', 'New Website Growth Review Request — ALIRA DIGITAL');
        fd.append('from_name', 'ALIRA DIGITAL Website');
        fd.append('replyto', email);
        fd.append('Form_Type', 'Free Website Growth Review');
        fd.append('Customer_Name', name);
        fd.append('Business_Name', biz);
        fd.append('Customer_Email', email);
        fd.append('Website_URL', validUrl);
        fd.append('Industry', industry);
        fd.append('Target_Market', market);
        fd.append('Primary_Website_Challenge', challenge);
        fd.append('Additional_Requirements', notes || 'None specified');
        fd.append('Submission_Timestamp', new Date().toISOString());
        fd.append('Website_Source', window.location.href);

        return fetch('https://api.web3forms.com/submit', {
          method: 'POST',
          headers: { Accept: 'application/json' },
          body: fd
        });
      })
      .then(function (res) {
        return res.json().catch(function () { return {}; }).then(function (data) {
          return { ok: res.ok, data: data };
        });
      })
      .then(function (r) {
        if (r.ok && r.data && r.data.success) {
          lastSubmittedKey = dedupeKey;
          lastSubmittedAt = Date.now();
          aliraTrack('website_review_submit', { channel: 'web3forms' });
          showReviewStatus(
            'Thank you for contacting ALIRA DIGITAL. Your request has been received successfully. Our team will review your information and get back to you within 1–2 business days.',
            false
          );
          reviewForm.reset();
        } else {
          showReviewStatus(
            (r.data && r.data.message) ? r.data.message : ('Unable to send your request right now. Please email ' + EMAIL_TO + ' or call +91 9313512434.'),
            true
          );
        }
      })
      .catch(function (err) {
        showReviewStatus(
          (err && err.message && err.message.indexOf('configured') !== -1)
            ? err.message
            : 'Network error while sending your request. Please check your connection and try again.',
          true
        );
      })
      .finally(function () {
        isReviewSubmitting = false;
        if (rBtnEmail) {
          rBtnEmail.disabled = false;
          if (origHtml) rBtnEmail.innerHTML = origHtml;
        }
      });
  }

  reviewForm.addEventListener('submit', function (e) {
    e.preventDefault();
    handleReviewSubmit();
  });

  if (rBtnEmail) {
    rBtnEmail.addEventListener('click', function (e) {
      e.preventDefault();
      handleReviewSubmit();
    });
  }

  if (rCopy) {
    rCopy.addEventListener('click', function () {
      var txt = rPreviewText ? rPreviewText.textContent : '';
      if (!txt) return;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(txt).then(function () {
          showReviewStatus('Website review brief copied to clipboard.', false);
        });
      }
    });
  }

  /* ---------- 5. Privacy-First Conversion & Event Measurement (Section 18) ---------- */
  function aliraTrack(eventName, detail) {
    var payload = {
      event: eventName,
      detail: detail || {},
      path: window.location.pathname,
      ts: Date.now()
    };
    try {
      var raw = sessionStorage.getItem('alira_events');
      var list = raw ? JSON.parse(raw) : [];
      list.push(payload);
      if (list.length > 50) list = list.slice(-50);
      sessionStorage.setItem('alira_events', JSON.stringify(list));
    } catch (e) {}
    try {
      window.dispatchEvent(new CustomEvent('alira:track', { detail: payload }));
      if (typeof window.gtag === 'function') {
        window.gtag('event', eventName, detail || {});
      } else if (Array.isArray(window.dataLayer)) {
        window.dataLayer.push({ event: eventName, alira_detail: detail || {} });
      }
    } catch (e) {}
  }

  window.aliraTrack = aliraTrack;

  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a, button') : null;
    if (!a) return;
    if (a.matches('[data-pricing-market]')) {
      aliraTrack('pricing_interaction', { market: a.getAttribute('data-pricing-market') });
    } else if (a.matches('[data-select-package]')) {
      aliraTrack('pricing_interaction', { package: a.getAttribute('data-select-package') });
    } else if (a.matches('.hero a[href="#website-review"]')) {
      aliraTrack('cta_primary_click', { label: 'Get a Free Website Review' });
    } else if (a.matches('.hero a[href="#work"]')) {
      aliraTrack('cta_secondary_click', { label: 'Explore Our Work' });
    } else if (a.matches('#dc-btn-wa, #dc-btn-email')) {
      aliraTrack('discovery_call_submit', { channel: a.id === 'dc-btn-wa' ? 'whatsapp' : 'email' });
    } else if (a.tagName === 'A') {
      var href = a.getAttribute('href') || '';
      if (href.indexOf('https://wa.me/') === 0) {
        aliraTrack('whatsapp_click', { href: href.slice(0, 60) });
      } else if (href.indexOf('mailto:') === 0) {
        aliraTrack('email_click', { href: href.split('?')[0] });
      } else if (href.indexOf('/projects/') !== -1) {
        aliraTrack('portfolio_visit', { project: href });
      }
    }
  });
})();
