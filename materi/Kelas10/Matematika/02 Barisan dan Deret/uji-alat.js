/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'pola-bilangan-dan-notasi': {pola: `for(const [i,v,k] of [[0,17,'tambah'],[1,15,'segitiga'],[2,25,'persegi']]){$$('.segmen button')[i].click();geser(0,v);tombol('Buka');await harap('pola '+k,k)}`},
  'barisan-aritmetika-beda': {tangga: `geser(0,5);geser(1,7);geser(2,6);await harap('5 naik 7','empatpuluh');geser(1,-2);await harap('beda -2','turun');`},
  'suku-tengah-sisipan-aritmetika': {tengah: `for(let i=0;i<3;i++)tombol('Pindahkan');await harap('4 dan 10','rata');geser(0,10);geser(1,14);await harap('10 dan 14','duabelas');geser(0,4);geser(1,7);tombol('Pindahkan');await harap('4 dan 7','koma');`, tiga: `geser(0,5);await harap('beda 5','cari');`},
  'deret-aritmetika-rumus-gauss': {pasang: `tombol('Pasang');await harap('salinan','satu');geser(0,4);geser(1,1);geser(2,8);await harap('4 sampai 11','enampuluh');`},
  'barisan-geometri-rasio': {lipat: `geser(0,7);await harap('7 lipatan','seratus');geser(0,14);await harap('14 lipatan','meter');`, rasio: `geser(0,5);geser(1,2);await harap('5 kali 2','tujuhlapan');geser(0,96);geser(1,.5);await harap('96 kali setengah','turun');geser(1,1);await harap('rasio 1','tetap');`},
  'deret-geometri-berhingga': {catur: `geser(0,10);await harap('petak 10','seribu');geser(0,64);await harap('petak 64','penuh');`},
  'deret-geometri-tak-hingga': {sisa: `geser(0,.5);geser(1,8);await harap('rasio 0,5','dekat');geser(0,.8);await harap('rasio 0,8','lima');geser(0,1.1);geser(1,20);await harap('rasio 1,1','lepas');`},
  'aplikasi-bola-memantul': {pantul: `geser(0,5);geser(1,.6);await harap('5 m','duapuluh');geser(1,.5);await harap('rasio 0,5','setengah');geser(0,10);geser(1,.8);await harap('10 m','jauh');tombol('Jatuhkan');await tunggu(300);`},
  'aplikasi-finansial-bunga-pertumbuhan': {bunga: `geser(1,1);await harap('1 tahun','sama');geser(0,6);geser(1,12);await harap('6% 12 tahun','dua');geser(0,8);geser(1,30);await harap('8% 30 tahun','jauh');`},
};
