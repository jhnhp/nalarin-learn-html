/* Cara menyelesaikan misi tiap alat, dijalankan contoh/uji/cek.js. */
module.exports = {
  'sistem-lingkungan-entalpi': {
    botol: `const pilih = (a, b) => $$('.segmen')[a].children[b].click(), coba = async (t, k) => { tombol('Masukkan soda kue'); await tunggu(7000); await harap(t, k); }; await coba('mulut terbuka', 'ringan'); pilih(0, 1); await coba('ditutup rapat', 'hangat'); pilih(1, 1); await coba('termos ideal', 'diam');`,
  },
  'reaksi-eksoterm-dan-endoterm': {
    larut: `const pilih = i => $$('.segmen')[0].children[i].click(), coba = async (t, k) => { tombol('Larutkan'); await tunggu(4000); await harap(t, k); }; pilih(1); await coba('melepas', 'panas'); pilih(4); tombol('Larutkan'); await tunggu(4000); geser(0, 15); pilih(3); await coba('menyerap', 'beku'); await harap('menyerap', 'dingin');`,
  },
  'energi-dalam-kalor-dan-kerja': {
    rekening: `const pilih = async i => { $$('[aria-pressed]')[i].click(); await tunggu(1300); }; await pilih(3); await harap('+60 J', 'naik'); await pilih(3); await pilih(1); await pilih(2); await harap('−90 J', 'turun'); await pilih(0); await harap('= 0 J', 'tetap');`,
  },
  'entalpi-dan-perubahan-entalpi': {
    tingkat: `const atur = async (r, p) => { geser(0, r); geser(1, p); await tunggu(700); }; await atur(300, 150); await harap('turun 150 kJ', 'ekso'); await atur(300, 400); await harap('naik 100 kJ', 'endo'); await atur(450, 300); await harap('turun 150 kJ', 'sama');`,
  },
  'persamaan-termokimia-dan-kondisi-standar': {
    persamaan: `const pilih = async (a, b) => { $$('.segmen')[a].children[b].click(); await tunggu(700); }; await pilih(0, 0); await harap('−46 kJ', 'separuh'); await pilih(0, 3); await harap('−276 kJ', 'besar'); await pilih(0, 2); await pilih(1, 1); await harap('+184 kJ', 'balik');`,
  },
  'kalorimetri-perhitungan-entalpi': {
    kalorimeter: `const coba = async (w, m) => { $$('.segmen')[0].children[w].click(); geser(0, m); tombol('Mulai'); await tunggu(3800); }; await coba(0, 100); await harap('4.536 J', 'luput'); await coba(2, 200); await harap('5.880 J', 'tepat'); await coba(1, 50); await harap('× 24,5', 'panas');`,
  },
  'menghitung-entalpi-per-mol': {
    netral: `const coba = async (a, b) => { geser(0, a); geser(1, b); tombol('Campurkan'); await tunggu(3800); }; await coba(50, 100); await harap('Sisa 0,1 mol NaOH', 'sisa'); await coba(100, 100); await harap('11.424 J', 'panas'); await harap('−57,1', 'sama');`,
  },
  'kalorimeter-bom': {
    bom: `const coba = async (z, m) => { $$('.segmen')[0].children[z].click(); geser(0, m); tombol('Bakar'); await tunggu(4900); }; await coba(0, 1); await harap('8,0 kJ/°C', 'kalibrasi'); await coba(1, 1); await coba(3, 1.5); await harap('59,3 kJ', 'tinggi'); await harap('39,5 kJ', 'banding');`,
  },
};
