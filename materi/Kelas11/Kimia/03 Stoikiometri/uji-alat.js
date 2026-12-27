/* Cara menyelesaikan misi tiap alat, dijalankan contoh/uji/cek.js. */
const koefisien = (...v) => v.map((n, i) => `for (let i = 1; i < ${n}; i++) $$('button[aria-label^="Tambah"]')[${i}].click();`).join('');
const pasang = (...b) => b.map(g => `$$('button').find(x => x.textContent === '${g} g' && x.getAttribute('aria-pressed') === 'false').click();`).join('');
module.exports = {
  'resep-sebuah-reaksi': {
    resep: `geser(0, 2.5); await harap('2,5 resep', 'pesanan'); tombol('Air'); geser(0, 4); await harap('8 molekul air', 'air'); tombol('Amonia'); geser(0, 5); await harap('15 hidrogen', 'amonia');`,
  },
  'menyetarakan-persamaan-reaksi': {
    jungkat: `${koefisien(1, 5, 3, 4)} await harap('propana 1, 5, 3, 4', 'elpiji'); tombol('Spiritus'); ${koefisien(2, 3, 2, 4)} await harap('metanol 2, 3, 2, 4', 'spiritus'); tombol('Penjernih'); ${koefisien(1, 3, 2, 3)} await harap('tawas 1, 3, 2, 3', 'tawas');`,
  },
  'konsep-mol-avogadro': {
    tangga: `geser(0, 9); await harap('satu miliar butir', 'kamar'); geser(0, 14); await harap('10 pangkat 14', 'monas'); geser(0, 24); await harap('satu mol', 'mol');`,
  },
  'massa-molar-konversi-gram': {
    satumol: `${pasang(10, 5, 2, 1)} await harap('18 g', 'air'); tombol('2 mol garam'); ${pasang(100, 10, 5, 2)} await harap('117 g', 'garam'); tombol('½ mol gula'); ${pasang(100, 50, 20, 1)} await harap('171 g', 'gula');`,
  },
  'volume-molar-gas': {
    gas: `geser(0, 1); geser(1, 0); await harap('22,4 L', 'stp'); await tunggu(600); tombol('Karbon'); await harap('ganti gas', 'jenis'); geser(1, 25); await harap('25 derajat', 'ruang');`,
  },
  'jembatan-mol': {
    jembatan: `const jalan = async (...L) => { for (const t of L) { tombol(t); await tunggu(900); } }; await jalan('÷ massa', '× 6,02'); await harap('9 g air', 'sendok'); tombol('Soal'); await jalan('÷ 22,4', '× massa'); tombol('Soal'); await jalan('÷ 6,02', '× 22,4'); tombol('Soal'); await jalan('÷ massa', '× 22,4'); await harap('keempat soal', 'semua', 'mulus');`,
  },
  'rumus-empiris-dan-molekul': {
    kelompok: `geser(0, 2); await tunggu(600); tombol('Benzena'); geser(0, 6); await harap('enam kelompok', 'benzena', 'kembar'); tombol('Vitamin'); geser(0, 2); await harap('dua kelompok', 'vitamin');`,
  },
  'komposisi-persen-unsur': {
    pupuk: `geser(0, 45); await harap('45 kg urea', 'urea'); tombol('ZA'); geser(0, 99); await harap('99 kg ZA', 'za'); tombol('Belerang'); geser(0, 66); await harap('16 kg belerang', 'belerang');`,
  },
  'rumus-empiris-dari-persen': {
    krus: `const bakar = async (...L) => { for (const g of L) { geser(0, g); tombol('Bakar'); await tunggu(1500); } }; await bakar(2, 6); await harap('MgO', 'magnesium'); tombol('Aluminium'); await bakar(2, 7); ${koefisien(2, 3)} await harap('Al2O3', 'aluminium'); tombol('Tembaga'); await bakar(3, 8); ${koefisien(2, 1)} await harap('Cu2O', 'tembaga');`,
  },
  'rumus-molekul-dari-massa-molar': {
    spektrum: `tombol('+ Tambah'); await harap('dua kelompok', 'cuka'); tombol('Yoghurt'); tombol('+ Tambah'); tombol('+ Tambah'); await harap('tiga kelompok', 'yoghurt'); tombol('Bayam'); tombol('+ Tambah'); await harap('dua kali 45', 'bayam');`,
  },
  'rumus-air-kristal-hidrat': {
    terusi: `const panas = async () => { for (let i = 0; i < 5; i++) { tombol('Panaskan'); await tunggu(900); } }; await panas(); ${koefisien(5)} await harap('lima air', 'terusi'); tombol('Garam Inggris'); await panas(); ${koefisien(7)} await harap('tujuh air', 'inggris'); tombol('Gips'); await panas(); ${koefisien(2)} await harap('dua air', 'gips');`,
  },
};
