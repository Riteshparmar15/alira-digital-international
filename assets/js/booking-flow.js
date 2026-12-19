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
  var bizEl = document.getElementById('dc-business');
  var marketEl = document.getElementById('dc-market');
  var dateEl = document.getElementById('dc-date');
  var slotEl = document.getElementById('dc-slot');
  var channelEl = document.getElementById('dc-channel');
  var pkgEl = document.getElementById('dc-package');
  var briefEl = document.getElementById('dc-brief');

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

  var isSubmitting = false;

  function submitDiscovery() {
    if (isSubmitting) return;
    var name = nameEl ? nameEl.value.trim() : '';
    var biz = bizEl ? bizEl.value.trim() : '';
    var market = marketEl ? marketEl.value : '';
    var date = dateEl ? dateEl.value : '';
    var slot = slotEl ? slotEl.value : '';
    var channel = channelEl ? channelEl.value : '';
    var brief = briefEl ? briefEl.value.trim() : '';

    if (!name) {
      showStatus('Please enter your name so we know who we are speaking with.', true);
      if (nameEl) nameEl.focus();
      return;
    }
    if (!brief) {
      showStatus('Please add a short note on your business and what you need from your website.', true);
      if (briefEl) briefEl.focus();
      return;
    }

    isSubmitting = true;
    var origHtml = prepareMailBtn ? prepareMailBtn.innerHTML : '';
    if (prepareMailBtn) {
      prepareMailBtn.disabled = true;
      prepareMailBtn.textContent = 'Sending...';
    }
    showStatus('Sending your request...', false);

    var fd = new FormData();
    fd.append('_subject', 'New Discovery Call Request — ' + name);
    fd.append('_template', 'table');
    fd.append('_captcha', 'false');
    fd.append('Name', name);
    fd.append('Business', biz || 'Not shared yet');
    fd.append('Market_Timezone', market);
    fd.append('Preferred_Date', date || 'Flexible');
    fd.append('Preferred_Time', slot);
    fd.append('Call_Platform', channel);
    fd.append('Project_Goal', brief);

    fetch('https://formsubmit.co/ajax/' + EMAIL_TO, {
      method: 'POST',
      headers: { 'Accept': 'application/json' },
      body: fd
    })
      .then(function (res) {
        return res.json().catch(function () { return {}; }).then(function (data) {
          return { ok: res.ok, status: res.status, data: data };
        });
      })
      .then(function (r) {
        if (r.ok || (r.data && (r.data.success === 'true' || r.data.success === true))) {
          showStatus('Thank you! Your discovery call request has been sent — our team will connect with you shortly.', false);
          form.reset();
          if (dateEl) {
            var todayReset = new Date().toISOString().split('T')[0];
            dateEl.min = todayReset;
            dateEl.value = todayReset;
          }
        } else if (r.data && r.data.message && /activat/i.test(r.data.message)) {
          showStatus('One-time setup needed: please open info.aliradigital@gmail.com and click the FormSubmit activation link.', true);
        } else {
          showStatus((r.data && r.data.message) ? r.data.message : ('Unable to send right now. Please email ' + EMAIL_TO + ' or call +91 9313512434.'), true);
        }
      })
      .catch(function () {
        showStatus('Unable to send right now. Please email us directly at ' + EMAIL_TO + ' or call +91 9313512434.', true);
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
