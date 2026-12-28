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
  'kalorimeter-dan-asas-black': {
    campur: `geser(0, 300); tombol('Campurkan'); await tunggu(4400); await harap('massa sama', 'tengah'); geser(2, 100); tombol('Campurkan'); await tunggu(4400); await harap('300 dan 100', 'tiga'); geser(0, 100); geser(1, 100); geser(2, 200); geser(3, 10); tombol('Campurkan'); await tunggu(4400); await harap('40 derajat', 'mandi');`,
    logamx: `const sg = $$('.segmen'), pilih = (a, b) => sg[a].children[b].click(); for(const [i, j, m] of [[0, 1, 'a'], [1, 3, 'b'], [2, 0, 'c']]){ pilih(0, i); tombol('Celupkan'); await tunggu(3700); pilih(1, 2); pilih(1, j); await harap('logam ' + m, m); }`,
  },
  'perubahan-fase-dan-kalor-laten': {
    kurva: `geser(1, 500); geser(0, .7); await harap('separuh', 'separuh'); geser(1, 1000); geser(0, 1.6); await harap('cepat', 'cepat'); geser(0, 6); await harap('habis', 'habis');`,
  },
  'campuran-es-air-dan-uap': {
    esair: `geser(0, 300); await harap('300 g es', 'sisa'); geser(0, 100); geser(2, 100); geser(3, 80); await harap('pas', 'pas'); geser(0, 150); geser(2, 200); geser(3, 75); await harap('sejuk', 'sejuk');`,
  },
  'pemuaian-panjang-luas-volume': {
    celah: `geser(0, 53); await harap('53 derajat', 'tutup'); geser(0, 60); geser(1, 50); geser(2, 24); await harap('aman', 'aman'); $$('.segmen')[0].children[2].click(); await harap('invar', 'tetap');`,
    bimetal: `geser(1, 4); geser(2, 0); geser(0, 100); await harap('panas', 'api'); geser(1, 0); geser(2, 4); geser(0, -40); await harap('dingin', 'beku'); geser(1, 3); geser(2, 3); geser(0, 140); await harap('sama', 'lurus');`,
  },
  'muai-luas-dan-volume': {
    cincin: `geser(0, 100); geser(1, 100); tombol('Turunkan bola'); await tunggu(1500); await harap('sama panas', 'sama'); geser(1, 20); await tunggu(1500); await harap('lolos', 'lolos'); geser(0, 20); tombol('Angkat bola'); await tunggu(1500); await harap('tertahan', 'jepit');`,
    tumpah: `geser(0, 60); $$('.segmen')[0].children[1].click(); await harap('alkohol', 'banyak'); $$('.segmen')[0].children[0].click(); geser(1, 2); await harap('aluminium', 'bahan'); geser(1, 1); geser(2, 9.6); await harap('9,6 liter', 'aman');`,
  },
  'anomali-air': {
    anomali: `geser(0, 4); await harap('4 derajat', 'padat'); geser(0, 8); await harap('8 derajat', 'kembar');`,
    danau: `for(let i = 1; i < 20; i++){ geser(0, i); await tunggu(60); } geser(0, 6); await tunggu(300); for(let i = 4; i < 12; i++){ geser(0, i); await tunggu(700); } await harap('4 derajat', 'empat'); geser(0, 90); await harap("hari 90", "atas"); $$('.segmen')[0].children[1].click(); geser(0, 90); await harap("beku", "dasar");`,
  },
  'konduksi-dan-hukum-fourier': {
    mentega: `geser(0, 2); await harap('tembaga habis lebih dulu', 'dulu'); geser(0, 20); await harap('20 menit', 'lama');`,
    dinding: `$$('.segmen')[0].children[3].click(); await harap('gabus 40 W', 'hemat'); $$('.segmen')[0].children[1].click(); geser(1, 20); await harap('luas dua kali', 'ganda'); geser(2, 25); await harap('suhu sama', 'nol');`,
  },
  'konduksi-bahan-berlapis': {
    sambung: `geser(2, 1); geser(1, 38); geser(3, 20); await harap('hambatan sama', 'tengah'); geser(2, 4); await harap('kaca di kanan', 'tinggi'); geser(2, 0); geser(1, 10); geser(3, 10); await harap('tembaga pendek', 'deras');`,
  },
  'konveksi-alamiah-dan-paksa': {
    arus: `akar.scrollIntoView(); geser(0, 100); await tunggu(9000); await harap('api di kanan', 'lawan'); geser(0, 0); await tunggu(9000); await harap('api di tengah', 'dua'); $$('.segmen')[0].children[2].click(); await tunggu(9000); await harap('es', 'dingin'); $$('.segmen')[0].children[1].click(); await tunggu(9000); await harap('pemanas di atas', 'diam');`,
    pantai: `geser(0, 14); await harap('siang', 'laut'); geser(0, 20); await harap('senja', 'tenang'); geser(0, 2); await harap('dini hari', 'nelayan');`,
  },
  'radiasi-hukum-stefan-boltzmann': {
    pancar: `geser(0, 1200); await harap('suhu 2 kali', 'suhu'); geser(0, 600); geser(1, 8); await harap('jari-jari 4 kali', 'besar'); geser(0, 1200); geser(1, 1); geser(2, .25); await harap('panas tetapi kecil dan mengilap', 'samar');`,
  },
  'hukum-pergeseran-wien': {
    wien: `geser(0, 5800); await harap('seperti Matahari', 'matahari'); geser(0, 3000); await harap('bintang jingga', 'infra'); geser(0, 9900); await harap('bintang biru', 'ultra');`,
  },
  'aplikasi-isolasi-termal': {
    termos: `const pasang = (...K) => $$('.saklar input').forEach((e, i) => { if(e.checked !== K[i]) e.click(); }); pasang(true, true, false); await harap('hampa dan perak', 'dua'); pasang(true, true, true); await harap('tiga pelindung', 'panas'); $$('.segmen')[0].children[1].click(); await harap('air es', 'dingin');`,
  },
};
