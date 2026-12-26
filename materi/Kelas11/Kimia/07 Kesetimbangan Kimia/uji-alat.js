/* Cara menyelesaikan misi tiap alat, dijalankan contoh/uji/cek.js. */
module.exports = {
  'reaksi-reversibel': {
    terusi: `geser(0, 110); await tunggu(1600); geser(0, 250); await tunggu(1700); await harap('semua air lepas', 'putih'); geser(0, 25); await tunggu(600); await harap('sudah dingin', 'dingin'); tombol('Teteskan'); await tunggu(3000); await harap('ditetesi air', 'biru');`,
    'pilah-balik': `for(const g of ['Tidak bisa', 'Bisa berbalik', 'Tidak bisa', 'Bisa berbalik', 'Bisa berbalik', 'Tidak bisa']){ tombol(g); await tunggu(120); const b = $$('button').find(x => !x.classList.contains('hidden') && /^(Berikutnya|Selesai)/.test(x.textContent)); b.click(); await tunggu(120); } await harap('enam peristiwa', 'semua');`,
  },
  'kesetimbangan-dinamis-reversibel': {
    dinamis: `akar.scrollIntoView(); const tenang = async () => { for(let i = 0; i < 60 && !/Setimbang/.test(akar.textContent); i++) await tunggu(500); }; await tenang(); await harap('mulai dari N2O4', 'setimbang'); tombol('Mulai dari NO2'); await tunggu(300); await tenang(); await harap('mulai dari NO2', 'balik'); tombol('Tandai'); for(let i = 0; i < 90 && !/berubah [3-9] kali/.test(akar.textContent); i++) await tunggu(500); await tunggu(900); await harap('tiga kali berubah', 'ikuti');`,
  },
};
