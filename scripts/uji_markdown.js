#!/usr/bin/env node
/* Menguji scripts/markdown.js: naskah yang benar menghasilkan isi yang diharapkan, dan setiap kesalahan
   penulisan ditolak dengan nomor barisnya. Jalankan setelah mengubah markdown.js:
   node scripts/uji_markdown.js */
'use strict';
const fs = require('fs');
const os = require('os');
const path = require('path');
const {cekRumus} = require('./bangun.js');
const {bacaBab, KOTAK_BARU} = require('./markdown.js');

const CEK = 'T\n\n- [x] a\n- [ ] b\n\nPetunjuk: x\nPembahasan: y';
const kotak = (jenis, isi) => `:::${jenis}\n${isi}\n:::`;

// [naskah, potongan yang harus ada di JSON hasilnya]
const BENAR = [
  ['Ini **tebal**, *miring*, `a<b`, H<sub>2</sub>O, dan 5 \\* 3.', '<b>tebal</b>, <i>miring</i>, <code>a&lt;b</code>, H<sub>2</sub>O, dan 5 * 3.'],
  ['Luasnya 5 cm² dan percepatannya 3 m/s².', 'Luasnya 5&nbsp;cm² dan percepatannya 3&nbsp;m/s².'],
  ['Massanya $9,1 \\times 10^{-3}$ kg.', '\\(9{,}1 \\times 10^{-3}\\) kg.'],
  ['$a < b$', '\\(a &lt; b\\)'],
  ['$$\na = 1\n$$\nLanjut.', '\\[a = 1\\]\n<p>Lanjut.</p>'],
  ['- satu\n- dua\n  $$y = 2$$\n  - dalam', '<ul><li>satu</li><li>dua\\[y = 2\\]<ul><li>dalam</li></ul></li></ul>'],
  ['3. tiga\n4. empat', '<ol start="3"><li>tiga</li>'],
  ['| a | b |\n|:--:|--:|\n| $|x|$ | 1 \\| 2 |', '<td class="tengah">\\(|x|\\)</td><td class="kanan">1 | 2</td>'],
  ['## Luas $x^2$', '{"type":"h","text":"Luas \\(x^2\\)"}'],
  ['![Segitiga](gambar/a.svg "Sisi $x$"){320 asli}', '{"type":"image","src":"gambar/a.svg","alt":"Segitiga","caption":"Sisi \\(x\\)","width":320,"asli":true}'],
  ['Lihat [b](#b) atau [c](/Lain/Bab#c).', 'href="bab.html?bab=Uji%2FBab&amp;p=b"'],
  ['<!-- catatan\ndua baris -->\nIsi.', '[{"type":"text","html":"<p>Isi.</p>"}]'],
  [':::rumus Luas\n$$L = s^2$$\n| Lambang | Arti |\n|---|---|\n| $s$ | sisi |\n:::', '{"type":"callout","variant":"rumus","title":"Luas","html":"\\[L = s^2\\]\n<table class="var-table">'],
  [kotak('contoh', 'Soal?\n\n1. Langkah:\n   $$1 + 1 = 2$$\n2. Selesai.\n\nJawaban: $2$'), '"steps":["Langkah:\\[1 + 1 = 2\\]","Selesai."],"answer":"\\(2\\)"'],
  [kotak('cek', CEK), '{"type":"check","question":"<p>T</p>","options":{"A":"a","B":"b"},"answer":"A","hint":"x","explanation":"y"}'],
  [':::alur Urutan\nMulai\n**Penting**\n- cabang\n:::', '{"type":"alur","title":"Urutan","items":[{"html":"Mulai"},{"html":"Penting","penting":true}],"cabang":["cabang"]}'],
  [':::sim sim/x.html 520 Judul\nCoba geser.\n:::', '{"type":"sim","src":"sim/x.html","title":"Judul","height":520,"caption":"Coba geser."}'],
  [':::video https://youtu.be/dQw4w9WgXcQ?t=30 Judul\nKanal: K\n:::', '{"type":"video","youtube":"dQw4w9WgXcQ","title":"Judul","channel":"K","start":30}'],
  [':::rangkuman Isi Bab\nPembuka.\n### Satu\n$$a$$\n### Dua\n- x\n:::', '<div class="cs-box"><h4>Dua</h4><ul><li>x</li></ul></div>'],
  [':::kuis\nAyo.\n:::', '{"type":"kuis","text":"Ayo."}'],
];

