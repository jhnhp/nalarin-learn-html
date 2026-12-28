/* Langkah menyelesaikan misi tiap alat, dijalankan oleh `node contoh/uji/cek.js learn "Persamaan Garis Lurus"`. */
const UJI = `const uji=(x,y)=>{geser(0,x);geser(1,y);tombol('Uji titik')};`;
module.exports = {
  'bentuk-umum-grafik-pgl': {'cari-titik': UJI + `uji(0,5);uji(1,4);uji(2,3);uji(3,3);await tunggu(400);if(misi().includes('satu'))L.push('titik yang salah ikut dihitung');uji(5,0);await harap('x + y = 5','satu');tombol('y = 2x');uji(1,-1);uji(2,1);uji(3,3);uji(4,5);await harap('y = 2x - 3','dua');`},
  'pengertian-kemiringan-gradien': {jalur: `geser(0,10.7);await tunggu(400);if(misi().length)L.push('10,7 m dianggap cukup landai');geser(0,10.8);await harap('10,8 m','aman');await harap('10,8 m','pendek');`},
  'persamaan-garis-gradien-titik': {paku: `geser(0,2);await harap('m = 2','a');geser(0,-0.5);await harap('m = -0,5','b');`},
  'persamaan-garis-dua-titik': {struk: `geser(0,6);geser(1,2);await harap('lewat struk pertama','satu');geser(0,5);geser(1,5);await harap('lewat keduanya','dua');`},
  'hubungan-garis-sejajar': {sejajar: `geser(0,0.5);geser(1,-2);await harap('sejajar','sejajar');geser(1,1);await harap('berimpit','impit');geser(0,-1);await harap('di sumbu y','sumbu');`},
  'hubungan-garis-tegak-lurus': {siku: `geser(0,1);geser(1,3);await tunggu(400);if(misi().includes('tiga'))L.push('belum diputar sudah dianggap selesai');geser(2,90);await harap('m = 3','tiga');geser(0,2);geser(1,-3);await harap('m = -3/2','negatif');geser(1,0);await harap('mendatar','datar');`},
  'titik-potong-dua-garis': {'dua-tarif': `geser(0,4);await harap('4 jam','sama');geser(0,6);await harap('6 jam','jingga');`},
  'penerapan-pgl-kontekstual': {tandon: `geser(0,80);geser(1,-10);geser(2,8);await harap('habis','habis');geser(0,20);geser(1,10);geser(2,6);await harap('naik','naik');geser(1,0);geser(2,10);await harap('tetap','tetap');`},
};
