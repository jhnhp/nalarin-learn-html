/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
const langkah = (...t) => t.map(x => `tombol('${x}');`).join('');
const kali = (n, t) => Array(n).fill(t), B = '← Barat', U = '↑ Utara', S = '↓ Selatan', T = 'Timur →';
module.exports = {
  'titik-acuan-jarak-perpindahan': {jejak: `${langkah(T, T, T)}await harap('30 m ke timur','lurus');tombol('Ulang');${langkah(...kali(4, T), ...kali(3, U))}await harap('40 m dan 30 m','lima');tombol('Ulang');${langkah(T, T, U, U, B, B, S, S)}await harap('pulang','pulang');`},
  'kelajuan-kecepatan': {spidometer: `geser(0,8);await harap('8 m/s','kampung');geser(0,13);await harap('13 m/s','kota');geser(0,15);await harap('15 m/s','tukar');`},
  'gerak-lurus-beraturan': {'tiru-grafik': `for(const [t,v,k] of [['Grafik 1',[3,0,3],'satu'],['Grafik 2',[1,2,5],'dua'],['Grafik 3',[5,1,0],'tiga']]){tombol(t);v.forEach((x,i)=>geser(i,x));tombol('Jalankan');await harap(t,k)}`},
  'percepatan-glbb': {'gerak-mobil': `geser(0,7);tombol('Jalankan');await tunggu(4000);await harap('7 m/s','tetap');tombol('Dipercepat');geser(0,2);geser(1,2);tombol('Jalankan');await tunggu(4000);await harap('2 m/s dan 2 m/s2','cepat');tombol('Diperlambat');geser(0,6);geser(1,1.5);tombol('Jalankan');await tunggu(4000);await harap('6 m/s dan 1,5 m/s2','berhenti');`},
  'konsep-gaya-resultan': {tambang: `geser(0,300);geser(1,450);await harap('300 dan 450','kanan');geser(0,450);await harap('450 dan 450','imbang');geser(0,650);await harap('650 dan 450','balik');`},
  'jenis-jenis-gaya': {timbang: `tombol('Bulan');geser(0,20);await harap('20 kg di Bulan','bulan');tombol('Mars');geser(0,30);await harap('30 kg di Mars','mars');tombol('Bumi');geser(0,4);await harap('4 kg di Bumi','sama');`},
  'gaya-gesek': {'dorong-kotak': `geser(0,85);await harap('85 N di kayu','batas');geser(0,60);await harap('60 N selagi bergerak','tetap');tombol('Hentikan');tombol('Karpet');geser(0,120);await harap('120 N di karpet','karpet');`},
  'hukum-1-newton': {gelinding: `tombol('Rumput');await harap('rumput','rumput');tombol('Es');await tunggu(3000);await harap('es','jauh');tombol('Tanpa');await tunggu(5000);await harap('tanpa gesekan','terus');`},
  'hukum-2-newton': {gerobak: `geser(2,9);geser(0,36);await harap('36 N, 9 kg','empat');geser(1,10);geser(2,10);geser(0,30);await harap('30 N, gesekan 10 N, 10 kg','gesek');geser(0,10);await harap('10 N dan 10 N','diam');`},
  'hukum-3-newton': {'papan-luncur': `geser(1,50);tombol('Dorong!');await tunggu(1500);await harap('50 dan 50','sama');geser(0,40);geser(1,80);tombol('Dorong!');await tunggu(1500);await harap('40 dan 80','dua');centang('dinding');tombol('Dorong!');await tunggu(1500);await harap('dinding','dinding');`},
};
