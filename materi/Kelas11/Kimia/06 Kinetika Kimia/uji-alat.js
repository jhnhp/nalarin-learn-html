/* Cara menyelesaikan misi tiap alat, dijalankan contoh/uji/cek.js. */
module.exports = {
  'teori-tumbukan-dan-energi-aktivasi': {
    tumbuk: `geser(1, 9); tombol('Tumbukkan'); await tunggu(2100); await harap('cepat, O di depan', 'cepat'); geser(0, 0); geser(1, 4); tombol('Tumbukkan'); await tunggu(2700); await harap('arah tepat, lambat', 'pelan'); geser(1, 9); tombol('Tumbukkan'); await tunggu(2600); await harap('arah tepat, cepat', 'jadi'); tombol('100'); await tunggu(2400); await harap('100 acak', 'acak');`,
    pilah: `const b = $$('.alat-isi button').filter(x => x.querySelector('svg')); b[0].click(); b[4].click(); tombol('Periksa'); await harap('dua yang efektif', 'semua');`,
  },
};