// [apa yang salah, naskah, potongan pesan galatnya]
const SALAH = [
  ['uang memakai $', 'Harganya $5 saja.', 'tidak punya pasangan'], ['uang memakai \\$', 'Harganya \\$5.', 'dolar AS'], ['spasi di dalam $', 'Nilai $ x $ itu.', '$'],
  ['tebal belum ditutup', 'Ini **tebal saja.', '**'], ['bintang biasa', 'Luas 5 * 3 cm.', '\\*'], ['rumus gagal', 'Ini $\\frac{1}{2$ ya', 'rumus'], ['rumus gagal di tengah', '$$\\fracc{1}{2}$$', 'rumus gagal'],
  ['persen di rumus', 'Naik $5%$ ya.', '\\%'], ['$$ belum ditutup', '$$a = 1\n\nlanjut', 'belum ditutup'], ['pangkat di luar $', 'Nilai x² ya.', 'luar $'], ['persamaan di luar $', 'Jadi v = 10 m/s.', 'luar $'], ['kali di luar $', 'Ada 3 × 4.', 'luar $'],
  ['kotak belum ditutup', ':::info\nisi\n\nlagi', 'belum ditutup'], ['kotak tidak dikenal', ':::ingat\nisi\n:::', 'tidak dikenal'], ['penutup tanpa pembuka', 'a\n\n:::', 'pembuka'], ['kotak bersarang', ':::info\nisi\n:::tips\nx\n:::\n:::', 'belum ditutup'], ['kotak kosong', ':::info\n:::', 'kosong'], ['subjudul di kotak', ':::info\n## x\n:::', 'subjudul'],
  ['tag HTML', 'Ini <div>x</div>', 'tidak didukung'], ['tautan HTML', 'x <a href="javascript:1">y</a>', 'tidak didukung'], ['komentar belum ditutup', '<!-- a', 'tidak ditutup'], ['judul #', '# Judul', '##'], ['daftar tidak menjorok', '- a\nlanjutan', 'menjorok'],
  ['gambar hilang', '![a](gambar/tidak.svg)', 'tidak ditemukan'], ['gambar tanpa penjelasan', '![](gambar/a.svg)', 'penjelasan'], ['gambar di luar bab', '![x](../a.svg)', 'luar folder'], ['gambar di dalam kalimat', 'Lihat ![x](gambar/a.svg) ini', 'baris sendiri'], ['gambar di kotak', kotak('info', '![x](gambar/a.svg)'), 'gambar'],
  ['kolom tabel kurang', '| a | b |\n|---|---|\n| 1 |', 'kolom'], ['tabel tanpa garis', '| a | b |\n| 1 | 2 |', 'baris judul'], ['tautan hilang', 'Lihat [x](#tidak-ada).', 'tidak ditemukan'], ['tautan bab hilang', 'Lihat [x](/Lain/Bab#x).', 'tidak ditemukan'],
  ['contoh tanpa langkah', kotak('contoh', 'Soal\n\nJawaban: 1'), 'langkah'], ['contoh tanpa jawaban', kotak('contoh', 'Soal\n\n1. a'), 'Jawaban'], ['contoh tanpa soal', kotak('contoh', '1. a\n\nJawaban: 1'), 'soal'],
  ['cek tanpa kunci', kotak('cek', CEK.replace('[x]', '[ ]')), 'belum ada pilihan benar'], ['cek dua kunci', kotak('cek', CEK.replace('[ ]', '[x]')), 'satu pilihan benar'], ['cek tanpa petunjuk', kotak('cek', CEK.replace('Petunjuk: x\n', '')), 'Petunjuk'], ['pilihan kembar', kotak('cek', CEK.replace('] b', '] a')), 'sama'], ['pilihan tanpa kotak', kotak('cek', CEK.replace('[ ] ', '')), 'pilihan ditulis'],
  ['sim tanpa tinggi', ':::sim sim/x.html Judul\nx\n:::', 'tinggi'], ['sim hilang', ':::sim sim/y.html 500 Judul\nx\n:::', 'tidak ditemukan'], ['video salah', ':::video abc Judul\n:::', 'video ditulis'], ['alur satu langkah', ':::alur J\nsatu\n:::', 'dua langkah'], ['alur tanpa judul', ':::alur\na\nb\n:::', 'judul'],
];

