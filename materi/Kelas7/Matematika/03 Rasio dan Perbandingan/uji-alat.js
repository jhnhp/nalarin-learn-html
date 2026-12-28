// Langkah untuk menyelesaikan misi setiap alat, dijalankan contoh/uji/cek.js
const KETUK = `const ketuk = async i => { akar.querySelector('[data-sel="' + i + '"]').dispatchEvent(new MouseEvent('click', {bubbles: true})); await tunggu(500); };`;
module.exports = {
  'konsep-dasar-rasio': {campur: `
    geser(0, 3); geser(1, 4); await harap('3 : 4', 'tebak');
    geser(1, 6); await harap('3 : 6', 'sama');
    geser(0, 2); geser(1, 5); await harap('2 : 5', 'kurang');`},
  'rasio-ekuivalen-tabel': {takaran: `
    geser(0, 5); geser(1, 6); await harap('5 beras dan 6 air', 'tambah');
    geser(1, 7.5); await harap('5 beras dan 7,5 air', 'lima');
    geser(0, 6); geser(1, 9); await harap('6 beras dan 9 air', 'enam');`},
  'bagian-bagian-keseluruhan': {batang: `
    geser(0, 1); geser(1, 3); geser(2, 80); await harap('jumlah 80 ribu, 1 : 3', 'upah');
    geser(0, 2); geser(1, 6); await harap('jumlah 80 ribu, 2 : 6', 'tetap');
    tombol('Selisihnya'); geser(0, 3); geser(1, 5); geser(2, 40); await harap('selisih 40 ribu, 3 : 5', 'selisih');`},
  'rasio-tiga-bagian': {samakan: `
    geser(0, 3); geser(1, 2); await harap('9 : 6 : 8', 'temu');
    tombol('5 : 2 dan 4 : 3'); geser(0, 2); await harap('10 : 4 : 3', 'sekali');
    tombol('4 : 3 dan 2 : 1'); geser(0, 2); geser(1, 3); await harap('8 : 6 : 3', 'akhir');`, pindah: `
    geser(0, 6); await harap('12 : 12', 'sama');
    geser(0, 12); await harap('6 : 18', 'balik');
    tombol('Tambah dari luar'); geser(0, 3); await harap('18 : 9', 'tambah');`},
  'laju-satuan-unit-rate': {kemasan: `
    geser(0, 1200); await harap('1.200 ml', 'banyak');
    geser(1, 15000); await harap('750 ml Rp15.000', 'impas');
    geser(1, 13500); await harap('750 ml Rp13.500', 'murah');`, lomba: `
    geser(0, 8); await harap('detik ke-8', 'delapan');
    geser(0, 1); await harap('detik ke-1', 'satu');
    geser(1, 24); await harap('24 m dalam 8 detik', 'imbang');`},
  'perbandingan-senilai-tabel-persamaan': {isi: `
    geser(0, 5); await harap('menit ke-5', 'lima');
    geser(1, 1); await harap('1 cm tiap menit', 'landai');
    tombol('Sudah 4 cm'); await tunggu(500); if(misi().includes('awal')) L.push('misi awal tercatat padahal baru satu menit yang dilihat');
    geser(0, 2); await harap('mulai 4 cm, dua menit berbeda', 'awal');`},
  'perbandingan-berbalik-nilai': {bagi: `
    geser(0, 12); await harap('12 anak', 'duabelas');
    geser(0, 3); await harap('3 anak', 'delapan');
    for(const n of [6, 8, 2]){ geser(0, n); await tunggu(200); } await harap('lima titik', 'kurva');`, gir: `
    tombol('8 gigi'); await harap('24 lawan 8 gigi', 'tiga');
    tombol('36 gigi'); await harap('24 lawan 36 gigi', 'lambat');
    geser(0, 2); await tunggu(1500); for(const g of [12, 16]){ tombol(g + ' gigi'); await tunggu(1500); } await harap('tiga roda jingga', 'tetap');`},
  'penerapan-variasi-perbandingan': {pilah: `
    tombol('Berbalik nilai'); await tunggu(500); if(misi().length) L.push('misi tercatat padahal jawabannya salah');
    for(const [i, n] of ['Senilai', 'Bukan keduanya', 'Berbalik nilai', 'Senilai', 'Bukan keduanya', 'Berbalik nilai', 'Berbalik nilai', 'Bukan keduanya'].entries()){ tombol(n); await tunggu(500); if(i < 7){ tombol('Cerita berikutnya'); await tunggu(200); } }
    await harap('delapan cerita', 'senilai', 'berbalik', 'bukan');`, tembok: `
    geser(0, 10); await harap('10 tukang', 'enam');
    geser(0, 6); geser(1, 4); geser(2, 3); await harap('6 tukang, lalu tambah 3', 'tambah');
    geser(0, 5); geser(1, 6); geser(2, 5); await harap('5 tukang, lalu tambah 5', 'tepat');`},
  'skala-peta-denah': {peta: `
    tombol('1 : 1.000.000'); await tunggu(900); tombol('1 : 500.000'); await harap('Kota Timur di tiga skala', 'tiga');
    tombol('Kaki Gunung'); await harap('Kaki Gunung pada 1 : 500.000', 'sepuluh');
    tombol('Mercusuar'); await harap('Mercusuar pada 1 : 500.000', 'muat');`, petak: `${KETUK}
    await ketuk('2,1'); await harap('1 : 100', 'satu');
    tombol('1 : 200'); await ketuk('1,1'); await harap('1 : 200', 'empat');
    tombol('1 : 50'); await ketuk('3,3'); await harap('1 : 50', 'seperempat');`}
};
