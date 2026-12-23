/* Beranda (daftar kelas & mapel) dan halaman kursus (semua bab satu mapel). */

const KELAS = P.get('kelas') || '', MAPEL = P.get('mapel') || '';
const JENJANG_ORDER = ['SMP', 'SMA', 'SMK', 'Lainnya'];
const KELOMPOK = P.get('kelompok') || (MAPEL ? kelompokOf(KELAS, MAPEL) : '');
const SMK = P.get('jenjang') === 'SMK';                           // dibuka dari bagian SMK di beranda
const namaKelas = (kelas, kp, smk) => (smk ? kelas.replace('TKA SMA', 'TKA SMK') : kelas) + (kp ? ' ' + kp : '');   // "TKA SMA Wajib", "TKA SMK Wajib"
const KELAS_LABEL = namaKelas(KELAS, KELOMPOK, SMK) + (SMK && /^Kelas/.test(KELAS) ? ' SMK' : '');
const urlKursus = (kelas, mapel, kp, smk) => courseUrl(kelas, mapel, kp) + (smk ? '&jenjang=SMK' : '');

// ilustrasi bab unggulan
const FEAT_ART = `<svg viewBox="0 0 300 200" aria-hidden="true">
  <defs><marker id="fa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>
  <g stroke="currentColor" opacity=".15">${Array.from({length: 13}, (_, i) => `<line x1="${i * 25}" y1="0" x2="${i * 25}" y2="200"/>`).join('')}${Array.from({length: 9}, (_, i) => `<line x1="0" y1="${i * 25}" x2="300" y2="${i * 25}"/>`).join('')}</g>
  <g stroke-width="5" stroke-linecap="round" fill="none">
    <line x1="50" y1="175" x2="175" y2="125" stroke="#2447f9" marker-end="url(#fa)"/>
    <line x1="175" y1="125" x2="225" y2="25" stroke="#e0344b" marker-end="url(#fa)"/>
    <line x1="50" y1="175" x2="225" y2="25" stroke="var(--c)" stroke-dasharray="2 10" marker-end="url(#fa)"/>
  </g>
  <g font-family="Inter Tight,sans-serif" font-weight="800" font-size="22">
    <text x="100" y="172" fill="#2447f9">A</text><text x="210" y="90" fill="#e0344b">B</text><text x="105" y="88" fill="var(--c)">R</text>
  </g></svg>`;

loadKatalog().then(d => {
  const bab = d.bab || [];
  if(KELAS) renderCourse(bab);
  else renderHome(bab, d);
}).catch(() => {
  const m = $('home'); m.classList.remove('hidden');
  showError($('levels'), 'Daftar materi belum bisa dimuat. Periksa koneksimu, lalu muat ulang halaman ini.');
});

