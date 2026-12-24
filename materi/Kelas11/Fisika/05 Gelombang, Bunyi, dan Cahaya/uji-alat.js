/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'jenis-gelombang': {pegas: `tombol('Goyang ke atas');await harap('goyang ke atas-bawah','atas');tombol('Dorong');await harap('dorong lalu tarik','dorong');geser(0,3);tombol('Goyang ke atas');await harap('pita dipindah','pindah');`},
  'besaran-gelombang': {tali: `geser(0,2);await harap('2 Hz','rapat');geser(1,25);await harap('25 cm','tinggi');tombol('Disambung');geser(0,.5);await harap('tali berat 0,5 Hz','berat');`},
  'fase-gelombang': {'dua-perahu': `geser(0,8);await harap('8 m','sefase');geser(0,12);await harap('12 m','lawan');geser(1,6);await harap('gelombang 6 m','lain');`},
  'persamaan-gelombang-berjalan': {rakit: `geser(2,1);await harap('k = π','panjang');geser(1,3);geser(2,2);await harap('1,5 m/s ke kanan','laju');tombol('ωt +');geser(0,5);await harap('ke kiri setinggi mungkin','kiri');`},
  'gelombang-stasioner-tegak': {pantul: `geser(1,30);await harap('30 cm','simpul');geser(1,45);await harap('45 cm','perut');tombol('Ujung bebas');geser(0,80);geser(1,20);await harap('ujung bebas 20 cm','bebas');`},
  'gelombang-bunyi-cepat-rambat': {'cari-retak': `geser(0,19);await harap('di atas retak besi','letak');geser(1,5);tombol('Bor di sini');await harap('bor 5 cm','bor');tombol('Balok plastik');geser(0,9);geser(1,4);tombol('Bor di sini');await harap('bor plastik 4 cm','plastik');`},
  'dawai': {dawai: `geser(0,40);await harap('dipendekkan ke 40 cm','pendek');geser(0,80);geser(1,8);await harap('dikencangkan ke 128 N','tegang');geser(1,4);geser(2,3);await harap('tiga perut','perut');`},
  'pipa-organa': {pipa: `geser(0,40);await harap('terbuka 40 cm','buka');tombol('Ujung tertutup');await harap('ditutup','tutup');geser(1,1);await harap('nada atas ke-1','atas');`},
  'resonansi': {bandul: `geser(0,4);tombol('Lepaskan');await harap('pendorong 42 cm','c');geser(0,0);tombol('Lepaskan');await harap('pendorong 15 cm','a');geser(0,1);tombol('Lepaskan');await harap('pendorong 20 cm','tidak');`, 'kolom-udara': `geser(0,17);await harap('17 cm','satu');geser(0,51);await harap('51 cm','dua');tombol('Garpu 680');geser(0,12.5);await tunggu(600);geser(0,37.5);await harap('dua letak di 680 Hz','lain');`},
  'efek-doppler-lengkap': {doppler: `geser(0,20);await harap('ambulans 20 m/s','sumber');geser(0,0);geser(1,10);await harap('hanya motor yang bergerak','pendengar');geser(0,40);geser(1,20);await harap('keduanya secepat mungkin','besar');`},
  'pelayangan-bunyi': {layangan: `geser(0,405);await harap('405 Hz','lima');geser(0,403);await tunggu(600);geser(0,397);await harap('397 dan 403 Hz','tiga');geser(0,400);await harap('400 Hz','hilang');`},
  'intensitas-dan-taraf-intensitas': {desibel: `tombol('10 mesin');await harap('10 mesin di 1 m','sepuluh');tombol('100 mesin');geser(0,2);await harap('100 mesin di 2 m','aman');geser(0,10);await harap('100 mesin di 10 m','sama');`},
  'interferensi-cahaya-celah-ganda': {'celah-ganda': `geser(0,1.6);await harap('1,6 mm','gelap');geser(0,6.5);await harap('6,5 mm','kedua');geser(1,.2);await harap('celah 0,2 mm','renggang');`},
  'difraksi-celah-tunggal': {'celah-tunggal': `geser(1,6.5);await harap('6,5 mm','gelap');geser(1,9.25);await harap('9,25 mm','samping');geser(0,.05);await harap('celah 0,05 mm','lebar');`},
  'kisi-difraksi': {kisi: `geser(1,23);await harap('23 derajat','orde2');geser(0,600);await harap('600 garis','lima');tombol('Lampu helium');geser(1,20.5);await harap('20,5 derajat','kuning');`},
};
