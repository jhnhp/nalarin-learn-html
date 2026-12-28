/* Bingkai halaman simulasi 3D: kepala halaman, panggung, misi, dan panel kendali. Isinya digambar <nama>.js lewat js/sim3d.js.
   Dipakai scripts/bangun.js (materi/<bab>/sim/<nama>.html) dan contoh/buat.js, supaya bentuknya selalu sama. */
'use strict';
const Blok = require('../js/blok.js');
const {esc, ic, px} = Blok;

const KATEX = '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.css">\n';
const TEMA = '<button class="icon-btn" id="theme" aria-label="Ganti tema terang/gelap"><svg class="i sun"><use href="#i-sun"/></svg><svg class="i moon"><use href="#i-moon"/></svg></button>';
// akar: alamat dari halaman ini ke folder utama repo
const kepala = (judul, akar, {css = [], ekstra = ''} = {}) => `<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<title>${esc(judul)}</title>
<script>document.documentElement.dataset.theme = (() => { try{ return localStorage.getItem('nalarin:theme'); }catch(e){} })() || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light')</script>
<link rel="icon" type="image/png" href="${akar}assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700;800&family=Inter:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
${ekstra}<link rel="stylesheet" href="${akar}css/learn.css">
<link rel="stylesheet" href="${akar}css/mapel.css">
${css.map(f => `<link rel="stylesheet" href="${f}">\n`).join('')}</head>
`;
const kembali = ke => `<a class="btn sm" data-kembali href="${esc(ke)}" aria-label="Kembali ke pelajaran">${ic('kembali', px(16))}<span>Kembali ke pelajaran</span></a>`;
const atas = (ke, judul) => `<header class="top"><div class="hbar">${kembali(ke)}<b class="nama">${esc(judul)}</b><span class="grow"></span><button type="button" class="btn sm" id="ulang">Ulang</button>${TEMA}</div></header>`;
const kotakMisi = (misi, b) => `<section class="misi-kotak"><h2>Misi</h2>${Blok.daftarMisi(misi, b)}</section>`;
const IKON = ['sun', 'moon', 'kembali', 'centang'];

/* lab: blok :::lab; tebak: blok :::tebak yang dibuktikan simulasi ini (boleh kosong); b: bab;
   kembali: alamat pelajarannya; lanjutan: HTML di bawah panel; skrip: berkas yang dimuat sesudah js/sim3d.js */
function halamanSim({lab, tebak, b, mapel, akar, css, kembali: ke, lanjutan = '', skrip}){
  const polos = t => t.replace(/<[^>]+>|\\\(|\\\)|\$/g, '').replace(/&nbsp;/g, '\u00a0');
  const badan = `<body class="baru simulasi" data-mapel="${esc(mapel)}" data-lab="${esc(Blok.kunci(lab.nama, b))}">
${Blok.sprite(IKON)}
${atas(ke, lab.title)}
<main><div class="panggung" id="panggung"><div class="muat" role="status">Menyiapkan simulasi 3D…</div><div class="rayakan" role="status"></div></div>
<aside class="panel-kendali"><div class="pembuka prose">${Blok.isi(lab.html, b)}</div>
${kotakMisi(lab.misi, b)}
${tebak ? `<section class="tebakanku hidden" data-tebakanku="${esc(Blok.kunci(tebak.id, b))}" data-benar="${tebak.benar}" data-pilihan="${esc(JSON.stringify(tebak.options.map(polos)))}"></section>` : ''}
<div id="kendali"></div><div id="catatan"></div>${lanjutan}</aside></main>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.min.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.188.0/examples/jsm/"}}</script>
<script src="${akar}js/alat.js"></script>
<script src="${akar}js/sim3d.js"></script>
${skrip.map(s => `<script src="${esc(s)}"></script>\n`).join('')}</body>
</html>
`;
  return kepala(`${lab.title} · Simulasi ${mapel}`, akar, {css, ekstra: badan.includes('class="katex') ? KATEX : ''}) + badan;
}

module.exports = {KATEX, TEMA, IKON, kepala, atas, kotakMisi, halamanSim};
