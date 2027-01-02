/* Langkah menyelesaikan misi tiap alat, dijalankan oleh `node contoh/uji/cek.js learn "Data dan Diagram"`. */
module.exports = {
  'konsep-data-dan-pengumpulan': {pilah: `await kosong('belum dipilah');for(const n of ['Numerik diskret','Numerik kontinu','Kategorik','Kategorik','Numerik kontinu','Numerik diskret','Kategorik','Numerik kontinu'])tombol(n);await harap('semua dipilah','semua','sempurna');`},
  'tabel-distribusi-frekuensi': {turus: `await kosong('belum dicatat');tombol('Bus');for(const i of [0,3,0,1,0,3,2,0,3,0,3,1,0,2,3,0,3,0])tombol(['Mobil','Bus','Truk','Sepeda'][i]);await harap('semua lewat','lima','selesai');`},
  'diagram-garis': {kecambah: `await kosong('hari ke-2');geser(0,5);await harap('hari ke-5','tercepat');geser(0,8);await harap('hari ke-8','akhir');`},
  'diagram-lingkaran-persen-derajat': {juring: `await kosong('8 dan 5');geser(0,5);await harap('jalan kaki 5','seperempat','setengah');geser(1,3);await harap('sepeda 3','limabelas');`},
  'memilih-diagram-yang-tepat': {'pilih-diagram': `tombol('Titik');await kosong('titik');tombol('Batang');await harap('batang','banding');tombol('Pertanyaan 2');tombol('Garis');await harap('garis','ubah');tombol('Pertanyaan 3');tombol('Lingkaran');await harap('lingkaran','bagian');`},
  'analisis-diagram-menyesatkan': {sumbu: `await kosong('mulai dari 0');geser(0,56);await harap('56','dua');geser(0,60);await harap('60','empat');geser(0,0);await harap('kembali ke 0','jujur');`},
};
