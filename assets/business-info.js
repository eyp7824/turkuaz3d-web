(function () {
  'use strict';
  var DAYS = ['MONDAY', 'TUESDAY', 'WEDNESDAY', 'THURSDAY', 'FRIDAY', 'SATURDAY', 'SUNDAY'];
  var NAMES = ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar'];
  var MONTHS = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık'];

  function istanbulToday() {
    try {
      var p = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Istanbul', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
      return p;
    } catch (e) { return new Date().toISOString().slice(0, 10); }
  }
  function dayDiff(a, b) { return Math.round((Date.parse(b + 'T00:00:00Z') - Date.parse(a + 'T00:00:00Z')) / 86400000); }
  function trDate(iso) { var d = iso.split('-'); return parseInt(d[2], 10) + ' ' + MONTHS[parseInt(d[1], 10) - 1]; }
  function span(a, b) { return a === b ? trDate(a) : trDate(a) + ' – ' + trDate(b); }
  function el(tag, text, cls) { var e = document.createElement(tag); if (text !== undefined) e.textContent = text; if (cls) e.className = cls; return e; }
  function row(label, value) { var li = el('li'); li.appendChild(el('span', label)); li.appendChild(el('strong', value)); return li; }
  function load(url) { return fetch(url, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error(url); return r.json(); }); }

  function renderHours(box, data) {
    var perDay = {};
    (data.regular_hours || []).forEach(function (p) {
      var key = p.open + ' – ' + p.close; perDay[p.open_day] = perDay[p.open_day] ? perDay[p.open_day] + ', ' + key : key;
    });
    var groups = [];
    DAYS.forEach(function (d, i) {
      var v = perDay[d] || 'Kapalı', last = groups[groups.length - 1];
      if (last && last.value === v) { last.to = i; } else { groups.push({ from: i, to: i, value: v }); }
    });
    var ul = el('ul');
    groups.forEach(function (g) {
      var label = g.from === g.to ? NAMES[g.from] : NAMES[g.from] + ' – ' + NAMES[g.to];
      ul.appendChild(row(label, g.value));
    });
    var today = istanbulToday();
    var specials = (data.special_hours || []).filter(function (s) { return s.end >= today && dayDiff(today, s.start) <= 45; })
      .sort(function (a, b) { return a.start < b.start ? -1 : 1; });
    var notes = el('ul', undefined, 'special');
    specials.forEach(function (s) {
      var v = s.closed ? 'Kapalı' : (s.open + ' – ' + s.close);
      var li = row((s.start <= today ? 'Bugün' : span(s.start, s.end)) + (s.start <= today && s.end >= today ? ' (özel gün)' : ''), v);
      notes.appendChild(li);
    });
    var title = box.querySelector('h4');
    box.textContent = '';
    if (title) box.appendChild(title);
    if (data.open_status === 'CLOSED_TEMPORARILY') box.appendChild(el('p', 'İşletme geçici olarak kapalı.', 'closed-note'));
    box.appendChild(ul);
    if (specials.length) { box.appendChild(el('h5', 'Özel gün saatleri')); box.appendChild(notes); }
  }

  function renderRating(box, data) {
    var avg = Number(data.average_rating), count = Number(data.total_review_count);
    if (!isFinite(avg) || avg <= 0 || !isFinite(count) || count <= 0) return;
    var rounded = Math.round(avg * 10) / 10, full = Math.round(avg);
    var stars = box.querySelector('.stars'), strong = box.querySelector('strong'), last = box.lastElementChild;
    if (stars) stars.textContent = '★★★★★'.slice(0, full) + '☆☆☆☆☆'.slice(0, 5 - full);
    if (strong) strong.textContent = String(rounded).replace('.', ',');
    if (last) last.textContent = count + ' Google yorumu';
    box.setAttribute('aria-label', 'Google puanı 5 üzerinden ' + String(rounded).replace('.', ',') + ', ' + count + ' yorum');
  }

  function init() {
    var hours = document.querySelector('.contact-hours'), rating = document.querySelector('.contact-rating');
    if (hours) load('/data/business-hours.json').then(function (d) { renderHours(hours, d); }).catch(function () {});
    if (rating) load('/data/google-reviews.json').then(function (d) { renderRating(rating, d); }).catch(function () {});
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
