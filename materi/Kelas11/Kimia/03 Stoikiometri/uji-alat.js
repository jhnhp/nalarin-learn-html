/* Cara menyelesaikan misi tiap alat, dijalankan contoh/uji/cek.js. */
const koefisien = (...v) => v.map((n, i) => `for (let i = 1; i < ${n}; i++) $$('button[aria-label^="Tambah"]')[${i}].click();`).join('');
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
};
