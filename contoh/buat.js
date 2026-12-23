/* node buat.js : naskah/*.md menjadi halaman contoh .html.
   Pengurai naskah, pemeriksa rumus, dan perender kotaknya dipinjam dari Nalarin Learn; berkas ini
   hanya menambah kotak-kotak baru (:::cerita, :::lab, :::bertahap, dan seterusnya). */
'use strict';
const fs = require('fs'), path = require('path');
const LEARN = path.join(__dirname, '..');
const {keBlok, Galat} = require(LEARN + '/scripts/markdown.js');
const {cekRumus, saring, rapikanRumus} = require(LEARN + '/scripts/bangun.js');
const Blok = require(LEARN + '/js/blok.js');
const baca = f => fs.readFileSync(path.join(__dirname, f), 'utf8').replace(/\r\n/g, '\n');
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

/* ---------- ikon: hanya yang dipakai, ditanam di halaman supaya tampil juga saat dibuka langsung dari berkas ---------- */
const SPRITE = fs.readFileSync(LEARN + '/assets/ikon.svg', 'utf8');
let dipakai = new Set();
const ikon = nama => { if(!SPRITE.includes(`id="${nama}"`)) throw new Error('ikon tidak ada: ' + nama); dipakai.add(nama); return `<svg class="ik" viewBox="0 0 24 24" aria-hidden="true"><use href="#${nama}"/></svg>`; };
const sprite = () => '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + [...dipakai].map(n => SPRITE.match(new RegExp(`<symbol id="${n}"[\\s\\S]*?</symbol>`))[0]).join('') + '</svg>';
const BAGIAN = {   // ikon tiap nama bagian
  'Masalah': 'kaca-pembesar', 'Cerita penemuannya': 'cerita', 'Tebak dulu': 'target', 'Simulasi': 'gir', 'Konsep dan contoh': 'kamus', 'Di dunia nyata': 'globe', 'Cek': 'papan-cek',
  'Teka-teki': 'kaca-pembesar', 'Cari polanya': 'kompas', 'Kenapa begitu': 'belah', 'Rumus dan syaratnya': 'penggaris', 'Contoh bertahap': 'tangga', 'Jebakan umum': 'perisai',
  'Situasi': 'megafon', 'Baca dan bedah teks': 'koran', 'Kaidahnya': 'daftar', 'Bandingkan': 'timbangan', 'Tulis sendiri': 'pena', 'Cek dengan teks baru': 'papan-cek',
  'Kasus': 'keranjang', 'Kamu pilih apa': 'percabangan', 'Model yang digeser': 'garis-potong', 'Data Indonesia': 'diagram-batang', 'Dampaknya': 'corong', 'Hitung': 'kalkulator',
};
const garis = (d, u = 18) => `<svg class="i" style="width:${u}px;height:${u}px" viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
const PANAH = '<path d="M5 12h14M13 6l6 6-6 6"/>', KIRI = '<path d="M19 12H5M11 18l-6-6 6-6"/>', CENTANG = '<path d="M5 12.5l4.5 4.5L19 7.5"/>', SUARA = '<path d="M4 9v6h4l5 4V5L8 9zM16.5 8.5a5 5 0 010 7M19 6a8.5 8.5 0 010 12"/>';
const PENUH = '<path d="M14 4h6v6M20 4l-7 7M10 20H4v-6M4 20l7-7"/>', ACAK = '<path d="M16 4h4v4M20 4l-7 7M4 20l6-6M16 20h4v-4M20 20l-5-5M4 4l5 5"/>', KISI = '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>', GAWAI = '<rect x="2.5" y="7" width="19" height="11" rx="5.5"/><path d="M7 10.5v4M5 12.5h4M15.5 11.5h.01M18 13.5h.01"/>';
// menu di kepala halaman
const NAV = kini => `<nav class="nav">${[['contoh', 'index.html', 'Semua contoh', KISI], ['main', 'main.html', 'Main simulasi', GAWAI]].map(([k, ke, n, d]) => `<a href="${ke}" aria-label="${n}"${k === kini ? ' class="on" aria-current="page"' : ''}>${garis(d)}<span>${n}</span></a>`).join('')}</nav>`;

/* ---------- teks ---------- */
let salah = [], kini = '';
const ctx = {
  catat(e){ if(!(e instanceof Galat)) throw e; salah.push(`${kini}:${e.no} ${e.message}`); },
  rumus(tex, display, no, mentah){
    tex = tex.replace(/(\d),(?=\d)/g, '$1{,}');
    const p = cekRumus(tex, display); if(p) throw new Galat(no, `rumus gagal: ${p}`);
    const t = mentah ? tex : tex.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    return display ? `\\[${t}\\]` : `\\(${t}\\)`;
  },
  aset(src, no){ if(!fs.existsSync(path.join(__dirname, src))) throw new Galat(no, 'berkas tidak ditemukan: ' + src); return src; },
  tautan: u => u,
};
const kosong = {id: 'x', kelas: '', mapel: '', title: '', no: 1, status: 'lengkap', kuis: []};
function blokHtml(b){
  if(b.type === 'image') return gambar(b.src, b.alt, b.caption ? rapikanRumus(b.caption) : '');
  return Blok.pelajaran({...kosong, lessons: [{title: '', blocks: [b]}]}, 0).match(/<div class="blocks">([\s\S]*)<\/div><nav/)[1];
}
const md = (L, no = 1) => keBlok(L, no, ctx).map(blokHtml).join('\n');
// satu atau beberapa paragraf tanpa bungkus <div class="prose">
const isi = (t, no = 1) => md(String(t).split('\n'), no).replace(/^<div class="prose">([\s\S]*)<\/div>$/, '$1');
const sebaris = (t, no) => isi(t, no).replace(/^<p>([\s\S]*)<\/p>$/, '$1');

function ukuran(src){   // lebar dan tinggi WebP atau SVG, supaya halaman tidak melompat saat gambarnya dimuat
  const b = fs.readFileSync(path.join(__dirname, src));
  if(src.endsWith('.svg')){ const m = b.toString('utf8').match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/); return m ? [m[1], m[2]] : null; }
  const j = b.toString('latin1', 12, 16);
  if(j === 'VP8X') return [1 + b.readUIntLE(24, 3), 1 + b.readUIntLE(27, 3)];
  if(j === 'VP8 ') return [b.readUInt16LE(26) & 0x3fff, b.readUInt16LE(28) & 0x3fff];
  if(j === 'VP8L'){ const n = b.readUInt32LE(21); return [(n & 0x3fff) + 1, ((n >> 14) & 0x3fff) + 1]; }
  return null;
}
const img = (src, alt, malas = true) => { const u = ukuran(src); return `<img src="${esc(src)}" alt="${esc(alt)}"${u ? ` width="${u[0]}" height="${u[1]}"` : ''}${malas ? ' loading="lazy"' : ''}>`; };
const gambar = (src, alt, ket) => `<figure class="foto">${img(src, alt, false)}${ket ? `<figcaption>${ket}</figcaption>` : ''}</figure>`;

/* ---------- alat bantu mengurai kotak baru ---------- */
// "### Judul" memecah kotak menjadi beberapa bagian
function pecah(L, no){
  const o = []; let k = {judul: '', no, L: []};
  L.forEach((s, i) => { const m = s.match(/^###\s+(.*)$/); if(m){ if(k.judul || k.L.some(x => x.trim())) o.push(k); k = {judul: m[1].trim(), no: no + i + 1, L: []}; } else k.L.push(s); });
  if(k.judul || k.L.some(x => x.trim())) o.push(k);
  return o;
}
// baris "kunci: isi" dikeluarkan; sisanya tetap teks
function ambil(L, ...kunci){
  const o = {sisa: []};
  L.forEach((s, i) => { const m = s.match(/^([a-z][a-z ]*):\s+(.*)$/); if(m && kunci.includes(m[1])) (o[m[1]] = o[m[1]] || []).push(m[2]); else o.sisa.push(s); });
  return o;
}
const satu = (x, k, no) => { if(!x[k]) throw new Galat(no, `kurang baris "${k}: …"`); return x[k][0]; };
const kotakJudul = (nama, teks) => `<div class="ct">${nama}${teks ? `<span>${teks}</span>` : ''}</div>`;
// [[jawaban|jawaban lain]] menjadi kolom isian
const isian = (html, ket) => html.replace(/\[\[([^\]]+)\]\]/g, (_, j) => { const a = j.split('|').map(x => x.trim()); return `<input class="isian" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" style="--n:${Math.max(3, ...a.map(x => x.length))}" data-jawab="${esc(a.join('|'))}" aria-label="${esc(ket || 'Isian')}">`; });

