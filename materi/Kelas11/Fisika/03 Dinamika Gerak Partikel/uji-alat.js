/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'kelembaman-dan-hukum-i-newton': {timba: `const j=async n=>{for(let i=0;i<n;i++){tombol('Jalankan');await tunggu(1250)}};tombol('132');await j(1);tombol('120');await j(1);await harap('naik tetap','naik');tombol('108');await j(1);tombol('120');await j(1);await harap('diam lagi','henti');tombol('Ulangi');tombol('108');await j(1);tombol('120');await j(1);await harap('turun tetap','turun');`},
  'diagram-benda-bebas-fbd': {diagram: `centang('Berat');await harap('berat pada bola','bola');tombol('Lampu');centang('Berat');centang('Tegangan');await harap('berat dan tegangan','lampu');tombol('Peti');['Berat','Gaya normal','Tegangan','Gaya gesek'].forEach(centang);await harap('empat gaya pada peti','peti');`},
  'hukum-newton-gerak-lurus': {koper: `geser(0,36);await harap('36 N mendatar','tiga');geser(1,4);geser(0,75);await harap('75 N, 53 derajat ke atas','ringan');geser(1,1);await harap('ditekan ke bawah','berat');`},
  'aksi-dan-reaksi': {sapi: `geser(0,1000);geser(1,400);await harap('1.000 N dan 400 N','maju');geser(0,700);await harap('700 N dan 400 N','tali');geser(0,400);await harap('sama besar','tetap');`},
  'gaya-gesek-statis-dan-kinetis': {lemari: `geser(0,160);await harap('160 N di ubin kering','puncak');geser(0,170);await tunggu(200);geser(0,120);await harap('120 N saat bergeser','tetap');tombol('Karpet');geser(0,250);await harap('250 N di karpet','karpet');`},
  'dinamika-pada-bidang-miring': {papan: `geser(0,26);await harap('kayu, 2 kg, 26 derajat','batas');$$('.segmen')[1].children[1].click();await harap('kayu, 8 kg, 26 derajat','massa');tombol('Es');geser(0,45);await harap('es, 45 derajat','licin');`},
};
