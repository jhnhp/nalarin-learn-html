/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
const pilah = kunci => `for(const t of ${JSON.stringify(kunci)}){tombol(t);await tunggu(60);const b=$$('button').find(x=>x.textContent==='Berikutnya'&&!x.parentNode.classList.contains('hidden'));if(b)b.click();await tunggu(60)}`;
const jepit = daftar => `for(const [n,v,k] of ${JSON.stringify(daftar)}){$$('.segmen button')[n].click();geser(0,0);const i=$('input[type=text]');i.value=v;tombol('Periksa');await harap(k,k)}`;
module.exports = {
  'sains-dan-pengukuran': {tongkat: `geser(0,16);await harap('16 cm','sepuluh');geser(0,23);await harap('23 cm','delapan');`},
  'besaran-satuan-dimensi': {pilah: pilah(['Pokok', 'Turunan', 'Pokok', 'Turunan', 'Pokok', 'Turunan', 'Pokok', 'Turunan']) + `await harap('delapan besaran','habis','bersih');`,
    koma: `for(const [n,v,k] of [[0,5,'rambut'],[1,-6,'bumi'],[2,4,'kertas']]){$$('.segmen button')[n].click();geser(0,v);await harap(k,k)}`},
  'dimensi': {dimensi: `for(const [n,p,k] of [[0,[0,1,-2],'percepatan'],[1,[1,1,-2],'gaya'],[2,[1,2,-3],'daya']]){$$('.segmen button')[n].click();p.forEach((v,i)=>geser(i,v));await harap(k,k)}`},
  'alat-ukur-panjang-presisi': {sorong: jepit([[0, '8,7', 'baut'], [1, '16,2', 'kelereng'], [2, '23,4', 'pipa']]), mikrometer: jepit([[0, '2,31', 'kawat'], [1, '4,86', 'pelat'], [2, '6,42', 'mur']])},
  'alat-ukur-massa-waktu': {mata: `geser(0,6);await harap('6 cm di atas','besar');geser(0,-6);await harap('6 cm di bawah','kecil');geser(0,0);await harap('sejajar','tepat');`},
  'aturan-angka-penting': {penting: `for(const [n,p] of [[0,'0 0 1 1 1'],[1,'1 1 1 1'],[2,'1 1 0 0'],[3,'0 1 1 1']]){$$('.segmen button')[n].click();const b=$$('button[aria-pressed]').filter(x=>!x.closest('.segmen'));p.split(' ').forEach((v,i)=>{if(v==='1')b[i].click()});tombol('Periksa');if(n===1)await harap('dua bilangan','dua')}await harap('empat bilangan','semua');`},
  'teori-ketidakpastian-pengukuran': {stopwatch: `for(let i=0;i<8;i++){tombol('Mulai');await tunggu(1800);tombol('Berhenti');await tunggu(40)}await harap('delapan data','lima','rapat');`},
  'sumber-kesalahan-sains': {timbang: `geser(1,0);geser(2,5);await harap('tanpa goyangan','sistematik');geser(0,0);geser(1,2);geser(2,10);await harap('sepuluh kali','acak','nol');`},
  'penyajian-data-regresi-linear': {garis: `geser(0,.041);await harap('0,041','pas');geser(1,120);await harap('120 g','baca');geser(1,300);await harap('300 g','ramal');`},
};
