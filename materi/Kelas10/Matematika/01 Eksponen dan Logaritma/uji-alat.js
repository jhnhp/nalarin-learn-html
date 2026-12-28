/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'konsep-pangkat-bulat': {sebar: `geser(0,3);geser(1,4);await harap('3 pangkat 4','lapan');geser(0,2);geser(1,6);await tunggu(60);geser(0,4);geser(1,3);await harap('64 dua cara','dua');`,
    satukan: `geser(0,4);geser(1,3);await harap('a7','tujuh');tombol('Bagi');geser(0,6);geser(1,2);await harap('a4','empat');tombol('Dipangkatkan');geser(0,4);geser(1,3);await harap('a12','duabelas');`},
  'pangkat-nol-negatif-pembuktian': {tangga: `for(const i of [0,1,2]){$$('.segmen button')[i].click();geser(0,0);await tunggu(60)}await harap('pangkat nol tiga basis','nol');$$('.segmen button')[1].click();geser(0,-2);await harap('sepersembilan','sembilan');$$('.segmen button')[2].click();geser(0,-3);await harap('seperseribu','seribu');`},
  'pangkat-pecahan-dan-definisi-akar': {setengah: `for(const [i,v,k] of [[0,3,'satu'],[1,2,'dua'],[2,1.41,'tiga']]){$$('.segmen button')[i].click();geser(0,v);await harap('pengali '+v,k)}`},
  'menyederhanakan-dan-operasi-akar': {akar: `for(const [v,k] of [[12,'duatiga'],[45,'tigalima'],[31,'polos']]){geser(0,v);await harap('luas '+v,k)}`},
  'merasionalkan-penyebut-sekawan': {sekawan: `for(const [i,t,k] of [[0,1,'satu'],[1,2,'dua'],[2,0,'tiga']]){$$('.segmen button')[i].click();$$('button.btn')[t].click();await harap('pecahan '+(i+1),k)}`},
  'fungsi-eksponensial-dan-grafik': {grafik: `geser(0,3);await harap('basis 3','sembilan');geser(0,.5);geser(1,4);await harap('turun dari 4','turun');geser(0,1);await harap('basis 1','lurus');`},
  'aplikasi-pertumbuhan-peluruhan': {koloni: `geser(0,60);await harap('60 menit','delapan');geser(0,140);await harap('140 menit','limaratus');`, nilai: `geser(0,-15);geser(1,5);await harap('susut 15%','setengah');geser(0,20);geser(1,4);await harap('naik 20%','dua');`},
  'persamaan-eksponensial-dasar': {timbang: `for(const [i,v,k] of [[0,4,'satu'],[1,1.5,'dua'],[2,3,'tiga']]){$$('.segmen button')[i].click();geser(0,v);await harap('x = '+v,k)}`},
  'definisi-logaritma-invers-eksponen': {balik: `geser(0,3);geser(1,4);await harap('log 81 basis 3','tiga');geser(1,0);await harap('log 1','nol');geser(0,5);geser(1,-2);await harap('log 1/25 basis 5','negatif');`},
  'sifat-dasar-operasi-logaritma': {mistar: `geser(0,2);geser(1,3);await harap('2 x 3','enam');geser(0,2.5);geser(1,4);await harap('2,5 x 4','sepuluh');geser(0,3);geser(1,3);await harap('9 : 3','bagi');`},
  'sifat-lanjutan-logaritma': {basis: `geser(0,2);geser(1,10);await harap('log 10 basis 2','sepuluh');geser(0,7);geser(1,49);await harap('log 49 basis 7','tujuh');geser(0,4);geser(1,8);await harap('log 8 basis 4','setengah');`},
  'aplikasi-logaritma-kehidupan': {tabung: `geser(0,6);geser(1,3);await harap('6% tiga kali','tiga');geser(0,15);geser(1,2);await harap('15% dua kali','cepat');`, skala: `geser(0,3);geser(1,6);await harap('pH 3 dan 6','ph');$$('.segmen button')[1].click();await tunggu(60);geser(0,5);geser(1,7);await harap('M5 dan M7','gempa');$$('.segmen button')[2].click();await tunggu(60);geser(0,60);geser(1,90);await harap('60 dan 90 dB','bunyi');`},
};
