/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
// mengetuk benda di dalam gambar, beberapa kali
const ketuk = (nama, kali = 1) => `for(let i=0;i<${kali};i++){$('[data-t="${nama}"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));await tunggu(60)}`;
// menunggu sampai tombol berteks itu bisa ditekan
const siap = nama => `for(let i=0;i<300;i++){await tunggu(60);const b=$$('button').find(b=>b.textContent.trim().startsWith(${JSON.stringify(nama)}));if(b&&!b.disabled)break}`;
// misi yang belum boleh tercentang pada keadaan ini
const belum = (ket, kunci) => `await tunggu(700);if(misi().includes('${kunci}'))L.push('${ket}: ${kunci} sudah tercentang');`;
module.exports = {
  'peran-tanah-ekosistem': {
    sarapan: `${ketuk('telur', 3)}await harap('telur ditelusuri','telur');${ketuk('piring')}${ketuk('meja', 2)}await harap('piring dan meja','benda');${ketuk('nasi')}tombol('Tandai tersisa');tombol('Hilangkan tanah');${siap('Kembalikan')}${belum('nasi ditandai', 'sisa')}tombol('Kembalikan');${ketuk('nasi')}tombol('Batal ditandai');${ketuk('ikan')}tombol('Tandai tersisa');${ketuk('garam')}tombol('Tandai tersisa');tombol('Hilangkan tanah');${siap('Kembalikan')}await harap('ikan dan garam tersisa','sisa');`,
    gambut: `geser(1,18);${belum('18 tahun, 99 cm', 'amblas')}geser(1,19);await harap('80 cm selama 19 tahun','amblas');geser(0,50);${belum('50 cm', 'separuh')}geser(0,40);await harap('40 cm','separuh');`},
  'proses-pembentukan-tanah': {
    pecah: `tombol('Pecah');${belum('8 keping', 'luas')}tombol('Pecah');await harap('64 keping','luas');geser(0,10);tombol('Pecah');${belum('512 keping, 10.000 tahun', 'habis')}tombol('Pecah');geser(0,4);${belum('4.096 keping, 4.000 tahun', 'habis')}geser(0,5);await harap('4.096 keping, 5.000 tahun','habis');`,
    waktu: `geser(0,8);await harap('lava, kering, tanpa tumbuhan','lambat');tombol('Abu gunung api');tombol('Panas');geser(0,1);${belum('tanpa tumbuhan', 'rakata')}tombol('Ada tumbuhan');await harap('abu 100 tahun','rakata');tombol('Lava keras');geser(0,4);${belum('lava 2.000 tahun', 'ladang')}geser(0,5);await harap('lava 4.000 tahun','ladang');`},
  'komponen-penyusun-tanah': {
    bongkar: `tombol('Tuangi air');${siap('Tuangi')}${belum('kebun segar dituangi', 'muat')}tombol('Oven');${siap('Tuangi')}${belum('baru dioven', 'isi')}tombol('Tuangi air');${siap('Tuangi')}await harap('tanah kering dituangi','muat');tombol('Tanur');${belum('dibakar saat basah', 'isi')}tombol('Oven');${siap('Tuangi')}tombol('Tanur');${siap('Tuangi')}await harap('tinggal mineral','isi');tombol('Jalan setapak');tombol('Tuangi air');${siap('Tuangi')}${belum('jalan setapak dituangi', 'sesak')}tombol('Sawah');tombol('Tuangi air');${siap('Tuangi')}await harap('sawah dituangi','sesak');`},
  'profil-horizon-tanah': {
    gali: `geser(0,15);${belum('15 cm', 'separuh')}geser(0,20);await harap('20 cm','separuh');geser(0,115);${belum('115 cm', 'mentok')}geser(0,140);await harap('sekop mentok','mentok');tombol('B');${ketuk('0')}tombol('A');tombol('O');${ketuk('1')}tombol('A');${ketuk('2')}tombol('B');${ketuk('3')}tombol('C');${ketuk('4')}${belum('empat papan', 'nama')}tombol('R');await harap('lima papan','nama');`,
    cuci: `const hujani=async n=>{for(let i=0;i<n;i++){tombol('Satu musim');${siap('Satu musim')}}};tombol('Tanpa pohon');await hujani(3);${belum('3 musim tanpa pohon', 'pindah')}await hujani(1);await harap('4 musim tanpa pohon','pindah');await hujani(2);${belum('6 musim tanpa pohon', 'tetap')}tombol('Ulang');tombol('Ada pohon');await hujani(5);${belum('5 musim', 'tetap')}await hujani(1);await harap('6 musim ada pohon','tetap');`},
  'sifat-fisika-tanah': {
    botol: `geser(0,1);${belum('10 detik', 'pasir')}geser(0,2);await harap('1 menit','pasir');geser(0,6);${belum('1 hari', 'tiga')}geser(0,7);await harap('2 hari','tiga');tombol('Sawah');tombol('Ini lempung');${belum('sawah', 'lempung')}tombol('Pantai');tombol('Ini lempung');${belum('pantai', 'lempung')}tombol('Kebun');tombol('Ini lempung');await harap('kebun','lempung');`,
    resap: `tombol('Tuang 400');${siap('Tuang')}geser(0,8);${belum('lempung 12 jam', 'genang')}${ketuk('2')}await harap('liat 12 jam','genang');${belum('liat 12 jam', 'boros')}${ketuk('0')}await harap('pasir 12 jam','boros');${ketuk('3')}${belum('60 pasir 10 liat', 'racik')}geser(1,45);await harap('45 pasir, 45 debu, 10 liat','racik');`},
  'sifat-kimia-tanah': {
    kapur: `geser(0,7);${belum('tanah liat, 7 ton', 'pas')}geser(0,8);await harap('tanah liat, 8 ton','pas');geser(0,2.5);await tunggu(500);tombol('Berpasir');${belum('2,5 ton di dua tanah', 'beda')}geser(0,3);await tunggu(500);tombol('Tanah liat');await harap('3 ton di dua tanah','beda');geser(0,12);${belum('tanah liat, 12 ton', 'kuning')}tombol('Berpasir');geser(0,4.5);${belum('berpasir, 4,5 ton', 'kuning')}geser(0,5);await harap('berpasir, 5 ton','kuning');`},
  'biologi-tanah-mikroba': {
    mikro: `${ketuk('cacing')}${belum('cacing saja', 'lorong')}${ketuk('semut')}await harap('cacing dan semut','lorong');geser(0,2);await tunggu(2600);${ketuk('nematoda')}${ketuk('protozoa')}${belum('100 kali, belum ada jamur', 'akar')}${ketuk('akar')}await harap('mikoriza','akar');${ketuk('benang')}${belum('satu pengurai', 'urai')}${ketuk('lup')}await tunggu(1500);${ketuk('bakteri')}await harap('jamur dan bakteri','urai');`},
};
