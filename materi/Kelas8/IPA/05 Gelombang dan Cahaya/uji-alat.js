/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
const dalam = 'const m=[...document.querySelectorAll(\'.deret button\')].filter(b=>/ m$/.test(b.textContent)&&b.offsetParent&&b.closest(\'[data-alat="sonar"]\')),v=m.map(b=>+b.textContent.replace(/\\D/g,\'\'));m[v.indexOf(Math.min(...v))].click();';
module.exports = {
  'getaran-frekuensi-periode': {bandul: `geser(0,20);tombol('Hitung 5 ayunan');await tunggu(5200);tombol('Bola besi 400 g');tombol('Hitung 5 ayunan');await tunggu(5200);await harap('kayu dan besi, 20 cm','berat');geser(0,30);tombol('Hitung 5 ayunan');await tunggu(6200);await harap('20 cm dan 30 cm','panjang');geser(0,100);tombol('Hitung 5 ayunan');await tunggu(10800);await harap('100 cm','dua');`},
  'karakteristik-gelombang': {gelombang: `tombol('Kirim satu denyut');await tunggu(4600);await harap('denyut di tali','naik');geser(0,1.25);tombol('Getarkan terus');await tunggu(9400);await harap('1,25 Hz','rapat');tombol('Slinki');tombol('Kirim satu denyut');await tunggu(4600);await harap('denyut di slinki','maju');`},
  'besaran-kecepatan-gelombang': {tali: `geser(0,2);tombol('Kirim gelombang');await tunggu(4400);geser(0,4);tombol('Kirim gelombang');await tunggu(4400);await harap('2 Hz dan 4 Hz di tali longgar','sama','rapat');tombol('Tali tegang');tombol('Kirim gelombang');await tunggu(2400);await harap('tali tegang','cepat');`},
  'karakteristik-bunyi': {
    nada: `tombol('do');await harap('do','rendah');tombol('do′');await harap('do tinggi','tinggi');geser(0,5);tombol('do′');await harap('do tinggi lebih keras','keras');`,
    dengar: `geser(0,1.24);await harap('17 Hz','gajah');geser(0,4.6);await harap('40.000 Hz','kucing');geser(0,4.9);await harap('79.000 Hz','lawar');`},
  'pemantulan-bunyi': {sonar: `for(const i of [1,2,3,4,5]){geser(0,i);tombol('Kirim bunyi');await tunggu(4000);${dalam}}await harap('titik 1 sampai 5','hitung','palung','peta');`},
  'sifat-cahaya-cermin-datar': {
    lampu: `tombol('Merah');await harap('merah','merah');tombol('Hijau');await harap('hijau','gelap','hijau');`,
    cermin: `geser(0,-11);await harap('-11 derajat','satu');geser(0,13);await harap('13 derajat','dua');geser(0,-45);await harap('-45 derajat','pulang');`},
  'cermin-cekung-cembung': {lengkung: `geser(0,15);await harap('15 cm','balik');geser(0,6);await harap('6 cm','rias');tombol('Cermin cembung');geser(0,4);geser(0,40);await harap('cembung 4 sampai 40 cm','cembung');`},
  'pembiasan-hukum-snellius': {bias: `geser(0,0);await harap('0 derajat','lurus');tombol('Intan');geser(0,45);await harap('45 derajat ke intan','intan');tombol('Dari dalam bahan');geser(0,60);await harap('60 derajat dari dalam','pantul');`},
  'lensa-cembung-cekung': {lensa: `geser(0,24);geser(1,12);await harap('24 cm dan 12 cm','tajam');tombol('Tutup separuh lensa');await harap('ditutup','tutup');geser(0,12);geser(1,24);await harap('12 cm dan 24 cm','besar');geser(0,5);await harap('5 cm','maya');`},
  'mata-alat-optik': {kacamata: `tombol('Cekung');await harap('rabun jauh dan lensa cekung','jauh');tombol('Cembung');await harap('rabun jauh dan lensa cembung','salah');tombol('Rabun dekat');tombol('Buku (dekat)');await harap('rabun dekat dan lensa cembung','dekat');`},
};
