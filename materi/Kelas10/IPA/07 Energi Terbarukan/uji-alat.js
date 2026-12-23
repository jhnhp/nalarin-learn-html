/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'urgensi-transisi-energi': {bak: `const p=j=>$$('.segmen')[0].children[j].click();p(1);geser(0,3);geser(1,50);await harap('kayu 3 satuan, 50 tahun','kayu');geser(0,8);await harap('kayu 8 satuan','rusak');p(2);await harap('batu bara','batubara');`},
  'bentuk-dan-transformasi-energi': {kelapa: `geser(2,50);await harap('setengah ketinggian','sama');geser(2,0);await harap('di tanah','tanah');geser(0,3);geser(1,10);geser(2,20);await harap('3 kg dari 10 m, tinggal 2 m','besar');`},
  'hukum-kekekalan-energi': {lintasan: `tombol('Lepaskan');await tunggu(9000);await harap('tanpa gesekan','bolakbalik');geser(0,3);tombol('Lepaskan');await tunggu(9000);await harap('gesekan besar','berhenti');`},
  'kalor-dan-suhu': {ketel: `geser(1,1750);geser(2,1);await harap('1.750 W, 1 menit','limapuluh');geser(1,2100);geser(2,2);await harap('2.100 W, 2 menit','cepat');geser(2,3);await harap('2.100 W, 3 menit','didih');`},
  'daya-dan-tagihan-listrik': {rumah: `const k=n=>$$('[data-alat-rumah="'+n+'"]')[0].dispatchEvent(new MouseEvent('click',{bubbles:true}));k(6);geser(0,2);await harap('pendingin 2 jam','satu');geser(0,4);await harap('pendingin 4 jam','ac');k(5);geser(0,2);await harap('ditambah setrika 2 jam','lima');`},
  'energi-surya-fotovoltaik': {panel: `geser(1,-45);await harap('pukul 9, miring 45 ke timur','pagi');geser(0,12);geser(1,0);await harap('pukul 12, mendatar','siang');tombol('Panel mengikuti');await harap('mengikuti Matahari','ikut');`},
  'energi-angin-turbin': {angin: `geser(1,4);await harap('bilah 4 m','bilah');geser(1,2);geser(0,8);await harap('angin 8 m/s','delapan');geser(0,12);geser(1,3);await harap('12 m/s, bilah 3 m','sepuluh');`},
  'energi-air-mikrohidro': {
    mikrohidro: `geser(1,50);await harap('20 m, 50 L/s','tujuh');geser(0,40);await harap('40 m, 50 L/s','sepuluh');geser(1,20);await harap('40 m, 20 L/s','sedikit');`,
    pasang: `for(let t=1;t<=8;t+=.5){geser(0,t);await tunggu(60)}await tunggu(500);geser(0,5);await harap('pukul 5','masuk');geser(0,12);await harap('pukul 12','keluar');`},
  'energi-panas-bumi-geotermal': {'panas-bumi': `geser(0,1.5);await harap('dekat, 1,5 km','dekat');$$('.segmen')[0].children[1].click();geser(0,4.5);await harap('jauh, 4,5 km','jauh');`},
  'bioenergi-dan-biomassa': {biogas: `geser(0,5);await harap('5 sapi','sepuluh');geser(0,8);await harap('8 sapi','limabelas');geser(0,1);await harap('1 sapi','satu');`},
  'merancang-sistem-energi-mandiri': {simpan: `geser(0,4);await harap('4 panel tanpa baterai','gelap');geser(0,5);geser(1,8);await harap('5 panel, 8 kWh','terang');await harap('5 panel, 8 kWh','hemat');`},
};
