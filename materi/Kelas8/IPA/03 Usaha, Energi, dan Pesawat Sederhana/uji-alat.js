/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
// menunggu sampai gerakannya selesai, yaitu saat tombolnya bisa ditekan lagi
const usai = 'for(let i=0;i<300;i++){await tunggu(150);if(!$$("button").some(b=>b.disabled))break}';
module.exports = {
  'konsep-usaha-ilmiah': {
    dorong: `geser(0,50);tombol('Lakukan');${usai}geser(0,150);geser(1,4);tombol('Lakukan');${usai}geser(0,200);geser(1,3);tombol('Lakukan');${usai}await harap('150 x 4 dan 200 x 3','enam');tombol('Dorong tembok');geser(0,300);geser(1,5);tombol('Lakukan');${usai}await harap('tembok 300 N','tembok');tombol('Bawa galon');geser(1,4);tombol('Lakukan');${usai}await harap('galon 4 m','galon');tombol('Angkat galon');geser(1,1.2);tombol('Lakukan');${usai}`},
  'energi-kinetik-potensial': {
    rem: `tombol('Rem');${usai}geser(0,20);tombol('Rem');${usai}await harap('10 dan 20 m/s','empat');tombol('300 kg');tombol('Rem');${usai}await harap('150 dan 300 kg pada 20 m/s','muatan');tombol('150 kg');geser(0,12);tombol('Rem');${usai}await harap('12 m/s','zebra');`},
};
