/* Cara menyelesaikan misi tiap alat, dijalankan contoh/uji/cek.js. */
module.exports = {
  'reaksi-reversibel': {
    terusi: `geser(0, 110); await tunggu(1600); geser(0, 250); await tunggu(1700); await harap('semua air lepas', 'putih'); geser(0, 25); await tunggu(600); await harap('sudah dingin', 'dingin'); tombol('Teteskan'); await tunggu(3000); await harap('ditetesi air', 'biru');`,
    'pilah-balik': `for(const g of ['Tidak bisa', 'Bisa berbalik', 'Tidak bisa', 'Bisa berbalik', 'Bisa berbalik', 'Tidak bisa']){ tombol(g); await tunggu(120); const b = $$('button').find(x => !x.classList.contains('hidden') && /^(Berikutnya|Selesai)/.test(x.textContent)); b.click(); await tunggu(120); } await harap('enam peristiwa', 'semua');`,
  },
  'kesetimbangan-dinamis-reversibel': {
    dinamis: `akar.scrollIntoView(); const tenang = async () => { for(let i = 0; i < 60 && !/Setimbang/.test(akar.textContent); i++) await tunggu(500); }; await tenang(); await harap('mulai dari N2O4', 'setimbang'); tombol('Mulai dari NO2'); await tunggu(300); await tenang(); await harap('mulai dari NO2', 'balik'); tombol('Tandai'); for(let i = 0; i < 90 && !/berubah [3-9] kali/.test($('.kabar').textContent); i++) await tunggu(500); await tunggu(900); await harap('tiga kali berubah', 'ikuti');`,
  },
  'kesetimbangan-homogen-heterogen': {
    kapur: `akar.scrollIntoView(); const tunggui = async pola => { for(let i = 0; i < 80 && !pola.test($('.kabar').textContent); i++) await tunggu(500); await tunggu(700); }; await tunggui(/Setimbang/); geser(1, 12); await tunggui(/bertambah, tetapi/); await harap('batu ditambah', 'tambah'); geser(0, 898); await tunggui(/Setimbang|tetap/); await harap('1 atm', 'satu'); geser(0, 950); tombol('Keran terbuka'); await tunggui(/Habis/); await harap('semua terurai', 'habis');`,
    'pilah-wujud': `for(const g of ['Homogen', 'Heterogen', 'Homogen', 'Heterogen', 'Homogen', 'Heterogen']){ tombol(g); await tunggu(120); const b = $$('button').find(x => !x.classList.contains('hidden') && /^(Berikutnya|Selesai)/.test(x.textContent)); b.click(); await tunggu(120); } await harap('enam kesetimbangan', 'semua');`,
  },
  'hukum-kesetimbangan-dan-tetapan-kc': {
    'cari-k': `geser(0, 2); await tunggu(600); await harap('N2O4', 'satu'); tombol('HI'); await tunggu(200); geser(2, 2); await tunggu(600); await harap('HI', 'dua');`,
    'susun-kc': `for(const [r, u] of [['Bawah', 'Bawah', 'Atas'], ['Tidak ditulis', 'Bawah', 'Tidak ditulis', 'Atas'], ['Bawah', 'Tidak ditulis', 'Atas', 'Atas']].entries()){ for(const t of u){ tombol(t); await tunggu(120); } if(r < 2) tombol('Reaksi berikutnya'); await tunggu(120); } await harap('tiga reaksi', 'tiga');`,
  },
  'perhitungan-tabel-ice-kesetimbangan': {
    'tabel-mbs': `geser(0, 1); await tunggu(600); await harap('2 mol NH3', 'ukur'); geser(0, 2); await tunggu(600); await harap('Kc 30', 'tetapan'); tombol('SO3'); await tunggu(200); geser(0, 1); await tunggu(600); await harap('O2 tersisa 2 mol', 'so3');`,
  },
  'derajat-disosiasi': {
    terurai: `geser(0, .5); await tunggu(600); await harap('separuh', 'separuh'); geser(0, .6); await tunggu(600); await harap('16 molekul', 'jumlah'); tombol('NH3'); await tunggu(200); geser(0, .4); await tunggu(600); await harap('6 H2', 'hidrogen');`,
  },
  'tetapan-kesetimbangan-tekanan-kp': {
    parsial: `geser(1, 2); await tunggu(700); await harap('tetap 3 atm', 'oksigen'); geser(2, 2); await tunggu(700); await harap('9 atm', 'sama'); geser(2, 4); await tunggu(700); await harap('12 atm', 'separuh');`,
  },
  'hubungan-matematis-kc-dan-kp': {
    'delta-n': `geser(0, 400); tombol('Coret'); await tunggu(700); await harap('32,8', 'suhu'); tombol('HI'); await tunggu(200); tombol('Coret'); tombol('Coret'); await tunggu(700); await harap('habis tercoret', 'habis'); tombol('NH3'); await tunggu(200); tombol('Coret'); tombol('Coret'); await tunggu(700); await harap('di bawah', 'bawah');`,
  },
  'manipulasi-aljabar-nilai-k': {
    'kartu-k': `tombol('Kali 2'); await tunggu(700); await harap('Cocok', 'satu'); tombol('Tujuan 2'); await tunggu(200); tombol('Balik'); tombol('Kali 2'); await tunggu(700); await harap('Cocok', 'dua'); tombol('Tujuan 3'); await tunggu(200); tombol('Kartu 2'); await tunggu(100); tombol('Balik'); await tunggu(700); await harap('dikalikan', 'tiga');`,
  },
  'kuotien-reaksi-dan-arah-pergeseran': {
    'q-k': `akar.scrollIntoView(); const tunggui = async () => { for(let i = 0; i < 60 && !/setimbang/.test($('.kabar').textContent); i++) await tunggu(250); await tunggu(500); }; geser(0, 6); await tunggu(200); tombol('Ke kanan'); await tunggui(); await harap('sama dengan K', 'kanan'); geser(0, 9); await tunggu(200); tombol('Ke kiri'); await tunggui(); await harap('sama dengan K', 'kiri'); geser(0, 8); await tunggu(200); tombol('Diam'); await tunggu(700); await harap('sejak awal', 'diam');`,
  },
  'asas-le-chatelier-konsentrasi-suhu': {
    tiosianat: `akar.scrollIntoView(); const tunggui = async () => { for(let i = 0; i < 60 && !/Setimbang lagi/.test($('.kabar').textContent); i++) await tunggu(250); await tunggu(600); }; tombol('+ Fe3+'); await tunggui(); await harap('Setimbang lagi', 'besi'); tombol('+ SCN'); await tunggui(); await harap('Setimbang lagi', 'lain'); tombol('↺'); await tunggu(200); tombol('+ NaOH'); await tunggui(); await harap('lebih pudar', 'pudar');`,
  },
};
