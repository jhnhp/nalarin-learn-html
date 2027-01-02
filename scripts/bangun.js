#!/usr/bin/env node
/* Mengubah naskah pelajaran (.md dengan rumus LaTeX) menjadi situs.

   node scripts/bangun.js            ubah semua naskah menjadi bab.json dan perbarui katalog.json
   node scripts/bangun.js --lihat    buka situs di komputer sendiri; naskah yang disimpan langsung ikut berubah
   node scripts/bangun.js --situs    buat situs siap terbit di _situs/ (rumus sudah jadi, tanpa menunggu di HP siswa)
   node scripts/bangun.js --cek      hanya memeriksa: gagal bila ada galat atau bab.json belum diperbarui

   Naskah ada di folder bab: bab.md dan satu berkas per pelajaran (01-nama.md, 02-nama.md, …).
   Bab lama yang belum punya bab.md tetap memakai bab.json-nya. Tidak ada pustaka yang perlu dipasang. */
'use strict';
const fs = require('fs');
const path = require('path');
const http = require('http');
const Blok = require('../js/blok.js');
const {bacaBab} = require('./markdown.js');
const Pustaka = require('./pustaka.js');
const {halamanSim} = require('./halaman_sim.js');

const AKAR = path.resolve(__dirname, '..');
const MATERI = path.join(AKAR, 'materi');
const SITUS = path.join(AKAR, '_situs');
const KATEX = process.env.KATEX_JS || path.join(__dirname, 'pustaka', 'katex-0.16.9.min.js');   // versi yang dimuat situs

const baca = p => fs.readFileSync(p, 'utf8').replace(/^\uFEFF/, '').replace(/\r\n/g, '\n');
const bacaJson = p => JSON.parse(baca(p));
const keJson = d => JSON.stringify(d, null, 2) + '\n';
const ada = p => fs.existsSync(p);

/* ---------- KaTeX ---------- */
const katex = require(KATEX);
// pesan galat KaTeX, atau '' bila rumusnya benar
const cekRumus = (tex, displayMode) => {
  if(/(^|[^\\])%/.test(tex)) return 'tulis \\% (tanpa \\, tanda % dan semua teks setelahnya hilang)';
  try { katex.renderToString(tex, {displayMode, throwOnError: true, strict: 'ignore'}); return ''; }
  catch(e){ return e.message.replace(/^KaTeX parse error: /, '').replace(/\u0332/g, '').slice(0, 160); }
};

/* ---------- naskah → bab.json ---------- */
function cariBab(){
  const out = [];
  const jalan = d => { for(const e of fs.readdirSync(d, {withFileTypes: true})) if(e.isDirectory() && !/^[._]/.test(e.name)){ const p = path.join(d, e.name); ada(path.join(p, 'bab.md')) ? out.push(p) : jalan(p); } };
  jalan(MATERI);
  return out;
}
const idBab = folder => path.relative(MATERI, folder).split(path.sep).join('/');
const _pelajaran = new Map();
function adaPelajaran(id, pel){
  if(!_pelajaran.has(id)){
    const d = path.join(MATERI, ...id.split('/')); let ids = [];
    if(ada(path.join(d, 'bab.md'))) ids = fs.readdirSync(d).filter(f => /^\d+-.+\.md$/.test(f)).flatMap(f => [f.replace(/^\d+-|\.md$/g, ''), ...(((baca(path.join(d, f)).split(/^---\s*$/m)[1] || '').match(/^lama:(.*)$/m) || [])[1] || '').split(',').map(x => x.trim()).filter(Boolean)]);
    else if(ada(path.join(d, 'bab.json'))) ids = bacaJson(path.join(d, 'bab.json')).lessons.flatMap(l => [l.id, ...(l.lama || [])]);   // alamat lama diteruskan situs, jadi tautannya tetap sah
    _pelajaran.set(id, ids);
  }
  return _pelajaran.get(id).includes(pel);
}
const IKON = baca(path.join(AKAR, 'assets', 'ikon.svg')), adaIkon = nama => IKON.includes(`id="${nama}"`);
const ubahBab = folder => bacaBab(folder, idBab(folder), {rumus: cekRumus, adaPelajaran, adaIkon});
const tulisGalat = (folder, galat) => galat.sort((a, b) => a.berkas.localeCompare(b.berkas, 'id', {numeric: true}) || a.no - b.no)
  .map(g => `materi/${idBab(folder)}/${g.berkas}:${g.no}\n    ${g.pesan}`).join('\n');

