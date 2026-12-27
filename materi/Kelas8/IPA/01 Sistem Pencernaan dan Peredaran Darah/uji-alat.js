/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
// menunggu sampai sebuah syarat terpenuhi
const sampai = syarat => `for(let i=0;i<900;i++){await tunggu(60);if(${syarat})break}`;
const tombolIni = nama => `$$("button").find(b=>b.textContent.trim()===${JSON.stringify(nama)})`;
// menekan tombol, lalu menunggu sampai tombol penanda bisa ditekan lagi (gerakannya selesai)
const tekan = (nama, penanda = nama) => `tombol(${JSON.stringify(nama)});await tunggu(80);${sampai(`${tombolIni(penanda)}&&!${tombolIni(penanda)}.disabled`)}`;
module.exports = {
  'nutrisi-uji-makanan': {
    uji: `tombol('Mangkuk biru');${tekan('Lugol')}tombol('Mangkuk hijau');${tekan('Lugol')}await harap('lugol di kedua bakso','bakso');tombol('Pisang mentah');${tekan('Lugol')}tombol('Pisang matang');${tekan('Lugol')}${tekan('Benedict', 'Panaskan')}${tekan('Panaskan', 'Lugol')}await harap('kedua pisang','pisang');tombol('Susu');${tekan('Benedict', 'Panaskan')}${tekan('Panaskan', 'Lugol')}${tekan('Biuret')}${tekan('Kertas buram')}await harap('susu','tiga');`,
    piring: `for(const n of ['Nasi','Telur rebus','Tempe','Bayam','Pisang'])tombol(n);await harap('kelima makanan','seimbang');tombol('Kosongkan piring');for(const n of ['Nasi','Nasi','Gula'])tombol(n);await harap('nasi dua porsi dan gula','kurang');tombol('Tempe');for(let k=0;k<2;k++)tombol('Minyak');await harap('tempe goreng','goreng');`},
  'saluran-pencernaan-organ': {
    jalan: `${tekan('Kunyah', 'Telan')}${tekan('Telan', 'Putar')}await tunggu(700);if(misi().length)L.push('jalan: tercentang sebelum digeser');geser(0,1.5);await harap('1 jam 30 menit','asam');for(const n of ['hati','empedu','pankreas']){$('[data-t="'+n+'"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));await tunggu(150)}await harap('tiga organ pembantu','kelenjar');geser(0,28);$('[data-t="besar"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));await harap('usus besar sesudah 28 jam','lama');`,
    telan: `tombol('Terbalik');await tunggu(1500);${tekan('Telan')}await harap('terbalik, otot bekerja','balik');tombol('Tegak');await tunggu(1500);${tekan('Telan')}await harap('tegak dan terbalik','sama');tombol('Otot tidak bekerja');tombol('Terbalik');await tunggu(1500);${tekan('Telan')}await harap('terbalik tanpa otot','tanpa');`},
  'kelenjar-enzim-pencernaan': {
    enzim: `const uji=async(t,p)=>{geser(0,t);if(p)geser(1,p);${tekan('Uji 10 menit')}};await uji(60);tombol('Enzim yang tadi');await uji(37);await harap('direbus lalu 37 derajat','rusak');tombol('Enzim baru');await uji(5);tombol('Enzim yang tadi');await uji(37);await harap('didinginkan lalu 37 derajat','dingin');tombol('Pepsin');await uji(37,2);await harap('pepsin pada pH 2','asam');`,
    empedu: `const S=i=>$$('.saklar input')[i].click();S(0);${tekan('Kocok', 'Tunggu 30 menit')}await harap('empedu, lalu dikocok','butir');${tekan('Tunggu 30 menit', 'Ulang')}await harap('empedu saja, 30 menit','bukan');S(1);${tekan('Kocok', 'Tunggu 30 menit')}${tekan('Tunggu 30 menit', 'Ulang')}await harap('empedu dan lipase','lipase');`},
  'pencernaan-mekanik-kimiawi': {
    usus: `const S=i=>$$('.saklar input')[i].click();S(2);await harap('hanya mikrovili','terbesar');S(0);await tunggu(1100);if(misi().includes('seliak'))L.push('usus: seliak tercentang sebelum lengkap');S(1);await harap('ketiganya','penuh');S(1);await harap('vili diratakan','seliak');`,
    kunyah: `${tekan('Beri enzim')}await harap('utuh sampai habis','utuh');geser(0,5);await harap('10 x 10 x 10','sepuluh');geser(0,4);${tekan('Beri enzim')}await harap('8 x 8 x 8 sampai habis','cepat');`},
  'gangguan-pencernaan': {
    kolon: `geser(0,30);geser(1,8);await tunggu(700);if(misi().includes('lunak'))L.push('kolon: lunak tercentang sebelum sembelit');geser(0,10);geser(1,4);await harap('serat 10 g, 4 gelas','sembelit');geser(0,30);geser(1,8);await harap('serat 30 g, 8 gelas','lunak');$$('.saklar input')[0].click();await harap('infeksi','diare');`,
    gejala: `const T=n=>$('[data-t="'+n+'"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));T('lambung');await tunggu(600);T('kerongkongan');tombol('Anak 2');T('besar');T('halus');tombol('Ini darurat');await tunggu(600);if(misi().length)L.push('gejala: tercentang sebelum waktunya');tombol('Kasus berikutnya');T('besar');await harap('ketiga anak di UKS','uks');tombol('Remaja');tombol('Ini darurat');await harap('kasus keempat ditandai darurat','darurat');T('apendiks');tombol('Kasus berikutnya');T('lambung');await harap('kelima kasus','semua');`},
};
