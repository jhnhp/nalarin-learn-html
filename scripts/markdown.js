/* Naskah pelajaran (.md) menjadi isi bab.json. Dipakai scripts/bangun.js.

   Bahasanya sengaja kecil dan ketat. Yang tidak dikenal menjadi galat dengan nama berkas dan nomor
   baris, bukan tampil aneh di layar siswa. Cara menulisnya dijelaskan di README.md. */
'use strict';
const fs = require('fs');
const path = require('path');

class Galat extends Error {
  constructor(no, pesan){ super(pesan); this.no = no; }
}
const gagal = (no, pesan) => { throw new Galat(no, pesan); };
const cuplik = s => { s = s.replace(/\s+/g, ' ').trim(); return s.length > 50 ? s.slice(0, 50) + '…' : s; };
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

const KARTU = ['rumus', 'info', 'tips', 'awas', 'konteks', 'sejarah', 'definisi'];
const BARU = ['tanya', 'tebak', 'cerita', 'lab', 'alat', 'nyata', 'bertahap', 'jebakan', 'sisi', 'svg'];   // hanya untuk pelajaran yang punya "pola:"
const WADAH = [...KARTU, 'contoh', 'cek', 'alur', 'sim', 'video', 'rangkuman', 'kuis', ...BARU];
const POLA = JSON.parse(fs.readFileSync(path.join(__dirname, 'pola.json'), 'utf8'));   // susunan bagian tiap kelompok mapel
const polaBernama = id => id === 'rangkuman' ? POLA.rangkuman : POLA.pola.find(p => p.id === id);

