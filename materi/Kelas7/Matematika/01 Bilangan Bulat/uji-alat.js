// Langkah untuk menyelesaikan misi setiap alat, dijalankan contoh/uji/cek.js
const KARTU = `const kartu = n => [...akar.querySelectorAll('[data-k]')].find(e => e.getAttribute('aria-label') === 'Ambil kartu ' + n).dispatchEvent(new MouseEvent('click', {bubbles: true}));`;
module.exports = {
  'konsep-bilangan-bulat': {acuan: `
    geser(0, -3); await harap('sungai −3', 'sungai');
    tombol('Lift'); geser(0, 2); await harap('lift 2', 'lift');
    tombol('Termometer'); geser(0, -4); await harap('termometer −4', 'beku');`},
  'garis-bilangan-nilai-mutlak': {jalan: `
    geser(0, -8); geser(1, 3); await harap('−8 dan 3', 'kecil');
    geser(0, -5); geser(1, 5); await harap('−5 dan 5', 'lawan');
    geser(0, -4); await harap('−4 dan 5', 'antara');`},
  'penjumlahan-bilangan-bulat': {lompat: `
    tombol('B dulu'); await harap('urutan ditukar', 'tukar');
    tombol('A dulu'); geser(0, 3); geser(1, -5); await harap('3 + (−5)', 'kiri');
    geser(1, -3); await harap('3 + (−3)', 'nol');`, keping: `
    tombol('Mulai lagi'); for(let i = 0; i < 3; i++) tombol('Tambah +1'); for(let i = 0; i < 8; i++) tombol('Tambah −1');
    for(let i = 0; i < 3; i++){ tombol('Hilangkan satu pasangan'); await tunggu(700); } await harap('3 + (−8)', 'campur');
    tombol('Mulai lagi'); for(let i = 0; i < 3; i++) tombol('Tambah +1'); for(let i = 0; i < 5; i++) tombol('Tambah −1'); await harap('3 dan 5 keping', 'delapan');`},
  'pengurangan-bilangan-bulat': {kartu: `${KARTU}
    kartu('−4'); await harap('kartu −4 diambil', 'ambil');
    tombol('Mulai lagi'); tombol('Taruh 4'); await harap('dari awal, kartu 4 ditaruh', 'sama');
    tombol('Mulai lagi'); tombol('Taruh 2'); await tunggu(700); kartu('2'); await tunggu(700); tombol('Taruh −2'); await harap('ambil 2 dan taruh −2', 'turun');`},
  'perkalian-aturan-tanda': {tandon: `
    geser(1, -3); await harap('turun 2 cm, 3 menit yang lalu', 'lalu');
    geser(0, -3); geser(1, 4); await tunggu(600); if(misi().includes('dua')) L.push('misi dua tercatat dengan satu cara');
    geser(0, 3); geser(1, -4); await harap('dua cara ke −12', 'dua');`},
  'pembagian-bilangan-bulat': {kotak: `
    geser(0, 17); geser(1, 5); await harap('17 : 5', 'sisa');
    geser(0, 18); for(const n of [2, 3, 6]){ geser(1, n); await tunggu(500); } await harap('18 dibagi 2, 3, dan 6', 'habis');
    geser(1, 0); for(let i = 0; i < 6; i++) tombol('Tambah satu kotak lagi'); await harap('isi 0', 'nol');`},
  'sifat-operasi-hitung': {belah: `
    geser(0, 7); geser(1, 13); geser(2, 10); await harap('7 × 13 = 7 × 10 + 7 × 3', 'puluh');
    tombol('Digenapkan ke 20'); geser(0, 6); geser(1, 19); await harap('6 × 19 = 6 × 20 − 6', 'genap');`},
  'operasi-hitung-campuran': {urut: `
    const kerja = async (soal, ...urutan) => { tombol(soal); for(const u of urutan){ const p = $$('[aria-label="Kerjakan ' + u + '"]')[0]; if(!p) return L.push('soal ' + soal + ': tidak ada ' + u); p.click(); await tunggu(80); } };
    await kerja('1', 'penjumlahan'); if(!$$('[aria-label="Kerjakan penjumlahan"]').length) L.push('penjumlahan boleh mendahului perkalian');
    await kerja('1', 'perkalian', 'penjumlahan'); await kerja('2', 'penjumlahan', 'perkalian'); await kerja('3', 'pembagian', 'perkalian'); await harap('soal 1 sampai 3', 'tiga');
    await kerja('4', 'pengurangan', 'penjumlahan'); await kerja('5', 'pangkat', 'perkalian', 'penjumlahan'); await kerja('6', 'pangkat'); $$('[aria-label="Kerjakan pengurangan"]')[1].click(); await tunggu(80);
    for(const u of ['perkalian', 'pengurangan']){ $$('[aria-label="Kerjakan ' + u + '"]')[0].click(); await tunggu(80); } await harap('keenam soal', 'semua');`},
  'faktor-kelipatan-prima': {susun: `
    geser(0, 24); for(const r of [1, 2, 3, 4]){ geser(1, r); await tunggu(450); } await harap('semua susunan 24', 'semua');
    geser(0, 29); for(let r = 1; r <= 5; r++){ geser(1, r); await tunggu(450); } await harap('29', 'prima');
    geser(0, 25); geser(1, 5); await harap('5 × 5', 'persegi');`, pohon: `
    for(const p of [2, 2, 3]){ tombol('Bagi ' + p); await tunggu(700); } await harap('60', 'tamat');
    tombol('Ulangi'); for(const p of [5, 3, 2]){ tombol('Bagi ' + p); await tunggu(700); } await harap('60 dengan urutan lain', 'beda');`},
  'fpb-dan-kpk': {ubin: `
    for(const i of [0, 2, 3]){ geser(0, i); await tunggu(500); } await harap('10, 20, dan 30 cm', 'tiga');
    geser(0, 7); await harap('60 cm', 'besar');`, irisan: `
    const sama = async () => { for(let i = 0; i < 6; i++){ const a = [...akar.querySelectorAll('[data-s="0"]')], c = [...akar.querySelectorAll('[data-s="1"]')].map(e => e.getAttribute('aria-label').split(' ')[1]), e = a.find(x => c.includes(x.getAttribute('aria-label').split(' ')[1])); if(!e) break; e.dispatchEvent(new MouseEvent('click', {bubbles: true})); await tunggu(900); } tombol('Tidak ada lagi yang sama'); };
    await sama(); await harap('20 dan 30', 'satu');
    tombol('24 dan 90'); await sama(); tombol('28 dan 45'); await sama(); await harap('28 dan 45', 'kosong'); await harap('ketiganya', 'semua');`},
  'penerapan-soal-cerita': {kalender: `
    geser(0, 3); geser(1, 5); await harap('3 dan 5 hari', 'lima');
    geser(0, 2); geser(1, 6); await harap('2 dan 6 hari', 'seling');
    geser(0, 7); geser(1, 8); await harap('7 dan 8 hari', 'lama');`, pilah: `
    const jawab = ['FPB', 'KPK', 'FPB', 'KPK', 'KPK', 'FPB'];
    for(let i = 0; i < 6; i++){ tombol('Pakai ' + jawab[i]); await tunggu(100); if(i < 5){ tombol('Cerita berikutnya'); await tunggu(100); } } await harap('keenam cerita', 'semua');`}
};
