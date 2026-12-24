/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
// menunggu sampai gerakannya selesai, yaitu saat tidak ada lagi tombol yang dimatikan
const usai = 'for(let i=0;i<200;i++){await tunggu(200);if(!$$("button").some(b=>b.disabled))break}';
module.exports = {
  '01-organ-saluran-pernapasan': {tenggorok: `tombol('Dinding trakea');await tunggu(4500);await harap('debu terbawa naik','silia');tombol('Kembali ke leher');${usai}tombol('Telan sesuap nasi');${usai}await harap('menelan','telan');tombol('Telan saat tertawa');${usai}await harap('menelan sambil tertawa','tersedak');`},
  '02-mekanisme-pernapasan-dada-perut': {paru: `tombol('Tutup pipa');await tunggu(700);geser(0,100);await tunggu(2800);tombol('Lepaskan jari');await tunggu(1800);await harap('ditarik saat tertutup, lalu dilepas','urutan');geser(0,0);await tunggu(2500);tombol('Napas otomatis');await tunggu(4400);await harap('satu putaran napas','otomatis');tombol('Hentikan napas');await tunggu(2200);tombol('Lubangi botol');await tunggu(400);geser(0,100);await tunggu(2500);await harap('ditarik saat berlubang','bocor');`},
  '03-volume-kapasitas-paru': {spiro: `tombol('Napas biasa');await tunggu(2600);tombol('Sesudah lari');tombol('Napas cepat');await tunggu(1900);await harap('istirahat lalu sesudah lari','tidal');tombol('Tarik sedalam');tombol('Embuskan');await tunggu(3900);await harap('dari penuh sampai habis','vital');tombol('Embuskan');await tunggu(1900);await harap('embus lagi di dasar','sisa');`},
};