/* ---------- beranda ---------- */
function renderHome(bab, d){
  $('home').classList.remove('hidden');

  // siswa yang sudah pernah belajar melihat "Lanjutkan belajar"; yang baru datang melihat bab unggulan
  const lanjut = kartuLanjut(bab);
  if(lanjut) $('featured').appendChild(lanjut);

  // bab unggulan: dari "unggulan" di katalog, atau bab lengkap pertama
  const f = bab.find(b => b.id === d.unggulan) || bab.find(b => b.status === 'lengkap');
  if(f && !lanjut){
    const a = mk('a', 'card feat'); a.href = babUrl(f.id); a.dataset.mapel = f.mapel;
    a.innerHTML = `<div class="art" style="color:var(--ink)">${FEAT_ART}</div>
      <div class="txt"><span class="eb">Bab unggulan · ${kelasLabel(f.kelas, f.mapel)} · ${f.mapel}</span><h3></h3><p class="muted"></p>
      <div style="display:flex;gap:8px;flex-wrap:wrap"><span class="pill">${f.lessons.length} pelajaran</span>${simCount(f) ? `<span class="pill">${simCount(f)} simulasi</span>` : ''}</div>
      <span class="btn primary" style="justify-self:start;margin-top:4px">Mulai belajar ${ic('arrow')}</span></div>`;
    a.querySelector('h3').textContent = f.title;
    a.querySelector('p').textContent = f.summary || '';
    $('featured').appendChild(a);
  }

  // jenjang › kelas › mapel
  const groups = {};
  bab.forEach(b => (untukSMK(b) ? ['SMA', 'SMK'] : [jenjang(b.kelas)]).forEach(j => {
    ((groups[j] = groups[j] || {})[b.kelas] = groups[j][b.kelas] || {});
    (groups[j][b.kelas][b.mapel] = groups[j][b.kelas][b.mapel] || []).push(b);
  }));
  const box = $('levels'), pilih = $('jenjang');
  JENJANG_ORDER.filter(j => groups[j]).forEach(j => {
    const h2 = mk('h2', 'sec-h', j), smk = j === 'SMK'; h2.id = j.toLowerCase(); box.appendChild(h2);
    if(smk) box.appendChild(mk('p', 'sec-p', 'Mapel umum SMK. Materinya sama dengan SMA.'));
    const ke = mk('a', '', j); ke.href = '#' + h2.id; pilih.appendChild(ke);
    const grid = mk('div', 'kelas-grid');
    const cardDefs = [];
    Object.keys(groups[j]).sort(nat).forEach(k => {
      const subjects = Object.keys(groups[j][k]).sort(nat);
      if(k === 'TKA SMA'){
        ['Wajib', 'Pilihan'].forEach(kp => {
          const isi = subjects.filter(m => kelompokOf(k, m) === kp);
          if(isi.length) cardDefs.push({label:namaKelas(k, kp, smk), kelas:k, kp, subjects:isi});
        });
      } else {
        cardDefs.push({label:k, kelas:k, subjects});
      }
    });
    cardDefs.forEach(def => {
      const c = mk('section', 'card kelas');
      const h = mk('h3'); const g = ikonGrup(def.label); h.innerHTML = g ? `<span class="mp" data-grup="${g.nama}">${g.svg}</span>` : '<span class="n"></span>'; if(!g) h.firstChild.textContent = tileOf(def.label);
      const ha = mk('a', '', def.label); ha.href = urlKursus(def.kelas, '', def.kp, smk); ha.style.cssText = 'color:inherit;text-decoration:none'; h.appendChild(ha);
      c.appendChild(h);
      const ul = mk('ul');
      def.subjects.forEach(m => {
        const list = groups[j][def.kelas][m];
        const li = mk('li'), a = mk('a'); a.href = urlKursus(def.kelas, m, '', smk); a.dataset.mapel = m;
        a.innerHTML = `<span class="mp">${ikonMapel(m)}</span><span></span><small>${list.length} bab</small>`;
        a.children[1].textContent = m;
        li.appendChild(a); ul.appendChild(li);
      });
      c.appendChild(ul); grid.appendChild(c);
    });
    box.appendChild(grid);
  });

  // pencarian bab dan pelajaran
  const res = $('sres');
  $('search').addEventListener('input', e => {
    const q = e.target.value.trim().toLowerCase();
    res.innerHTML = '';
    $('featured').classList.toggle('hidden', !!q);
    $('levels').classList.toggle('hidden', !!q);
    pilih.classList.toggle('hidden', !!q);
    if(!q) return;
    const hits = [];
    bab.forEach(b => {
      if((b.title + ' ' + b.mapel + ' ' + kelasLabel(b.kelas, b.mapel)).toLowerCase().includes(q)) hits.push({b});
      b.lessons.forEach(l => { if(l.title.toLowerCase().includes(q)) hits.push({b, l}); });
    });
    if(!hits.length){ res.appendChild(mk('p', 'muted', 'Tidak ada materi yang cocok.')); return; }
    hits.slice(0, 30).forEach(({b, l}) => {
      const a = mk('a', 'card'); a.href = babUrl(b.id, l && l.id); a.dataset.mapel = b.mapel;
      a.innerHTML = `${l ? `<span class="kind">${ic(kindOf(l.kind).icon)}</span>` : ikonBab(b)}<div><b></b><small></small></div>`;
      a.querySelector('b').textContent = l ? l.title : 'Bab: ' + b.title;
      a.querySelector('small').textContent = kelasLabel(b.kelas, b.mapel) + ' · ' + b.mapel + (l ? ' · ' + b.title : '');
      res.appendChild(a);
    });
  });
}

