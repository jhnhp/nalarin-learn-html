/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
const pilah = (...j) => `for(const t of ${JSON.stringify(j)}){tombol(t);await tunggu(60);const l=$$('button').find(b=>b.textContent==='Berikutnya'&&!b.closest('.hidden'));if(l)l.click();await tunggu(60)}`;
module.exports = {
  'anatomi-segitiga-siku-siku': {'pindah-sudut': `tombol('Sudut di pasir');await harap('sudut di pasir','depan');tombol('Sudut di puncak');await harap('sudut di puncak','samping');`,
    'nama-sisi': pilah('Depan', 'Samping', 'Samping', 'Depan', 'Miring', 'Depan') + `await harap('enam segitiga','habis','bersih');`},
  'definisi-tiga-trigonometri-utama': {bayangan: `for(const t of ['1,5 m','3 m','4,5 m']){tombol(t);await tunggu(40)}await harap('tiga pohon','tiga');geser(0,45);await harap('45 derajat','satu');`,
    segitiga: `for(const u of [4,6,10]){geser(1,u);await tunggu(40)}await harap('tiga ukuran','tetap');geser(0,30);await harap('30 derajat','setengah');geser(0,45);await harap('45 derajat','kembar');`},
  'tiga-rasio-trigonometri-kebalikan': {papan: `geser(0,30);await harap('30 derajat','dua');geser(0,45);await harap('45 derajat','sama');geser(0,16);await harap('16 derajat','landai');`},
  'nilai-sudut-istimewa-bukti': {belah: `tombol('Belah dua');await harap('persegi','persegi');tombol('Segitiga sama sisi');await tunggu(40);tombol('Belah dua');await harap('segitiga','segitiga');`,
    istimewa: `const tepat=t=>$$('button').find(b=>b.textContent.trim()===t).click();for(const t of ['½√2','½√3','√3','½','½√2','⅓√3','½','½√3','1']){tepat(t);await tunggu(40)}await harap('sembilan kotak','habis','bersih');`},
  'menghitung-sisi-sudut-segitiga': {terbang: `geser(0,60);geser(1,70);await harap('60 m, 70 derajat','tinggi');geser(0,40);geser(1,60);await harap('40 m, 60 derajat','dekat');geser(1,30);await harap('40 m, 30 derajat','rendah');`,
    tangga: `geser(0,1.3);await harap('1,3 m','aman');geser(0,3);await harap('3 m','empat');`},
  'sudut-elevasi-dan-depresi': {tebing: `geser(0,20);await harap('20 m','curam');geser(0,60);await harap('60 m','sama');geser(0,104);await harap('104 m','tigapuluh');`},
  'dua-sudut-pandang': {sungai: `geser(0,30);tombol('Ukur');await harap('30 m','empatlima');geser(0,52);tombol('Ukur');geser(0,80);tombol('Ukur');await harap('tiga tempat','tiga');`,
    'dua-titik': `geser(0,90);geser(1,30);await harap('90 m dan 30 m','enampuluh');geser(1,52);await harap('90 m dan 52 m','empatlima');`},
  'aplikasi-klinometer-lapangan': {klinometer: `for(const [t,q,k] of [['Pohon',40,'pohon'],['Tugu',55,'tugu'],['Gedung',35,'gedung']]){tombol(t);await tunggu(40);geser(0,q);await harap(t,k)}`},
  'lingkaran-satuan-dan-kuadran': {kincir: `geser(0,90);await harap('90 derajat','puncak');geser(0,30);await tunggu(600);geser(0,150);await harap('30 dan 150 derajat','kembar');geser(0,225);await harap('225 derajat','negatif');`},
  'identitas-trigonometri-dasar': {identitas: `geser(0,30);await harap('30 derajat','seperempat');geser(0,75);await harap('75 derajat','sembilan');`},
};
