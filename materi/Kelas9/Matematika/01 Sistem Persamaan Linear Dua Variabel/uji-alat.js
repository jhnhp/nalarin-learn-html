/* Langkah menyelesaikan misi tiap alat; dijalankan node contoh/uji/cek.js learn "Kelas9/Matematika/01" */
const klik = (t, n) => `for(let i=0;i<${n};i++)$$('button').find(b=>b.getAttribute('aria-label')==='${t}').click();`;
const panah = (k, n) => `for(let i=0;i<${n};i++)$('[role=slider]').dispatchEvent(new KeyboardEvent('keydown',{key:'${k}',bubbles:true}));`;
module.exports = {
  'konsep-pldv-dan-solusi': {belanja: `${klik('Kurangi Jus', 1)}${klik('Tambah Roti', 7)}await harap('(0, 8)','satu');${klik('Tambah Jus', 3)}${klik('Kurangi Roti', 4)}${klik('Tambah Jus', 3)}${klik('Kurangi Roti', 4)}await harap('tiga titik','semua');`},
  'metode-grafik-spldv': {
    susul: `geser(0,6);await harap('menit 6','jauh');geser(0,9);await harap('menit 9','temu');`,
    titik: `${panah('ArrowLeft', 1)}await harap('(4, 5)','satu');${panah('ArrowLeft', 2)}${panah('ArrowDown', 2)}await harap('(2, 3)','dua');`},
  'konsep-spldv-interpretasi-geometri': {'dua-garis': `${klik('Kurangi ruas kanan', 3)}await harap('x − y = 0','titik');${klik('Tambah koefisien y', 3)}await harap('x + 2y = 0','sejajar');${klik('Tambah koefisien x', 1)}${klik('Tambah koefisien y', 2)}${klik('Tambah ruas kanan', 12)}await harap('2x + 4y = 12','berimpit');`},
  'metode-substitusi-spldv': {timbang: `tombol('Ganti melon');await harap('ditukar','ganti');tombol('Bagi');tombol('Tukar lagi');await harap('selesai','selesai');`},
  'metode-eliminasi-spldv': {eliminasi: `tombol('Kurangkan');await harap('dikurangkan','kurang');tombol('Beda');await tunggu(600);tombol('Jumlahkan');await harap('dijumlahkan','tambah');tombol('Belum');tombol('Kurangkan');${klik('Tambah pengali persamaan atas', 4)}${klik('Tambah pengali persamaan bawah', 1)}await harap('× 5 dan × 2','kali');`},
  'metode-campuran-eliminasi-substitusi': {penyebut: `geser(0,4);await harap('× 4','satu');geser(0,12);await harap('× 12','kecil');`},
  'pemodelan-soal-cerita-spldv': {perahu: `geser(0,0);await harap('semua kecil','kecil');geser(0,7);await harap('7 besar','pas');`},
  'bilangan-umur-ukuran': {tukar: `geser(0,9);geser(1,5);await harap('95','enam');geser(0,7);geser(1,2);await harap('72','teka');`},
};