let halaman = null;   // keterangan halaman yang sedang dibuat
// teks bacaan di halaman Bahasa Inggris ditandai bahasanya, supaya pembaca layar dan pemeriksa ejaan tidak keliru
const LANG = () => /^Bahasa Inggris/.test(halaman.mapel) ? ' lang="en"' : '';
const KOTAK = {
  // pertanyaan besar yang dijawab halaman ini
  tanya: (arg, L, no) => `<div class="tanya">${isi(L.join('\n'), no)}</div>`,

  cerita(arg, L, no){
    const p = pecah(L, no), sumber = p[p.length - 1].judul === 'Sumber' ? p.pop() : null;
    return `<div class="cerita">${p.map((x, i) => {
      const g = ambil(x.L, 'gambar'), m = satu(g, 'gambar', x.no).match(/^(\S+)\s+(.*)$/); ctx.aset(m[1], x.no);
      return `<article class="panel">${img(m[1], m[2])}<div><small>${esc(x.judul)}</small>${isi(g.sisa.join('\n'), x.no)}</div></article>`;
    }).join('')}</div><p class="ket">Gambarnya ilustrasi, bukan foto.${sumber ? ' ' + sebaris(sumber.L.join('\n').trim(), sumber.no) : ''}</p>`;
  },

  tebak(id, L, no){
    const x = ambil(L, 'benar', 'terbukti', 'meleset'), p = x.sisa.filter(s => /^- /.test(s)).map(s => s.slice(2)), t = x.sisa.filter(s => !/^- /.test(s)).join('\n');
    const benar = p.findIndex(s => s.startsWith('*')); if(benar < 0) throw new Galat(no, 'tebak butuh satu pilihan "- * …"');
    halaman.tebak = {id, benar, pilihan: p.map(s => s.replace(/^\* /, ''))};
    return `<section class="card tebak" data-tebak="${esc(id)}" data-benar="${benar}">${kotakJudul(ikon('target'), 'Tebakanmu dulu')}<div class="qq prose">${isi(t, no)}</div>
      <div class="opts">${p.map((s, i) => `<button type="button" class="opt" aria-pressed="false"><span class="k">${'ABCD'[i]}</span><span>${sebaris(s.replace(/^\* /, ''), no)}</span></button>`).join('')}</div>
      <p class="simpan" aria-live="polite">Belum yakin juga tidak apa-apa. Pilih yang paling masuk akal.</p>
      <div class="buka hidden"><div class="fb ok prose hidden" data-hasil="1"><b>Tebakanmu benar.</b> ${sebaris(satu(x, 'terbukti', no), no)}</div><div class="fb no prose hidden" data-hasil="0"><b>Ternyata bukan itu.</b> ${sebaris(satu(x, 'meleset', no), no)}</div></div></section>`;
  },

  lab(arg, L, no){
    const [nama, foto, ...j] = arg.split(/\s+/), x = ambil(L, 'misi', 'alt', 'durasi'), p = pecah(x.sisa, no), judul = j.join(' ');
    ctx.aset(foto, no);
    const misi = (x.misi || []).map(s => { const [k, ...t] = s.split('|'); return {k: k.trim(), t: sebaris(t.join('|').trim(), no)}; });
    halaman.lab = {nama, judul, misi, pembuka: isi(p[0].L.join('\n'), no)};
    const hasil = p.find(b => b.judul === 'Hasil');
    return `<section class="card lab" data-lab="${esc(nama)}"><a class="lab-foto" href="simulasi/${nama}.html">${img(foto, satu(x, 'alt', no))}<span class="btn primary">Buka simulasi ${garis(PANAH)}</span></a>
      <div class="lab-isi"><h3>${esc(judul)}</h3><div class="prose">${isi(p[0].L.join('\n'), no)}</div>
      <ul class="misi">${misi.map(m => `<li data-misi="${esc(m.k)}"><span class="cek">${garis(CENTANG, 14)}</span><span>${m.t}</span></li>`).join('')}</ul>
      ${hasil ? `<details class="hasil"><summary>Tidak bisa membuka simulasinya? Ini yang akan kamu temukan</summary><div class="prose">${md(hasil.L, hasil.no)}</div></details>` : ''}</div></section>`;
  },

  // alat 2D kecil langsung di pelajaran; isinya digambar aset/alat/<skrip>.js
  alat(arg, L, no){
    const [nama, ...j] = arg.split(/\s+/);
    return `<section class="card alat" data-alat="${esc(nama)}"><div class="alat-h"><b>${esc(j.join(' '))}</b>${MAIN.some(x => x.id === nama) ? `<a class="penuh" href="simulasi/${nama}.html" aria-label="Buka di layar penuh, lengkap dengan misinya">${garis(PENUH, 16)}<span>Layar penuh</span></a>` : ''}</div><div class="alat-isi"><p class="muted">Bagian ini butuh JavaScript.</p></div>${L.some(s => s.trim()) ? `<div class="cap prose">${isi(L.join('\n').trim(), no)}</div>` : ''}</section>`;
  },

  nyata: (arg, L, no) => `<div class="nyata">${pecah(L, no).map(x => { const g = ambil(x.L, 'ikon', 'gambar'); const f = g.gambar && g.gambar[0].match(/^(\S+)\s+(.*)$/);
    return `<article class="card">${f ? img(ctx.aset(f[1], x.no), f[2]) : `<span class="mp">${ikon(satu(g, 'ikon', x.no))}</span>`}<div><h3>${sebaris(x.judul, x.no)}</h3>${isi(g.sisa.join('\n').trim(), x.no)}</div></article>`; }).join('')}</div>`,

  // tiga soal: langkahnya lengkap → sebagian dikosongkan → dikerjakan sendiri
  bertahap(arg, L, no){
    const p = pecah(L, no), nama = ['Lihat', 'Lengkapi', 'Coba sendiri'];
    if(p.length !== 3) throw new Galat(no, 'bertahap butuh tiga "### …"');
    return `<section class="card bertahap"><div class="tahap" role="tablist">${nama.map((n, i) => `<button type="button" role="tab" aria-selected="${!i}"><i>${i + 1}</i>${n}</button>`).join('')}</div>${p.map((x, i) => {
      const g = ambil(x.L, 'jawab', 'satuan', 'keliru', 'bahas', 'gambar'), k = g.sisa.findIndex(s => /^1\. /.test(s)), soal = (k < 0 ? g.sisa : g.sisa.slice(0, k)).join('\n').trim();
      const langkah = k < 0 ? [] : g.sisa.slice(k).join('\n').split(/\n(?=\d+\. )/).map(s => s.replace(/^\d+\.\s*/, '').trim()).filter(Boolean);
      return `<div role="tabpanel"${i ? ' class="hidden"' : ''}><h3>${sebaris(x.judul, x.no)}</h3>${g.gambar ? svgSisip(g.gambar[0], x.no) : ''}<div class="qq prose">${isi(soal, x.no)}</div>
        ${langkah.length ? `<ol class="steps">${langkah.map(s => `<li><div class="prose">${isian(isi(s, x.no), 'Isi yang kosong')}</div></li>`).join('')}</ol>` : ''}
        ${g.jawab ? `<div class="jawab"><label>Jawabanmu <input class="isian besar" type="text" inputmode="decimal" autocomplete="off" data-jawab="${esc(g.jawab[0])}"> ${esc((g.satuan || [''])[0])}</label><button type="button" class="btn primary sm" data-periksa>Periksa</button></div>
          <div class="fb no prose hidden" aria-live="polite"><b>Belum tepat.</b> <span data-umum>Periksa lagi langkahmu, lalu coba sekali lagi.</span></div>${(g.keliru || []).map(s => { const [a, ...t] = s.split('|'); return `<template data-keliru="${esc(a.trim())}">${sebaris(t.join('|').trim(), x.no)}</template>`; }).join('')}
          <div class="fb ok prose hidden"><b>Benar!</b> ${sebaris(satu(g, 'bahas', x.no), x.no)}</div>` : ''}
        ${i < 2 ? `<button type="button" class="btn sm" data-lanjut-tahap>${i ? 'Sekarang kerjakan sendiri' : 'Lanjut: lengkapi langkahnya'} ${garis(PANAH, 16)}</button>` : ''}</div>`;
    }).join('')}</section>`;
  },

  jebakan: (arg, L, no) => `<div class="jebakan">${pecah(L, no).map(x => { const g = ambil(x.L, 'salah', 'benar'); return `<article class="card"><h3>${sebaris(x.judul, x.no)}</h3><div class="dua"><div class="sal"><small>Salah</small>${sebaris(satu(g, 'salah', x.no), x.no)}</div><div class="ben"><small>Benar</small>${sebaris(satu(g, 'benar', x.no), x.no)}</div></div>${g.sisa.some(s => s.trim()) ? `<div class="prose">${isi(g.sisa.join('\n').trim(), x.no)}</div>` : ''}</article>`; }).join('')}</div>`,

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

  // satu kejadian dari beberapa sisi
  sisi(arg, L, no){
    const p = pecah(L, no);
    return `<section class="card sisi-tab"><div class="tahap" role="tablist">${p.map((x, i) => `<button type="button" role="tab" aria-selected="${!i}">${esc(x.judul)}</button>`).join('')}</div>${p.map((x, i) => { const g = ambil(x.L, 'gambar'); return `<div role="tabpanel"${i ? ' class="hidden"' : ''}>${g.gambar ? svgSisip(g.gambar[0], x.no) : ''}<div class="prose">${isi(g.sisa.join('\n').trim(), x.no)}</div></div>`; }).join('')}</section>`;
  },

  // pilihan yang tiap jawabannya membuka akibatnya sendiri (tidak ada yang salah)
  peran: (arg, L, no) => `<section class="card peran" data-peran>${kotakJudul(ikon('percabangan'), esc(arg))}<div class="opts">${pecah(L, no).map(x => `<button type="button" class="opt" aria-pressed="false"><span>${sebaris(x.judul, x.no)}</span></button><div class="akibat prose hidden">${isi(x.L.join('\n').trim(), x.no)}</div>`).join('')}</div></section>`,

  // bacaan tanpa ketukan, misalnya teks baru di bagian Cek
  teks: (arg, L, no) => `<section class="card bacasaja"${LANG()}><h3>${esc(arg)}</h3>${isi(L.join('\n').trim(), no)}</section>`,

  sumber: (arg, L, no) => `<div class="sumber"><b>Sumber</b>${isi(L.join('\n').trim(), no)}</div>`,
  svg: (arg, L, no) => `<figure class="gbr">${svgSisip(arg, no)}${L.some(s => s.trim()) ? `<figcaption>${sebaris(L.join(' ').trim(), no)}</figcaption>` : ''}</figure>`,
};
// SVG ditanam supaya warnanya ikut tema halaman
function svgSisip(f, no){ return baca(ctx.aset(f, no)).replace(/<\?xml[\s\S]*?\?>/, '').trim(); }

