/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'ruang-sampel-dan-peluang-klasik': {'pasangan-dadu': `geser(0,7);await harap('jumlah 7','banyak');geser(0,4);geser(0,10);await harap('jumlah 4 dan 10','tiga');tombol('Ada angka 6');await harap('angka 6','enam');`},
  'distribusi-frekuensi-relatif-harapan': {'lempar-koin': `const acak=Math.random;let i=0;Math.random=()=>.1;tombol('Ulang');tombol('Lempar 10');await harap('meleset jauh','jauh');Math.random=()=>i++%2?.1:.9;tombol('Ulang');tombol('Lempar 1.000');tombol('Lempar 1.000');await harap('tepat 0,5','dekat');Math.random=acak;`},
  'kejadian-sebaliknya': {roda: `geser(0,2);await harap('2 dari 8','seperempat');geser(0,4);await harap('4 dari 8','sama');geser(0,0);await harap('0 dari 8','pasti');`},
  'kejadian-majemuk-dan-diagram-venn': {venn: `geser(2,0);await harap('irisan kosong','lepas');geser(0,20);geser(1,16);geser(2,6);await harap('20, 16, 6','semua');geser(1,8);geser(2,8);await harap('film di dalam musik','dalam');`},
  'aturan-penjumlahan': {kartu: `const p=(a,b)=>{$$('.segmen')[0].children[a].click();$$('.segmen')[1].children[b].click()};p(0,1);await harap('K dan Q','lepas');p(0,2);await harap('K dan merah','duadelapan');p(4,3);await harap('bergambar dan sekop','duadua');`},
  'kejadian-saling-bebas-stokastik': {luas: `geser(0,.5);geser(1,.5);await harap('0,5 dan 0,5','seperempat');geser(0,.3);geser(1,.4);await harap('0,3 dan 0,4','duabelas');geser(0,.9);geser(1,.1);await harap('0,9 dan 0,1','tepat');`},
  'pengantar-kejadian-bersyarat': {kantong: `tombol('Ambil merah');tombol('Ambil merah');await harap('dua merah','duamerah','setengah');tombol('Dikembalikan');tombol('Ambil merah');tombol('Ambil kuning');await harap('dikembalikan','tetap');`},
  'paling-sedikit-satu': {enam: `geser(0,4);await harap('4 lemparan','setengah');geser(0,13);await harap('13 lemparan','sembilan');`},
  'tabel-kontingensi-dua-arah': {'dua-arah': `const p=(a,b)=>{$$('.segmen')[0].children[a].click();$$('.segmen')[1].children[b].click()};p(1,0);await harap('di antara yang sarapan','sarapan');p(2,0);await harap('di antara yang tidak sarapan','tanpa');p(3,1);await harap('di antara yang mengantuk','balik');`},
  'aplikasi-peluang-pengambilan-keputusan': {tes: `geser(1,1);await harap('positif palsu 1%','tesnya');geser(1,10);geser(0,12);await harap('sakit 12%','penyakitnya');`},
};
