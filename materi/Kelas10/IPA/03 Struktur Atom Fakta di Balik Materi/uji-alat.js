/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
const atur = (...v) => v.map((x, i) => `geser(${i},${x});`).join('');
module.exports = {
  'sejarah-model-atom-dalton-thomson': {katode: `geser(0,6);await harap('pelat atas positif','atas');geser(0,-6);await harap('pelat bawah positif','bawah');`},
  'percobaan-rutherford-dan-inti-atom': {hambur: `tombol('Roti');geser(0,0);await harap('roti kismis','roti');tombol('Model inti');geser(0,12);await harap('12 dari tengah','tajam');geser(0,1);await harap('1 dari tengah','balik');`},
  'partikel-subatom-dan-notasi-atom': {rakit: `${atur(2, 2, 2)}await harap('helium','helium');${atur(6, 7, 6)}await harap('karbon-13','karbon');${atur(8, 10, 8)}await harap('oksigen-18','beda');`},
  'isotop-isobar-isoton-dan-ion': {ubah: `geser(2,10);await harap('10 elektron','kation');geser(2,11);geser(1,11);await harap('natrium-22','isotop');${atur(9, 10, 10)}await harap('fluorida','anion');`, rerata: `geser(0,80);await harap('80 persen','boron');geser(0,100);await harap('100 persen','tengah');`},
  'model-atom-bohr-spektrum-emisi': {nyala: `for(const t of ['Litium','Natrium','Kalium','Kalsium','Tembaga']){tombol(t);await tunggu(40)}await harap('lima garam','semua');`,
    loncat: `for(const n of [3,4,5,6]){geser(0,n);tombol('Jatuhkan');for(let i=0;i<60&&!$('.kabar').textContent.startsWith('Cahaya');i++)await tunggu(150);if(n===3)await harap('3 ke 2','merah')}await harap('empat garis','empat');`},
  'konfigurasi-elektron-kulit-bohr': {kulit: `geser(0,18);await harap('kalium','empat');geser(0,16);await harap('klorin','tujuh');geser(0,17);await harap('argon','penuh');`},
  'sim/orbital': {orbital: `geser(0,100);await harap('semua titik','penuh');tombol('2s');centang('Belah');await harap('2s dibelah','kosong');for(const t of ['2p x','2p y','2p z']){tombol(t);await tunggu(700)}await harap('tiga orbital 2p','tiga');`},
  'sejarah-sistem-periodik-unsur': {ramal: `geser(0,72);tombol('Bandingkan');await harap('massa 72','massa');geser(1,5.5);tombol('Bandingkan');await harap('massa jenis 5,5','jenis');`},
  'struktur-tabel-periodik-modern': {tabel: `geser(0,19);await harap('kalium','alkali');geser(0,14);await harap('silikon','semi');geser(0,39);await harap('itrium','jarang');`},
  'sifat-keperiodikan-jari-jari-atom': {tren: `geser(0,4);await harap('sesium','lemah');tombol('Golongan VIIA');await harap('fluorin','kuat');tombol('Periode 2');geser(0,6);await harap('fluorin di periode 2','periode');`},
  'sifat-keperiodikan-afinitas-elektronegativitas': {tarik: `geser(0,5);geser(1,5);await harap('O dan O','imbang');geser(0,6);geser(1,0);await harap('F dan K','kiri','jauh');`},
};
