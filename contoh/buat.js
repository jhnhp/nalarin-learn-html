/* node buat.js : naskah/*.md menjadi halaman contoh .html.
   Naskahnya dibaca scripts/markdown.js dan bloknya digambar js/blok.js, sama dengan Nalarin Learn. Berkas ini hanya
   menambah bingkai halaman contoh, halaman Main simulasi, dan kotak bahasa serta ekonomi yang belum dipasang di Learn. */
'use strict';
const fs = require('fs'), path = require('path');
const LEARN = path.join(__dirname, '..');
const {keBlok, bacaBerkas, Galat, POLA, polaBernama, bantu} = require(LEARN + '/scripts/markdown.js');
const {cekRumus, saring, rapikanRumus} = require(LEARN + '/scripts/bangun.js');
const {KATEX, TEMA, kepala: kepalaHalaman, atas, kotakMisi, halamanSim, IKON} = require(LEARN + '/scripts/halaman_sim.js');
const Blok = require(LEARN + '/js/blok.js');
const {esc, slug, ic, px} = Blok;

/* ---------- ikon: hanya yang dipakai, ditanam di halaman supaya tampil juga saat dibuka langsung dari berkas ---------- */
const SPRITE = fs.readFileSync(LEARN + '/assets/ikon.svg', 'utf8'), adaIkon = nama => SPRITE.includes(`id="${nama}"`);
let dipakai = new Set();
const ikon = nama => { if(!adaIkon(nama)) throw new Error('ikon tidak ada: ' + nama); dipakai.add(nama); return `<svg class="ik" viewBox="0 0 24 24" aria-hidden="true"><use href="#${nama}"/></svg>`; };
const sprite = () => '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + [...dipakai].map(n => SPRITE.match(new RegExp(`<symbol id="${n}"[\\s\\S]*?</symbol>`))[0]).join('') + '</svg>';
const garis = (d, u = 18) => `<svg class="i" style="width:${u}px;height:${u}px" viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
const PANAH = Blok.IKON.arrow, CENTANG = Blok.IKON.centang;
const ACAK = '<path d="M16 4h4v4M20 4l-7 7M4 20l6-6M16 20h4v-4M20 20l-5-5M4 4l5 5"/>', KISI = '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>', GAWAI = '<rect x="2.5" y="7" width="19" height="11" rx="5.5"/><path d="M7 10.5v4M5 12.5h4M15.5 11.5h.01M18 13.5h.01"/>';
// menu di kepala halaman
const NAV = kini => `<nav class="nav">${[['contoh', 'index.html', 'Semua contoh', KISI], ['main', 'main.html', 'Main simulasi', GAWAI]].map(([k, ke, n, d]) => `<a href="${ke}" aria-label="${n}"${k === kini ? ' class="on" aria-current="page"' : ''}>${garis(d)}<span>${n}</span></a>`).join('')}</nav>`;

/* ---------- naskah ---------- */
let salah = [], kini = '', halaman = null;   // halaman: keterangan naskah yang sedang dibaca
const ctx = {
  catat(e){ if(!(e instanceof Galat)) throw e; salah.push(`${kini}:${e.no} ${e.message}`); },
  rumus(tex, display, no, mentah){
    tex = tex.replace(/(\d),(?=\d)/g, '$1{,}');
    const p = cekRumus(tex, display); if(p) throw new Galat(no, `rumus gagal: ${p}`);
    const t = mentah ? tex : tex.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    return display ? `\\[${t}\\]` : `\\(${t}\\)`;
  },
  letak: src => path.join(__dirname, src),
  aset(src, no){ if(!fs.existsSync(path.join(__dirname, src))) throw new Galat(no, 'berkas tidak ditemukan: ' + src); return src; },
  adaIkon, tautan: u => u,
};
const TANPA_BAB = {id: 'contoh', kelas: '', mapel: '', title: '', no: 1, status: 'lengkap', kuis: []};

/* ---------- kotak bahasa dan ekonomi ----------
   Dipindah ke Learn saat bab pertama yang memakainya dikerjakan (lihat rencana/kelas-7.md). Isi kotaknya langsung menjadi HTML. */
const pecah = bantu.pecahBagian, ambil = (L, ...kunci) => bantu.ambilBaris(L, 0, ...kunci), satu = bantu.satuBaris;
const isi = (t, no) => Blok.isi(bantu.isiHtml(String(t).split('\n'), no, ctx), TANPA_BAB), sebaris = (t, no) => Blok.isi(bantu.sebaris(t, no, ctx), TANPA_BAB);
const kotakJudul = (nama, teks) => `<div class="ct">${nama}${teks ? `<span>${teks}</span>` : ''}</div>`, isian = Blok.isian;
// teks bacaan di halaman Bahasa Inggris ditandai bahasanya, supaya pembaca layar dan pemeriksa ejaan tidak keliru
const LANG = () => /^Bahasa Inggris/.test(halaman.mapel) ? ' lang="en"' : '';
const KOTAK = {
  // teks yang bagian-bagiannya diketuk: {kunci: potongan teks}
  bacaan(arg, L, no){
    const g = ambil(L, 'label', 'catatan', 'perintah'), label = satu(g, 'label', no).split(';').map(s => { const [k, t] = s.split('='); return {k: k.trim(), t: (t || k).trim()}; }), ada = new Set(label.map(x => x.k));
    const badan = g.sisa.join('\n').trim().split(/\n\n+/).map(par => { const j = par.match(/^# (.*)$/); let h = sebaris(j ? j[1] : par, no);
      h = h.replace(/\{([a-z0-9]+): ([^{}]*)\}/g, (_, k, t) => { if(!ada.has(k)) throw new Galat(no, `label ${k} tidak ada`); return `<span class="bidik" role="button" tabindex="0" data-k="${k}">${t}</span>`; });
      return j ? `<h3>${h}</h3>` : `<p>${h}</p>`; }).join('');
    return `<section class="card bacaan"><div class="bac-h"><b>${esc(arg)}</b><span class="skor" aria-live="polite"></span></div><p class="perintah">${sebaris((g.perintah || ['Pilih satu pertanyaan, lalu ketuk bagian teks yang menjawabnya.'])[0], no)}</p>
      <div class="cips">${label.map(x => `<button type="button" class="cip" data-k="${esc(x.k)}" aria-pressed="false">${esc(x.t)}</button>`).join('')}</div>
      <div class="teks"${LANG()}>${badan}</div><p class="pesan" aria-live="polite"></p>${(g.catatan || []).map(s => { const [k, ...t] = s.split('|'); return `<template data-catatan="${esc(k.trim())}">${sebaris(t.join('|').trim(), no)}</template>`; }).join('')}</section>`;
  },

  banding: (arg, L, no) => `<div class="banding">${pecah(L, no).map(x => { const g = ambil(x.L, 'nilai'); const baik = (g.nilai || [''])[0] === 'baik'; return `<article class="card ${baik ? 'baik' : 'kurang'}"${LANG()}><small>${sebaris(x.judul, x.no)}</small>${isi(g.sisa.join('\n').trim(), x.no)}</article>`; }).join('')}</div>`,

  tulis(id, L, no){
    const g = ambil(L, 'mulai', 'periksa', 'contoh'), c = g.sisa.findIndex(s => s.trim() === '---'), tugas = (c < 0 ? g.sisa : g.sisa.slice(0, c)).join('\n').trim(), jadi = c < 0 ? '' : g.sisa.slice(c + 1).join('\n').trim();
    return `<section class="card tulis" data-tulis="${esc(id)}">${kotakJudul(ikon('pena'), 'Giliranmu')}<div class="qq prose">${isi(tugas, no)}</div>
      <label class="sr" for="t-${esc(id)}">Tulisanmu</label><textarea id="t-${esc(id)}" rows="8"${LANG()} placeholder="${esc((g.mulai || ['Tulis di sini…'])[0])}"></textarea><p class="simpan"><span data-kata>0 kata</span><span data-status></span></p>
      <fieldset><legend>Periksa tulisanmu</legend>${(g.periksa || []).map(s => `<label><input type="checkbox"> <span>${sebaris(s, no)}</span></label>`).join('')}</fieldset>
      ${jadi ? `<details class="hasil"><summary>Lihat satu contoh tulisan jadi</summary><div class="prose">${isi(jadi, no)}</div></details>` : ''}</section>`;
  },

  // kalimat rumpang: She [[went|go]] … (jawaban | petunjuk)
  rumpang(arg, L, no){
    const b = L.filter(s => s.trim());
    return `<section class="card rumpang">${kotakJudul(ikon('pensil'), esc(arg))}<ol>${b.map(s => { const [t, p] = s.split(' // '); return `<li><p${LANG()}>${isian(sebaris(t, no).replace(/\[\[([^\]|]+)\|([^\]]+)\]\]/g, (_, a, dasar) => `[[${a}]] <em>(${dasar})</em>`), 'Bentuk kata kerjanya')}</p>${p ? `<p class="petunjuk hidden">${sebaris(p, no)}</p>` : ''}</li>`; }).join('')}</ol><button type="button" class="btn sm" data-periksa-rumpang>Periksa</button> <span class="skor" aria-live="polite"></span></section>`;
  },

  // menyusun kata menjadi kalimat
  susun: (arg, L, no) => `<section class="card susun">${kotakJudul(ikon('daftar'), esc(arg))}${L.filter(s => s.trim()).map(s => { const [k, p] = s.split(' // '); return `<div class="soal" data-kalimat="${esc(k.trim())}"><p class="muted">${sebaris(p || '', no)}</p><div class="hasilnya" aria-live="polite"${LANG()}></div><div class="kata"${LANG()}></div></div>`; }).join('')}</section>`,

  // peta argumen: ### sisi, lalu "klaim | alasan | bukti"
  argumen(arg, L, no){
    const p = pecah(L, no), bukti = [];
    const sisi = p.map(x => `<div class="sisi"><h4>${sebaris(x.judul, x.no)}</h4>${x.L.filter(s => /^- /.test(s)).map(s => { const [k, a, b, ket] = s.slice(2).split(' | '); bukti.push({b, ket}); const n = bukti.length - 1;
      return `<div class="klaim" data-n="${n}"><p><small>Claim</small>${sebaris(k, x.no)}</p><p><small>Reason</small>${sebaris(a, x.no)}</p><button type="button" class="slot"><small>Evidence</small><span>Choose a card below, then tap here</span></button><p class="ket hidden">${sebaris(ket || '', x.no)}</p></div>`; }).join('')}</div>`).join('');
    const acak = bukti.map((x, i) => i).sort((a, b) => (a * 7 + 3) % bukti.length - (b * 7 + 3) % bukti.length);
    return `<section class="card argumen"${LANG()}>${kotakJudul(ikon('percabangan'), esc(arg))}<div class="peta">${sisi}</div><p class="perintah">Evidence cards. Match each one to the claim it supports.</p><div class="kartu">${acak.map(i => `<button type="button" data-n="${i}" aria-pressed="false">${sebaris(bukti[i].b, no)}</button>`).join('')}</div><p class="pesan" aria-live="polite"></p></section>`;
  },

  // pilihan yang tiap jawabannya membuka akibatnya sendiri (tidak ada yang salah)
  peran: (arg, L, no) => `<section class="card peran" data-peran>${kotakJudul(ikon('percabangan'), esc(arg))}<div class="opts">${pecah(L, no).map(x => `<button type="button" class="opt" aria-pressed="false"><span>${sebaris(x.judul, x.no)}</span></button><div class="akibat prose hidden">${isi(x.L.join('\n').trim(), x.no)}</div>`).join('')}</div></section>`,

  // bacaan tanpa ketukan, misalnya teks baru di bagian Cek
  teks: (arg, L, no) => `<section class="card bacasaja"${LANG()}><h3>${esc(arg)}</h3>${isi(L.join('\n').trim(), no)}</section>`,

  sumber: (arg, L, no) => `<div class="sumber"><b>Sumber</b>${isi(L.join('\n').trim(), no)}</div>`,
};
ctx.kotak = Object.fromEntries(Object.entries(KOTAK).map(([nama, buat]) => [nama, n => ({type: 'mentah', html: buat(n.sisa, n.isi, n.noIsi)})]));

const KEPALA = ['mapel', 'kelas', 'bab', 'judul', 'ringkas', 'pola', 'sampul', 'menonjol', 'skrip'];
function urai(id){
  kini = id + '.md'; dipakai = new Set(); const {depan, L, no0} = bacaBerkas(path.join(__dirname, 'naskah', kini), KEPALA, KEPALA.filter(k => k !== 'sampul' && k !== 'skrip'));
  halaman = depan; ctx.pola = polaBernama(depan.pola); if(!ctx.pola) throw new Error(`${kini}: pola "${depan.pola}" tidak ada di scripts/pola.json`);
  ctx.skrip = depan.skrip; const alat = depan.skrip ? fs.readFileSync(ctx.letak(`aset/alat/${depan.skrip}.js`), 'utf8') : ''; ctx.adaAlat = nama => alat.includes(`buat('${nama}'`);
  const blocks = keBlok(L, no0, ctx), cari = t => blocks.find(b => b.type === t);
  return {...depan, id, ikon: dipakai, blocks, bagian: blocks.filter(b => b.type === 'bagian'), tebak: cari('tebak'), lab: cari('lab')};
}

/* ---------- bingkai halaman ---------- */
const kepala = (judul, ekstra = '') => kepalaHalaman(judul, '../', {css: ['aset/contoh.css'], ekstra});
const merek = '<a class="brand" href="index.html" aria-label="Daftar contoh halaman"><img class="ic" src="../assets/icon.png" alt=""><img class="wm wm-b" src="../assets/wordmark-blue.png" alt=""><img class="wm wm-w" src="../assets/wordmark-white.png" alt=""><span class="tag">Learn</span></a>';
const img = (src, alt, malas = true) => { const b = Blok.foto({src: ctx.aset(src, 1), alt, ukuran: bantu.ukuranGambar(ctx.letak(src))}, TANPA_BAB, malas); return b; };
// HTML dibuat dulu supaya semua ikonnya tercatat di "dipakai"
const tulis = (berkas, atasnya, kelas, badan) => fs.writeFileSync(path.join(__dirname, berkas), `${atasnya}<body class="${kelas}">\n${sprite()}${Blok.sprite()}${badan}</body>\n</html>\n`);
const SKRIP = (...f) => ['../js/ikon.js', '../js/blok.js', '../js/umum.js', '../js/alat.js', '../js/pelajaran.js', 'aset/contoh.js', ...f].map(x => `<script src="${x}"></script>\n`).join('');

function tulisHalaman(h, semua){
  dipakai = new Set(h.ikon);
  const nomorBab = h.bab.match(/^(\d+)\s+(.*)$/), i = semua.indexOf(h), lanjut = semua[(i + 1) % semua.length];
  const daftar = h.bagian.map(b => `<li><a href="#${slug(b.nama)}"><span class="kind">${ikon(b.ikon)}</span><span class="jd">${esc(b.nama)}</span></a></li>`).join('');
  tulis(h.id + '.html', kepala(`${h.judul} · Contoh ${h.mapel}`, KATEX), 'baru contoh', `
<header class="top"><div class="hbar"><button class="icon-btn" id="menu-btn" aria-label="Buka daftar bagian">${ic('menu')}</button>${merek}<span class="grow"></span>${NAV('')}${TEMA}</div></header>
<div class="bab" data-mapel="${esc(h.mapel)}">
<aside class="side" aria-label="Bagian halaman"><div class="ctx"><span class="mp">${ikon(slug(h.mapel))}</span>${esc(h.mapel)}</div><h2>${esc(h.judul)}</h2><ol class="isi">${daftar}</ol>
<p class="lain">Contoh mapel lain</p><ol class="lainnya">${semua.filter(x => x !== h).map(x => `<li><a href="${x.id}.html" data-mapel="${esc(x.mapel)}"><span class="mp">${ikon(slug(x.mapel))}</span><span class="jd">${esc(x.mapel)}</span></a></li>`).join('')}</ol></aside>
<main class="content" id="lesson"><article class="lesson"><div class="lesson-h"><small><span>${esc(h.kelas)} · ${esc(h.mapel)}${nomorBab ? ` · Bab ${nomorBab[1]} ${esc(nomorBab[2])}` : ''}</span></small><h1>${esc(h.judul)}</h1><p class="ringkas">${esc(h.ringkas)}</p></div>
${Blok.isiBagian(h, TANPA_BAB)}</div>
<nav class="pager"><a class="prev" href="index.html"><small>← Kembali</small><b>Semua contoh halaman</b></a><a class="next" href="${lanjut.id}.html"><small>Contoh berikutnya →</small><b>${esc(lanjut.mapel)}</b></a></nav></article></main></div>
${SKRIP(...(h.skrip ? [`aset/alat/${h.skrip}.js`] : []))}`);
}

/* Main simulasi: daftar di aset/main.js. Simulasi 3D sudah punya halaman sendiri; alat 2D mendapat halaman penuh di sini. */
const MAIN = require('./aset/main.js');
const asalnya = (x, semua) => { const h = semua.find(s => s.id === x.pelajaran); if(!h) throw new Error(`aset/main.js: pelajaran "${x.pelajaran}" untuk "${x.id}" tidak ada`); return h; };
const judulnya = (x, semua) => x.judul || asalnya(x, semua).lab.title;
// bagian pelajaran tempat alat itu dipakai
const letaknya = (x, h) => { let nama = ''; for(const b of h.blocks) if(b.type === 'bagian') nama = b.nama; else if((b.type === 'alat' || b.type === 'lab') && b.nama === x.id) return `${h.id}.html#${slug(nama)}`; throw new Error(`aset/main.js: "${x.id}" tidak dipakai di ${h.id}`); };
function lanjutan(x, semua){
  const h = asalnya(x, semua), n = MAIN[(MAIN.indexOf(x) + 1) % MAIN.length];
  return `<nav class="lanjut-sim" aria-label="Lanjut"><a data-berikutnya href="${n.id}.html?dari=main">Berikutnya: ${esc(judulnya(n, semua))}</a><a href="../${letaknya(x, h)}">Pelajarannya: ${esc(h.judul)}</a><a href="../main.html">Semua simulasi</a></nav>`;
}
function tulisAlat(x, semua){
  const h = asalnya(x, semua);
  const alat = `<section class="alat" data-alat="${x.id}"><div class="alat-isi"><p class="muted">Bagian ini butuh JavaScript.</p></div></section>`;
  const html = `<body class="baru simulasi datar${x.teks ? ' bacaannya' : ''}" data-mapel="${esc(h.mapel)}" data-lab="${x.id}">
${Blok.sprite(IKON)}
${atas('../' + letaknya(x, h), x.judul)}
<main><div class="panggung" id="panggung"><div class="lembar">${x.teks ? alat : ''}</div><div class="rayakan" role="status"></div></div>
<aside class="panel-kendali"><div class="pembuka prose"><p>${esc(x.ajak)}</p></div>
${kotakMisi(x.misi.map(([k, t]) => ({k, t})), TANPA_BAB)}
${x.teks ? '' : alat}
${lanjutan(x, semua)}</aside></main>
<script src="../../js/alat.js"></script>
<script src="../aset/main.js"></script>
<script src="../aset/alat/${x.skrip}.js"></script>
</body>
</html>
`;
  fs.writeFileSync(path.join(__dirname, 'simulasi', x.id + '.html'), kepalaHalaman(`${x.judul} · Simulasi ${h.mapel}`, '../../', {css: ['../aset/contoh.css']}) + html);
}
function tulisMain(semua){
  dipakai = new Set(); const mapel = semua.map(h => h.mapel).filter((m, i, a) => a.indexOf(m) === i && MAIN.some(x => asalnya(x, semua).mapel === m));
  const kartu = MAIN.map((x, i) => { const h = asalnya(x, semua), misi = x.misi ? x.misi.map(m => m[0]) : h.lab.misi.map(m => m.k);
    return `<a class="card kartu" href="simulasi/${x.id}.html?dari=main" data-mapel="${esc(h.mapel)}" data-lab="${x.id}"><span class="foto-main">${img('aset/gambar/' + x.gambar, '', i > 3)}${x.skrip ? '' : '<span class="lencana">3D</span>'}</span><div class="kartu-isi"><span class="mapelnya"><span class="mp">${ikon(slug(h.mapel))}</span>${esc(h.mapel)}</span><h2>${esc(judulnya(x, semua))}</h2><p>${esc(x.ajak)}</p><span class="misinya">${misi.map(k => `<i data-misi="${esc(k)}">${garis(CENTANG, 12)}</i>`).join('')}<span class="berapa">${misi.length} misi</span></span></div></a>`; }).join('\n');
  tulis('main.html', kepala('Main simulasi · Nalarin Learn'), 'baru contoh daftar utama-main', `
<header class="top"><div class="hbar">${merek}<span class="grow"></span>${NAV('main')}${TEMA}</div></header>
<main class="wrap"><section class="hero"><div><h1>Main <em>simulasi</em></h1><p>Pilih satu, coba sendiri, lalu selesaikan misinya.</p></div>
<div class="kemajuan"><span data-total></span><div class="bar"><i></i></div><button type="button" class="btn primary" id="acak">${garis(ACAK)}<span>Pilihkan untukku</span></button></div></section>
<div class="saring" role="group" aria-label="Pilih mapel"><button type="button" data-saring="" aria-pressed="true">Semua</button>${mapel.map(m => `<button type="button" data-saring="${esc(m)}" data-mapel="${esc(m)}" aria-pressed="false"><span class="mp">${ikon(slug(m))}</span>${esc(m)}</button>`).join('')}</div>
<div class="main-grid">${kartu}</div></main>
<footer class="foot">Tanda misi disimpan di perangkat ini saja.</footer>
${SKRIP('aset/main.js')}`);
}

function tulisSimulasi(h, semua){
  if(!h.lab) return; const nama = h.lab.nama, model = `aset/model/${nama}.js`;
  fs.writeFileSync(path.join(__dirname, 'simulasi', nama + '.html'), halamanSim({lab: h.lab, tebak: h.tebak, b: TANPA_BAB, mapel: h.mapel, akar: '../../', css: ['../aset/contoh.css'],
    kembali: '../' + letaknya({id: nama}, h), lanjutan: lanjutan(MAIN.find(x => x.id === nama), semua), skrip: [...(fs.existsSync(ctx.letak(model)) ? ['../' + model] : []), nama + '.js']}));
}

/* ---------- daftar contoh dan pola semua mapel ---------- */
function tulisDaftar(semua){
  dipakai = new Set();
  const cip = m => { const s = POLA.ikon[m] || slug(m); return `<span class="mapelnya" data-mapel="${esc(m)}"><span class="mp">${ikon(s)}</span>${esc(m)}</span>`; };
  tulis('index.html', kepala('Contoh halaman per mapel · Nalarin Learn'), 'baru contoh daftar', `
<header class="top"><div class="hbar">${merek}<span class="grow"></span>${NAV('contoh')}${TEMA}</div></header>
<main class="wrap"><section class="hero"><h1>Contoh halaman untuk <em>tiap mapel</em></h1><p>${esc(POLA.pembuka)}</p></section>
<a class="card ajakan" href="main.html"><span class="ajakan-foto">${['sim-biologi', 'lain-lemari', 'ekonomi-cabai', 'main-persegi'].map(f => img(`aset/gambar/${f}.webp`, '', false)).join('')}</span><span class="ajakan-isi"><b>Main simulasi</b><span>${MAIN.length} simulasi dari ${new Set(MAIN.map(x => x.pelajaran)).size} mapel, lengkap dengan misinya.</span></span><span class="btn primary">Main ${garis(PANAH)}</span></a>
<div class="contoh-grid">${semua.map(h => `<a class="card kartu" href="${h.id}.html" data-mapel="${esc(h.mapel)}">${h.sampul ? img(h.sampul, '') : ''}<div class="kartu-isi"><span class="mapelnya"><span class="mp">${ikon(slug(h.mapel))}</span>${esc(h.mapel)}</span><h2>${esc(h.judul)}</h2><p>${esc(h.menonjol)}</p>${h.lab ? '<span class="pill">Simulasi 3D</span>' : ''}</div></a>`).join('')}</div>
<section class="pola"><h2>Susunan halaman per kelompok mapel</h2><p class="muted">Bagian berwarna adalah bagian utamanya. Mapel yang belum ada di web juga sudah punya pola.</p>
${POLA.pola.map(p => `<article class="card" data-mapel="${esc(p.warna)}"><h3>${esc(p.nama)}</h3><ol>${p.susunan.map(s => `<li${s === p.utama ? ' class="on"' : ''}>${esc(s)}</li>`).join('')}</ol><div class="siapa">${p.mapel.map(cip).join('')}</div>${p.catatan ? `<p class="muted">${esc(p.catatan)}</p>` : ''}</article>`).join('')}</section></main>
<footer class="foot">Halaman contoh untuk pengembangan. Belum ditautkan dari Nalarin Learn.</footer>
${SKRIP()}`);
}

Blok.atur({jadi: true, bersih: saring, rumus: rapikanRumus, ikon, aset: src => src, sim: nama => `simulasi/${nama}.html`, kunci: nama => nama, penuh: nama => MAIN.some(x => x.skrip && x.id === nama) ? `simulasi/${nama}.html` : ''});
const semua = POLA.urutan.filter(id => fs.existsSync(path.join(__dirname, 'naskah', id + '.md'))).map(urai);
if(salah.length){ console.log(salah.join('\n') + `\n${salah.length} galat; halamannya belum dibuat ulang.`); process.exit(1); }
semua.forEach(h => { tulisHalaman(h, semua); tulisSimulasi(h, semua); }); MAIN.filter(x => x.skrip).forEach(x => tulisAlat(x, semua)); tulisMain(semua); tulisDaftar(semua);
console.log(`${semua.length} halaman, ${semua.filter(h => h.lab).length} simulasi 3D, ${MAIN.filter(x => x.skrip).length} alat 2D.`);
