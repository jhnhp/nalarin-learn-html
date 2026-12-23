/* Langkah menyelesaikan misi tiap alat, dijalankan oleh `node contoh/uji/cek.js learn "Statistika"`. */
module.exports = {
  'ukuran-pemusatan-mean': {jungkat: `await tunggu(300);if(misi().length)L.push('misi selesai sebelum digeser');geser(0,5);await harap('Seimbang di 5','awal');const t=akar.querySelector('[data-t="t5"]');t.dispatchEvent(new MouseEvent('click',{bubbles:true}));await harap('5 beban','tambah');`},
  'pengaruh-pencilan-outlier': {gaji: `geser(0,6);await harap('mean = median','sama');geser(0,20);await tunggu(400);if(misi().includes('lewat'))L.push('20 juta dianggap cukup');geser(0,21);await harap('mean lewat enam gaji','lewat');`},
  'ukuran-penyebaran-jangkauan': {rentang: `geser(0,3);await harap('jangkauan 12','sama');geser(0,0);await harap('jangkauan 0','nol');geser(0,20);await harap('jangkauan 80','lebar');`},
  'kuartil-data-tunggal': {potong: `geser(0,1.5);geser(1,3.5);geser(2,5.5);await harap('8 data','genap');tombol('7 data');geser(0,1);geser(1,3);geser(2,5);await harap('7 data','ganjil');`},
  'interpretasi-pengambilan-keputusan': {laga: `geser(0,8);await harap('target 8','aman');geser(0,13);await harap('target 13','nekat');`},
};
