/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
const atur = (...v) => v.map((x, i) => `geser(${i},${x});`).join('');
const pilah = kunci => `for(const t of ${JSON.stringify(kunci)}){tombol(t);await tunggu(60);const b=$$('button').find(x=>x.textContent==='Berikutnya'&&!x.parentNode.classList.contains('hidden'));if(b)b.click();await tunggu(60)}`;
// animasinya melambat di tab latar, jadi ditunggu sampai hasilnya tertulis
const reaksi = `tombol('Mulai reaksi');for(let i=0;i<60&&!$('.kabar').textContent.startsWith('Massanya');i++)await tunggu(150);`;
module.exports = {
  'tanda-reaksi-dan-persamaan-kimia': {gejala: pilah(['Gas', 'Bukan', 'Warna', 'Endapan', 'Bukan', 'Panas']) + `await harap('enam peristiwa','habis','bersih');`},
  'penyetaraan-persamaan-reaksi': {setara: `${atur(2, 1, 2)}await harap('air','air');tombol('Metana');${atur(1, 2, 1, 2)}await harap('metana','metana');tombol('Karat');${atur(4, 3, 2)}await harap('karat','karat');`},
  'hukum-lavoisier-kekekalan-massa': {wadah: `${reaksi}await harap('sabut besi terbuka','naik');tombol('Tablet');${reaksi}await harap('tablet terbuka','turun');centang('Tutup');${reaksi}tombol('Membakar');${reaksi}await harap('keduanya tertutup','tetap');`},
  'massa-atom-relatif-ar-mr': {mr: `${atur(0, 2, 1, 0)}await harap('air','air');${atur(1, 0, 2, 0)}await harap('karbon dioksida','karbon');${atur(0, 3, 0, 1)}await harap('amonia','amonia');`,
    mol: `geser(0,.5);await harap('setengah mol karbon','karbon');tombol('Air');geser(0,3);await harap('3 mol air','air');tombol('Garam');geser(0,2);await harap('2 mol garam','garam');`},
  'hukum-proust-perbandingan-tetap': {tetap: `${atur(14, 8)}await harap('14 dan 8','pas');${atur(21, 8)}await harap('21 dan 8','sisa');${atur(28, 16)}await harap('28 dan 16','besar');`},
  'hukum-dalton-perbandingan-berganda': {berganda: `geser(0,2);await harap('dua kali','nitrogen');tombol('Karbon dan');geser(0,4);await harap('empat kali','karbon');`},
  'hukum-gay-lussac-perbandingan-volume': {gas: `${atur(40, 20)}await harap('40 dan 20','pas');${atur(40, 40)}await harap('40 dan 40','sisa');${atur(60, 30)}await harap('60 dan 30','uap');`},
  'aplikasi-terpadu-hukum-dasar': {tanur: `geser(0,56);await harap('56 ton','limaenam');geser(0,140);await harap('140 ton','bijih');geser(0,224);await harap('224 ton','gas');`},
};