// bagian katalog.json yang berasal dari isi bab; sisanya diurus buat-katalog.py
const isiKatalog = d => ({title: d.title, summary: d.summary, status: d.status, sims: d.lessons.flatMap(l => l.blocks).filter(b => ['sim', 'lab', 'alat'].includes(b.type)).length,
  lessons: d.lessons.map(l => ({id: l.id, title: l.title, kind: l.kind, duration: l.duration, ...(l.lama ? {lama: l.lama} : {})}))});

/* Halaman simulasi 3D untuk setiap kotak :::lab: sim/<nama>.html dibuat dari sim/<nama>.js. Halaman simulasi
   yang ditulis tangan (kotak :::sim) tidak pernah ditimpa. Hasil: [{berkas, isi}] dan daftar galatnya. */
const TANDA_SIM = '<!-- Dibuat scripts/bangun.js dari kotak :::lab. Ubah naskahnya atau berkas .js-nya, bukan berkas ini. -->\n';
function simBab(folder, data, mapel){
  const b = {...data, id: idBab(folder), kuis: []}, halaman = [], galat = [], akar = '../'.repeat(b.id.split('/').length + 2), depan = {bersih: saring, rumus: rapikanRumus, akar, jadi: true};
  for(const L of data.lessons){
    let bagian = '', tebak = null;
    for(const x of L.blocks){
      if(x.type === 'bagian') bagian = Blok.slug(x.nama); if(x.type === 'tebak') tebak = x; if(x.type !== 'lab') continue;
      const skrip = path.join(folder, 'sim', x.nama + '.js'), berkas = path.join(folder, 'sim', x.nama + '.html'), model = `model-${x.nama}.js`;
      if(!ada(skrip)){ galat.push(`materi/${b.id} › ${L.id}: sim/${x.nama}.js untuk :::lab belum ada`); continue; }
      if(ada(berkas) && !baca(berkas).includes(TANDA_SIM)){ galat.push(`materi/${b.id} › ${L.id}: sim/${x.nama}.html ditulis tangan; pakai nama lain untuk :::lab`); continue; }
      if(halaman.some(h => h.berkas === berkas)){ galat.push(`materi/${b.id} › ${L.id}: simulasi ${x.nama} sudah dipakai di pelajaran lain`); continue; }
      Blok.atur(depan);
      halaman.push({berkas, isi: halamanSim({lab: x, tebak, b, mapel, akar, kembali: `${akar}bab.html?bab=${encodeURIComponent(b.id)}&p=${L.id}#${bagian}`,
        skrip: [...(ada(path.join(folder, 'sim', model)) ? [model] : []), x.nama + '.js']}).replace('<html lang="id">\n', m => m + TANDA_SIM)});
    }
  }
  return {halaman, galat};
}

function ubahSemua(hanyaCek){
  const katalogBerkas = path.join(AKAR, 'katalog.json'), katalog = bacaJson(katalogBerkas), lama = JSON.stringify(katalog);
  let salah = 0, ganti = 0;
  const folder = cariBab();
  for(const f of folder){
    const id = idBab(f), {data, galat} = ubahBab(f), tujuan = path.join(f, 'bab.json');
    if(galat.length){ salah += galat.length; console.log(tulisGalat(f, galat)); continue; }
    const beda = !ada(tujuan) || baca(tujuan) !== keJson(data);
    if(beda && hanyaCek){ salah++; console.log(`materi/${id}: bab.json belum diperbarui; jalankan node scripts/bangun.js`); }
    if(beda && !hanyaCek){ fs.writeFileSync(tujuan, keJson(data)); ganti++; }
    const k = katalog.bab.find(x => x.id === id), sim = simBab(f, data, k ? k.mapel : id.split('/')[1]);
    sim.galat.forEach(t => { salah++; console.log(t); });
    for(const h of sim.halaman) if(!ada(h.berkas) || baca(h.berkas) !== h.isi){
      if(hanyaCek){ salah++; console.log(`materi/${id}: ${path.basename(h.berkas)} belum diperbarui; jalankan node scripts/bangun.js`); } else fs.writeFileSync(h.berkas, h.isi);
    }
    if(k) Object.assign(k, isiKatalog(data));
    else console.log(`materi/${id}: belum ada di katalog.json (bab ini tampil setelah punya kuis dan buat-katalog.py dijalankan)`);
  }
  if(JSON.stringify(katalog) !== lama){
    if(hanyaCek){ salah++; console.log('katalog.json belum diperbarui; jalankan node scripts/bangun.js'); }
    else fs.writeFileSync(katalogBerkas, JSON.stringify(katalog, null, 2));
  }
  console.log(`${folder.length} bab dari naskah .md, ${salah ? salah + ' galat' : 'semua benar'}${hanyaCek ? '' : `, ${ganti} bab.json diperbarui`}.`);
  return salah;
}

