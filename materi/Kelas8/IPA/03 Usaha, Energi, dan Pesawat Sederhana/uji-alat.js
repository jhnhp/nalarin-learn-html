/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
// menunggu sampai gerakannya selesai, yaitu saat tombolnya bisa ditekan lagi
const usai = 'for(let i=0;i<300;i++){await tunggu(150);if(!$$("button").some(b=>b.disabled))break}';
module.exports = {
  'konsep-usaha-ilmiah': {
    dorong: `geser(0,50);tombol('Lakukan');${usai}geser(0,150);geser(1,4);tombol('Lakukan');${usai}geser(0,200);geser(1,3);tombol('Lakukan');${usai}await harap('150 x 4 dan 200 x 3','enam');tombol('Dorong tembok');geser(0,300);geser(1,5);tombol('Lakukan');${usai}await harap('tembok 300 N','tembok');tombol('Bawa galon');geser(1,4);tombol('Lakukan');${usai}await harap('galon 4 m','galon');tombol('Angkat galon');geser(1,1.2);tombol('Lakukan');${usai}`},
  'energi-kinetik-potensial': {
    rem: `tombol('Rem');${usai}geser(0,20);tombol('Rem');${usai}await harap('10 dan 20 m/s','empat');tombol('300 kg');tombol('Rem');${usai}await harap('150 dan 300 kg pada 20 m/s','muatan');tombol('150 kg');geser(0,12);tombol('Rem');${usai}await harap('12 m/s','zebra');`,
    acuan: `tombol('Meja',1);await harap('garis nol di meja','nol');for(const garis of ['Tanah','Lantai atas']){tombol(garis,1);await tunggu(700);tombol('Lantai atas');await tunggu(700);tombol('Rak');await tunggu(1100)}await harap('lantai atas ke rak, dua garis nol','selisih');`},
  'kekekalan-energi-mekanik': {
    luncur: `tombol('Luncurkan');await tunggu(500);tombol('Jeda');await tunggu(300);tombol('Lanjutkan');${usai}tombol('Landai');tombol('Luncurkan');${usai}await harap('curam dan landai dari 4 m','kembar');geser(0,7.2);tombol('Luncurkan');${usai}await harap('7,2 m','duabelas');tombol('Mangkuk');tombol('Ada gesekan');geser(0,2);tombol('Luncurkan');${usai}await harap('mangkuk dengan gesekan','panas');`},
  'konsep-daya-efisiensi': {
    tangga: `tombol('Naik');${usai}geser(1,10);tombol('Naik');${usai}await harap('30 s dan 10 s','sama');geser(0,50);geser(1,30);tombol('Naik');${usai}await harap('50 kg, 6 m, 30 s','seratus');geser(1,4);tombol('Naik');${usai}await harap('50 kg, 6 m, 4 s','kuda');`,
    kincir: `geser(0,40);await harap('air 20 kg menjadi 40 kg','debit');tombol('Poros diminyaki');await harap('poros diminyaki','minyak');geser(1,3);await harap('90 lampu','lampu');`},
  'prinsip-pesawat-sederhana': {
    tukar: `tombol('Tarik');${usai}await harap('250 N, 1 m','kurang');geser(0,100);geser(1,5);tombol('Tarik');${usai}await harap('100 N, 5 m','rak');geser(0,250);geser(1,4);tombol('Dengan gesekan');tombol('Tarik');${usai}await harap('gesekan, 250 N','gesek');`},
  'tuas-pengungkit': {
    tuas: `geser(0,.4);geser(2,1.6);tombol('Angkat');${usai}await harap('900 N dengan 150 N','ringan');geser(0,0);geser(1,.6);geser(2,1.8);tombol('Angkat');${usai}await harap('beban di tengah, 300 N','dua');geser(2,.4);geser(1,2);geser(3,100);tombol('Angkat');${usai}await harap('100 N dengan 500 N','tiga');`,
    golong: `for(const [t,j] of [[2,'Tumpu'],[1,'Beban'],[3,'Kuasa'],[2,'Tumpu'],[3,'Kuasa'],[1,'Beban'],[3,'Tumpu'],[1,'Kuasa'],[1,'Beban']]){tombol('Titik '+t);await tunggu(40);tombol(j);await tunggu(600);if($$('button').some(b=>b.textContent==='Alat berikutnya'))tombol('Alat berikutnya');await tunggu(40)}await harap('sembilan alat','satu');await harap('sembilan alat','dua');await harap('sembilan alat','tiga');`},
  'bidang-miring-sekrup': {
    papan: `tombol('Dorong');${usai}geser(1,6);tombol('Dorong');${usai}await harap('600 N lewat 2 m dan 6 m','sama');geser(2,900);geser(1,5);tombol('Dorong');${usai}await harap('900 N lewat papan 5 m','ringan');tombol('Ada gesekan');geser(1,2);tombol('Dorong');${usai}await harap('ada gesekan','gesek');`,
    ulir: `geser(0,10);await harap('10 putaran','satu');geser(0,40);await harap('40 putaran ulir rapat','lurus');tombol('Ulir renggang');geser(0,20);await harap('20 putaran ulir renggang','renggang');`},
  'katrol-tetap-bebas-majemuk': {
    katrol: `geser(1,1);await harap('120 N, katrol tetap, 1 m','tetap');geser(0,500);geser(1,1);await tunggu(2200);tombol('Majemuk 3');geser(0,1000);geser(1,1.5);await harap('1.000 N dengan 3 tali','berat');tombol('Majemuk 4');geser(1,4);await harap('4 tali ditarik 4 m','empat');`},
  'roda-bergandar-gir': {
    gir: `tombol('Kayuh');${usai}tombol('28');tombol('28',1);tombol('Kayuh');${usai}await harap('28/28 di tanjakan','ringan');await harap('42/14 dan 28/28 di tanjakan','sama');tombol('Datar');tombol('42');tombol('14');tombol('Kayuh');${usai}await harap('42/14 di jalan datar','jauh');`},
  'pesawat-sederhana-tubuh-manusia': {
    lengan: `tombol('Angkat');${usai}await harap('otot memendek 3 cm, beban di 36 cm','jauh');geser(1,12);await harap('40 N di 12 cm','dekat');geser(0,60);geser(1,16);await harap('60 N di 16 cm','kuat');`},
};
