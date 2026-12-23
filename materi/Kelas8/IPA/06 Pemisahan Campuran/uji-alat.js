/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
// menunggu sampai gerakannya selesai, yaitu saat tombolnya bisa ditekan lagi
const usai = 'for(let i=0;i<200;i++){await tunggu(200);if(!$$("button").some(b=>b.disabled))break}';
// menunggu sampai sebuah syarat terpenuhi
const sampai = syarat => `for(let i=0;i<900;i++){await tunggu(60);if(${syarat})break}`;
const tombolIni = nama => `$$("button").find(b=>b.textContent===${JSON.stringify(nama)})`;
// ayak: dua tombolnya memang mati sebelum diayak, jadi yang ditunggu tombol "Campur lagi"
const terayak = `await tunggu(300);${sampai('!' + tombolIni('Campur lagi') + '.disabled')}`;
const isi = nama => `document.querySelector('[data-alat="${nama}"]').textContent`;
module.exports = {
  'campuran-larutan-suspensi': {senter: `tombol('Nyalakan senter');await harap('disorot','senter');tombol('Diamkan 1 jam');${usai}await harap('satu jam','endap');tombol('Saring');${usai}await harap('disaring','saring');`},
  'melarutkan-zat': {
    larut: `tombol('Gula pasir');geser(0,60);tombol('Masukkan gula');${usai}tombol('Gula halus');tombol('Masukkan gula');${usai}await harap('pasir dan halus pada 60 derajat','bentuk');geser(0,90);tombol('Masukkan gula');${usai}await harap('60 dan 90 derajat','suhu');tombol('Diaduk');tombol('Masukkan gula');${usai}await harap('halus, 90 derajat, diaduk','kilat');`,
    timbang: `tombol('+ 10 g garam');${usai}tombol('Aduk');${usai}await harap('10 g','tetap');for(let k=0;k<4;k++){tombol('+ 10 g garam');${usai}}tombol('Aduk');${usai}await harap('50 g pada 20 derajat','jenuh');tombol('Air 80 °C');tombol('Aduk');${usai}await harap('50 g pada 80 derajat','panas');`},
  'filtrasi-penyaringan': {
    ayak: `geser(0,6);tombol('Ayak');${terayak}await harap('lubang 5 mm','jagung');tombol('Lanjut dengan yang di nampan');geser(0,4);tombol('Ayak');${terayak}await harap('lalu lubang 2 mm','hijau');tombol('Campur lagi');geser(0,1);tombol('Ayak');${terayak}await harap('lubang 0,3 mm','tepung');`,
    magnet: `for(const n of ['Paku besi','Klip kertas','Baut baja','Koin Rp1.000']){tombol(n);await tunggu(600)}await harap('empat benda berbahan besi','empat');tombol('Koin Rp500');await tunggu(600);await harap('kedua koin','koin');for(const n of ['Kaleng aluminium','Kawat tembaga']){tombol(n);await tunggu(600)}await harap('tiga logam lain','logam');`},
  'kristalisasi-evaporasi': {
    tambak: `for(let k=0;k<2;k++){tombol('Lewati 5 hari');${usai}}await harap('hari ke-10','asin');tombol('Lewati 5 hari');${usai}tombol('Lewati 1 hari');${usai}await harap('hari ke-16','kristal');tombol('Hujan semalam');${usai}await harap('hujan','hujan');`,
    dingin: `geser(0,40);await harap('40 derajat','tawas');geser(0,20);await harap('20 derajat','garam');geser(0,80);await harap('dipanaskan lagi','panas');`},
  'distilasi-penyulingan': {suling: `const suhu=()=>parseFloat([...document.querySelectorAll('[data-alat="suling"] svg text')].map(t=>t.textContent).find(t=>t.endsWith(' °C')));tombol('Nyalakan pemanas');${sampai('suhu()>=70')}tombol('Ganti labu');await harap('diganti pada 70 derajat','aseton');${sampai('$$("button").some(b=>b.disabled)')}await harap('sampai labunya hampir kering','air');tombol('Ulangi');tombol('Nyalakan pemanas');${sampai('suhu()>=57')}tombol('Matikan air pendingin');await tunggu(2500);await harap('tanpa air pendingin','lepas');`},
  'sublimasi': {sublim: `geser(0,3);await harap('30 menit','basah');geser(0,5);await harap('3 jam','hilang');geser(0,9);await harap('3 bulan','lambat');`},
  'kromatografi-kertas': {kroma: `geser(0,16);await harap('16 menit','pisah');tombol('Pena C');await harap('pena C','mirip');tombol('Pena B');await harap('pena B','cocok');`},
  'ekstraksi-dekantasi-sentrifugasi': {
    putar: `for(let k=0;k<6;k++){tombol('Jalankan 10 menit');${usai}}await harap('didiamkan 60 menit','diam');tombol('1.500 × g');tombol('Jalankan 10 menit');${usai}await harap('1.500 x g','cepat');tombol('500 × g');tombol('Jalankan 10 menit');${usai}tombol('Jalankan 10 menit');${usai}await harap('500 x g dua kali','lima');`,
    corong: `tombol('Buka keran');${sampai(isi('corong') + '.includes("59 mL air")')}tombol('Tutup keran');await harap('ditutup di batasnya','air');tombol('Ganti gelas');tombol('Buka keran');${sampai(tombolIni('Buka keran') + '?.disabled')}await harap('minyak di gelas kedua','minyak');tombol('Ulangi');tombol('Buka keran');${sampai(isi('corong') + '.includes("5 mL minyak")')}tombol('Tutup keran');await harap('terlambat ditutup','lewat');`},
  'pengolahan-limbah-air': {
    jernih: `tombol('Saring kasar');tombol('Beri tawas');tombol('Endapkan');${usai}tombol('Saring pasir');await harap('sesudah saringan pasir','jernih');tombol('Beri klorin');await harap('sesudah klorin','aman');tombol('Air laut di muara');tombol('Saring kasar');tombol('Beri tawas');tombol('Endapkan');${usai}tombol('Saring pasir');tombol('Membran');await harap('sesudah membran','tawar');`,
    urut: `tombol('Dekatkan magnet');await harap('magnet','besi');tombol('Ayak 5 mm');tombol('Beri air');tombol('Uapkan airnya');await harap('ayak, saring, uapkan','garam','semua');`},
};
