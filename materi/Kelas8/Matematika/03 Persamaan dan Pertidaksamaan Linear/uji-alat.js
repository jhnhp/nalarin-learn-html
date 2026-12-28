// Langkah untuk menyelesaikan misi setiap alat, dijalankan contoh/uji/cek.js
module.exports = {
  'konsep-kalimat-terbuka-plsv': {pilah: `
    const jawab = ['Benar', 'Tergantung', 'Salah', 'Tergantung', 'Salah', 'Benar'];
    for(let i = 0; i < 6; i++){ tombol(jawab[i]); await tunggu(60); if(i === 1){ geser(0, 5); await harap('kalimat kedua diisi 5', 'isi'); } if(i < 5) tombol('Kalimat berikutnya'); await tunggu(60); }
    await harap('keenam kalimat', 'semua');`},
  'konsep-kesetaraan-persamaan': {neraca: `
    tombol('Kiri saja'); tombol('Ambil 1 bola'); await tunggu(700); if(misi().includes('imbang')) L.push('misi imbang tercatat saat miring');
    tombol('Kanan saja'); tombol('Ambil 1 bola'); await harap('miring lalu seimbang', 'imbang');
    tombol('Kedua piring'); tombol('Ambil 1 bola'); tombol('Ambil 1 bola'); tombol('Bagi dua'); await harap('2x + 3 = 11', 'satu');`},
  'menyelesaikan-plsv-bertahap': {bungkus: `
    tombol('Bagi 3'); await tunggu(100); if(misi().length) L.push('urutan salah dianggap benar');
    tombol('Kurangi 4'); await tunggu(700); tombol('Bagi 3'); await harap('3x + 4 = 19', 'satu');
    tombol('2'); tombol('Tambah 6'); await tunggu(700); tombol('Bagi 5'); await tunggu(700);
    tombol('3'); tombol('Kurangi 3'); await tunggu(700); tombol('Kali 2'); await harap('ketiga persamaan', 'semua');`},
  'plsv-tanda-kurung-pecahan': {baki: `
    tombol('Dikumpulkan'); await harap('dikumpulkan', 'kumpul');
    geser(0, 3); geser(1, 5); await harap('3(x + 2) = 21', 'pas');`},
  'konsep-pertidaksamaan-linear': {tinggi: `
    geser(0, 120); await harap('paling sedikit, tepat 120', 'ikut');
    tombol('Lebih dari'); await harap('lebih dari, tepat 120', 'tolak');`},
  'grafik-himpunan-solusi-ptlsv': {garis: `
    tombol('x ≤'); geser(0, -3); await harap('x ≤ −3', 'kiri');
    tombol('Asli'); geser(0, 3); await harap('1, 2, 3', 'tiga');`},
  'sifat-ptlsv-pembalikan-tanda': {cermin: `
    if(misi().includes('balik')) L.push('tanda sudah berbalik sebelum diubah');
    geser(2, -1); await harap('dikali −1', 'balik'); geser(0, -4); geser(1, -2); geser(2, -3); await harap('dua bilangan negatif', 'negatif'); geser(2, 0); await harap('dikali 0', 'nol');`},
  'pemodelan-soal-cerita-plsv-ptlsv': {celengan: `
    geser(0, 50); geser(1, 15); await harap('50 + 15m = 200', 'kasus'); geser(0, 80); geser(1, 20); await harap('80 + 20m = 200', 'lain');`},
  'soal-cerita-pertidaksamaan': {perahu: `
    geser(0, 24); await harap('24 anak', 'penuh'); geser(0, 25); await harap('25 anak', 'sendiri');`},
};
