// Uji klik alat bab ini, dijalankan contoh/uji/cek.js bersama pemeriksaan tampilannya.
// Setiap alat dimainkan sampai semua misinya selesai.
const KETUK = "const ketuk = (sifat, i) => akar.querySelector('[data-' + sifat + '=\"' + i + '\"]').dispatchEvent(new MouseEvent('click', {bubbles: true})); ";
module.exports = {
  'konsep-dasar-rasio': {
    campur: `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); geser(0, 3); geser(1, 4); await harap('manis B 3 : 4', 'lebih manis'); await tunggu(600); geser(1, 6); await harap('sama', 'sama manis'); await tunggu(600); geser(0, 2); geser(1, 5); await harap('kurang', 'kurang manis'); await tunggu(700);`
  },
  'rasio-ekuivalen-tabel': {
    takaran: `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); geser(0, 5); geser(1, 6); await harap('cara menambah', 'kurang'); await tunggu(600); geser(1, 7.5); await harap('5 gelas', 'Pas'); await tunggu(600); geser(0, 6); geser(1, 9); await harap('6 gelas', '3 paket'); await tunggu(700);`
  },
  'bagian-bagian-keseluruhan': {
    batang: `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); geser(0, 1); geser(1, 3); geser(2, 80); await harap('1 : 3', 'Rp60.000'); await tunggu(600); geser(0, 2); geser(1, 6); await harap('2 : 6', 'Rp60.000'); await tunggu(600); tombol('Selisihnya'); geser(0, 3); geser(1, 5); geser(2, 40); await harap('selisih', 'Rp100.000'); await tunggu(700);`
  },
  'rasio-tiga-bagian': {
    samakan: `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); geser(0, 3); geser(1, 2); await harap('pertama', '9 : 6 : 8'); await tunggu(600); tombol('5 : 2 dan 4 : 3'); geser(0, 2); await harap('kedua', '10 : 4 : 3'); await tunggu(600); tombol('4 : 3 dan 2 : 1'); geser(0, 2); geser(1, 3); await harap('ketiga', '8 : 6 : 3'); await tunggu(700);`,
    pindah: `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); geser(0, 6); await harap('sama banyak', '1 : 1'); await tunggu(600); geser(0, 12); await harap('terbalik', '1 : 3'); await tunggu(600); tombol('Tambah dari luar'); geser(0, 3); await harap('dari luar', '2 : 1'); await tunggu(700);`
  },
  'laju-satuan-unit-rate': {
    kemasan: `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); await harap('100 ml', 'Rp2.200'); geser(0, 1200); await harap('1.200 ml', 'Rp26.400'); await tunggu(600); geser(1, 15000); await harap('impas', 'sama murah'); await tunggu(600); geser(1, 13500); await harap('besar lebih murah', 'besar'); await tunggu(700);`,
    lomba: `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); geser(0, 8); await harap('8 detik', '24 m'); await tunggu(600); geser(0, 1); await harap('1 detik', '2,5 m/detik'); await tunggu(600); geser(1, 24); await harap('imbang', 'laju'); await tunggu(700);`
  },
  'perbandingan-senilai-tabel-persamaan': {
    isi: `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); geser(0, 5); await harap('5 menit', '15 : 5'); await tunggu(600); geser(1, 1); await harap('landai', 'senilai'); await tunggu(600); tombol('Sudah 4 cm'); geser(0, 1); geser(0, 2); await harap('sudah berisi', 'tidak senilai'); await tunggu(700);`
  },
  'perbandingan-berbalik-nilai': {
    bagi: `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); geser(0, 12); await harap('12 anak', '2 hari'); await tunggu(600); geser(0, 3); await harap('8 hari', '8 hari'); await tunggu(600); geser(0, 6); geser(0, 8); geser(0, 2); await harap('kurva', 'kurva'); await tunggu(700);`,
    gir: `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); tombol('8 gigi'); await harap('8 gigi', '3 putaran'); await tunggu(600); tombol('36 gigi'); await harap('36 gigi', '36'); await tunggu(600); geser(0, 2); tombol('12 gigi'); tombol('16 gigi'); await harap('tetap', '3 putaran'); await tunggu(2200);`
  },
  'penerapan-variasi-perbandingan': {
    pilah: `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); tombol('Berbalik nilai'); await harap('salah dulu', 'Belum tepat'); const J = [0, 2, 1, 0, 2, 1, 1, 2], N = ['Senilai', 'Berbalik nilai', 'Bukan keduanya']; for(let i = 0; i < 8; i++){ tombol(N[J[i]]); await tunggu(80); if(i < 7) tombol('Cerita berikutnya'); await tunggu(80); } await harap('terakhir', 'Bukan keduanya'); await tunggu(700);`,
    tembok: `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); geser(0, 10); await harap('10 tukang', '6 hari'); await tunggu(600); geser(0, 6); geser(1, 4); geser(2, 3); await harap('tambahan', '8 hari'); await tunggu(600); geser(0, 5); geser(1, 6); geser(2, 5); await harap('hari ke-9', '9 hari'); await tunggu(700);`
  },
  'skala-peta-denah': {
    peta: `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); await harap('awal', '60 km'); tombol('1 : 1.000.000'); await tunggu(500); tombol('1 : 500.000'); await harap('tetap', '60 km'); await tunggu(600); tombol('Kaki Gunung'); await harap('10 cm', '10 cm'); await tunggu(600); tombol('Mercusuar'); await harap('20 cm', '100 km'); await tunggu(1200);`,
    petak: KETUK + `L.push('dimuat: ' + misi().filter(x => x[0]).length + ' misi'); ketuk('sel', '2,1'); await harap('1 : 100', '1 m²'); await tunggu(600); tombol('1 : 200'); ketuk('sel', '1,1'); await harap('1 : 200', '4 m²'); await tunggu(600); tombol('1 : 50'); ketuk('sel', '3,3'); await harap('1 : 50', '96'); await tunggu(700);`
  }
};