// pelajaran berikutnya di bab yang terakhir dibuka
function kartuLanjut(bab){
  const t = Jejak.baca().terakhir, b = t && bab.find(x => x.id === t.bab);
  if(!b || !b.lessons.length) return null;
  const ids = b.lessons.map(l => l.id), sudah = Jejak.selesai(b.id, ids), sisa = berikutnya(b, t.p);
  const e = mk('section', 'card lanjut'); e.dataset.mapel = b.mapel;
  e.innerHTML = ikonBab(b, 'mp') + '<div class="txt"><small></small><h2></h2><p></p></div><div class="aksi"></div><button type="button" class="hapus">Hapus jejak belajar</button>';
  e.querySelector('small').textContent = `${kelasLabel(b.kelas, b.mapel)} · ${b.mapel} · Bab ${b.no}`;
  e.querySelector('h2').textContent = b.title;
  e.querySelector('p').textContent = sisa ? (sudah.length || ids.indexOf(t.p) > 0 ? 'Berikutnya: ' : 'Mulai dari: ') + sisa.title : 'Semua pelajaran di bab ini sudah selesai kamu baca.';
  e.querySelector('.txt').appendChild(bilahMaju(sudah.length, ids.length));
  const tombol = (href, teks, utama) => { const a = mk('a', utama ? 'btn primary' : 'btn'); a.href = href; a.innerHTML = `<span></span> ${ic('arrow')}`; a.firstChild.textContent = teks; e.querySelector('.aksi').appendChild(a); };
  if(sisa) tombol(babUrl(b.id, sisa.id), 'Lanjutkan belajar', true);
  else {
    const teman = bab.filter(x => x.kelas === b.kelas && x.mapel === b.mapel), next = teman[teman.indexOf(b) + 1];
    if(b.kuis.length) tombol(kuisLink(b.kuis), 'Kerjakan kuis bab ini', true);
    if(next) tombol(babUrl(next.id), 'Bab berikutnya', !b.kuis.length);
  }
  e.querySelector('.hapus').onclick = () => { if(confirm('Hapus semua tanda selesai di perangkat ini?')){ Jejak.hapus(); location.reload(); } };
  return e;
}
// pelajaran p bila belum selesai, lalu yang belum selesai sesudahnya, lalu yang terlewat
function berikutnya(b, p){
  const sudah = Jejak.selesai(b.id, b.lessons.map(l => l.id)), i = Math.max(0, b.lessons.findIndex(l => l.id === p));
  return [...b.lessons.slice(i), ...b.lessons.slice(0, i)].find(l => !sudah.includes(l.id));
}
// kembali lewat tombol Back: halaman lama ditampilkan lagi, jadi muat ulang bila jejaknya berubah
const jejakAwal = Jejak.mentah();
addEventListener('pageshow', e => { if(e.persisted && Jejak.mentah() !== jejakAwal) location.reload(); });

