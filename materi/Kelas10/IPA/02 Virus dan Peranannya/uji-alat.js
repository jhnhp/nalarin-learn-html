/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
const pilah = kunci => `for(const t of ${JSON.stringify(kunci)}){tombol(t);await tunggu(60);const b=$$('button').find(x=>x.textContent==='Berikutnya'&&!x.parentNode.classList.contains('hidden'));if(b)b.click();await tunggu(60)}`;
module.exports = {
  'sejarah-penemuan-virus': {saring: `geser(0,3);await harap('200 nm','lolos');geser(0,5);await harap('10 nm','tahan');`},
  'sim/virus': {virus: `geser(0,100);await harap('bakteriofag','dna');tombol('Mosaik');geser(0,100);await harap('mosaik tembakau','batang');tombol('Influenza');geser(0,100);await harap('influenza','amplop');`},
  'hidup-atau-tidak': {ciri: pilah(['Bakteri', 'Keduanya', 'Virus', 'Bakteri', 'Keduanya', 'Virus']) + `await harap('enam ciri','habis','bersih');`},
  'replikasi-siklus-litik': {siklus: `for(let i=0;i<4;i++)tombol('Lanjut');await harap('lisis','litik');tombol('Siklus lisogenik');tombol('Lanjut');tombol('Lanjut');for(let i=0;i<3;i++)tombol('Sel membelah');await harap('8 sel','delapan');tombol('Beri pemicu');tombol('Lanjut');tombol('Lanjut');await harap('pemicu','beralih');`},
  'kunci-dan-gembok': {gembok: `const pilih=(b,i)=>$$('.segmen')[b].querySelectorAll('button')[i].click();for(let c=0;c<3;c++){pilih(1,c);await tunggu(40)}await harap('mosaik tembakau pada tiga sel','tembakau');for(let c=0;c<3;c++){pilih(0,c);pilih(1,c);await tunggu(40)}await harap('tiga pasangan','pasang');`,
    sabun: `geser(0,40);await harap('40 molekul','robek');tombol('Tanpa amplop');geser(0,30);await harap('tanpa amplop','angkat');`},
  'penyakit-virus-pada-manusia': {hujan: `geser(0,2);await harap('dua bulan','cocok');`, jentik: `geser(0,5);await harap('5 hari','nol');geser(0,7);await harap('7 hari','jarang');`},
  'peranan-menguntungkan-virus': {cawan: `for(let i=0;i<3;i++)tombol('Tunggu');await harap('6 jam tanpa fag','kontrol');tombol('Ulang');for(let i=0;i<6;i++)tombol('Teteskan');for(let i=0;i<8;i++)tombol('Tunggu');await harap('enam tetes','separuh');`},
  'vaksinasi-dan-antivirus': {antibodi: `for(let h=0;h<=20;h++){geser(0,h);await tunggu(470)}await harap('belum divaksin','lambat');tombol('Sudah');for(let h=0;h<=8;h++){geser(0,h);await tunggu(470)}await harap('sudah divaksin','cepat');`,
    efikasi: `geser(0,10);geser(1,100);await harap('10 dan 100','sembilan');geser(0,25);await harap('25 dan 100','tujuhlima');geser(0,100);await harap('100 dan 100','nol');`},
};
