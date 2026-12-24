/* Cara menyelesaikan misi tiap alat, dijalankan contoh/uji/cek.js. */
module.exports = {
  'suhu-dan-kesetimbangan-termal': {
    sentuh: `tombol('Sentuhkan'); await tunggu(6700); await harap('A lebih panas', 'kanan'); tombol('Pisahkan'); geser(0, 10); tombol('Sentuhkan'); await tunggu(6700); await harap('B lebih panas', 'kiri'); tombol('Pisahkan'); geser(0, 20); tombol('Sentuhkan'); await tunggu(6700); await harap('suhu sama', 'diam');`,
  },
  'skala-suhu': {
    skala: `geser(0, 100); await harap('100', 'tetap'); geser(0, 177); await harap('177', 'kue'); geser(0, 160); await harap('160', 'dobel'); geser(0, -40); await harap('-40', 'sama');`,
    skalamu: `geser(2, 25); await harap('25', 'seperempat'); geser(0, 32); geser(1, 212); await harap('fahrenheit', 'fahrenheit'); geser(0, -40); geser(1, 60); geser(2, 40); await harap('nol', 'nol');`,
  },
  'konsep-kalor-dan-kapasitas': {
    pemanas: `geser(0, 2); geser(2, 4); tombol('Panaskan 60 detik'); await tunggu(3800); await harap('aluminium dan besi 1 kg', 'dua'); geser(3, 2); tombol('Panaskan 60 detik'); await tunggu(3800); await harap('aluminium 1 kg dan besi 2 kg', 'imbang'); geser(3, 4); tombol('Panaskan 60 detik'); await tunggu(3800); await harap('besi 4 kg', 'kapas');`,
  },
  'percobaan-joule': {
    joule: `geser(0, 21); geser(1, 2); geser(2, .5); tombol('5 kali'); await tunggu(3800); await harap('5 kali', 'satu', 'hemat'); geser(0, 26); geser(1, 1.6); geser(2, 6); for(let i = 0; i < 4; i++){ tombol('5 kali'); await tunggu(3300); } await tunggu(500); await harap('angka Joule', 'asli');`,
  },
};
