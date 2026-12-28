/* Langkah menyelesaikan misi tiap alat, dijalankan oleh `node contoh/uji/cek.js learn "Relasi dan Fungsi"`. */
const T = `const tk=t=>{const g=akar.querySelector('[data-t="'+t+'"]');if(g)g.dispatchEvent(new MouseEvent('click',{bubbles:true}));else L.push('tidak ada '+t)};`;
module.exports = {
  'memahami-konsep-relasi': {jajan: T + `tk('a0');tk('b1');await harap('Ani punya dua','dua');tk('b2');tk('a2');tk('b2');await harap('es teh disukai tiga anak','rebut');`},
  'definisi-fungsi-pemetaan': {'mesin-minuman': T + `for(const i of '01230123')tk(i);await harap('mesin 1','fungsi');tombol('Mesin 2');tk('1');await tunggu(400);if(misi().includes('dua'))L.push('satu tekanan dianggap dua hasil');tk('1');await harap('mesin 2','dua');tombol('Mesin 3');tk('3');await harap('mesin 3','nol');`},
  'domain-kodomain-range': {saring: T + `tk('-1');tk('-2');await harap('empat anggota','hemat');for(const i of ['-1','-2','1','0','3'])tk(i);await harap('range 0, 4, 9','sembilan');`},
  'menentukan-bentuk-fungsi': {'tebak-rumus': `const coba=async(a,b,k)=>{geser(0,0);tombol('Masukkan');geser(0,2);tombol('Masukkan');geser(1,a);geser(2,b);tombol('Cek rumusku');await harap(k,k)};await coba(2,4,'satu');tombol('Mesin 2');await coba(-2,5,'dua');tombol('Mesin 3');await coba(4,-3,'tiga');`},
  'korespondensi-satu-satu': {loker: T + `const isi=c=>{[...c].forEach((l,k)=>{tk('k'+k);tk('l'+l)});tombol('Kosongkan')};for(const c of ['012','021','102','120','201'])isi(c);await tunggu(400);if(misi().includes('tiga'))L.push('lima cara dianggap lengkap');isi('210');await harap('enam cara','tiga');tombol('2 kunci');isi('01');isi('10');await harap('dua cara','dua');`},
  'grafik-fungsi-linear': {'titik-garis': `geser(0,1.5);await tunggu(400);if(misi().includes('nol'))L.push('1,5 dianggap ada di domain bulat');tombol('Per 0,5');await harap('x = 1,5','nol');tombol('Real');await harap('semua real','garis');`},
  'penerapan-fungsi-kehidupan': {sandi: `geser(0,3);await harap('geseran 3','satu');tombol('Pesan 2');geser(0,9);await harap('geseran 9','dua');`},
};
