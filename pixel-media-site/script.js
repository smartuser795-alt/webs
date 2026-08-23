/* Pixel Media — campaign data + interactions
   Figures transcribed from the account's Ads Manager export. */

'use strict';

var REDUCED = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ── the account ──────────────────────────────────────── */
var DATA = {
  leads: [
    { name:'Test - New Leads campaign FEB', res:745, unit:'Leads (Form)', cpr:44.88,  reach:50459, spend:33437.46 },
    { name:'CAP BOT',                       res:508, unit:'Leads (Form)', cpr:49.66,  reach:39932, spend:25228.21 },
    { name:'NLC BOT 28-10',                 res:401, unit:'Leads (Form)', cpr:109.70, reach:59000, spend:43991.65 },
    { name:'CRypto',                        res:398, unit:'Leads (Form)', cpr:98.86,  reach:60674, spend:39345.59 },
    { name:'June 2',                        res:369, unit:'Leads',        cpr:53.14,  reach:41052, spend:19607.82 },
    { name:'4Trade ads',                    res:349, unit:'Leads (Form)', cpr:42.17,  reach:18308, spend:14718.84 },
    { name:'New Leads campaign 2',          res:138, unit:'Leads',        cpr:20.16,  reach:5766,  spend:2782.02  },
    { name:'New Leads campaign KISH',       res:107, unit:'Leads (Form)', cpr:65.98,  reach:7705,  spend:7059.71  },
    { name:'New Leads campaign aug',        res:65,  unit:'Leads',        cpr:19.59,  reach:3368,  spend:1273.30  },
    { name:'May 15 leads',                  res:64,  unit:'Leads',        cpr:34.38,  reach:14476, spend:2200.24  },
    { name:'THunderleads',                  res:60,  unit:'Leads (Form)', cpr:45.45,  reach:5338,  spend:2726.97  },
    { name:'July cam 2',                    res:32,  unit:'Leads',        cpr:26.49,  reach:2754,  spend:847.78   },
    { name:'CAP Manual',                    res:19,  unit:'Leads (Form)', cpr:66.93,  reach:2431,  spend:1271.60  },
    { name:'New Leads campaign',            res:12,  unit:'Leads',        cpr:63.81,  reach:2206,  spend:765.69   },
    { name:'June 8',                        res:6,   unit:'Leads',        cpr:79.46,  reach:1512,  spend:476.76   },
    { name:'New April WK',                  res:4,   unit:'Leads',        cpr:140.91, reach:1131,  spend:563.63   }
  ],
  aware: [
    { name:'Test - Aware 1',        res:434167, unit:'Reach', cpr:3.29, reach:434167, spend:1429.26 },
    { name:'Aware 1',               res:296123, unit:'Reach', cpr:3.39, reach:296123, spend:1003.60 },
    { name:'NLC BOT 29-10 Aware',   res:52002,  unit:'Reach', cpr:2.65, reach:52002,  spend:137.76  }
  ],
  traffic: [
    { name:'New Traffic campaign',  res:891, unit:'Link Clicks',        cpr:1.19, reach:81367, spend:1062.45 },
    { name:'Diwali cam',            res:736, unit:'Link Clicks',        cpr:1.53, reach:95492, spend:1128.80 },
    { name:'New Engagement TBS',    res:294, unit:'Link Clicks',        cpr:0.87, reach:19498, spend:254.44  },
    { name:'New Traffic campaign',  res:802, unit:'Landing page views', cpr:0.65, reach:16554, spend:519.40  }
  ]
};

var FOOT = {
  leads:   'Cost per result is cost per lead. Lowest cost per lead on the account: ₹19.59.',
  aware:   'Cost per result is cost per 1,000 people reached. Frequency held between 1.00 and 1.30.',
  traffic: 'Cost per result is cost per link click, except the landing page view row.'
};

/* ── formatting ───────────────────────────────────────── */
/* Meta Ads Manager reports these with Western grouping — match the export exactly. */
function grp(n){ return n.toLocaleString('en-US'); }
function rupee(n){
  return '₹' + n.toLocaleString('en-US',{ minimumFractionDigits:2, maximumFractionDigits:2 });
}

/* ── table ────────────────────────────────────────────── */
var body   = document.getElementById('tblBody');
var foot   = document.getElementById('tblFoot');
var count  = document.getElementById('rowCount');
var objNow = 'leads';
var sortK  = 'res';
var sortD  = 'desc';

function draw(){
  var rows = DATA[objNow].slice();
  var best = Math.min.apply(null, rows.map(function(r){ return r.cpr; }));

  rows.sort(function(a,b){
    var x = a[sortK], y = b[sortK], c;
    c = (typeof x === 'string') ? x.localeCompare(y) : x - y;
    return sortD === 'asc' ? c : -c;
  });

  body.innerHTML = rows.map(function(r){
    return '<tr>' +
      '<td><span class="sw" role="img" aria-label="Campaign on"></span></td>' +
      '<td><span class="cname">' + r.name + '</span></td>' +
      '<td><span class="deliv"><span class="dot" aria-hidden="true"></span>On</span></td>' +
      '<td class="num"><span class="res">' + grp(r.res) + '<small>' + r.unit + '</small></span></td>' +
      '<td class="num"><span class="cell' + (r.cpr === best ? ' cell--best' : '') + '">' + rupee(r.cpr) + '</span></td>' +
      '<td class="num"><span class="cell">' + grp(r.reach) + '</span></td>' +
      '<td class="num"><span class="cell">' + rupee(r.spend) + '</span></td>' +
    '</tr>';
  }).join('');

  count.textContent = rows.length + ' campaigns';
  foot.textContent  = FOOT[objNow];

  Array.prototype.forEach.call(document.querySelectorAll('.sortr'), function(b){
    if (b.dataset.k === sortK) { b.dataset.dir = sortD; }
    else { delete b.dataset.dir; }
  });
}

