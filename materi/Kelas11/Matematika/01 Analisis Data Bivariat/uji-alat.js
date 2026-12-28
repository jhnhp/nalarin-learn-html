/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
const TITIK = `const isi=(...Y)=>Y.forEach((y,i)=>{const g=$$('g[role=slider]')[i];for(let k=0;k<40&&+g.getAttribute('aria-valuenow')!==y;k++)g.dispatchEvent(new KeyboardEvent('keydown',{key:+g.getAttribute('aria-valuenow')<y?'ArrowUp':'ArrowDown',bubbles:true}))});`;
module.exports = {
  'data-kategorikal-dan-numerikal': {
    jenis: `tombol('Angka');tombol('Label');tombol('Rata-ratakan');await harap('nomor punggung dirata-ratakan','coba');['Label','Angka','Label','Angka','Label','Angka'].forEach(t=>tombol(t));await harap('delapan kartu','semua');`,
    telur: `geser(0,50);geser(1,60);await harap('50 dan 60','resmi');geser(0,53);await harap('53 dan 60','rata');tombol('Simpan kelompoknya');tombol('Kembalikan beratnya');await harap('dikembalikan','kembali');`},
  'pengertian-data-bivariat': {pasang: `tombol('Telapak',1);await harap('tinggi dan telapak','angka');tombol('Angkutan',0);tombol('Sepatu',1);await harap('angkutan dan sepatu','label');tombol('Tinggi',0);await harap('tinggi dan sepatu','campur');`},
  'tabel-silang-dan-frekuensi-relatif-bersyarat': {silang: `const sel=k=>$('[data-sel="'+k+'"]').onclick();'02 10 01 02 10 12 00 02 11 01 10 02'.split(' ').forEach(sel);await harap('dua belas pembeli','urut');sel('10');await harap('3 dari 12','seperempat');`},
  'asosiasi-dua-variabel': {kelompok: `geser(1,20);await harap('40 dan 20','sama');geser(1,30);await harap('40 dan 30','tipu');`},
  'diagram-pencar-pola-sebaran': {titik: `${TITIK}isi(2,3,4,5,6,7,8);await harap('lurus naik','naik');isi(8,7,6,5,4,3,2);await harap('lurus turun','turun');isi(2,5,7,8,7,5,2);await harap('parabola','lengkung');`},
  'korelasi-dan-sebab-akibat': {bangau: `tombol('Luas dan bangau');tombol('Luas dan bayi');await harap('dua diagram luas','luas');tombol('Per 1.000');await harap('per 1.000 km²','adil');`},
  'kovarians-dan-arah-korelasi': {kuadran: `${TITIK}isi(6,5,4,3,2);await harap('turun','negatif');isi(2,4,2,4,2);await harap('naik turun','nol');isi(2,4,3,6,5);tombol('Ubah tinggi');await harap('milimeter','satuan');`},
  'koefisien-korelasi-pearson': {tebakr: `const tebak=v=>{geser(0,v);tombol('Periksa')};tebak(.8);await harap('tebakan pertama','satu');tombol('Titik berikutnya');tebak(-.5);tombol('Titik berikutnya');tebak(.2);await harap('tebakan ketiga','tiga');`},
  'garis-regresi-linear-ols': {garis: `geser(0,0);geser(1,5);await harap('mendatar di 5','nol');geser(0,1.2);await harap('kemiringan 1,2','kecil');`},
  'analisis-residual-dan-plot-sisaan': {kuartet: `tombol('Lihat plot residual');await harap('data 1','acak');tombol('Data 2');await harap('data 2','lengkung');tombol('Data 4');await harap('data 4','sendiri');`},
  'koefisien-determinasi-r2': {jelas: `geser(0,.5);await harap('kemiringan 0,5','separuh');geser(0,1.2);await harap('kemiringan 1,2','habis');`},
  'interpolasi-ekstrapolasi-dan-pencilan': {jangkauan: `geser(0,8.5);await harap('8,5 tahun','dalam');geser(0,32.5);await harap('32,5 tahun','rekor');`},
  'titik-berpengaruh': {pencilan: `geser(0,12);geser(1,12);await harap('P di kanan atas','semu');geser(1,.5);await harap('P di kanan bawah','balik');`},
};
