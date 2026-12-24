/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'tekanan-gaya-dibagi-luas': {paku: `geser(0,1);await harap('satu paku, 10 N','pecah');geser(0,10);geser(1,100);await harap('100 paku, 100 N','tahan');geser(1,150);geser(0,9);await harap('81 paku, 150 N','sedikit');`},
  'tinjauan-fluida-statis-tekanan': {menyelam: `geser(0,20);await harap('air tawar 20 m','tiga');geser(0,35);tombol('Lepaskan gelembung');await tunggu(4400);await harap('gelembung dari 35 m','buih');geser(0,40);await tunggu(300);$$('.segmen')[0].children[2].click();await harap('air tawar dan Laut Mati di 40 m','garam');`},
  'sim/torricelli': {torricelli: `tombol('Air',1);await harap('air','cair');tombol('Raksa');geser('Kemiringan',60);await harap('miring 60','miring');geser('Kemiringan',0);geser('Ketinggian',3676);await harap('3.676 m','gunung');`},
  'sedotan-dan-pompa-isap': {sedotan: `geser(0,70);await harap('70 kPa','tiga');geser(0,0);await harap('hampa','hampa');geser(0,60);await tunggu(300);$$('.segmen')[0].children[2].click();await harap('air dan madu di 60 kPa','dua');`},
  'pipa-u-dan-manometer': {'pipa-u': `geser(0,15);await harap('minyak 15 cm di atas air','selisih');$$('.segmen')[0].children[1].click();geser(0,20);await harap('minyak 20 cm di atas raksa','berat');geser(1,18);await harap('minyak 20 cm dan air 18 cm','rata');`,
    manometer: `geser(0,1);await harap('1 atm','satu');geser(0,1.5);await harap('1,5 atm','lebih');geser(0,.8);await harap('0,8 atm','kurang');`},
  'hukum-pascal-dan-archimedes-lanjut': {dongkrak: `geser(0,250);geser(1,400);tombol('Tekan 20 cm');await tunggu(1700);await harap('mobil, 250 N, 400 cm²','mobil');$$('.segmen')[0].children[0].click();geser(1,100);tombol('Tekan 20 cm');await tunggu(1700);await harap('motor naik 2 cm','dua');geser(1,500);geser(0,30);tombol('Tekan 20 cm');await tunggu(1700);await harap('motor, 30 N','kecil');`},
};