Array.prototype.forEach.call(document.querySelectorAll('.sortr'), function(b){
  b.addEventListener('click', function(){
    var k = b.dataset.k;
    if (sortK === k) { sortD = (sortD === 'desc' ? 'asc' : 'desc'); }
    else { sortK = k; sortD = (k === 'name' ? 'asc' : 'desc'); }
    draw();
  });
});

Array.prototype.forEach.call(document.querySelectorAll('.seg'), function(s){
  s.addEventListener('click', function(){
    Array.prototype.forEach.call(document.querySelectorAll('.seg'), function(o){
      o.classList.remove('is-on');
      o.setAttribute('aria-selected','false');
    });
    s.classList.add('is-on');
    s.setAttribute('aria-selected','true');
    objNow = s.dataset.obj;
    sortK = 'res'; sortD = 'desc';
    draw();
  });
});

draw();

/* ── signature: the figure assembles out of pixels ────── */
(function(){
  if (REDUCED) { return; }

  var host = document.getElementById('figureVal');
  var num  = document.getElementById('figureNum');
  if (!host || !num) { return; }

  var made = false;

  function run(){
    if (made) { return; }
    made = true;

    var box = num.getBoundingClientRect();
    var ref = host.getBoundingClientRect();
    var left = box.left - ref.left;
    var top  = box.top  - ref.top;
    var unit = Math.max(6, Math.round(box.height / 13));
    var n = 26;

    num.animate(
      [{ opacity:0, filter:'blur(7px)' }, { opacity:1, filter:'blur(0)' }],
      { duration:620, delay:210, easing:'cubic-bezier(.2,.7,.3,1)', fill:'backwards' }
    );

    for (var i = 0; i < n; i++) {
      var s = document.createElement('span');
      var size = unit * (Math.random() < 0.35 ? 1 : 0.62);
      s.className = 'px';
      s.style.width  = size + 'px';
      s.style.height = size + 'px';
      s.style.left   = (left - unit * 1.2) + 'px';
      s.style.top    = (top + Math.random() * box.height) + 'px';
      s.style.opacity = 0;
      host.appendChild(s);

      var dx = -(20 + Math.random() * 118);
      var dy = (Math.random() - 0.5) * box.height * 0.85;

      s.animate(
        [
          { transform:'translate(' + dx + 'px,' + dy + 'px) scale(.5)', opacity:0 },
          { opacity:.9, offset:.45 },
          { transform:'translate(0,0) scale(1)', opacity:0 }
        ],
        {
          duration: 900 + Math.random() * 700,
          delay: Math.random() * 380,
          easing: 'cubic-bezier(.25,.8,.35,1)',
          fill: 'forwards'
        }
      );
    }

    setTimeout(function(){
      Array.prototype.forEach.call(host.querySelectorAll('.px'), function(p){ p.remove(); });
    }, 2300);
  }

  if (document.fonts && document.fonts.ready) { document.fonts.ready.then(run); }
  else { window.addEventListener('load', run); }
})();

/* ── screenshots: show the block only if the files exist ─ */
(function(){
  var block = document.getElementById('shots');
  if (!block) { return; }

  var imgs = block.querySelectorAll('img');
  var left = imgs.length;
  var ok = 0;

  function settle(){
    left -= 1;
    if (left === 0 && ok > 0) { block.hidden = false; }
  }

  Array.prototype.forEach.call(imgs, function(img){
    /* probe the webp the browser will actually use, so the png fallback
       isn't downloaded purely to test that it exists */
    var src = img.getAttribute('src');
    var pic = img.parentNode;
    if (pic && pic.tagName === 'PICTURE') {
      var s = pic.querySelector('source[srcset]');
      if (s) { src = s.getAttribute('srcset'); }
    }

    var probe = new Image();
    probe.onload  = function(){ ok += 1; settle(); };
    probe.onerror = function(){
      var fig = img.closest('.shot');
      if (fig) { fig.remove(); }
      settle();
    };
    probe.src = src;
  });
})();

/* ── form ─────────────────────────────────────────────── */
(function(){
  var form = document.getElementById('form');
  if (!form) { return; }

  var note = document.getElementById('formNote');

  function fail(input, msg){
    var slot = form.querySelector('.err[data-for="' + input.id + '"]');
    if (slot) { slot.textContent = msg; }
    input.setAttribute('aria-invalid','true');
  }

  function clear(input){
    var slot = form.querySelector('.err[data-for="' + input.id + '"]');
    if (slot) { slot.textContent = ''; }
    input.removeAttribute('aria-invalid');
  }

  form.addEventListener('submit', function(e){
    e.preventDefault();

    var name = document.getElementById('f-name');
    var mail = document.getElementById('f-mail');
    var bad  = null;

    clear(name); clear(mail);
    note.textContent = '';

    if (!name.value.trim()) {
      fail(name, 'Add your name so we know who we are replying to.');
      bad = bad || name;
    }
    if (!mail.value.trim()) {
      fail(mail, 'Add an email so we can send the audit.');
      bad = bad || mail;
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail.value.trim())) {
      fail(mail, 'Check the email address — that one looks incomplete.');
      bad = bad || mail;
    }

    if (bad) { bad.focus(); return; }

    note.textContent = 'Request received. We will reply within one working day.';
    form.reset();
  });

  Array.prototype.forEach.call(form.querySelectorAll('input'), function(i){
    i.addEventListener('input', function(){ if (i.getAttribute('aria-invalid')) { clear(i); } });
  });
})();