/* ---------- kursus ---------- */
function renderCourse(bab){
  $('course').classList.remove('hidden');
  const inKelas = bab.filter(b => b.kelas === KELAS && (!KELOMPOK || kelompokOf(b.kelas, b.mapel) === KELOMPOK) && (!SMK || untukSMK(b)));
  const list = inKelas.filter(b => !MAPEL || b.mapel === MAPEL);
  const main = $('course'); main.dataset.mapel = MAPEL;

  const cr = $('crumbs');
  const crumb = (t, href) => { if(cr.children.length) cr.appendChild(mk('span', '', '›')); const e = mk(href ? 'a' : 'span', '', t); if(href) e.href = href; cr.appendChild(e); };
  crumb('Beranda', 'index.html'); crumb(KELAS_LABEL, MAPEL ? urlKursus(KELAS, '', KELOMPOK, SMK) : null); if(MAPEL) crumb(MAPEL);
  document.title = (MAPEL ? MAPEL + ' ' : '') + KELAS_LABEL + ' · Nalarin Learn';

  const lessons = list.reduce((n, b) => n + b.lessons.length, 0);
  const sims = list.reduce((n, b) => n + simCount(b), 0);
  const quizzes = list.reduce((n, b) => n + b.kuis.length, 0);
  const bn = $('banner'), grup = !MAPEL && ikonGrup(KELAS_LABEL); if(grup) bn.dataset.grup = grup.nama;
  bn.innerHTML = `<h1></h1><p></p><div class="stats"><span><b>${list.length}</b>bab</span><span><b>${lessons}</b>pelajaran</span><span><b>${sims}</b>simulasi</span><span><b>${quizzes}</b>kuis latihan</span></div>${MAPEL || grup ? `<span class="bi">${grup ? grup.svg : ikonMapel(MAPEL)}</span>` : ''}`;
  bn.querySelector('h1').textContent = MAPEL ? MAPEL + ' · ' + KELAS_LABEL : KELAS_LABEL;
  bn.querySelector('p').textContent = SMK ? (KELOMPOK ? 'Mapel wajib TKA SMK sama dengan SMA, jadi materinya dipakai bersama.' : 'Mapel umum SMK. Materinya sama dengan SMA.') : MAPEL ? 'Kurikulum Merdeka. Pelajari tiap bab, lalu uji pemahamanmu lewat kuis.' : 'Pilih mata pelajaran.';

  const units = $('units'), toc = $('toc');
  if(!list.length){ units.innerHTML = '<div class="card empty">Belum ada materi untuk pilihan ini.</div>'; toc.classList.add('hidden'); return; }

  // tanpa mapel: tampilkan kartu mapel di kelas ini
  if(!MAPEL){
    toc.classList.add('hidden'); $('course').querySelector('.course').style.gridTemplateColumns = '1fr';
    const grid = mk('div', 'kelas-grid');
    [...new Set(list.map(b => b.mapel))].sort(nat).forEach(m => {
      const c = mk('section', 'card kelas'); c.dataset.mapel = m;
      const items = list.filter(b => b.mapel === m);
      c.innerHTML = `<h3><span class="mp">${ikonMapel(m)}</span><a style="color:inherit;text-decoration:none"></a></h3><ul></ul>`;
      const h = c.querySelector('h3 a'); h.textContent = m; h.href = urlKursus(KELAS, m, KELOMPOK, SMK);
      items.forEach(b => {
        const li = mk('li'), a = mk('a'); a.href = babUrl(b.id);
        a.innerHTML = `${ikonBab(b)}<span></span>`; a.children[1].textContent = b.title;
        li.appendChild(a); c.querySelector('ul').appendChild(li);
      });
      grid.appendChild(c);
    });
    units.appendChild(grid);
    return;
  }

  toc.appendChild(mk('div', 'muted', 'Daftar bab')).style.cssText = 'font-size:14px;font-weight:700;padding:6px 10px';
  list.forEach((b, i) => {
    const anchor = 'bab-' + (i + 1);
    const t = mk('a'); t.href = '#' + anchor; t.innerHTML = `${ikonBab(b)}<span><small>Bab ${b.no || i + 1}</small></span>`; t.lastChild.append(b.title); toc.appendChild(t);

    const sudah = Jejak.selesai(b.id, b.lessons.map(l => l.id)), tamat = sudah.length > 0 && sudah.length === b.lessons.length;
    const u = mk('section', 'card unit'); u.id = anchor;
    u.innerHTML = `<div class="unit-h">${ikonBab(b)}<div class="jd"><small>Bab ${b.no || i + 1}</small><h2><a></a></h2></div>
      <span class="pill ${b.status === 'lengkap' ? 'ok' : 'draf'}">${b.status === 'lengkap' ? ic('check', 'width:13px;height:13px') + 'Materi lengkap' : 'Draf'}</span></div>
      <p class="sum"></p><ul class="lessons"></ul><div class="unit-f"></div>`;
    const h = u.querySelector('h2 a'); h.textContent = b.title; h.href = babUrl(b.id);
    u.querySelector('.sum').textContent = b.summary || '';
    const ul = u.querySelector('.lessons');
    b.lessons.forEach(l => {
      const li = mk('li'), a = mk('a'); a.href = babUrl(b.id, l.id);
      a.innerHTML = `<span class="kind" title="${kindOf(l.kind).label}">${ic(kindOf(l.kind).icon)}</span><span></span>`;
      a.lastChild.textContent = l.title; if(sudah.includes(l.id)) centang(a);
      li.appendChild(a); ul.appendChild(li);
    });
    if(sudah.length){
      ul.before(bilahMaju(sudah.length, b.lessons.length));
      t.lastChild.appendChild(mk('small', 'maju-toc', tamat ? '✓ Selesai' : `${sudah.length} dari ${b.lessons.length} selesai`));
    }
    const f = u.querySelector('.unit-f');
    const go = mk('a', 'btn primary sm'); go.href = babUrl(b.id, sudah.length && !tamat ? berikutnya(b, sudah[sudah.length - 1]).id : ''); go.innerHTML = `${tamat ? 'Baca lagi' : sudah.length ? 'Lanjutkan belajar' : 'Mulai belajar'} ${ic('arrow', 'width:16px;height:16px')}`;
    f.appendChild(go);
    if(b.kuis.length){
      const q = mk('a', 'quizlink'); q.href = kuisLink(b.kuis);
      q.innerHTML = `<span class="kind">${ic('quiz')}</span><div><b>Latihan: kuis bab ini</b><small></small></div>`;
      q.querySelector('small').textContent = b.kuis.length > 1 ? paketInfo(b.kuis) : b.kuis[0].title + ' · ' + b.kuis[0].questions + ' soal';
      f.appendChild(q);
    }
    units.appendChild(u);
  });
  if(location.hash){ const el = document.querySelector(location.hash); if(el) el.scrollIntoView(); }
}

function simCount(b){ return b.sims || 0; }   // jumlah blok simulasi, dihitung buat-katalog.py
// isi kotak kecil: angka kelas ("Kelas 10" → 10), singkatan ("TKA SMA" → TKA)
function tileOf(s){
  const m = s.match(/\d+/); if(m) return m[0];
  const w = s.split(/\s+/)[0]; if(/^[A-Z]{2,4}$/.test(w)) return w;
  return s.slice(0, 2);
}
