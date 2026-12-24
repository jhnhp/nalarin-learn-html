/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
// menunggu sampai gerakannya selesai, yaitu saat tidak ada lagi tombol yang dimatikan
const usai = 'for(let i=0;i<200;i++){await tunggu(200);if(!$$("button").some(b=>b.disabled))break}';
module.exports = {
  '01-organ-saluran-pernapasan': {tenggorok: `tombol('Dinding trakea');await tunggu(4500);await harap('debu terbawa naik','silia');tombol('Kembali ke leher');${usai}tombol('Telan sesuap nasi');${usai}await harap('menelan','telan');tombol('Telan saat tertawa');${usai}await harap('menelan sambil tertawa','tersedak');`},
};
