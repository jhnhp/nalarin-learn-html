/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'tiga-tingkat-keanekaragaman': {kebun: `tombol('Datangkan');await harap('satu varietas','habis');geser(0,3);tombol('Datangkan');await harap('tiga varietas','separuh');geser(0,6);tombol('Datangkan');await harap('enam varietas','aman');`},
  'biogeografi-biodiversitas-indonesia': {
    'zaman-es': `geser(0,120);await harap('120 m lebih rendah','surut');tombol('Tampilkan garis');await harap('garis Wallace','garis');`,
    fauna: `const W=['Barat','Timur','Tengah','Barat','Timur','Tengah','Barat','Tengah','Timur'];for(let i=0;i<9;i++){tombol(W[i]);if(i===2)await harap('tiga hewan','tiga');if(i<8)tombol('Hewan berikutnya')}await harap('sembilan hewan','semua');`},
  'manfaat-dan-ancaman-biodiversitas': {habitat: `geser(0,60);await harap('60% dibuka','luas');$$('.segmen')[0].children[1].click();geser(0,0);await harap('terpotong jalan','potong');tombol('Bangun koridor');await harap('koridor','koridor');`},
  'strategi-konservasi-biodiversitas': {kultur: `geser(0,1);geser(1,4);geser(2,3);await harap('1 x 4^3','enampuluh');geser(1,5);await harap('1 x 5^3','seratus');geser(2,4);await harap('1 x 5^4','satu');`},
  'sistem-klasifikasi-tiga-domain': {
    dna: `const p=j=>$$('.segmen')[0].children[j].click();p(0);await harap('kuda nil','dekat');p(3);await harap('hiu','jauh');p(2);await harap('keempatnya','semua');`,
    kingdom: `const J=[['Tidak'],['Ya','Tidak'],['Ya','Ya','Ya'],['Ya','Ya','Tidak','Ya'],['Ya','Ya','Tidak','Tidak']];for(let i=0;i<5;i++){for(const j of J[i])tombol(j);if(i===1)await harap('dua makhluk','dua');if(i<4)tombol('Makhluk berikutnya')}await harap('lima makhluk','semua');`},
  'dunia-bakteri-dan-archaea': {gram: `tombol('1.');tombol('2.');tombol('3.');await harap('setelah alkohol','luntur');tombol('4.');await harap('setelah safranin','selesai');`},
  'dunia-fungi-mikoriza-liken': {serasah: `const p=j=>$$('.segmen')[0].children[j].click();geser(0,4);await harap('4 minggu','separuh');geser(0,24);await harap('24 minggu','habis');p(1);await harap('steril','steril');`},
  'interaksi-komunitas-dinamis': {wereng: `tombol('Jalankan');await tunggu(3600);await harap('60 hari','tanpa');tombol('Semprot');tombol('Jalankan');await tunggu(3600);await harap('setelah disemprot','meledak');`},
  'aliran-energi': {
    piramida: `geser(1,10);geser(0,80000);await harap('80.000 kJ, 10%','delapanpuluh');geser(1,20);await harap('80.000 kJ, 20%','delapan');geser(1,5);geser(0,20000);await harap('20.000 kJ, 5%','kecil');`,
    jaring: `const k=n=>$$('[data-hewan="'+n+'"]')[0].dispatchEvent(new MouseEvent('click',{bubbles:true}));k('udang');await harap('udang','udang');k('bangau');await harap('bangau','puncak');k('tumbuhan');await harap('tumbuhan','dasar');`},
};
