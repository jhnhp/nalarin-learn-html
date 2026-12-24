/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'tekanan-gaya-dibagi-luas': {paku: `geser(0,1);await harap('satu paku, 10 N','pecah');geser(0,10);geser(1,100);await harap('100 paku, 100 N','tahan');geser(1,150);geser(0,9);await harap('81 paku, 150 N','sedikit');`},
  'tinjauan-fluida-statis-tekanan': {menyelam: `geser(0,20);await harap('air tawar 20 m','tiga');geser(0,35);tombol('Lepaskan gelembung');await tunggu(4400);await harap('gelembung dari 35 m','buih');geser(0,40);await tunggu(300);$$('.segmen')[0].children[2].click();await harap('air tawar dan Laut Mati di 40 m','garam');`},
};
