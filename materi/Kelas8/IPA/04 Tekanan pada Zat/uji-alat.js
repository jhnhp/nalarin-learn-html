/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
// menunggu sampai gerakannya selesai, yaitu saat salah satu tombolnya bisa ditekan lagi
const usai = 'await tunggu(60);for(let i=0;i<200;i++){if($$(".deret .btn").some(b=>!b.disabled))break;await tunggu(60)}';
module.exports = {
  'tekanan-zat-padat': {paku: `const buku=async n=>{for(let k=0;k<n;k++){tombol('Tambah buku');${usai}}};await buku(1);await harap('1 paku, 1 buku','satu');tombol('100');${usai}await buku(6);await harap('100 paku, 6 buku','utuh');tombol('9');${usai}await buku(3);await harap('9 paku, 3 buku','batas');`},
  'tekanan-hidrostatis': {
    botol: `tombol('semua');await harap('botol penuh, ketiganya dibuka','semua');geser('Tinggi air',20);await harap('air tinggal 20 cm','kering');geser('Tinggi air',24);geser('Balok',4);await harap('diganjal 12 cm','ganjal');`,
    selam: `geser('Kedalaman',10);tombol('Catat');geser('Kedalaman',20);tombol('Catat');await harap('10 lalu 20 m di air laut','dua');tombol('tawar');tombol('Catat');tombol('Laut Mati');tombol('Catat');await harap('air tawar dan Laut Mati di 20 m','cair');tombol('laut');geser('Kedalaman',70);await harap('70 m di laut','bajo');`},
  'hukum-utama-hidrostatis-bejana': {bejana: `tombol('Tuang air');await tunggu(1900);geser('Kemiringan',16);await harap('miring 16 derajat','miring');tombol('Air dan minyak');for(let k=0;k<3;k++){tombol('Tuang minyak');await tunggu(2400)}await harap('minyak 15 cm','minyak');geser('Garis ukur',-6);await harap('garis ukur tepat di batas','garis');`},
  'hukum-pascal': {dongkrak: `const selesai=async()=>{${usai}};geser('Luas penghisap kecil',5);geser('Luas penghisap besar',600);tombol('Pompa');await selesai();await harap('5 dan 600 cm2, 100 N','angkat');geser('Gaya',300);for(let k=0;k<3;k++){tombol('Pompa 10');await selesai()}await harap('naik 5 cm','tinggi');tombol('Ada gelembung');tombol('Pompa');await selesai();await harap('sekali pompa dengan gelembung','udara');`},
};
