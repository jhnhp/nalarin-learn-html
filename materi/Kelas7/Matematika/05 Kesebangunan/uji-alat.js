/* Langkah menyelesaikan misi tiap alat, dijalankan oleh `node contoh/uji/cek.js learn "Kesebangunan"`. */
module.exports = {
  'pengantar-sudut-geometri': {
    'jarum-jam': `geser(0,240);await kosong('pukul 4.00');geser(0,210);await harap('pukul 3.30','setengah');geser(0,360);await harap('pukul 6.00','lurus');geser(0,510);await harap('pukul 8.30','sama');`,
    busur: `geser(0,60);await kosong('60 derajat');geser(0,90);await harap('90 derajat','siku');geser(0,125);await harap('125 derajat','tumpul');geser(0,270);await harap('270 derajat','refleks');`},
  'hubungan-sudut-khusus': {
    gunting: `await kosong('50 derajat');geser(0,40);await harap('40 derajat','empatpuluh');geser(0,30);await harap('30 derajat','lima');geser(0,90);await harap('90 derajat','sama');`,
    pasangan: `await kosong('25 derajat');geser(0,60);await harap('60 dan 30','penyiku');tombol('Pelurus');geser(0,36);await harap('36 dan 144','pelurus');`},
  'sudut-dalam-luar-segitiga': {sobek: `await kosong('utuh');geser(1,100);await harap('tersusun','dalam');geser(0,320);await harap('tumpul','tumpul');tombol('Sudut luar');geser(1,100);await harap('sudut luar','luar');`},
  'konsep-kongruensi': {tumpuk: `await kosong('belum digeser');geser(0,100);geser(1,60);await harap('bayangan 1','satu');tombol('Bayangan 2');tombol('Dibalik');geser(1,135);await harap('bayangan 2','dua');tombol('Bayangan 3');tombol('Tidak dibalik');geser(1,40);await harap('bayangan 3','tiga');`},
  'arti-kesebangunan-bangun': {foto: `geser(0,10);geser(1,8);await harap('10 x 8','dua');geser(0,7.5);geser(1,6);await harap('7,5 x 6','koma');geser(1,3);await harap('7,5 x 3','gepeng');`},
  'perhitungan-panjang-sudut-sebangun': {
    luas: `await kosong('2 kali');geser(0,3);await harap('3 kali','tiga');geser(0,4);await harap('4 kali','enambelas');`,
    'garis-tinggi': `await kosong('BD 6');geser(0,10);await harap('BD 10','sama');geser(0,4);await harap('BD 4','delapan');`},
  'penerapan-kesebangunan-nyata': {
    bayangan: `await kosong('1,2 m');geser(0,1);await harap('1 m','satu');geser(0,1.5);await harap('1,5 m','sama');`,
    cermin: `await kosong('2,8 m');geser(0,2);await harap('2 m','tepat');`},
};
