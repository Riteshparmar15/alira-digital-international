/**
 * Alira Digital — Discovery Call Booking & Package Selection Flow
 * Prepares a verified WhatsApp or Email booking request without fake submission.
 */
(function () {
  var WA_NUMBER = '919313512434';
  var SMS_NUMBER = '+919313512434';
  var EMAIL_TO = 'info.aliradigital@gmail.com';

  var form = document.getElementById('discoveryForm');
  if (!form) return;

  var nameEl = document.getElementById('dc-name');
  var emailEl = document.getElementById('dc-email');
  var bizEl = document.getElementById('dc-business');
  var marketEl = document.getElementById('dc-market');
  var dateEl = document.getElementById('dc-date');
  var slotEl = document.getElementById('dc-slot');
  var channelEl = document.getElementById('dc-channel');
  var pkgEl = document.getElementById('dc-package');
  var briefEl = document.getElementById('dc-brief');
  var botEl = document.getElementById('dc-botcheck');

  var statusEl = document.getElementById('dc-status');
  var previewEl = document.getElementById('dc-preview');
  var previewTextEl = document.getElementById('dc-preview-text');
  var waBtn = document.getElementById('dc-open-wa');
  var smsBtn = document.getElementById('dc-open-sms');
  var mailBtn = document.getElementById('dc-open-email');
  var copyBtn = document.getElementById('dc-copy');
  var prepareWaBtn = document.getElementById('dc-btn-wa');
  var prepareMailBtn = document.getElementById('dc-btn-email');

  if (dateEl) {
    var today = new Date().toISOString().split('T')[0];
    dateEl.min = today;
    if (!dateEl.value) dateEl.value = today;
  }

  function applyPackage(val) {
    if (!pkgEl || !val) return;
    var norm = String(val).toLowerCase();
    for (var i = 0; i < pkgEl.options.length; i++) {
      if (pkgEl.options[i].value.toLowerCase() === norm) {
        pkgEl.selectedIndex = i;
        return;
      }
    }
  }

  try {
    var params = new URLSearchParams(window.location.search);
    if (params.get('package')) applyPackage(params.get('package'));
    if (params.get('market') && marketEl) {
      var mk = params.get('market').toLowerCase();
      for (var j = 0; j < marketEl.options.length; j++) {
        if (marketEl.options[j].value.toLowerCase().indexOf(mk) !== -1) {
          marketEl.selectedIndex = j;
          break;
        }
      }
    }
  } catch (e) {}

  window.addEventListener('click', function (e) {
    var btn = e.target && e.target.closest ? e.target.closest('[data-select-package]') : null;
    if (btn) {
      applyPackage(btn.getAttribute('data-select-package'));
      return;
    }
    var indBtn = e.target && e.target.closest ? e.target.closest('[data-industry]') : null;
    if (indBtn && briefEl) {
      var ind = indBtn.getAttribute('data-industry');
      if (ind && !briefEl.value.trim()) {
        briefEl.value = 'Looking for a conversion-focused website for a ' + ind + ' business.';
      }
    }
  }, true);

  function showStatus(msg, isError) {
    if (!statusEl) return;
    statusEl.textContent = msg;
    statusEl.className = 'booking-status is-visible ' + (isError ? 'is-error' : 'is-ready');
  }

  function buildMessage() {
    var name = nameEl ? nameEl.value.trim() : '';
    var biz = bizEl ? bizEl.value.trim() : '';
    var market = marketEl ? marketEl.value : '';
    var date = dateEl ? dateEl.value : '';
    var slot = slotEl ? slotEl.value : '';
    var channel = channelEl ? channelEl.value : '';
    var pkg = pkgEl ? pkgEl.options[pkgEl.selectedIndex].text : '';
    var brief = briefEl ? briefEl.value.trim() : '';

    var lines = [
      'Hi Alira Digital, I would like to book a 15-minute discovery call.',
      '',
      'Name: ' + name,
      'Business / Current Website: ' + (biz || 'Not shared yet'),
      'Market / Timezone: ' + market,
      'Preferred Date: ' + (date || 'Flexible'),
      'Preferred Time Window: ' + slot,
      'Call Platform: ' + channel,
      (pkg ? 'Package Interest: ' + pkg : null),
      'Project Goal: ' + brief
    ].filter(Boolean);
    return lines.join('\n');
  }

  function isValidEmail(val) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(String(val || '').trim());
  }

  var isSubmitting = false;

  var cachedWeb3Key = '';

  function getWeb3FormsKey() {
    if (cachedWeb3Key) return Promise.resolve(cachedWeb3Key);
    return fetch('/api/config', { headers: { Accept: 'application/json' } })
      .then(function (res) { return res.json().catch(function () { return {}; }); })
      .then(function (cfg) {
        if (cfg && cfg.ok && cfg.key) {
          cachedWeb3Key = cfg.key;
          return cachedWeb3Key;
        }
        throw new Error((cfg && cfg.message) || 'Email service is not configured.');
      });
  }

  function submitDiscovery() {
    if (isSubmitting) return;
    var name = nameEl ? nameEl.value.trim() : '';
    var email = emailEl ? emailEl.value.trim() : '';
    var biz = bizEl ? bizEl.value.trim() : '';
    var market = marketEl ? marketEl.value.trim() : '';
    var date = dateEl ? dateEl.value : '';
    var slot = slotEl ? slotEl.value.trim() : '';
    var channel = channelEl ? channelEl.value.trim() : '';
    var brief = briefEl ? briefEl.value.trim() : '';

    if (!name) {
      showStatus('Please enter your full name.', true);
      if (nameEl) nameEl.focus();
      return;
    }
    if (!email || !isValidEmail(email)) {
      showStatus('Please enter a valid email address so we can send your confirmation.', true);
      if (emailEl) emailEl.focus();
      return;
    }
    if (!market || !slot || !channel) {
      showStatus('Please select your market timezone, preferred time window, and call platform.', true);
      return;
    }
    if (!brief) {
      showStatus('Please add a short note on what your website should achieve.', true);
      if (briefEl) briefEl.focus();
      return;
    }

    if (botEl && botEl.checked) {
      showStatus(
        'Thank you for contacting ALIRA DIGITAL. Your request has been received successfully. Our team will review your information and get back to you within 1–2 business days.',
        false
      );
      form.reset();
      return;
    }

    isSubmitting = true;
    var origHtml = prepareMailBtn ? prepareMailBtn.innerHTML : '';
    if (prepareMailBtn) {
      prepareMailBtn.disabled = true;
      prepareMailBtn.textContent = 'Sending...';
    }
    showStatus('Sending your discovery call request...', false);

    getWeb3FormsKey()
      .then(function (accessKey) {
        var fd = new FormData();
        fd.append('access_key', accessKey);
        fd.append('subject', 'New Discovery Call Request — ALIRA DIGITAL');
        fd.append('from_name', 'ALIRA DIGITAL Website');
        fd.append('replyto', email);
        fd.append('Form_Type', 'Book a 15-Minute Discovery Call');
        fd.append('Customer_Name', name);
        fd.append('Business_Name', biz || 'Not provided');
        fd.append('Customer_Email', email);
        fd.append('Market_Timezone', market);
        fd.append('Preferred_Date', date || 'Flexible');
        fd.append('Preferred_Time_Window', slot);
        fd.append('Call_Platform', channel);
        fd.append('Project_Goal', brief);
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
          showStatus(
            'Thank you for contacting ALIRA DIGITAL. Your request has been received successfully. Our team will review your information and get back to you within 1–2 business days.',
            false
          );
          form.reset();
          if (dateEl) {
            var todayReset = new Date().toISOString().split('T')[0];
            dateEl.min = todayReset;
            dateEl.value = todayReset;
          }
        } else {
          showStatus(
            (r.data && r.data.message) ? r.data.message : ('Unable to send your request right now. Please email ' + EMAIL_TO + ' or call +91 9313512434.'),
            true
          );
        }
      })
      .catch(function (err) {
        showStatus(
          (err && err.message && err.message.indexOf('configured') !== -1)
            ? err.message
            : 'Network error while sending your request. Please check your connection and try again.',
          true
        );
      })
      .finally(function () {
        isSubmitting = false;
        if (prepareMailBtn) {
          prepareMailBtn.disabled = false;
          if (origHtml) prepareMailBtn.innerHTML = origHtml;
        }
      });
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    submitDiscovery();
  });

  if (prepareMailBtn) {
    prepareMailBtn.addEventListener('click', function (e) {
      e.preventDefault();
      submitDiscovery();
    });
  }

  if (copyBtn) {
    copyBtn.addEventListener('click', function () {
      var txt = previewTextEl ? previewTextEl.textContent : '';
      if (!txt) return;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(txt).then(function () {
          showStatus('Discovery call brief copied to clipboard.', false);
        });
      }
    });
  }
})();
