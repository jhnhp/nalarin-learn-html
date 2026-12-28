/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'tabel-distribusi-frekuensi-kelompok': {kelas: `geser(0,0);await harap('lebar 2','rinci');geser(0,3);await harap('lebar 25','kasar');geser(0,2);await harap('lebar 10','pas');`},
  'histogram-dan-poligon-frekuensi': {batang: `tombol('Tampilkan poligon');await harap('poligon','poligon');tombol('41–50');geser(0,7);await harap('7 dari 35','duapuluh');for(const [t,f] of [['1–10',12],['11–20',9],['21–30',6],['31–40',4],['41–50',2]]){tombol(t);geser(0,f)}await harap('makin pendek','ekor');`},
  'ogive-frekuensi-kumulatif': {ogive: `geser(0,23.5);await harap('23,5 menit','separuh');geser(0,34);await harap('34 menit','sepuluh');`},
  'rata-rata-median-modus': {jungkat: `geser(0,5);await harap('tumpuan di 5','datar');geser(1,13);await harap('ungu di 13','enam');geser(1,14);await harap('ungu di 14','beda');`},
  'mean-data-kelompok': {wakil: `tombol('Pindahkan');await tunggu(1100);await harap('lebar 10','pindah');tombol('Lebar 25');await harap('lebar 25','kasar');`},
  'median-data-kelompok': {belah: `geser(0,23.5);await harap('23,5','tengah');geser(0,15);await harap('15','seperempat');`},
  'kuartil-dan-persentil-kelompok': {antre: `geser(0,8);await harap('8 orang','antara');geser(0,9);await harap('9 orang','tepat');`},
  'diagram-kotak-garis-dan-pencilan': {kotak: `geser(0,19);await harap('19 menit','belum');geser(0,20);await harap('20 menit','sudah');`},
  'ukuran-penyebaran-varians-sd': {simpangan: `const isi=async(v,...k)=>{for(let i=0;i<4;i++){tombol('Data '+(i+1));geser(0,v[i])}await harap(v.join(),...k)};await isi([4,4,8,8],'dua');await isi([6,6,6,6],'nol');await isi([1,1,11,11],'lebar');`},
  'diagram-pencar-scatter-plot': {pencar: `geser(0,4);geser(1,37);await harap('4x + 37','pas','ramal');`, korelasi: `geser(0,-.9);await harap('-0,9','negatif');geser(0,0);await harap('0','nol');`},
  'interpretasi-kritis-distribusi': {gaji: `geser(0,12);await harap('12 juta','enam');geser(0,48);await harap('48 juta','dua');`},
};