/* ---------- satu naskah ---------- */
function urai(berkas){
  kini = berkas; const L = baca('naskah/' + berkas).split('\n'), d = {}; let i = 1;
  if(L[0] !== '---') throw new Error(berkas + ': baris pertama harus ---');
  for(; L[i] !== '---'; i++){ const m = L[i].match(/^([a-z]+):\s*(.*)$/); if(m) d[m[1]] = m[2]; }
  halaman = d; const bagian = []; let b = null, biasa = [], noBiasa = 0;
  const tutup = () => { if(b && biasa.some(s => s.trim())) b.html += md(biasa, noBiasa) + '\n'; biasa = []; };
  for(i++; i < L.length; i++){
    const s = L[i], h = s.match(/^## ([^|]+?)\s*\|\s*(.+)$/), k = s.match(/^:::([a-z]+)\s*(.*)$/);
    if(h){ tutup(); if(!BAGIAN[h[1]]) salah.push(`${berkas}:${i + 1} bagian "${h[1]}" belum punya ikon`); bagian.push(b = {nama: h[1], judul: sebaris(h[2], i + 1), html: ''}); noBiasa = i + 2; }
    else if(k && KOTAK[k[1]]){
      tutup(); const no = i + 2, isiKotak = []; while(L[++i] !== ':::'){ if(i >= L.length) throw new Error(`${berkas}:${no - 1} ::: belum ditutup`); isiKotak.push(L[i]); }
      try{ b.html += KOTAK[k[1]](k[2].trim(), isiKotak, no) + '\n'; }catch(e){ ctx.catat(e); } noBiasa = i + 2;
    } else biasa.push(s);
  }
  tutup(); return {...d, id: berkas.replace(/\.md$/, ''), bagian};
}

/* ---------- bingkai halaman ---------- */
const kepala = (judul, akar, ekstra = '') => `<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<title>${esc(judul)}</title>
<script>document.documentElement.dataset.theme = (() => { try{ return localStorage.getItem('nalarin:theme'); }catch(e){} })() || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light')</script>
<link rel="icon" type="image/png" href="${akar}aset/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700;800&family=Inter:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
${ekstra}<link rel="stylesheet" href="${akar}aset/learn.css">
<link rel="stylesheet" href="${akar}aset/mapel.css">
<link rel="stylesheet" href="${akar}aset/contoh.css">
</head>
`;
const KATEX = '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">\n';
const TEMA = '<button class="icon-btn" id="theme" aria-label="Ganti tema terang/gelap"><svg class="i sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="i moon" viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 019.5 4 8 8 0 1020 14.5z"/></svg></button>';
const merek = akar => `<a class="brand" href="${akar}index.html" aria-label="Daftar contoh halaman"><img class="ic" src="${akar}aset/icon.png" alt=""><img class="wm wm-b" src="${akar}aset/wordmark-blue.png" alt=""><img class="wm wm-w" src="${akar}aset/wordmark-white.png" alt=""><span class="tag">Learn</span></a>`;
const POLA = JSON.parse(baca('naskah/pola.json'));

function tulisHalaman(h, semua){
  dipakai = new Set([...h.ikon]);
  const nomorBab = h.bab.match(/^(\d+)\s+(.*)$/), pola = POLA.pola.find(p => p.id === h.pola), i = semua.indexOf(h), lanjut = semua[(i + 1) % semua.length];
  const daftar = h.bagian.map((b, n) => `<li><a href="#${slug(b.nama)}"><span class="kind">${ikon(BAGIAN[b.nama])}</span><span class="jd">${esc(b.nama)}</span></a></li>`).join('');
  const html = `<body class="contoh">
<header class="top"><div class="hbar"><button class="icon-btn" id="menu-btn" aria-label="Buka daftar bagian"><svg class="i" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>${merek('')}<span class="grow"></span>${NAV('')}${TEMA}</div></header>
<div class="bab" data-mapel="${esc(h.mapel)}">
<aside class="side" aria-label="Bagian halaman"><div class="ctx"><span class="mp">${ikon(slug(h.mapel))}</span>${esc(h.mapel)}</div><h2>${esc(h.judul)}</h2><ol class="isi">${daftar}</ol>
<p class="lain">Contoh mapel lain</p><ol class="lainnya">${semua.filter(x => x !== h).map(x => `<li><a href="${x.id}.html" data-mapel="${esc(x.mapel)}"><span class="mp">${ikon(slug(x.mapel))}</span><span class="jd">${esc(x.mapel)}</span></a></li>`).join('')}</ol></aside>
<main class="content" id="lesson"><article class="lesson"><div class="lesson-h"><small><span>${esc(h.kelas)} · ${esc(h.mapel)}${nomorBab ? ` · Bab ${nomorBab[1]} ${esc(nomorBab[2])}` : ''}</span></small><h1>${esc(h.judul)}</h1><p class="ringkas">${esc(h.ringkas)}</p></div>
<nav class="peta" aria-label="Bagian halaman">${h.bagian.map(b => `<a href="#${slug(b.nama)}">${esc(b.nama)}</a>`).join('')}</nav>
<div class="blocks">${h.bagian.map(b => `<section class="bagian${b.nama === pola.utama ? ' utama' : ''}" id="${slug(b.nama)}"><p class="label"><span class="mp">${ikon(BAGIAN[b.nama])}</span>${esc(b.nama)}</p><h2>${b.judul}</h2>
${b.html}</section>`).join('\n')}</div>
<nav class="pager"><a class="prev" href="index.html"><small>← Kembali</small><b>Semua contoh halaman</b></a><a class="next" href="${lanjut.id}.html"><small>Contoh berikutnya →</small><b>${esc(lanjut.mapel)}</b></a></nav></article></main></div>
<script src="aset/contoh.js"></script>${h.skrip ? `\n<script src="aset/alat/${h.skrip}.js"></script>` : ''}
</body>
</html>
`;
  fs.writeFileSync(path.join(__dirname, h.id + '.html'), kepala(`${h.judul} · Contoh ${h.mapel}`, '', KATEX) + html.replace('<body class="contoh">', '<body class="contoh">\n' + sprite() + Blok.sprite()));
}

/* Main simulasi: daftar di aset/main.js. Simulasi 3D sudah punya halaman sendiri; alat 2D mendapat halaman penuh di sini. */
const MAIN = require('./aset/main.js');
const KEMBALI = ke => `<a class="btn sm" data-kembali href="${ke}" aria-label="Kembali ke pelajaran">${garis(KIRI, 16)}<span>Kembali ke pelajaran</span></a>`;
const daftarMisi = misi => `<section class="misi-kotak"><h2>Misi</h2><ul class="misi">${misi.map(m => `<li data-misi="${esc(m.k)}"><span class="cek">${garis(CENTANG, 14)}</span><span>${m.t}</span></li>`).join('')}</ul></section>`;
const asalnya = (x, semua) => { const h = semua.find(s => s.id === x.pelajaran); if(!h) throw new Error(`aset/main.js: pelajaran "${x.pelajaran}" untuk "${x.id}" tidak ada`); return h; };
const judulnya = (x, semua) => x.judul || asalnya(x, semua).lab.judul;
// bagian pelajaran tempat alat itu dipakai
const letaknya = (x, h) => { const b = h.bagian.find(b => b.html.includes(`data-alat="${x.id}"`) || b.html.includes(`data-lab="${x.id}"`)); if(!b) throw new Error(`aset/main.js: "${x.id}" tidak dipakai di ${h.id}`); return `${h.id}.html#${slug(b.nama)}`; };
function lanjutan(x, semua){
  const h = asalnya(x, semua), n = MAIN[(MAIN.indexOf(x) + 1) % MAIN.length];
  return `<nav class="lanjut-sim" aria-label="Lanjut"><a data-berikutnya href="${n.id}.html?dari=main">Berikutnya: ${esc(judulnya(n, semua))}</a><a href="../${letaknya(x, h)}">Pelajarannya: ${esc(h.judul)}</a><a href="../main.html">Semua simulasi</a></nav>`;
}
function tulisAlat(x, semua){
  const h = asalnya(x, semua); dipakai = new Set();
  const alat = `<section class="alat" data-alat="${x.id}"><div class="alat-isi"><p class="muted">Bagian ini butuh JavaScript.</p></div></section>`;
  const html = `<body class="simulasi datar${x.teks ? ' bacaannya' : ''}" data-mapel="${esc(h.mapel)}" data-lab="${x.id}">
<header class="top"><div class="hbar">${KEMBALI('../' + letaknya(x, h))}<b class="nama">${esc(x.judul)}</b><span class="grow"></span><button type="button" class="btn sm" id="ulang">Ulang</button>${TEMA}</div></header>
<main><div class="panggung" id="panggung"><div class="lembar">${x.teks ? alat : ''}</div><div class="rayakan" role="status"></div></div>
<aside class="panel-kendali"><div class="pembuka prose"><p>${esc(x.ajak)}</p></div>
${daftarMisi(x.misi.map(([k, t]) => ({k, t})))}
${x.teks ? '' : alat}
${lanjutan(x, semua)}</aside></main>
<script src="../aset/contoh.js"></script>
<script src="../aset/main.js"></script>
<script src="../aset/alat/${x.skrip}.js"></script>
</body>
</html>
`;
  fs.writeFileSync(path.join(__dirname, 'simulasi', x.id + '.html'), kepala(`${x.judul} · Simulasi ${h.mapel}`, '../') + html);
}
function tulisMain(semua){
  dipakai = new Set(); const mapel = semua.map(h => h.mapel).filter((m, i, a) => a.indexOf(m) === i && MAIN.some(x => asalnya(x, semua).mapel === m));
  const kartu = MAIN.map((x, i) => { const h = asalnya(x, semua), misi = x.misi ? x.misi.map(m => m[0]) : h.lab.misi.map(m => m.k);
    return `<a class="card kartu" href="simulasi/${x.id}.html?dari=main" data-mapel="${esc(h.mapel)}" data-lab="${x.id}"><span class="foto-main">${img(ctx.aset('aset/gambar/' + x.gambar, 1), '', i > 3)}${x.skrip ? '' : '<span class="lencana">3D</span>'}</span><div class="kartu-isi"><span class="mapelnya"><span class="mp">${ikon(slug(h.mapel))}</span>${esc(h.mapel)}</span><h2>${esc(judulnya(x, semua))}</h2><p>${esc(x.ajak)}</p><span class="misinya">${misi.map(k => `<i data-misi="${esc(k)}">${garis(CENTANG, 12)}</i>`).join('')}<span class="berapa">${misi.length} misi</span></span></div></a>`; }).join('\n');
  const html = `<body class="contoh daftar utama-main">
<header class="top"><div class="hbar">${merek('')}<span class="grow"></span>${NAV('main')}${TEMA}</div></header>
<main class="wrap"><section class="hero"><div><h1>Main <em>simulasi</em></h1><p>Pilih satu, coba sendiri, lalu selesaikan misinya.</p></div>
<div class="kemajuan"><span data-total></span><div class="bar"><i></i></div><button type="button" class="btn primary" id="acak">${garis(ACAK)}<span>Pilihkan untukku</span></button></div></section>
<div class="saring" role="group" aria-label="Pilih mapel"><button type="button" data-saring="" aria-pressed="true">Semua</button>${mapel.map(m => `<button type="button" data-saring="${esc(m)}" data-mapel="${esc(m)}" aria-pressed="false"><span class="mp">${ikon(slug(m))}</span>${esc(m)}</button>`).join('')}</div>
<div class="main-grid">${kartu}</div></main>
<footer class="foot">Tanda misi disimpan di perangkat ini saja.</footer>
<script src="aset/contoh.js"></script>
<script src="aset/main.js"></script>
</body>
</html>
`;
  fs.writeFileSync(path.join(__dirname, 'main.html'), kepala('Main simulasi · Nalarin Learn', '') + html.replace('<body class="contoh daftar utama-main">', '<body class="contoh daftar utama-main">\n' + sprite()));
}

function tulisSimulasi(h, semua){
  if(!h.lab) return;
  const {nama, judul, misi, pembuka} = h.lab, t = h.tebak; dipakai = new Set();
  const html = `<body class="simulasi" data-mapel="${esc(h.mapel)}" data-lab="${esc(nama)}">
<header class="top"><div class="hbar">${KEMBALI(`../${h.id}.html#simulasi`)}<b class="nama">${esc(judul)}</b><span class="grow"></span><button type="button" class="btn sm" id="ulang">Ulang</button>${TEMA}</div></header>
<main><div class="panggung" id="panggung"><div class="muat" role="status">Menyiapkan simulasi 3D…</div><div class="rayakan" role="status"></div></div>
<aside class="panel-kendali"><div class="pembuka prose">${pembuka}</div>
${daftarMisi(misi)}
${t ? `<section class="tebakanku hidden" data-tebakanku="${esc(t.id)}" data-benar="${t.benar}" data-pilihan="${esc(JSON.stringify(t.pilihan.map(s => s.replace(/<[^>]+>|\$/g, ''))))}"></section>` : ''}
<div id="kendali"></div><div id="catatan"></div>${lanjutan(MAIN.find(x => x.id === nama), semua)}</aside></main>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.min.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.188.0/examples/jsm/"}}</script>
<script src="../aset/contoh.js"></script>
<script src="kerangka.js"></script>${fs.existsSync(path.join(__dirname, 'aset/model/' + nama + '.js')) ? `\n<script src="../aset/model/${nama}.js"></script>` : ''}
<script src="${nama}.js"></script>
</body>
</html>
`;
  fs.writeFileSync(path.join(__dirname, 'simulasi', nama + '.html'), kepala(`${judul} · Simulasi ${h.mapel}`, '../') + html);
}

/* ---------- daftar contoh dan pola semua mapel ---------- */
function tulisDaftar(semua){
  dipakai = new Set();
  const cip = m => { const s = POLA.ikon[m] || slug(m); return `<span class="mapelnya" data-mapel="${esc(m)}"><span class="mp">${ikon(s)}</span>${esc(m)}</span>`; };
  const html = `<body class="contoh daftar">
<header class="top"><div class="hbar">${merek('')}<span class="grow"></span>${NAV('contoh')}${TEMA}</div></header>
<main class="wrap"><section class="hero"><h1>Contoh halaman untuk <em>tiap mapel</em></h1><p>${esc(POLA.pembuka)}</p></section>
<a class="card ajakan" href="main.html"><span class="ajakan-foto">${['sim-biologi', 'lain-lemari', 'ekonomi-cabai', 'main-persegi'].map(f => img(ctx.aset(`aset/gambar/${f}.webp`, 1), '', false)).join('')}</span><span class="ajakan-isi"><b>Main simulasi</b><span>${MAIN.length} simulasi dari ${new Set(MAIN.map(x => x.pelajaran)).size} mapel, lengkap dengan misinya.</span></span><span class="btn primary">Main ${garis(PANAH)}</span></a>
<div class="contoh-grid">${semua.map(h => `<a class="card kartu" href="${h.id}.html" data-mapel="${esc(h.mapel)}">${h.sampul ? img(ctx.aset(h.sampul, 1), '') : ''}<div class="kartu-isi"><span class="mapelnya"><span class="mp">${ikon(slug(h.mapel))}</span>${esc(h.mapel)}</span><h2>${esc(h.judul)}</h2><p>${esc(h.menonjol)}</p>${h.lab ? '<span class="pill">Simulasi 3D</span>' : ''}</div></a>`).join('')}</div>
<section class="pola"><h2>Susunan halaman per kelompok mapel</h2><p class="muted">Bagian berwarna adalah bagian utamanya. Mapel yang belum ada di web juga sudah punya pola.</p>
${POLA.pola.map(p => `<article class="card" data-mapel="${esc(p.warna)}"><h3>${esc(p.nama)}</h3><ol>${p.susunan.map(s => `<li${s === p.utama ? ' class="on"' : ''}>${esc(s)}</li>`).join('')}</ol><div class="siapa">${p.mapel.map(cip).join('')}</div>${p.catatan ? `<p class="muted">${esc(p.catatan)}</p>` : ''}</article>`).join('')}</section></main>
<footer class="foot">Halaman contoh untuk pengembangan. Belum ditautkan dari Nalarin Learn.</footer>
<script src="aset/contoh.js"></script>
</body>
</html>
`;
  fs.writeFileSync(path.join(__dirname, 'index.html'), kepala('Contoh halaman per mapel · Nalarin Learn', '') + html.replace('<body class="contoh daftar">', '<body class="contoh daftar">\n' + sprite()));
}

(async () => {
  Blok.atur({akar: '', jadi: true, bersih: saring, rumus: rapikanRumus});
  for(const [dari, ke] of [['css/learn.css', 'learn.css'], ['css/mapel.css', 'mapel.css'], ['assets/icon.png', 'icon.png'], ['assets/favicon.png', 'favicon.png'], ['assets/wordmark-blue.png', 'wordmark-blue.png'], ['assets/wordmark-white.png', 'wordmark-white.png']])
    if(!fs.existsSync(path.join(__dirname, 'aset', ke)) || process.argv.includes('--segarkan')) fs.copyFileSync(path.join(LEARN, dari), path.join(__dirname, 'aset', ke));
  const semua = [];
  for(const id of POLA.urutan){ if(!fs.existsSync(path.join(__dirname, 'naskah', id + '.md'))) continue; dipakai = new Set(); const h = urai(id + '.md'); h.ikon = dipakai; semua.push(h); }
  if(salah.length){ console.log(salah.join('\n')); process.exitCode = 1; }
  semua.forEach(h => { tulisHalaman(h, semua); tulisSimulasi(h, semua); }); MAIN.filter(x => x.skrip).forEach(x => tulisAlat(x, semua)); tulisMain(semua); tulisDaftar(semua);
  console.log(`${semua.length} halaman, ${semua.filter(h => h.lab).length} simulasi 3D, ${MAIN.filter(x => x.skrip).length} alat 2D${salah.length ? `, ${salah.length} galat` : ''}.`);
})();
