/* Cara menyelesaikan misi tiap alat, dijalankan contoh/uji/cek.js. */
module.exports = {
  'reaksi-reversibel': {
    terusi: `geser(0, 110); await tunggu(1600); geser(0, 250); await tunggu(1700); await harap('semua air lepas', 'putih'); geser(0, 25); await tunggu(600); await harap('sudah dingin', 'dingin'); tombol('Teteskan'); await tunggu(3000); await harap('ditetesi air', 'biru');`,
    'pilah-balik': `for(const g of ['Tidak bisa', 'Bisa berbalik', 'Tidak bisa', 'Bisa berbalik', 'Bisa berbalik', 'Tidak bisa']){ tombol(g); await tunggu(120); const b = $$('button').find(x => !x.classList.contains('hidden') && /^(Berikutnya|Selesai)/.test(x.textContent)); b.click(); await tunggu(120); } await harap('enam peristiwa', 'semua');`,
  },
};
