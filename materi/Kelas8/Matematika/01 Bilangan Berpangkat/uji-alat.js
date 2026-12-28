/* Langkah menyelesaikan misi tiap alat, dijalankan oleh `node contoh/uji/cek.js learn "Bilangan Berpangkat"`. */
module.exports = {
  'konsep-pangkat-bulat-positif': {lipat: `geser(0,20);await kosong('20 lipatan');geser(0,21);await harap('21 lipatan','monas');geser(0,42);await harap('42 lipatan','bulan');`},
  'sifat-perkalian-pembagian-pangkat': {faktor: `geser(0,5);geser(1,4);await harap('5 dan 4 dikali','gabung');tombol('Dibagi');geser(0,6);geser(1,3);await harap('6 dan 3 dibagi','coret');`},
  'sifat-pemangkatan-bilangan': {kelompok: `geser(0,3);geser(1,4);await harap('4 kelompok','empat');geser(0,4);geser(1,3);await harap('3 kelompok','tiga');`},
  'notasi-ilmiah-bentuk-baku': {koma: `for(let i=0;i<8;i++)tombol('← Koma');await harap('Bulan','besar');tombol('Sel darah');for(let i=0;i<6;i++)tombol('Koma ke kanan');await harap('sel darah merah','kecil');`},
  'konsep-bentuk-akar': {sisi: `geser(0,5);await harap('sisi 5','bulat');geser(0,3.6);tombol('+ 0,01');await harap('sisi 3,61','tiga');`},
  'menyederhanakan-bentuk-akar': {'ubin-akar': `geser(0,3);await harap('45','a');tombol('Luas 48');geser(0,2);await tunggu(600);if(misi().includes('b'))L.push('2 akar 12 dianggap selesai');geser(0,4);await harap('48','b');tombol('Luas 98');geser(0,7);await harap('98','c');`},
  'operasi-hitung-bentuk-akar': {batang: `geser(0,2);await harap('akar 12','satu');tombol('√12 +');geser(0,5);await harap('jumlahnya','dua');`},
  'merasionalkan-penyebut-sederhana': {pengali: `tombol('× √2/√2');await harap('akar per akar','tepat');tombol('× √2/1');await harap('akar per satu','berubah');`},
};