/* ---------- situs siap terbit ---------- */
const HURUF = {amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: '\u00a0', rarr: '→', bull: '•', ne: '≠', le: '≤', ge: '≥', times: '×', deg: '°'};
const lepasEntitas = s => s.replace(/&(?:#(\d+)|#x([\da-f]+)|([a-z]+));/gi, (m, d, h, n) => d ? String.fromCodePoint(+d) : h ? String.fromCodePoint(parseInt(h, 16)) : HURUF[n] ?? m);

/* Penyaring HTML untuk materi lama. Sama dengan sanitizeHTML() di js/umum.js, tetapi yang
   berbahaya dan tag yang tidak berpasangan menghentikan pembangunan. */
const TERLARANG = /^(script|style|iframe|object|embed|form|input|button|link|meta|base|svg|math)$/;
const KOSONG = /^(br|img|hr|col|wbr)$/;
const BOLEH_TERBUKA = /^(p|li|td|th|tr|thead|tbody)$/;      // penutupnya boleh dihilangkan menurut aturan HTML
function saring(html){
  const tumpuk = [];
  const o = html.replace(/<!--[\s\S]*?-->/g, '').replace(/<(\/?)([a-zA-Z][a-zA-Z0-9]*)((?:\s+[^\s=>/]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+))?)*)\s*\/?>|<|&(?!(?:#\d+|#x[\da-f]+|[a-z]\w*);)/gi, (m, tutup, nama, atribut) => {
    if(!nama) return m === '<' ? '&lt;' : '&amp;';
    nama = nama.toLowerCase();
    if(TERLARANG.test(nama)) throw new Error(`tag <${nama}> tidak boleh ada di materi`);
    if(tutup){
      while(tumpuk.length && tumpuk[tumpuk.length - 1] !== nama && BOLEH_TERBUKA.test(tumpuk[tumpuk.length - 1])) tumpuk.pop();
      if(tumpuk.pop() !== nama) throw new Error(`</${nama}> tidak punya pasangan`);
      return `</${nama}>`;
    }
    if(!KOSONG.test(nama)) tumpuk.push(nama);
    let a = '';
    atribut.replace(/([^\s=]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g, (_, k, x, y, z) => {
      k = k.toLowerCase(); const v = x ?? y ?? z ?? '';
      if(/^on|^srcdoc$|^style$/.test(k)) return;
      if(/^(href|src)$/.test(k) && !/^(https?:|mailto:|#|(?![a-z][a-z0-9+.-]*:|\/\/))/i.test(v.trim())) return;
      a += ` ${k}="${v.replace(/"/g, '&quot;')}"`;
    });
    return `<${nama}${a}>`;
  });
  const sisa = tumpuk.filter(t => !BOLEH_TERBUKA.test(t));
  if(sisa.length) throw new Error(`<${sisa[0]}> belum ditutup`);
  return o;
}

// rumus di dalam HTML → HTML KaTeX. Cara mencarinya mengikuti auto-render KaTeX yang dipakai bab.html.
const KANAN = {'\\[': '\\]', '$$': '$$', '\\(': '\\)', '$': '$'};
const simpananRumus = new Map(); let galatRumus = 0;
function gambarRumus(tex, displayMode){
  const k = (displayMode ? '1' : '0') + tex;
  if(!simpananRumus.has(k)){
    if(cekRumus(tex, displayMode)) galatRumus++;
    // sama dengan katex.renderToString, tetapi potongan satu ruas disatukan dulu (lihat Blok.ruas)
    const pohon = katex.__renderToDomTree(tex, {displayMode, throwOnError: false, strict: 'ignore'});
    const cari = n => (n.classes || []).includes('katex-html') ? n : (n.children || []).map(cari).find(Boolean), h = cari(pohon);
    if(h){
      const potong = h.children.filter(x => x.classes.includes('base'));
      const hubung = x => x.children.filter(c => !c.classes.includes('mspace')).pop().classes.includes('mrel');
      const tulis = html => ({classes: [], toMarkup: () => html});
      Blok.ruas(potong.map(hubung)).forEach(([awal, akhir], i) => {
        const satu = potong.slice(awal, akhir), html = satu.map(x => x.toMarkup()).join('');
        h.children.splice(h.children.indexOf(satu[0]), satu.length, tulis((i ? '<wbr>' : '') + (satu.length > 1 ? `<span class="ruas">${html}</span>` : html)));
      });
    }
    simpananRumus.set(k, pohon.toMarkup());
  }
  return simpananRumus.get(k);
}
function rapikanRumus(html){
  if(!/\\\(|\\\[|\$/.test(html)) return html;
  return html.split(/(<(?:pre|code)\b[\s\S]*?<\/(?:pre|code)>|<\/?[a-zA-Z][^>]*>)/).map((s, i) => {
    if(i % 2) return s;
    let o = '';
    for(;;){
      const m = s.match(/\\\[|\$\$|\\\(|\$/); if(!m) return o + s;
      const kiri = m[0], kanan = KANAN[kiri], mulai = m.index + kiri.length;
      let j = mulai, kurung = 0;
      for(; j < s.length; j++){
        if(kurung <= 0 && s.startsWith(kanan, j)) break;
        if(s[j] === '\\') j++; else if(s[j] === '{') kurung++; else if(s[j] === '}') kurung--;
      }
      if(j >= s.length) return o + s;
      o += s.slice(0, m.index) + gambarRumus(lepasEntitas(s.slice(mulai, j)), kiri === '\\[' || kiri === '$$');
      s = s.slice(j + kanan.length);
    }
  }).join('');
}

// ukuran SVG, supaya tempatnya sudah tersedia sebelum gambarnya dimuat
const _ukuran = new Map();
function ukuranGambar(src, b){
  const p = path.join(MATERI, ...b.id.split('/'), src);
  if(!_ukuran.has(p)){
    const m = /\.svg$/i.test(src) && ada(p) && baca(p).match(/<svg\b[^>]*\bviewBox="[\d.-]+[ ,]+[\d.-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"/);
    _ukuran.set(p, m ? ` width="${Math.round(m[1])}" height="${Math.round(m[2])}"` : '');
  }
  return _ukuran.get(p);
}

const polos = html => lepasEntitas(html.replace(/\\[([][\s\S]*?\\[)\]]|\$[^$]*\$/g, ' … ').replace(/<[^>]*>/g, ' ')).replace(/\s+/g, ' ').replace(/ ([.,;:!?])/g, '$1').trim();
function deskripsi(b, L){
  const t = L.blocks.find(x => x.type === 'text' && polos(x.html).length > 60), s = L.ringkas ? polos(L.ringkas) : t ? polos(t.html) : b.summary || '';
  return s.length <= 155 ? s : s.slice(0, 155).replace(/\s+\S*$/, '') + '…';
}

function bangunSitus(){
  const mulai = Date.now(), tanda = path.join(SITUS, '.dibuat-bangun');
  if(ada(SITUS) && !ada(tanda)) throw new Error('_situs/ sudah ada tetapi bukan buatan skrip ini; pindahkan dulu isinya');
  fs.rmSync(SITUS, {recursive: true, force: true}); fs.mkdirSync(SITUS); fs.writeFileSync(tanda, ''); fs.writeFileSync(path.join(SITUS, '.nojekyll'), '');

  // Hanya yang disebut di sini yang ikut terbit. Buku di _Source/ tidak pernah ikut karena tidak boleh disebarluaskan.
  for(const f of ['css', 'js', 'assets', 'katalog.json']) fs.cpSync(path.join(AKAR, f), path.join(SITUS, f), {recursive: true});
  fs.cpSync(path.join(AKAR, 'Kuis'), path.join(SITUS, 'Kuis'), {recursive: true, filter: p => !/\.(py|md)$|[\\/](\.git|_template|__pycache__)(?=[\\/]|$)/.test(p)});
  fs.cpSync(MATERI, path.join(SITUS, 'materi'), {recursive: true, filter: p => !/\.md$|[\\/](bab\.json|uji-alat\.js)$/.test(p)});
  const jadi = s => s.replace('<html lang="id">', '<html lang="id" data-jadi>');
  for(const f of ['index.html', 'bab.html', 'dukung.html', 'nalarin-class.html', 'privasi.html', 'tentang.html']){ const s = baca(path.join(AKAR, f)); if(jadi(s) === s) throw new Error(`${f}: <html lang="id"> tidak ditemukan`); fs.writeFileSync(path.join(SITUS, f), jadi(s)); }

  // halaman pelajaran memakai bab.html sebagai cetakan
  const naik = '../../../../';
  Blok.atur({akar: naik, jadi: true, bersih: saring, rumus: rapikanRumus, ukuran: ukuranGambar});
  const cetakan = jadi(baca(path.join(AKAR, 'bab.html')))
    .replace(/<script\b[^>]*(?:katex|auto-render)[^>]*><\/script>\n/g, '').replace(/<script src="js\/bab\.js"><\/script>\n/, '')
    .replace(/\b(href|src)="(?!https?:|[#/]|data:|mailto:)([^"]+)"/g, `$1="${naik}$2"`);
  const ganti = (s, lama, baru) => { if(s.split(lama).length !== 2) throw new Error(`cetakan bab.html berubah: "${lama}" harus ada satu kali`); return s.split(lama).join(baru); };
  if(/katex\.min\.js|js\/bab\.js/.test(cetakan)) throw new Error('cetakan bab.html berubah: skrip KaTeX atau bab.js masih tertinggal');

  const buku = bacaJson(path.join(AKAR, 'buku.json')).buku, dipakai = new Set(); let halaman = 0, ukuran = 0;
  for(const k of bacaJson(path.join(AKAR, 'katalog.json')).bab){
    const b = {...bacaJson(path.join(MATERI, ...k.id.split('/'), 'bab.json')), id: k.id, kelas: k.kelas, mapel: k.mapel, no: k.no, kuis: k.kuis || [],
      buku: buku.find(x => 'Kelas ' + x.kelas === k.kelas && x.mapel === k.mapel)};
    b.lessons.forEach((L, i) => {
      const alamat = Blok.alamat(b.id, L.id), judul = Blok.esc(Blok.judulHalaman(b, L)), ket = Blok.esc(deskripsi(b, L));
      if(dipakai.has(alamat) || !/^[a-z0-9-]+$/.test(L.id)) throw new Error(`alamat pelajaran kembar atau tidak sah: ${alamat}`);
      dipakai.add(alamat);
      let isi, samping;
      try { isi = Blok.pelajaran(b, i); samping = Blok.samping(b, i); } catch(e){ throw new Error(`materi/${b.id} › ${L.id}: ${e.message}`); }
      let s = ganti(cetakan, '<title>Nalarin Learn</title>', `<title>${judul}</title>\n<meta property="og:type" content="article">\n<meta property="og:title" content="${judul}">\n<meta property="og:description" content="${ket}">\n<meta property="og:locale" content="id_ID">`);
      s = s.replace(/(<meta name="description" content=")[^"]*/, (_, a) => a + ket);
      s = ganti(s, 'id="side" aria-label="Pelajaran dalam bab ini"></aside>', `id="side" aria-label="Pelajaran dalam bab ini">${samping}</aside>`);
      s = ganti(s, '<p class="muted">Memuat materi…</p>', isi);
      if(b.kuis[0]) s = ganti(s, `href="${naik}Kuis/index.html" id="nav-kuis"`, `href="${Blok.esc(Blok.kuisLink(b.kuis))}" id="nav-kuis"`);
      const ikon = [...new Set([...s.matchAll(/href="#i-(\w+)"/g)].map(m => m[1]))].sort();
      s = ganti(s, '<body>', `<body data-mapel="${Blok.esc(b.mapel)}"${L.pola ? ' class="baru"' : ''}>\n${Blok.sprite(ikon)}`);
      if(L.skrip) s = ganti(s, '\n</body>', `\n<script src="${naik}materi/${Blok.enc(b.id)}/alat/${L.skrip}.js"></script>\n</body>`);
      const p = path.join(SITUS, ...alamat.split('/'));
      if(!i) fs.mkdirSync(path.dirname(p), {recursive: true});
      fs.writeFileSync(p, s); halaman++; ukuran += Buffer.byteLength(s);
      if(!i) fs.writeFileSync(path.join(path.dirname(p), 'index.html'), s.replace('</title>', `</title>\n<link rel="canonical" href="${L.id}.html">`));   // alamat bab saja membuka pelajaran pertama
      for(const x of L.lama || []){      // alamat lama tetap hidup dan menuju pelajaran penggantinya
        const lama = Blok.alamat(b.id, x); if(dipakai.has(lama)) throw new Error(`alamat lama ${lama} masih dipakai halaman lain`); dipakai.add(lama);
        fs.writeFileSync(path.join(SITUS, ...lama.split('/')), `<!DOCTYPE html>\n<html lang="id">\n<head>\n<meta charset="UTF-8">\n<title>${judul}</title>\n<meta name="robots" content="noindex">\n<link rel="canonical" href="${L.id}.html">\n<meta http-equiv="refresh" content="0; url=${L.id}.html">\n<script>location.replace('${L.id}.html' + location.hash)</script>\n</head>\n<body><p>Pelajaran ini pindah ke <a href="${L.id}.html">${Blok.esc(L.title)}</a>.</p></body>\n</html>\n`);
      }
    });
  }
  if(galatRumus) throw new Error(`${galatRumus} rumus gagal; jalankan python scripts/cek_kualitas.py untuk melihat letaknya`);
  console.log(`${halaman} halaman pelajaran di _situs/belajar/, rata-rata ${Math.round(ukuran / halaman / 1024)} KB, ${simpananRumus.size} rumus berbeda, ${((Date.now() - mulai) / 1000).toFixed(1)} detik.`);
}

/* ---------- lihat di komputer sendiri ---------- */
const TIPE = {html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', webp: 'image/webp', woff2: 'font/woff2'};
function lihat(port, folder){
  const server = http.createServer((req, res) => {
    const kirim = (kode, tipe, isi) => { res.writeHead(kode, {'Content-Type': tipe + (/^(text|application)/.test(tipe) ? '; charset=utf-8' : ''), 'Cache-Control': 'no-store'}); res.end(isi); };
    let p, pustaka; try { const a = decodeURIComponent(new URL(req.url, 'http://localhost').pathname); pustaka = Pustaka.letak(a); p = pustaka || path.normalize(path.join(folder, a)); } catch(e){ return kirim(400, 'text/plain', 'Alamat tidak sah'); }
    if(!pustaka && p !== folder && !p.startsWith(folder + path.sep)) return kirim(403, 'text/plain', 'Di luar folder situs');
    const d = path.dirname(p);
    if(path.basename(p) === 'bab.json' && folder === AKAR && ada(path.join(d, 'bab.md'))){      // naskah diubah saat halamannya dibuka
      _pelajaran.clear();
      const {data, galat} = ubahBab(d);
      if(galat.length){ const t = tulisGalat(d, galat); console.log(t); return kirim(500, 'text/plain', t); }
      return kirim(200, 'application/json', keJson(data));
    }
    if(ada(p) && fs.statSync(p).isDirectory()) p = path.join(p, 'index.html');
    if(!ada(p)) return kirim(404, 'text/html', '<p>Tidak ditemukan. <a href="/">Beranda</a></p>');
    kirim(200, TIPE[path.extname(p).slice(1).toLowerCase()] || 'application/octet-stream', !pustaka && /\.(html|js)$/.test(p) ? Pustaka.lokal(fs.readFileSync(p, 'utf8')) : fs.readFileSync(p));
  });
  server.on('error', e => { console.error(e.code === 'EADDRINUSE' ? `Port ${port} sedang dipakai. Coba: node scripts/bangun.js --lihat ${port + 1}` : e.message); process.exit(1); });
  server.listen(port, '127.0.0.1', () => console.log(`Buka http://localhost:${port} (hentikan dengan Ctrl+C).\n${folder === AKAR ? 'Ubah naskah .md, simpan, lalu muat ulang halamannya.' : 'Yang tampil adalah situs jadi di _situs/.'}`));
}

/* ---------- perintah ---------- */
if(require.main !== module) module.exports = {cekRumus, saring, rapikanRumus, deskripsi, ubahBab, simBab, cariBab, AKAR};
else (async () => {
  const [perintah = '', nilai] = process.argv.slice(2);
  if(!['', '--cek', '--situs', '--lihat'].includes(perintah)){ console.log(baca(__filename).match(/\/\*([\s\S]*?)\*\//)[1].replace(/^ {3}/gm, '').trim()); process.exit(perintah === '--bantuan' ? 0 : 2); }
  if(perintah === '--lihat') return lihat(+nilai || 8000, nilai === 'situs' ? SITUS : AKAR);
  if(ubahSemua(perintah === '--cek')) process.exit(1);
  if(perintah === '--situs') bangunSitus();
})().catch(e => { console.error('Gagal: ' + e.message); process.exit(1); });
