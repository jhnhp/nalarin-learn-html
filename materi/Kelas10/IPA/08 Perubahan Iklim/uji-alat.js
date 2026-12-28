/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'cuaca-vs-iklim-dan-atmosfer': {cuaca: `geser(0,30);await harap('Kota A, 30 tahun','tetap');$$('.segmen')[0].children[1].click();await harap('Kota B, 30 tahun','naik');geser(0,6);for(let m=1;m<=35;m++){geser(1,m);await tunggu(470)}await harap('Kota B, 6 tahun','tipu');`},
  'fisika-efek-rumah-kaca-antropogenik': {selimut: `geser(0,560);await harap('560 ppm','timbun');tombol('Biarkan waktu berjalan');await tunggu(3600);await harap('setelah lama','seimbang');$$('.segmen')[0].children[0].click();await harap('tanpa gas rumah kaca','beku');`},
  'penyebab-antropogenik-utama': {karbon: `geser(1,0);geser(2,8);await harap('hutan saja','hutan');geser(0,29);await harap('29 miliar ton','seimbang');geser(0,20);await harap('20 miliar ton','turun');`},
  'satu-liter-bensin': {setara: `const p=j=>$$('.segmen')[0].children[j].click();geser(0,11);geser(1,7);geser(2,8);await harap('heptana','heptana');p(1);geser(0,8);geser(1,5);geser(2,6);await harap('pentana','pentana');p(2);geser(0,3);geser(1,2);geser(2,3);await harap('etanol','etanol');`},
  'feedback-loop-iklim-albedo': {albedo: `const lewat=()=>{for(let i=0;i<5;i++)tombol('Musim panas berikutnya')};geser(0,1);lewat();await harap('tanpa umpan balik','biasa');$$('.segmen')[0].children[1].click();lewat();await harap('dengan umpan balik','balik');geser(0,2);lewat();await harap('2 derajat','separuh');`},
  'dampak-oseanografi-pengasaman-laut': {
    karang: `geser(0,.5);geser(1,12);await harap('0,5 derajat, 12 minggu','tahan');geser(0,1);geser(1,5);await harap('1 derajat, 5 minggu','putih');geser(0,3);geser(1,3);await harap('3 derajat, 3 minggu','cepat');`,
    rob: `geser(0,12);geser(2,30);await harap('laut saja','laut');geser(1,10);await harap('ditambah tanah turun','lantai');geser(0,4);await harap('4 mm dan 10 cm','sepuluh');`},
  'el-nino-dan-la-nina': {enso: `geser(0,0);await harap('angin sangat lemah','el');geser(0,4);await harap('angin sangat kuat','la');geser(0,2);await harap('angin biasa','netral');`},
  'dampak-cuaca-ekstrem-dan-sosial': {nyamuk: `geser(0,1.5);await harap('1,5 derajat','tiga');geser(0,2);geser(1,1500);await harap('2 derajat, 1.500 m','cari');geser(0,4);await harap('4 derajat','semua');`},
  'lapisan-ozon-dan-protokol-montreal': {ozon: `tombol('Langkah berikutnya');tombol('Langkah berikutnya');await harap('satu putaran','satu');tombol('Lakukan 10 putaran');await harap('11 putaran','sepuluh');for(let i=0;i<3;i++)tombol('Lakukan 10 putaran');await harap('40 putaran','habis');`},
  'mitigasi-adaptasi-dan-kebijakan-paris': {kota: `const k=n=>$$('[data-aksi="'+n+'"]')[0].dispatchEvent(new MouseEvent('click',{bubbles:true}));k(0);k(1);k(2);await harap('surya, bus, hutan','emisi');k(0);k(1);k(2);k(5);k(4);k(7);await harap('tanggul, bakau, sirene','lindung');k(5);k(1);k(2);k(3);await harap('bus, hutan, kompos, bakau, sirene','lengkap');`},
};