/* ---------- teks di dalam baris ---------- */
const TAG_BOLEH = /^(?:<\/?(?:sub|sup|u|mark|small)>|<br\s*\/?>)/i;
const BISA_DILEPAS = /[\\`*_{}[\]()#+\-.!|<>~=]/;   // huruf yang boleh didahului \ supaya tampil apa adanya
// Lambang yang menandakan rumus diketik sebagai teks biasa. "1 m = 100 cm", "9 m²", dan "3 m/s²" boleh; "v = 10 m/s" harus $v = 10$ m/s.
const RUMUS_POLOS = /[¹⁰⁴-⁹⁺⁻₀-₉√∛≤≥≠≈×÷∑∫∞∝∆Δπθαβγλμρω]|(?<!(?<!\p{L})[kcdm]?m|\p{L}\/s)[²³]|(?<!\p{L}|\d\s?)\p{L}\s*=\s*\S|\d\s*=\s*[\d(−-]/u;

// angka dan satuannya tidak boleh terpisah baris (untuk rumus dan satuannya: rapat() di js/blok.js)
const SATUAN = /^(?:[kcmdµ]?m(?:\/s)?|km\/jam|[kmµ]?g|m?L|N|k?J|k?W|k?Pa|°C|K|k?Hz|V|A|s|mol|[KMGT]B)(?![\p{L}\d])/u;

// posisi $ penutup, atau -1
function akhirRumus(s, i){
  for(; i < s.length; i++){ if(s[i] === '\\') i++; else if(s[i] === '$') return i; }
  return -1;
}
// posisi tanda penutup (* atau **), melompati rumus, kode, dan penekanan lain
function akhirTanda(s, i, tanda){
  while(i < s.length){
    if(s[i] === '\\') i += 2;
    else if(s[i] === '$'){ const j = akhirRumus(s, i + 1); if(j < 0) return -1; i = j + 1; }
    else if(s[i] === '`'){ const j = s.indexOf('`', i + 1); i = j < 0 ? i + 1 : j + 1; }
    else if(s.startsWith('**', i)){ if(tanda === '**') return i; const j = akhirTanda(s, i + 2, '**'); if(j < 0) return -1; i = j + 2; }
    else if(s[i] === '*'){ if(tanda === '*') return i; const j = akhirTanda(s, i + 1, '*'); if(j < 0) return -1; i = j + 1; }
    else i++;
  }
  return -1;
}

function sebaris(s, no, ctx){
  let o = '', polos = '', i = 0;
  const diBaris = () => no + (s.slice(0, i).match(/\n/g) || []).length;
  const salah = pesan => gagal(diBaris(), pesan);
  while(i < s.length){
    const c = s[i], sisa = s.slice(i);
    if(c === '\\' && BISA_DILEPAS.test(s[i + 1] || '')){ o += esc(s[i + 1]); i += 2; continue; }
    if(c === '\\' && s[i + 1] === '$') salah('$ hanya untuk rumus; untuk uang tulis "dolar AS" atau "USD"');
    if(c === '$'){
      if(s[i + 1] === '$') salah('$$ hanya untuk rumus di baris sendiri; di dalam kalimat pakai satu $');
      const j = akhirRumus(s, i + 1);
      if(j < 0) salah(`tanda $ tidak punya pasangan: ${cuplik(sisa)}`);
      const tex = s.slice(i + 1, j);
      if(!tex.trim() || /^\s|\s$/.test(tex)) salah(`rumus $…$ tidak boleh kosong atau diapit spasi: $${cuplik(tex)}$`);
      o += ctx.rumus(tex.replace(/\n/g, ' '), false, diBaris()); polos += ' '; i = j + 1; continue;
    }
    if(c === '`'){
      const j = s.indexOf('`', i + 1); if(j < 0) salah('tanda ` tidak punya pasangan');
      o += '<code>' + esc(s.slice(i + 1, j)) + '</code>'; polos += ' '; i = j + 1; continue;
    }
    if(c === '*'){
      const tanda = s[i + 1] === '*' ? '**' : '*', j = akhirTanda(s, i + tanda.length, tanda);
      if(j < 0) salah(`tanda ${tanda} tidak punya pasangan: ${cuplik(sisa)} (untuk bintang biasa tulis \\*)`);
      const isi = s.slice(i + tanda.length, j); if(!isi.trim()) salah(`tanda ${tanda} tidak berisi apa-apa`);
      const t = tanda === '**' ? 'b' : 'i';
      o += `<${t}>${sebaris(isi, diBaris(), ctx)}</${t}>`; polos += ' '; i = j + tanda.length; continue;
    }
    if(sisa.startsWith('![')) salah('gambar harus di baris sendiri, dengan baris kosong di atas dan di bawahnya');
    if(c === '['){
      const m = sisa.match(/^\[((?:[^[\]\\]|\\.)+)\]\(((?:[^()\s]|\([^()\s]*\)|(?<=\S) (?=[^()\s"]))+)\)/);
      if(m){ o += `<a href="${esc(ctx.tautan(m[2], diBaris())).replace(/"/g, '&quot;')}">${sebaris(m[1], diBaris(), ctx)}</a>`; polos += ' '; i += m[0].length; continue; }
      if(/^\[[^\]]*\]\(/.test(sisa)) salah(`tautan tidak lengkap: ${cuplik(sisa)}`);
    }
    if(c === '<'){
      const m = sisa.match(TAG_BOLEH);
      if(m){ o += /^<br/i.test(m[0]) ? '<br>' : m[0].toLowerCase(); i += m[0].length; continue; }
      if(/^<\/?[a-zA-Z]/.test(sisa)) salah(`tag HTML tidak didukung: ${cuplik(sisa.slice(0, 20))} (yang boleh: <sub>, <sup>, <u>, <mark>, <small>, <br>)`);
    }
    if(c === '&' && /^&(?:[a-z]+|#\d+);/i.test(sisa)){ const m = sisa.match(/^&(?:[a-z]+|#\d+);/i)[0]; o += m; i += m.length; continue; }
    const erat = /\s/.test(c) && (s[i + 1] === '…' || /\d$/.test(o) && SATUAN.test(s.slice(i + 1, i + 9)));
    o += erat ? '&nbsp;' : c === '\n' ? ' ' : esc(c); polos += c; i++;
  }
  const m = polos.match(RUMUS_POLOS);
  if(m) gagal(no, `rumus atau lambang di luar $…$: "${cuplik(polos.slice(Math.max(0, m.index - 20), m.index + 30))}"`);
  return o;
}

// judul blok: teks biasa yang boleh memuat rumus $…$ (HTML-nya diurus js/blok.js)
function teksJudul(s, no, ctx){
  s = s.trim();
  let o = '', i = 0;
  while(i < s.length){
    if(s[i] === '\\' && BISA_DILEPAS.test(s[i + 1] || '')){ o += s[i + 1]; i += 2; }
    else if(s[i] === '$'){
      const j = akhirRumus(s, i + 1); if(j < 0) gagal(no, `tanda $ di judul tidak punya pasangan: ${cuplik(s)}`);
      o += ctx.rumus(s.slice(i + 1, j), false, no, true); i = j + 1;
    } else if(s.startsWith('**', i)) gagal(no, 'judul sudah tebal, jadi tidak perlu **');
    else o += s[i++];
  }
  return o;
}

/* ---------- blok ---------- */
const DAFTAR = /^( {0,3})([-*]|\d{1,3}\.)( +)(.*)$/;
const jorok = s => s.match(/^ */)[0].length;
const mulaiBlok = s => /^(:::|\$\$|```|#{1,6} |\||!\[|<!--|[-*] |1\. )/.test(s);

function pecahSel(s, no){
  const sel = ['']; let i = 1;
  s = s.trim(); if(!s.endsWith('|')) gagal(no, 'baris tabel harus diakhiri |');
  while(i < s.length - 1){
    if(s[i] === '\\'){ sel[sel.length - 1] += s.slice(i, i + 2); i += 2; }
    else if(s[i] === '$'){ const j = akhirRumus(s, i + 1); if(j < 0) gagal(no, 'tanda $ di tabel tidak punya pasangan'); sel[sel.length - 1] += s.slice(i, j + 1); i = j + 1; }
    else if(s[i] === '`' && s.indexOf('`', i + 1) > 0){ const j = s.indexOf('`', i + 1); sel[sel.length - 1] += s.slice(i, j + 1); i = j + 1; }
    else if(s[i] === '|'){ sel.push(''); i++; }
    else sel[sel.length - 1] += s[i++];
  }
  return sel.map(x => x.trim());
}

// baris-baris naskah → simpul [{t, no, …}]
function urai(L, no0, ctx){
  const out = []; let i = 0;
  const bacaDaftar = (m) => {
    const angka = /\d/.test(m[2]), item = [], dasar = m[1].length, no = no0 + i;
    while(i < L.length){
      const k = L[i].match(DAFTAR);
      if(!k || /\d/.test(k[2]) !== angka || k[1].length > dasar + 1) break;
      const lebar = k[0].length - k[4].length, isi = [k[4]], noItem = no0 + i; i++;
      for(;;){
        let j = i; while(j < L.length && !L[j].trim()) j++;
        if(j >= L.length || jorok(L[j]) < Math.min(lebar, dasar + 2)) break;
        while(i < j){ isi.push(''); i++; }
        isi.push(L[i].slice(Math.min(jorok(L[i]), lebar))); i++;
      }
      item.push({no: noItem, isi: urai(isi, noItem, ctx)});
      let j = i; while(j < L.length && !L[j].trim()) j++;      // item berikutnya boleh berjarak baris kosong
      if(j < L.length && DAFTAR.test(L[j])) i = j;
    }
    if(i < L.length && L[i].trim() && !mulaiBlok(L[i])) gagal(no0 + i, `sambungan daftar harus menjorok 2 spasi, atau beri baris kosong sebelum paragraf baru: ${cuplik(L[i])}`);
    return {t: angka ? 'ol' : 'ul', no, mulai: angka ? parseInt(m[2], 10) : 1, item};
  };
  const satu = () => {
    const b = L[i], no = no0 + i;
    let m;
    if(b.startsWith('<!--')){
      while(i < L.length && !L[i].includes('-->')) i++;
      if(i >= L.length) gagal(no, 'komentar <!-- tidak ditutup -->');
      i++; return null;
    }
    if(b.startsWith(':::')){
      m = b.match(/^:::\s*(\S*)\s*(.*)$/); i++;
      if(!m[1]) gagal(no, '::: penutup ini tidak punya pembuka');
      const mulai = i;
      while(i < L.length && !L[i].startsWith(':::')) i++;
      if(i >= L.length || L[i].trim() !== ':::') gagal(no, `:::${m[1]} belum ditutup dengan ::: di baris sendiri`);
      i++;
      if(!WADAH.includes(m[1]) && !(ctx.kotak && ctx.kotak[m[1]])) gagal(no, `:::${m[1]} tidak dikenal (yang ada: ${WADAH.join(', ')})`);
      return {t: 'wadah', no, jenis: m[1], sisa: m[2].trim(), isi: L.slice(mulai, i - 1), noIsi: no0 + mulai};
    }
    if(b.startsWith('$$')){
      const kum = []; let s = b.slice(2);
      for(;;){
        const k = s.indexOf('$$');
        if(k >= 0){ if(s.slice(k + 2).trim()) gagal(no0 + i, 'setelah $$ penutup harus pindah baris'); kum.push(s.slice(0, k)); i++; break; }
        kum.push(s); i++;
        if(i >= L.length || !L[i].trim()) gagal(no, 'rumus $$ belum ditutup');
        s = L[i];
      }
      const tex = kum.join('\n').trim(); if(!tex) gagal(no, 'rumus $$ kosong');
      return {t: 'rumus', no, tex};
    }
    if(b.startsWith('```')){
      const kum = []; i++;
      while(i < L.length && !L[i].startsWith('```')) kum.push(L[i++]);
      if(i >= L.length) gagal(no, 'kode ``` belum ditutup');
      i++; return {t: 'kode', no, teks: kum.join('\n')};
    }
    if(b.startsWith('|')){
      const baris = []; while(i < L.length && L[i].startsWith('|')) baris.push([L[i], no0 + i++]);
      if(baris.length < 3 || !/^\|(\s*:?-+:?\s*\|)+\s*$/.test(baris[1][0])) gagal(no, 'tabel butuh baris judul, lalu baris |---|---|, lalu isinya');
      const rata = pecahSel(...baris[1]).map(x => /^:.*:$/.test(x) ? 'tengah' : /:$/.test(x) ? 'kanan' : '');
      const sel = [baris[0], ...baris.slice(2)].map(([s, n]) => { const x = pecahSel(s, n); if(x.length !== rata.length) gagal(n, `baris tabel ini punya ${x.length} kolom, seharusnya ${rata.length}`); return {no: n, sel: x}; });
      return {t: 'tabel', no, rata, sel};
    }
    if((m = b.match(/^(#{1,6})\s+(.+?)\s*$/))){ i++; return {t: 'judul', no, level: m[1].length, teks: m[2]}; }
    if(b.startsWith('![')){
      m = b.match(/^!\[([^\]]*)\]\((\S+?)(?:\s+"(.*)")?\)(?:\{(\d+)?( ?asli)?\})?\s*$/); i++;
      if(!m) gagal(no, 'gambar ditulis ![penjelasan gambar](gambar/nama.svg "keterangan"){lebar}');
      if(!m[1].trim()) gagal(no, 'gambar butuh penjelasan di dalam […] untuk siswa yang memakai pembaca layar');
      return {t: 'gambar', no, alt: m[1].trim(), src: m[2], ket: m[3] || '', lebar: m[4] ? +m[4] : 0, asli: !!m[5]};
    }
    if((m = b.match(DAFTAR))) return bacaDaftar(m);
    if(/^ {4,}\S/.test(b)) gagal(no, `baris menjorok tanpa daftar di atasnya: ${cuplik(b)}`);
    const p = [b.trim()]; i++;
    while(i < L.length && L[i].trim() && !mulaiBlok(L[i])) p.push(L[i++].trim());
    return {t: 'p', no, teks: p.join('\n')};
  };
  while(i < L.length){
    if(!L[i].trim()){ i++; continue; }
    const awal = i;
    try { const n = satu(); if(n) out.push(n); }
    catch(e){ ctx.catat(e); if(i <= awal) i = awal + 1; while(i < L.length && L[i].trim()) i++; }   // lanjut ke blok berikutnya, supaya semua galat terlihat sekaligus
  }
  return out;
}

/* ---------- simpul → HTML ---------- */
// satu paragraf tidak dibungkus <p> (dipakai untuk isi daftar, langkah, pilihan, jawaban)
function ringkas(simpul, ctx){
  const satu = simpul.filter(n => n.t === 'p').length <= 1;
  return simpul.map(n => satu && n.t === 'p' ? sebaris(n.teks, n.no, ctx) : keHtml(n, ctx)).join('');
}
function keHtml(n, ctx, opsi = {}){
  switch(n.t){
    case 'p': return `<p>${sebaris(n.teks, n.no, ctx)}</p>`;
    case 'rumus': return ctx.rumus(n.tex, true, n.no);
    case 'kode': return `<pre><code>${esc(n.teks)}</code></pre>`;
    case 'ul': case 'ol': return `<${n.t}${n.mulai > 1 ? ` start="${n.mulai}"` : ''}>${n.item.map(x => `<li>${ringkas(x.isi, ctx)}</li>`).join('')}</${n.t}>`;
    case 'tabel': {
      const sel = (r, tag) => '<tr>' + r.sel.map((s, i) => `<${tag}${n.rata[i] ? ` class="${n.rata[i]}"` : ''}>${sebaris(s, r.no, ctx)}</${tag}>`).join('') + '</tr>';
      return `<table${opsi.variabel ? ' class="var-table"' : ''}><thead>${sel(n.sel[0], 'th')}</thead><tbody>${n.sel.slice(1).map(r => sel(r, 'td')).join('')}</tbody></table>`;
    }
    case 'gambar': return gagal(n.no, 'gambar tidak boleh di dalam daftar atau kotak; taruh di luar');
    case 'judul': return gagal(n.no, 'subjudul tidak boleh di dalam daftar atau kotak');
    case 'wadah': return gagal(n.no, 'kotak ::: tidak boleh di dalam daftar atau kotak lain');
  }
}
const gabung = (simpul, ctx, opsi) => simpul.map(n => keHtml(n, ctx, opsi)).join('\n');

/* ---------- kotak ::: ---------- */
// memisahkan isi kotak menurut penanda di awal baris, misalnya "Jawaban:"
function belah(n, penanda){
  const bagian = {'': {no: n.noIsi, L: []}}; let kini = bagian[''];
  n.isi.forEach((s, i) => {
    const m = s.match(/^([A-Z][a-z]+):(?:\s+(.*)|\s*)$/);
    if(m && penanda.includes(m[1])){
      if(bagian[m[1]]) gagal(n.noIsi + i, `"${m[1]}:" ditulis dua kali`);
      kini = bagian[m[1]] = {no: n.noIsi + i, L: [m[2] || '']};
    } else kini.L.push(s);
  });
  return bagian;
}
const wajib = (x, no, pesan) => x && x.L.some(s => s.trim()) ? x : gagal(no, pesan);

const KOTAK = {
  contoh(n, ctx){
    const b = belah(n, ['Jawaban']), simpul = urai(b[''].L, b[''].no, ctx), langkah = simpul.pop();
    if(!langkah || langkah.t !== 'ol') gagal(n.no, 'contoh butuh soal, lalu langkah bernomor 1. 2. 3., lalu "Jawaban:"');
    if(!simpul.length) gagal(n.no, 'contoh belum punya soal di atas langkahnya');
    const j = wajib(b.Jawaban, n.no, 'contoh butuh baris "Jawaban: …"');
    return {type: 'example', title: teksJudul(n.sisa || 'Contoh soal', n.no, ctx), question: gabung(simpul, ctx),
      steps: langkah.item.map(x => ringkas(x.isi, ctx)), answer: ringkas(urai(j.L, j.no, ctx), ctx)};
  },
  cek(n, ctx){
    const b = belah(n, ['Petunjuk', 'Pembahasan']), simpul = urai(b[''].L, b[''].no, ctx), daftar = simpul.pop();
    if(!daftar || daftar.t !== 'ul') gagal(n.no, 'cek butuh pertanyaan, lalu pilihan "- [ ] …" dan satu "- [x] …"');
    if(!simpul.length) gagal(n.no, 'cek belum punya pertanyaan di atas pilihannya');
    const options = {}; let answer = '';
    daftar.item.forEach((x, i) => {
      const p = x.isi[0], m = p && p.t === 'p' && p.teks.match(/^\[([ xX])\]\s+([\s\S]+)$/);
      if(!m) gagal(x.no, 'pilihan ditulis "- [ ] isi" atau "- [x] isi" untuk yang benar');
      const huruf = 'ABCDE'[i]; if(!huruf) gagal(x.no, 'pilihan paling banyak lima');
      options[huruf] = ringkas([{...p, teks: m[2]}, ...x.isi.slice(1)], ctx);
      if(m[1] !== ' '){ if(answer) gagal(x.no, 'hanya boleh ada satu pilihan benar [x]'); answer = huruf; }
    });
    if(daftar.item.length < 2) gagal(n.no, 'pilihan paling sedikit dua');
    if(new Set(Object.values(options)).size !== daftar.item.length) gagal(n.no, 'ada dua pilihan yang isinya sama');
    if(!answer) gagal(n.no, 'belum ada pilihan benar; tandai dengan [x]');
    const teks = k => { const x = wajib(b[k], n.no, `cek butuh baris "${k}: …"`); return ringkas(urai(x.L, x.no, ctx), ctx); };
    return {type: 'check', ...(n.sisa ? {title: teksJudul(n.sisa, n.no, ctx)} : {}), question: gabung(simpul, ctx), options, answer, hint: teks('Petunjuk'), explanation: teks('Pembahasan')};
  },
  alur(n, ctx){
    const items = [], cabang = [];
    n.isi.forEach((s, i) => {
      s = s.trim(); if(!s) return;
      const no = n.noIsi + i;
      if(/^[-*] /.test(s)) return cabang.push(sebaris(s.slice(2), no, ctx));
      if(cabang.length) gagal(no, 'cabang "- …" harus di akhir bagan alir');
      const m = s.match(/^\*\*([^*]+)\*\*$/);
      items.push({html: sebaris(m ? m[1] : s, no, ctx), ...(m ? {penting: true} : {})});
    });
    if(items.length < 2) gagal(n.no, 'bagan alir butuh paling sedikit dua langkah, satu per baris');
    return {type: 'alur', title: teksJudul(n.sisa, n.no, ctx) || gagal(n.no, 'bagan alir butuh judul'), items, ...(cabang.length ? {cabang} : {})};
  },
  sim(n, ctx){
    const m = n.sisa.match(/^(\S+)\s+(\d+)\s+(.+)$/);
    if(!m) gagal(n.no, 'simulasi ditulis :::sim sim/nama.html tinggi Judul simulasi');
    ctx.aset(m[1], n.no);
    const x = ctx.pola ? ambilBaris(n.isi, n.noIsi, 'misi') : {sisa: n.isi}, misi = x.misi ? daftarMisi(x, ctx) : [];   // misi hanya di pelajaran gaya baru
    const caption = ringkas(urai(x.sisa, n.noIsi, ctx), ctx);
    if(!caption) gagal(n.no, 'simulasi butuh tugas atau petunjuk di dalam kotaknya');
    return {type: 'sim', ...(misi.length ? {nama: namaSah(m[1].replace(/^.*\/|\.html$/g, ''), n.no, 'nama simulasi')} : {}), src: m[1], title: teksJudul(m[3], n.no, ctx), height: +m[2], caption, ...(misi.length ? {misi} : {})};
  },
  video(n, ctx){
    const m = n.sisa.match(/^(\S+)\s+(.+)$/), id = m && (m[1].match(/^([\w-]{11})$/) || m[1].match(/(?:youtu\.be\/|[?&]v=|\/embed\/|\/shorts\/)([\w-]{11})/));
    if(!id) gagal(n.no, 'video ditulis :::video https://youtu.be/… Judul video');
    const t = m[1].match(/[?&](?:t|start)=(\d+)/), kanal = (n.isi.find(s => /^Kanal:/.test(s)) || '').slice(6).trim();
    const note = ringkas(urai(n.isi.map(s => /^Kanal:/.test(s) ? '' : s), n.noIsi, ctx), ctx);
    return {type: 'video', youtube: id[1], title: m[2], ...(kanal ? {channel: kanal} : {}), ...(t ? {start: +t[1]} : {}), ...(note ? {note} : {})};
  },
  // lembar yang bisa dicetak: tiap ### menjadi satu kotak
  rangkuman(n, ctx){
    const simpul = urai(n.isi, n.noIsi, ctx), kotak = []; const pembuka = [];
    for(const x of simpul){
      if(x.t === 'judul'){ if(x.level !== 3) gagal(x.no, 'kotak di dalam rangkuman memakai ###'); kotak.push({judul: teksJudul(x.teks, x.no, ctx), isi: []}); }
      else (kotak.length ? kotak[kotak.length - 1].isi : pembuka).push(x);
    }
    if(!kotak.length) gagal(n.no, 'rangkuman butuh paling sedikit satu kotak "### Judul"');
    if(pembuka.length > 1 || (pembuka[0] && pembuka[0].t !== 'p')) gagal(n.no, 'sebelum ### pertama hanya boleh ada satu kalimat pembuka');
    const html = `<div class="cs-grid">\n${kotak.map(k => `<div class="cs-box"><h4>${esc(k.judul)}</h4>${gabung(k.isi, ctx, {variabel: true})}</div>`).join('\n')}\n</div>`;
    return {type: 'cheatsheet', badge: 'Lembar rangkuman', title: teksJudul(n.sisa || 'Rangkuman', n.no, ctx), subtitle: pembuka[0] ? teksJudul(pembuka[0].teks.replace(/\n/g, ' '), pembuka[0].no, ctx) : 'Semua yang perlu diingat dari bab ini.', html};
  },
  kuis(n, ctx){
    const teks = n.isi.join(' ').trim();
    return {type: 'kuis', ...(teks ? {text: teksJudul(teks, n.noIsi, ctx)} : {})};
  },
};

/* ---------- kotak gaya baru ----------
   Kotak ini isinya beberapa bagian "### Judul" atau baris "kunci: isi". Bentuk HTML-nya di js/blok.js. */
// "### Judul" memecah isi kotak
function pecahBagian(L, no){
  const o = []; let k = {judul: '', no, L: []};
  const tutup = () => { if(k.judul || k.L.some(x => x.trim())) o.push(k); };
  L.forEach((s, i) => { const m = s.match(/^###\s+(.*)$/); if(m){ tutup(); k = {judul: m[1].trim(), no: no + i + 1, L: []}; } else k.L.push(s); });
  tutup(); return o;
}
// baris "kunci: isi" dikeluarkan; sisanya tetap teks. Nomor baris ikut disimpan untuk pesan galat.
function ambilBaris(L, no, ...kunci){
  const o = {sisa: L.map(s => s), no: {}};
  L.forEach((s, i) => { const m = s.match(/^([a-z][a-z ]*):\s+(.*)$/); if(m && kunci.includes(m[1])){ (o[m[1]] = o[m[1]] || []).push(m[2].trim()); (o.no[m[1]] = o.no[m[1]] || []).push(no + i); o.sisa[i] = ''; } });
  return o;
}
const satuBaris = (x, k, no) => x[k] ? x[k][0] : gagal(no, `kurang baris "${k}: …"`);
const isiHtml = (L, no, ctx) => gabung(urai(L, no, ctx), ctx);
const wajibHtml = (L, no, ctx, apa) => isiHtml(L, no, ctx) || gagal(no, `${apa} masih kosong`);
const bagianWajib = (n, min, apa) => { const p = pecahBagian(n.isi, n.noIsi); if(p.length < min || p.some(x => !x.judul)) gagal(n.no, apa); return p; };
const namaSah = (s, no, apa) => /^[a-z0-9][a-z0-9-]*$/.test(s || '') ? s : gagal(no, `${apa} ditulis dengan huruf kecil, angka, dan tanda hubung`);
// "berkas teks alternatif" → {src, alt, ukuran}
function gambarDari(s, no, ctx){
  const m = s.match(/^(\S+)\s+(.+)$/); if(!m) gagal(no, 'gambar ditulis "gambar: berkas penjelasan gambarnya"');
  return {src: ctx.aset(m[1], no), alt: m[2], ...ukuran(m[1], ctx)};
}
// lebar dan tinggi WebP, PNG, atau SVG, supaya halaman tidak melompat saat gambarnya dimuat
function ukuranGambar(p){
  const b = fs.readFileSync(p);
  if(/\.svg$/i.test(p)){ const m = b.toString('utf8').match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/); return m ? [+m[1], +m[2]] : null; }
  if(/\.png$/i.test(p)) return [b.readUInt32BE(16), b.readUInt32BE(20)];
  const j = b.toString('latin1', 12, 16);
  if(j === 'VP8X') return [1 + b.readUIntLE(24, 3), 1 + b.readUIntLE(27, 3)];
  if(j === 'VP8 ') return [b.readUInt16LE(26) & 0x3fff, b.readUInt16LE(28) & 0x3fff];
  if(j === 'VP8L'){ const n = b.readUInt32LE(21); return [(n & 0x3fff) + 1, ((n >> 14) & 0x3fff) + 1]; }
  return null;
}
const ukuran = (src, ctx) => { const u = ukuranGambar(ctx.letak(src)); return u ? {ukuran: u} : {}; };
// SVG ditanam di halaman supaya warnanya ikut tema
function svgSisip(src, no, ctx){
  if(!/\.svg$/i.test(src)) gagal(no, `diagram harus .svg: ${src}`);
  const s = fs.readFileSync(ctx.letak(ctx.aset(src, no)), 'utf8').replace(/\r\n/g, '\n').replace(/<\?xml[\s\S]*?\?>/, '').trim();
  if(!/^<svg\b[^>]*\bviewBox=/.test(s) || !/<\/svg>$/.test(s)) gagal(no, `${src} harus berupa satu <svg viewBox="…">`);
  if(/<script|<foreignObject|\son\w+\s*=|javascript:|\b(?:href|src)="(?!#)/i.test(s)) gagal(no, `${src} tidak boleh berisi skrip atau memuat berkas lain`);
  if(!/\baria-label="[^"]+"|<title>/.test(s)) gagal(no, `${src} butuh aria-label untuk siswa yang memakai pembaca layar`);
  return s;
}
function daftarMisi(x, ctx){
  const misi = (x.misi || []).map((s, i) => { const [k, ...t] = s.split('|'), no = x.no.misi[i]; if(!t.length) gagal(no, 'misi ditulis "misi: kunci | kalimatnya"'); return {k: namaSah(k.trim(), no, 'kunci misi'), t: sebaris(t.join('|').trim(), no, ctx)}; });
  if(new Set(misi.map(m => m.k)).size !== misi.length) gagal(x.no.misi[0], 'ada dua misi dengan kunci yang sama');
  return misi;
}

const KOTAK_BARU = {
  // pertanyaan besar yang dijawab halaman ini
  tanya: (n, ctx) => ({type: 'tanya', html: wajibHtml(n.isi, n.noIsi, ctx, ':::tanya')}),

  tebak(n, ctx){
    const x = ambilBaris(n.isi, n.noIsi, 'terbukti', 'meleset'), pilihan = [], soal = [...x.sisa];
    x.sisa.forEach((s, i) => { if(/^- /.test(s)){ pilihan.push({no: n.noIsi + i, benar: /^- \* /.test(s), t: s.replace(/^- (\* )?/, '')}); soal[i] = ''; } });
    if(pilihan.length < 2) gagal(n.no, 'tebak butuh paling sedikit dua pilihan "- …"');
    if(pilihan.filter(p => p.benar).length !== 1) gagal(n.no, 'tebak butuh tepat satu pilihan "- * …"');
    return {type: 'tebak', id: namaSah(n.sisa, n.no, 'nama tebakan'), question: wajibHtml(soal, n.noIsi, ctx, 'pertanyaan tebakan'), options: pilihan.map(p => sebaris(p.t, p.no, ctx)), benar: pilihan.findIndex(p => p.benar),
      terbukti: sebaris(satuBaris(x, 'terbukti', n.no), n.noIsi, ctx), meleset: sebaris(satuBaris(x, 'meleset', n.no), n.noIsi, ctx)};
  },

  cerita(n, ctx){
    const p = bagianWajib(n, 3, 'cerita butuh paling sedikit dua panel "### Tahun · Tempat", lalu "### Sumber"'), s = p.pop();
    if(s.judul !== 'Sumber') gagal(n.no, 'panel terakhir cerita harus "### Sumber"');
    const sumber = sebaris(s.L.join('\n').trim(), s.no + 1, ctx); if(!/<a /.test(sumber)) gagal(s.no, 'sumber cerita butuh tautan');
    return {type: 'cerita', panel: p.map(x => { const g = ambilBaris(x.L, x.no + 1, 'gambar'); return {judul: x.judul, ...gambarDari(satuBaris(g, 'gambar', x.no), x.no, ctx), html: wajibHtml(g.sisa, x.no + 1, ctx, 'panel cerita')}; }), sumber};
  },

  // kartu simulasi 3D; halamannya dibuat scripts/halaman_sim.js
  lab(n, ctx){
    const m = n.sisa.match(/^(\S+)\s+(\S+)\s+(.+)$/); if(!m) gagal(n.no, 'lab ditulis :::lab nama gambar/foto.webp Judul simulasi');
    const x = ambilBaris(n.isi, n.noIsi, 'misi', 'alt'), p = pecahBagian(x.sisa, n.noIsi), misi = daftarMisi(x, ctx), hasil = p.find(b => b.judul === 'Hasil');
    if(!p.length || p[0].judul) gagal(n.no, 'lab butuh satu kalimat pembuka');
    if(!misi.length) gagal(n.no, 'lab butuh paling sedikit satu "misi: kunci | kalimatnya"');
    if(!hasil) gagal(n.no, 'lab butuh "### Hasil" untuk siswa yang tidak bisa membuka simulasinya');
    return {type: 'lab', nama: namaSah(m[1], n.no, 'nama simulasi'), title: m[3], src: ctx.aset(m[2], n.no), alt: satuBaris(x, 'alt', n.no), ...ukuran(m[2], ctx), html: isiHtml(p[0].L, p[0].no, ctx), misi, hasil: isiHtml(hasil.L, hasil.no + 1, ctx)};
  },

  // alat 2D di dalam pelajaran; isinya digambar skrip di folder alat/ (baris "skrip:" di kepala naskah)
  alat(n, ctx){
    const m = n.sisa.match(/^(\S+)\s+(.+)$/); if(!m) gagal(n.no, 'alat ditulis :::alat nama Judul alat');
    if(!ctx.skrip) gagal(n.no, 'pelajaran yang memakai :::alat butuh "skrip:" di kepala naskahnya');
    const nama = namaSah(m[1], n.no, 'nama alat'), x = ambilBaris(n.isi, n.noIsi, 'misi'), misi = daftarMisi(x, ctx), caption = isiHtml(x.sisa, n.noIsi, ctx);
    if(ctx.adaAlat && !ctx.adaAlat(nama)) gagal(n.no, `alat/${ctx.skrip}.js tidak berisi Alat.buat('${nama}', …)`);
    return {type: 'alat', nama, title: m[2], ...(caption ? {caption} : {}), ...(misi.length ? {misi} : {})};
  },

  nyata: (n, ctx) => ({type: 'nyata', items: bagianWajib(n, 1, 'nyata butuh paling sedikit satu "### Judul"').map(x => {
    const g = ambilBaris(x.L, x.no + 1, 'ikon', 'gambar'), ikon = g.gambar ? '' : satuBaris(g, 'ikon', x.no);
    if(ikon && !ctx.adaIkon(ikon)) gagal(x.no, `ikon tidak ada di assets/ikon.svg: ${ikon}`);
    return {judul: sebaris(x.judul, x.no, ctx), ...(ikon ? {ikon} : gambarDari(g.gambar[0], x.no, ctx)), html: wajibHtml(g.sisa, x.no + 1, ctx, 'kartu ini')};
  })}),

  // tiga soal: langkahnya lengkap → sebagian dikosongkan → dikerjakan sendiri
  bertahap(n, ctx){
    const p = bagianWajib(n, 3, 'bertahap butuh tiga "### Judul"'); if(p.length !== 3) gagal(n.no, 'bertahap butuh tepat tiga "### Judul"');
    return {type: 'bertahap', tahap: p.map((x, i) => {
      const no = x.no + 1, g = ambilBaris(x.L, no, 'jawab', 'satuan', 'keliru', 'bahas', 'gambar'), k = g.sisa.findIndex(s => /^1\. /.test(s));
      const steps = k < 0 ? [] : urai(g.sisa.slice(k), no + k, ctx).flatMap(s => s.t === 'ol' ? s.item.map(y => gabung(y.isi, ctx)) : gagal(s.no, 'sesudah langkah bernomor tidak boleh ada paragraf lain'));
      if(i < 2 && !steps.length) gagal(x.no, 'tahap ini butuh langkah bernomor 1. 2. 3.');
      if(i === 1 && !/\[\[[^\]]+\]\]/.test(steps.join())) gagal(x.no, 'tahap kedua butuh langkah rumpang [[jawaban]]');
      if(i === 2 && !g.jawab) gagal(x.no, 'tahap ketiga butuh "jawab: …"');
      const keliru = (g.keliru || []).map((s, j) => { const [a, ...t] = s.split('|'); if(!t.length) gagal(g.no.keliru[j], 'ditulis "keliru: angka | petunjuk"'); return {jawab: a.trim(), html: sebaris(t.join('|').trim(), g.no.keliru[j], ctx)}; });
      return {judul: sebaris(x.judul, x.no, ctx), ...(g.gambar ? {svg: svgSisip(g.gambar[0], g.no.gambar[0], ctx)} : {}), question: wajibHtml(k < 0 ? g.sisa : g.sisa.slice(0, k), no, ctx, 'soal tahap ini'), ...(steps.length ? {steps} : {}),
        ...(g.jawab ? {jawab: g.jawab[0], ...(g.satuan ? {satuan: g.satuan[0]} : {}), ...(keliru.length ? {keliru} : {}), bahas: sebaris(satuBaris(g, 'bahas', x.no), g.no.bahas[0], ctx)} : {})};
    })};
  },

  jebakan: (n, ctx) => ({type: 'jebakan', items: bagianWajib(n, 1, 'jebakan butuh paling sedikit satu "### Judul"').map(x => {
    const g = ambilBaris(x.L, x.no + 1, 'salah', 'benar'), html = isiHtml(g.sisa, x.no + 1, ctx);
    return {judul: sebaris(x.judul, x.no, ctx), salah: sebaris(satuBaris(g, 'salah', x.no), x.no, ctx), benar: sebaris(satuBaris(g, 'benar', x.no), x.no, ctx), ...(html ? {html} : {})};
  })}),

  // satu kejadian dari beberapa sisi, satu tab per ###
  sisi: (n, ctx) => ({type: 'sisi', items: bagianWajib(n, 2, 'sisi butuh paling sedikit dua "### Judul"').map(x => {
    const g = ambilBaris(x.L, x.no + 1, 'gambar');
    return {judul: x.judul, ...(g.gambar ? {svg: svgSisip(g.gambar[0], g.no.gambar[0], ctx)} : {}), html: wajibHtml(g.sisa, x.no + 1, ctx, 'tab ini')};
  })}),

  svg(n, ctx){
    if(!n.sisa) gagal(n.no, 'diagram ditulis :::svg gambar/nama.svg');
    // "latar:" = render Blender di bawah diagramnya; ukurannya harus sebanding dengan viewBox supaya panahnya jatuh di tempat yang benar
    const svg = svgSisip(n.sisa, n.no, ctx), x = ambilBaris(n.isi, n.noIsi, 'latar'), t = x.sisa.join('\n').trim(), latar = x.latar && ctx.aset(x.latar[0], n.no), u = latar && ukuranGambar(ctx.letak(latar)), v = latar && ukuranGambar(ctx.letak(n.sisa));
    if(latar && (!u || !v || Math.abs(u[0] / u[1] / (v[0] / v[1]) - 1) > .01)) gagal(n.no, `ukuran ${latar} tidak sebanding dengan viewBox ${n.sisa}`);
    return {type: 'svg', svg, ...(latar ? {src: latar, ukuran: u} : {}), ...(t ? {caption: sebaris(t, n.noIsi, ctx)} : {})};
  },
};

function kotak(n, ctx){
  if(ctx.kotak && ctx.kotak[n.jenis]) return ctx.kotak[n.jenis](n, ctx);
  if(KOTAK_BARU[n.jenis]) return ctx.pola ? KOTAK_BARU[n.jenis](n, ctx) : gagal(n.no, `:::${n.jenis} hanya untuk pelajaran yang punya "pola:" di kepala naskahnya`);
  if(KOTAK[n.jenis]) return KOTAK[n.jenis](n, ctx);
  const simpul = urai(n.isi, n.noIsi, ctx);
  if(!simpul.length) gagal(n.no, `:::${n.jenis} masih kosong`);
  return {type: 'callout', variant: n.jenis, ...(n.sisa ? {title: teksJudul(n.sisa, n.no, ctx)} : {}), html: gabung(simpul, ctx, {variabel: n.jenis === 'rumus'})};
}

/* ---------- pelajaran ---------- */
// "## Nama | Judulnya" membuka satu bagian; namanya dan urutannya mengikuti pola mapelnya
function bagian(n, ctx, sudah){
  const m = n.teks.match(/^([^|]+?)\s*\|\s*(.+)$/), susunan = ctx.pola.susunan;
  if(!m) gagal(n.no, 'bagian ditulis "## Nama bagian | Judulnya"');
  const i = susunan.indexOf(m[1]); if(i < 0) gagal(n.no, `bagian "${m[1]}" tidak ada di pola ini (yang ada: ${susunan.join(', ')})`);
  if(sudah.length && i <= sudah[sudah.length - 1]) gagal(n.no, `bagian "${m[1]}" harus sebelum "${susunan[sudah[sudah.length - 1]]}", dan tidak boleh ditulis dua kali`);
  sudah.push(i);
  return {type: 'bagian', nama: m[1], ikon: POLA.ikonBagian[m[1]] || 'daftar', judul: sebaris(m[2], n.no, ctx), ...(ctx.pola.utama === m[1] ? {utama: true} : {})};
}
function keBlok(L, no0, ctx){
  const out = [], sudah = []; let prosa = [];
  const simpan = () => { if(prosa.length){ out.push({type: 'text', html: prosa.join('\n')}); prosa = []; } };
  for(const n of urai(L, no0, ctx)){
    try {
      if(n.t === 'judul'){
        if(ctx.pola && n.level === 2){ const b = bagian(n, ctx, sudah); simpan(); out.push(b); continue; }
        if(n.level !== 2 && n.level !== 3) gagal(n.no, 'subjudul memakai ## atau ###; judul pelajaran ditulis di bagian atas berkas');
        simpan(); out.push({type: 'h', ...(n.level === 3 ? {level: 3} : {}), text: teksJudul(n.teks, n.no, ctx)});
      } else if(n.t === 'gambar'){
        ctx.aset(n.src, n.no); simpan();
        out.push({type: 'image', src: n.src, alt: n.alt, ...(n.ket ? {caption: sebaris(n.ket, n.no, ctx)} : {}), ...(n.lebar ? {width: n.lebar} : {}), ...(n.asli ? {asli: true} : {}),
          ...(ctx.pola && !/\.svg$/i.test(n.src) ? {foto: true, ...ukuran(n.src, ctx)} : {})});
      } else if(n.t === 'wadah'){ const b = kotak(n, ctx); simpan(); out.push(b); }
      else prosa.push(keHtml(n, ctx));
    } catch(e){ ctx.catat(e); }
  }
  simpan();
  if(ctx.pola && out.length && out[0].type !== 'bagian') ctx.catat(new Galat(no0, 'pelajaran yang punya "pola:" harus diawali bagian "## Nama | Judulnya"'));
  return out;
}

/* Jenis dan durasi pelajaran, dihitung dari isinya. Rumusnya sama dengan hitung_meta() di
   scripts/cek_kualitas.py, yang memeriksa hasilnya. */
const teksDari = v => typeof v === 'string' ? v : v && typeof v === 'object' ? Object.values(v).map(teksDari).join(' ') : '';
const kata = v => teksDari(v).replace(/<[a-zA-Z/!][^>]*>/g, ' ').replace(/&nbsp;/g, ' ').split(/\s+/).filter(Boolean).length;
function hitungMeta(blok){
  const jenis = t => blok.filter(b => b.type === t), latih = [...jenis('example'), ...jenis('check')];
  const sims = jenis('sim').length, contoh = jenis('example').length;
  // kotak gaya baru; di bab yang tidak memakainya semua angka ini nol
  const alat = jenis('alat').length, lab = jenis('lab').length, tahap = jenis('bertahap').flatMap(b => b.tahap);
  const baru = kata(jenis('tanya').map(b => b.html)) + kata(jenis('cerita').map(b => b.panel.map(x => x.html))) + kata(jenis('lab').map(b => [b.html, b.misi.map(m => m.t)])) + kata(jenis('alat').map(b => [b.caption, (b.misi || []).map(m => m.t)]))
    + kata(jenis('nyata').map(b => b.items.map(x => [x.judul, x.html]))) + kata(jenis('jebakan').map(b => b.items.map(x => [x.judul, x.salah, x.benar, x.html]))) + kata(jenis('sisi').map(b => b.items.map(x => [x.judul, x.html]))) + kata(jenis('svg').map(b => b.caption));
  const materi = baru + ['text', 'callout', 'cheatsheet'].flatMap(jenis).reduce((n, b) => n + kata(b.html), 0) + jenis('alur').reduce((n, b) => n + kata([b.items, b.cabang]), 0);
  const latihan = latih.reduce((n, {type, title, ...x}) => n + kata(x), 0) + kata(jenis('tebak').map(b => [b.question, b.options])) + kata(tahap.map(x => [x.question, x.steps]));
  const kind = sims || alat || lab ? 'simulasi' : jenis('video').length ? 'video'
    : jenis('kuis').length || (latih.length && materi < 60) ? 'latihan' : 'artikel';
  const menit = (materi + latihan) / 120 + 2 * sims + contoh + 0.5 * jenis('check').length + 0.5 * jenis('image').length
    + 2 * (lab + alat) + tahap.length + 0.5 * jenis('tebak').length;
  return {kind, menit: Math.min(20, Math.max(2, Math.floor(menit + 0.5)))};
}

/* ---------- berkas ---------- */
// bagian atas berkas: baris "kunci: nilai" di antara dua ---
function bacaBerkas(berkas, kunciBoleh, kunciWajib){
  const L = fs.readFileSync(berkas, 'utf8').replace(/^\uFEFF/, '').replace(/\t/g, '    ').split(/\r?\n/);
  if(L[0].trim() !== '---') gagal(1, 'berkas harus diawali --- lalu judul: …');
  const depan = {}; let i = 1;
  for(; i < L.length && L[i].trim() !== '---'; i++){
    if(!L[i].trim()) continue;
    const m = L[i].match(/^([a-z]+):\s*(.*?)\s*$/);
    if(!m || !kunciBoleh.includes(m[1])) gagal(i + 1, `baris ini tidak dikenal: ${cuplik(L[i])} (yang ada: ${kunciBoleh.join(', ')})`);
    depan[m[1]] = m[2];
  }
  if(i >= L.length) gagal(1, 'bagian atas belum ditutup dengan ---');
  for(const k of kunciWajib) if(!depan[k]) gagal(1, `"${k}:" wajib diisi`);
  return {depan, L: L.slice(i + 1), no0: i + 2};
}

// "5, 13 | 2" → [[5, 13], [2]]: nomor soal kuis yang diajarkan, dipisah | bila babnya punya beberapa paket
function bacaSoal(s){
  return s.split('|').map(x => x.split(',').map(y => y.trim()).filter(Boolean).map(y => /^\d+$/.test(y) ? +y : gagal(2, `"soal:" berisi nomor soal, misalnya: 5, 13 (bukan "${y}")`)));
}

/* Satu folder bab yang berisi bab.md → {data, galat}. opsi.rumus(tex, display) mengembalikan pesan galat
   KaTeX atau ''; opsi.adaPelajaran(bab, pelajaran) memeriksa tautan ke bab lain. */
function bacaBab(folder, idBab, opsi){
  const galat = [], berkas = fs.readdirSync(folder).filter(f => f.endsWith('.md')).sort((a, b) => a.localeCompare(b, 'id', {numeric: true}));
  const pelajaran = berkas.filter(f => f !== 'bab.md').map(f => ({f, id: (f.match(/^\d+-([a-z0-9-]+)\.md$/) || [])[1]}));
  const ids = pelajaran.map(p => p.id);
  const konteks = f => ({
    catat: e => { if(!(e instanceof Galat)) throw e; galat.push({berkas: f, no: e.no, pesan: e.message}); },
    letak: src => path.resolve(folder, src),
    adaIkon: opsi.adaIkon || (() => true),
    rumus(tex, display, no, mentah){
      tex = tex.replace(/(\d),(?=\d)/g, '$1{,}');                 // koma desimal tampil rapat
      const pesan = opsi.rumus(tex, display); if(pesan) gagal(no, `rumus gagal: ${pesan}`);
      const t = mentah ? tex : esc(tex);
      return display ? `\\[${t}\\]` : `\\(${t}\\)`;
    },
    aset(src, no){
      const p = path.resolve(folder, src);
      if(!p.startsWith(path.resolve(folder) + path.sep)) gagal(no, `berkas di luar folder bab: ${src}`);
      if(!fs.existsSync(p) || !fs.statSync(p).isFile()) gagal(no, `berkas tidak ditemukan: ${src}`);
      return src;
    },
    tautan(u, no){
      if(/^(https?:|mailto:)/i.test(u)) return u;
      const m = u.match(/^(\/[^#]*)?#([a-z0-9-]+)$/);
      if(m){
        const bab = m[1] ? m[1].slice(1) : idBab;
        if(bab === idBab ? !ids.includes(m[2]) : !opsi.adaPelajaran(bab, m[2])) gagal(no, `pelajaran tidak ditemukan: ${u}`);
        return 'bab.html?bab=' + encodeURIComponent(bab) + '&p=' + m[2];
      }
      return this.aset(u, no);
    },
  });
  const lamaTerpakai = new Map(), namaTerpakai = new Map();
  const data = {title: '', summary: '', status: 'draf', versi: 2, lessons: []};
  const coba = (f, kerja) => { const ctx = konteks(f); try { kerja(ctx); } catch(e){ ctx.catat(e); } };
  coba('bab.md', () => {
    const {depan} = bacaBerkas(path.join(folder, 'bab.md'), ['judul', 'ringkasan', 'status', 'nomor'], ['judul', 'ringkasan', 'status']);
    if(!['lengkap', 'draf'].includes(depan.status)) gagal(2, 'status diisi "lengkap" atau "draf"');
    Object.assign(data, {title: depan.judul, summary: depan.ringkasan, status: depan.status}, depan.nomor ? {no: +depan.nomor} : {});
  });
  if(!pelajaran.length) galat.push({berkas: 'bab.md', no: 1, pesan: 'folder ini belum punya pelajaran (misalnya 01-pengantar.md)'});
  for(const {f, id} of pelajaran) coba(f, ctx => {
    if(!id) gagal(1, 'nama berkas pelajaran harus seperti 01-nama-pelajaran.md (huruf kecil, angka, dan tanda hubung)');
    if(ids.indexOf(id) !== ids.lastIndexOf(id)) gagal(1, `ada dua pelajaran bernama ${id}`);
    const {depan, L, no0} = bacaBerkas(path.join(folder, f), ['judul', 'soal', 'ringkas', 'pola', 'sampul', 'skrip', 'lama'], ['judul']);
    if(/[$<]|\\\(/.test(depan.judul)) gagal(2, 'judul pelajaran berupa teks biasa, tanpa rumus');
    const nomorBaris = k => 2 + Math.max(0, fs.readFileSync(path.join(folder, f), 'utf8').split(/\r?\n/).slice(1).findIndex(s => s.startsWith(k + ':')));
    const kepala = {};
    if(depan.pola){
      ctx.pola = polaBernama(depan.pola); if(!ctx.pola) gagal(nomorBaris('pola'), `pola "${depan.pola}" tidak ada (yang ada: ${[...POLA.pola.map(p => p.id), 'rangkuman'].join(', ')})`);
      if(!depan.ringkas) gagal(nomorBaris('pola'), 'pelajaran yang punya "pola:" wajib punya "ringkas:"');
      Object.assign(kepala, {ringkas: teksJudul(depan.ringkas, nomorBaris('ringkas'), ctx), pola: depan.pola});
      if(depan.sampul) kepala.sampul = ctx.aset(depan.sampul, nomorBaris('sampul'));
      if(depan.skrip){
        ctx.skrip = kepala.skrip = namaSah(depan.skrip, nomorBaris('skrip'), 'skrip');
        const isi = fs.readFileSync(ctx.letak(ctx.aset(`alat/${depan.skrip}.js`, nomorBaris('skrip'))), 'utf8');
        ctx.adaAlat = nama => new RegExp(`\\bbuat\\(\\s*['"]${nama}['"]`).test(isi);
      }
    } else for(const k of ['ringkas', 'sampul', 'skrip']) if(depan[k]) gagal(nomorBaris(k), `"${k}:" hanya untuk pelajaran yang punya "pola:"`);
    if(depan.lama){
      kepala.lama = depan.lama.split(',').map(x => x.trim()).filter(Boolean);
      for(const x of kepala.lama){
        namaSah(x, nomorBaris('lama'), 'alamat lama');
        if(ids.includes(x)) gagal(nomorBaris('lama'), `"${x}" masih dipakai pelajaran di bab ini, jadi bukan alamat lama`);
        if(lamaTerpakai.has(x)) gagal(nomorBaris('lama'), `alamat lama "${x}" sudah diteruskan ke ${lamaTerpakai.get(x)}`);
        lamaTerpakai.set(x, id);
      }
    }
    const sebelum = galat.length, blocks = keBlok(L, no0, ctx), {kind, menit} = hitungMeta(blocks);
    if(!blocks.length && galat.length === sebelum) gagal(no0, 'pelajaran ini masih kosong');
    // tebakan, simulasi, dan alat dicatat di perangkat siswa memakai namanya, jadi harus berbeda di satu bab
    for(const b of blocks){
      const nama = {tebak: 'id', lab: 'nama', alat: 'nama', sim: 'nama'}[b.type]; if(!nama || !b[nama]) continue;
      const kunci = (b.type === 'tebak' ? 'tebak ' : 'alat ') + b[nama]; if(namaTerpakai.has(kunci)) ctx.catat(new Galat(no0, `nama "${b[nama]}" di :::${b.type} sudah dipakai di ${namaTerpakai.get(kunci)}`));
      namaTerpakai.set(kunci, id);
    }
    data.lessons.push({id, title: depan.judul, kind, duration: menit + ' menit', ...kepala, ...(depan.soal ? {soal: bacaSoal(depan.soal)} : {}), blocks});
  });
  return {data, galat};
}

// yang dipakai contoh/buat.js untuk kotak bahasa dan ekonomi, yang belum dipasang di Learn
const bantu = {sebaris, isiHtml, pecahBagian, ambilBaris, satuBaris, ukuranGambar};
module.exports = {bacaBab, bacaBerkas, hitungMeta, keBlok, Galat, WADAH, KOTAK_BARU: BARU, POLA, polaBernama, bantu};
