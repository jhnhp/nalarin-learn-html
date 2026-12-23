/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'sim/tiga-bidang': {'tiga-bidang': `geser(0,1);await harap('melintang, d = 1','titik');tombol('Searah garis temu');geser(0,2);await harap('searah, d = 2','garis');geser(0,4);await harap('searah, d = 4','kosong');`},
  'metode-eliminasi-bertingkat-spltv': {eliminasi: `geser(0,1);geser(1,-1);await harap('(1) - (2)','empat');tombol('(1) dan (3)');geser(0,2);geser(1,1);await harap('2 x (1) + (3)','lima');tombol('(4) dan (5)');geser(0,1);geser(1,-1);await harap('(4) - (5)','akhir');`},
  'metode-substitusi-dan-campuran-spltv': {menara: `geser(0,5);await harap('5 balok merah','duadua');geser(0,7);await harap('7 balok merah','tigapuluh');`},
  'pemodelan-matematis-spltv': {struk: `geser(0,15);geser(1,4);geser(2,2);await harap('15, 4, 2','satu','semua');`},
  'pertidaksamaan-linear-dua-variabel': {jajan: `const beli=async(x,y)=>{geser(0,x);geser(1,y);tombol('Tandai');await tunggu(40)};await beli(3,4);await harap('(3, 4)','habis');await beli(6,3);await harap('(6, 3)','kurang');for(const [x,y] of [[1,1],[2,2],[0,5],[4,1]])await beli(x,y);await harap('lima titik','lima');`,
    'garis-batas': `geser(0,-1);geser(1,3);await harap('y <= -x + 3','bawah');tombol('>');geser(0,1);geser(1,-2);await harap('y > x - 2','atas');`},
  'sistem-pertidaksamaan-linear-sptldv': {feri: `geser(0,3);geser(1,6);await harap('3 mobil, 6 motor','penuh');geser(0,5);geser(1,0);await harap('5 mobil','mobil');geser(0,1);geser(1,11);await harap('1 mobil, 11 motor','satu');`,
    irisan: `tombol('x ≥ 0');tombol('y ≥ 0');tombol('x + 2y');await harap('segitiga','tiga');tombol('y ≤ x + 1');tombol('x ≤ 5');await harap('segi lima','lima');tombol('y ≥ 5');await harap('kosong','kosong');`},
  'menentukan-sistem-dari-grafik': {kebun: `for(const [t,a,b,c,s,k] of [['Mawar',3,4,24,'≤','mawar'],['Melati',5,4,20,'≤','melati'],['Lavender',2,-3,-6,'≥','lavender']]){tombol(t);await tunggu(40);tombol(s);geser(0,a);geser(1,b);geser(2,c);await harap(t,k)}`},
  'pengantar-program-linear-sederhana': {bengkel: `geser(0,1);geser(1,6);await tunggu(600);geser(0,4);geser(1,4);await harap('(1, 6) dan (4, 4)','dua');geser(0,8);geser(1,1);await harap('(8, 1)','kurang');geser(0,4);geser(1,6);await harap('(4, 6)','maks');`},
};