/* Kotak gaya baru, hanya di pelajaran yang punya "pola:". Setiap kotak wajib punya paling sedikit satu uji benar dan satu uji salah.
   [kotak, apa yang diuji, naskahnya, potongan hasil atau pesan galat] */
const SVG = '<svg viewBox=\"0 0 360 120\" aria-label=\"Balok\"><path d=\"M0 0\"/></svg>';
const PANEL = '### 1600 · Pisa\ngambar: gambar/a.png Menara\nIa mengukur.\n### 1687 · London\ngambar: gambar/a.png Buku\nBukunya terbit.\n';
const TEBAK = 'Mana yang lebih dulu?\n- Batu\n- * Sama saja\nterbukti: Benar, sama.\nmeleset: Keduanya sama.';
const LAB = 'alt: Gambar simulasi\nPutar bolanya.\nmisi: penuh | Buat $x = 2$\n### Hasil\nBola berputar.';
const TAHAP = '### Satu\nSoal satu.\n1. $1 + 1 = 2$\n### Dua\nSoal dua.\n1. Hasilnya [[4|empat]] meter.\n### Tiga\nSoal tiga.\njawab: 2,5\nsatuan: m\nkeliru: 5 | Bagi dua dulu.\nbahas: Hasilnya $2,5$ m.';
const BENAR_BARU = [
  ['tanya', 'teks', kotak('tanya', 'Ke mana $x$ pergi?'), '{"type":"tanya","html":"<p>Ke mana \\(x\\) pergi?</p>"}'],
  ['tebak', 'satu pilihan benar', kotak('tebak jatuh', TEBAK), '{"type":"tebak","id":"jatuh","question":"<p>Mana yang lebih dulu?</p>","options":["Batu","Sama saja"],"benar":1,"terbukti":"Benar, sama.","meleset":"Keduanya sama."}'],
  ['cerita', 'panel dan sumber', kotak('cerita', PANEL + '### Sumber\nSumber: [Arsip](https://contoh.id/a).'), '{"judul":"1600 · Pisa","src":"gambar/a.png","alt":"Menara","ukuran":[3,2],"html":"<p>Ia mengukur.</p>"}'],
  ['lab', 'misi dan hasil', kotak('lab bola gambar/a.png Bola berputar', LAB), '"misi":[{"k":"penuh","t":"Buat \\(x = 2\\)"}],"hasil":"<p>Bola berputar.</p>"}'],
  ['alat', 'keterangan dan misi', kotak('alat timbang Timbangan', 'Geser bebannya.\nmisi: imbang | Buat seimbang'), '{"type":"alat","nama":"timbang","title":"Timbangan","caption":"<p>Geser bebannya.</p>","misi":[{"k":"imbang","t":"Buat seimbang"}]}'],
  ['sim', 'misi', kotak('sim sim/x.html 520 Judul', 'Coba geser.\nmisi: jauh | Buat jaraknya 10 m'), '{"type":"sim","nama":"x","src":"sim/x.html","title":"Judul","height":520,"caption":"Coba geser.","misi":[{"k":"jauh","t":"Buat jaraknya 10&nbsp;m"}]}'],
  ['nyata', 'ikon dan gambar', kotak('nyata', '### Sepeda\nikon: roda\nRemnya bergesek.\n### Menara\ngambar: gambar/a.png Menara miring\nMiring.'), '{"judul":"Sepeda","ikon":"roda","html":"<p>Remnya bergesek.</p>"}'],
  ['bertahap', 'tiga tahap', kotak('bertahap', TAHAP), '"jawab":"2,5","satuan":"m","keliru":[{"jawab":"5","html":"Bagi dua dulu."}],"bahas":"Hasilnya \\(2{,}5\\) m."}'],
  ['jebakan', 'salah dan benar', kotak('jebakan', '### Massa bukan berat\nsalah: berat 5 kg\nbenar: massa 5 kg\nBerat diukur dalam newton.'), '{"judul":"Massa bukan berat","salah":"berat 5&nbsp;kg","benar":"massa 5&nbsp;kg","html":"<p>Berat diukur dalam newton.</p>"}'],
  ['sisi', 'dua tab', kotak('sisi', '### Dari samping\ngambar: gambar/b.svg\nTampak datar.\n### Dari atas\nTampak bulat.'), '{"judul":"Dari atas","html":"<p>Tampak bulat.</p>"}'],
  ['svg', 'keterangan', kotak('svg gambar/b.svg', 'Balok *diam*.'), '"caption":"Balok <i>diam</i>."}'],
  ['svg', 'latar', kotak('svg gambar/b.svg', 'latar: gambar/latar.png\nBalok.'), '"src":"gambar/latar.png","ukuran":[720,240],"caption":"Balok."}'],
];
const SALAH_BARU = [
  ['tanya', 'kosong', kotak('tanya', ''), 'kosong'],
  ['tebak', 'tanpa pilihan benar', kotak('tebak jatuh', TEBAK.replace('* ', '')), 'tepat satu pilihan'], ['tebak', 'tanpa nama', kotak('tebak', TEBAK), 'nama tebakan'],
  ['cerita', 'tanpa sumber', kotak('cerita', PANEL + '### 1700 · Roma\ngambar: gambar/a.png Kota\nSelesai.'), 'Sumber'], ['cerita', 'sumber tanpa tautan', kotak('cerita', PANEL + '### Sumber\nBuku lama.'), 'tautan'],
  ['lab', 'tanpa misi', kotak('lab bola gambar/a.png Bola', LAB.replace(/misi.*\n/, '')), 'misi'], ['lab', 'tanpa hasil', kotak('lab bola gambar/a.png Bola', LAB.replace(/### Hasil[^]*/, '')), 'Hasil'],
  ['alat', 'tidak ada di skripnya', kotak('alat neraca Neraca', 'Geser.'), "Alat.buat('neraca'"],
  ['sim', 'misi tanpa kunci', kotak('sim sim/x.html 520 Judul', 'Coba geser.\nmisi: Buat jaraknya 10 m'), 'misi'],
  ['nyata', 'tanpa ikon atau gambar', kotak('nyata', '### Sepeda\nRemnya bergesek.'), 'ikon'], ['nyata', 'ikon tidak ada', kotak('nyata', '### Sepeda\nikon: tidak-ada\nx'), 'ikon tidak ada'],
  ['bertahap', 'dua tahap saja', kotak('bertahap', TAHAP.replace(/### Dua[^]*(?=### Tiga)/, '')), 'tiga'], ['bertahap', 'tahap kedua tanpa rumpang', kotak('bertahap', TAHAP.replace('[[4|empat]]', '4')), 'rumpang'],
  ['jebakan', 'tanpa yang benar', kotak('jebakan', '### Massa\nsalah: berat 5 kg'), 'benar'],
  ['sisi', 'satu tab', kotak('sisi', '### Dari samping\nTampak datar.'), 'dua'],
  ['svg', 'berisi skrip', kotak('svg gambar/jahat.svg', ''), 'skrip'], ['svg', 'tidak ada', kotak('svg gambar/tidak.svg', ''), 'tidak ditemukan'], ['svg', 'latar tidak sebanding', kotak('svg gambar/b.svg', 'latar: gambar/a.png'), 'tidak sebanding'],
];

(async () => {
  const f = fs.mkdtempSync(path.join(os.tmpdir(), 'uji-markdown-')), opsi = {rumus: cekRumus, adaPelajaran: (bab, p) => bab === 'Lain/Bab' && p === 'c'};
  const tulis = (nama, isi) => { fs.mkdirSync(path.dirname(path.join(f, nama)), {recursive: true}); fs.writeFileSync(path.join(f, nama), isi); };
  const baca = isi => { tulis('01-a.md', `---\njudul: A\n---\n${isi}\n`); return bacaBab(f, 'Uji/Bab', opsi); };
  let gagal = 0, banyak = BENAR.length + SALAH.length + 1;
  const lapor = (benar, teks) => { if(!benar){ gagal++; console.log('✗ ' + teks); } };
  try {
    tulis('bab.md', '---\njudul: Uji\nringkasan: Uji.\nstatus: draf\n---\n'); tulis('02-b.md', '---\njudul: B\n---\nIsi.\n'); tulis('gambar/a.svg', '<svg/>'); tulis('sim/x.html', 'x');
    for(const [isi, harap] of BENAR){
      const {data, galat} = baca(isi), hasil = JSON.stringify(data.lessons[0].blocks).replace(/\\(["\\])/g, '$1').replace(/\\n/g, '\n');
      lapor(!galat.length && hasil.includes(harap), `${isi}\n    hasil: ${galat.map(g => g.pesan).join('; ') || hasil}`);
    }
    for(const [apa, isi, pesan] of SALAH){
      const {galat} = baca(isi);
      lapor(galat.some(g => g.no >= 4 && g.pesan.includes(pesan)), `${apa}: ${galat.map(g => g.no + ' ' + g.pesan).join('; ') || 'tidak ditolak'}`);
    }
    // kotak gaya baru
    tulis('gambar/b.svg', SVG); tulis('gambar/jahat.svg', SVG.replace('<path', '<script>x</script><path')); tulis('alat/ukur.js', "buat('timbang', isi => {});");
    const png = Buffer.alloc(24); png.writeUInt32BE(3, 16); png.writeUInt32BE(2, 20); fs.writeFileSync(path.join(f, 'gambar/a.png'), png); png.writeUInt32BE(720, 16); png.writeUInt32BE(240, 20); fs.writeFileSync(path.join(f, 'gambar/latar.png'), png);
    opsi.adaIkon = nama => nama === 'roda';
    const bagian = '## Masalah | Kenapa?\n', bacaBaru = (isi, kepala = '') => { tulis('01-a.md', `---\njudul: A\nringkas: Pendek.\npola: sains\nskrip: ukur\n${kepala}---\n${isi}\n`); return bacaBab(f, 'Uji/Bab', opsi); };
    for(const [nama, apa, isi, harap] of BENAR_BARU){
      const {data, galat} = bacaBaru(bagian + isi), hasil = JSON.stringify((data.lessons[0] || {}).blocks || []).replace(/\\(["\\])/g, '$1').replace(/\\n/g, '\n');
      lapor(!galat.length && hasil.includes(harap), `${nama}, ${apa}\n    hasil: ${galat.map(g => g.pesan).join('; ') || hasil}`);
    }
    for(const [nama, apa, isi, pesan] of SALAH_BARU){
      const {galat} = bacaBaru(bagian + isi);
      lapor(galat.some(g => g.no >= 8 && g.pesan.includes(pesan)), `${nama}, ${apa}: ${galat.map(g => g.no + ' ' + g.pesan).join('; ') || 'tidak ditolak'}`);
    }
    for(const nama of KOTAK_BARU) lapor(BENAR_BARU.some(x => x[0] === nama) && SALAH_BARU.some(x => x[0] === nama), `kotak ${nama} belum punya uji benar dan uji salah`);
    // kepala naskah, bagian, dan alamat lama
    const lama = bacaBaru(bagian + 'Isi.\n\n## Cek | Sudah paham?\nIsi.', 'lama: dulu, dulu-sekali\n');
    lapor(!lama.galat.length && JSON.stringify(lama.data.lessons[0]).includes('"ringkas":"Pendek.","pola":"sains","skrip":"ukur","lama":["dulu","dulu-sekali"],"blocks":[{"type":"bagian","nama":"Masalah","ikon":"kaca-pembesar","judul":"Kenapa?"}'), 'kepala gaya baru: ' + JSON.stringify(lama));
    const KEPALA_SALAH = [
      ['bagian tidak dikenal', bacaBaru('## Pembuka | X\nIsi.'), 'tidak ada di pola'], ['urutan bagian', bacaBaru('## Cek | X\nIsi.\n\n## Masalah | Y\nIsi.'), 'harus sebelum'], ['tanpa bagian', bacaBaru('Isi.'), 'diawali bagian'],
      ['kotak baru tanpa pola', baca(kotak('tanya', 'Apa?')), 'pola:'], ['alamat lama masih dipakai', bacaBaru(bagian + 'Isi.', 'lama: b\n'), 'masih dipakai'],
    ];
    for(const [apa, {galat}, pesan] of KEPALA_SALAH) lapor(galat.some(g => g.pesan.includes(pesan)), `${apa}: ${galat.map(g => g.no + ' ' + g.pesan).join('; ') || 'tidak ditolak'}`);
    banyak += BENAR_BARU.length + SALAH_BARU.length + KOTAK_BARU.length + 1 + KEPALA_SALAH.length;

    const dua = baca('Ini **a\n\nItu $b\n\nBenar.').galat;      // semua kesalahan terlihat sekaligus
    lapor(dua.length === 2 && dua[0].no === 4 && dua[1].no === 6, `dua kesalahan: ${JSON.stringify(dua)}`);
  } finally { fs.rmSync(f, {recursive: true, force: true}); }
  console.log(`${banyak} uji, ${gagal ? gagal + ' gagal' : 'semua lolos'}.`);
  process.exit(gagal ? 1 : 0);
})();
