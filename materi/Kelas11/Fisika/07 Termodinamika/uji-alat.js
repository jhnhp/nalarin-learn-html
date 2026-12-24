/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'teori-kinetik-tekanan-energi': {molekul: `geser(0,40);await harap('40 molekul','sering');geser(0,20);geser(1,600);await harap('600 K','panas');geser(0,30);geser(1,300);geser(2,9);await harap('30 molekul, 9 L','tetap');`},
  'suhu-dan-kecepatan-molekul': {balap: `geser(0,300);geser(1,300);await harap('Helium 300 K','energi');tombol('Oksigen');geser(0,280);geser(1,320);await harap('Oksigen 320 K','laju');geser(0,800);await harap('Nitrogen 800 K','dobel');`},
  'hukum-boyle': {boyle: `geser(0,15);await harap('15 mL','dua');geser(0,60);await harap('60 mL','setengah');geser(0,12);await harap('12 mL','cari');`, napas: `geser(0,10);await harap('karet ditarik','tarik');await tunggu(4200);await harap('karet ditahan','tahan');geser(0,0);await harap('karet dilepas','embus');`},
  'hukum-charles-dan-gay-lussac': {charles: `geser(0,327);await harap('bebas 327','dua');tombol('Torak dikunci');geser(0,177);await harap('dikunci 177','setengah');geser(0,97);geser(0,7);geser(0,-73);await harap('didinginkan','nol');`},
  'persamaan-keadaan-gas-ideal': {selam: `geser(0,200);geser(1,0);await harap('200 bar di permukaan','penuh');geser(1,10);await harap('200 bar, 10 m','sejam');geser(0,150);geser(1,20);await harap('150 bar, 20 m','hemat');`},
  'sistem-dan-hukum-ke-0': {sup: `geser(0,60);await harap('tanpa tutup','terbuka');tombol('Pasang tutup');await harap('ditutup','tertutup');tombol('Pasang busa');await harap('ditutup dan dibungkus','terisolasi');`},
  'derajat-kebebasan-dan-energi-dalam': {kebebasan: `geser(0,1500);geser(1,1500);await harap('energi sama','energi');geser(1,2500);await harap('suhu sama','suhu');tombol('Oksigen panas');geser(1,3500);await harap('getaran aktif','getar');`},
  'usaha-luar-pada-proses-termodinamika': {pv: `geser(0,8);geser(1,1);await harap('4 L ke 8 L','besar');tombol('Atas');tombol('Bawah');await harap('tiga jalur','jalur');geser(0,4);await harap('volume tetap','nol');geser(0,2);await harap('dimampatkan','negatif');tombol('▶ Jalankan');await tunggu(1200);`},
  'hukum-1-termodinamika': {neraca: `geser(0,0);geser(1,-300);await harap('dimampatkan 300 J','mampat');geser(0,400);geser(1,400);await harap('kalor habis jadi usaha','habis');geser(0,200);geser(1,500);await harap('mendingin','dingin');`},
};
