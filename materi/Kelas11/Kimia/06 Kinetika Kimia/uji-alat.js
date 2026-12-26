/* Cara menyelesaikan misi tiap alat, dijalankan contoh/uji/cek.js. */
module.exports = {
  'teori-tumbukan-dan-energi-aktivasi': {
    tumbuk: `geser(1, 9); tombol('Tumbukkan'); await tunggu(2100); await harap('cepat, O di depan', 'cepat'); geser(0, 0); geser(1, 4); tombol('Tumbukkan'); await tunggu(2700); await harap('arah tepat, lambat', 'pelan'); geser(1, 9); tombol('Tumbukkan'); await tunggu(2600); await harap('arah tepat, cepat', 'jadi'); tombol('100'); await tunggu(2400); await harap('100 acak', 'acak');`,
    pilah: `const b = $$('.alat-isi button').filter(x => x.querySelector('svg')); b[0].click(); b[4].click(); tombol('Periksa'); await harap('dua yang efektif', 'semua');`,
  },
  'energi-aktivasi': {
    lintas: `geser(0, 100); tombol('Tumbukkan'); await tunggu(5200); await harap('100 kurang', 'gagal'); geser(0, 132); tombol('Tumbukkan'); await tunggu(5200); await harap('132 pas', 'pas'); $$('.segmen button')[1].click(); geser(0, 358); tombol('Tumbukkan'); await tunggu(5200); await harap('358 balik', 'balik');`,
    ukur: `const b = $$('.segmen button'); b[2].click(); b[6].click(); await harap('energi aktivasi', 'ea'); b[1].click(); b[7].click(); await harap('entalpi B', 'dh'); b[4].click(); b[6].click(); await harap('balik', 'balik');`,
  },
  'konsep-laju-reaksi': {
    suntik: `akar.scrollIntoView(); tombol('Mulai'); for(let i = 0; i < 40 && !/mL : /.test(akar.textContent); i++) await tunggu(500); await harap('selesai', 'jalan'); geser(1, 30); await harap('30 detik pertama', 'cepat'); geser(1, 210); geser(0, 150); await harap('mendatar', 'nol');`,
  },
  'laju-dan-koefisien': {
    kotak: `akar.scrollIntoView(); tombol('Mulai'); for(let i = 0; i < 40 && !/habis bersamaan/.test(akar.textContent); i++) await tunggu(500); await harap('habis', 'habis'); geser(0, 5); await harap('10 NH3', 'sepuluh'); tombol('2 reaksi'); geser(0, 1); await harap('6 H2', 'enam');`,
  },
};
