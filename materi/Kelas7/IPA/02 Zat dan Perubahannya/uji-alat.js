// Langkah untuk menyelesaikan misi setiap alat, dijalankan contoh/uji/cek.js
const SENTUH = `const sentuh = i => { const g = akar.querySelector('.bidang [data-i="' + i + '"]'); if(!g) throw new Error('tidak ada bagian ' + i); g.dispatchEvent(new MouseEvent('click', {bubbles: true})); };`;
const TETAP = `const tetap = async (n, k) => { await tunggu(550); if(misi().includes(k)) L.push(n + ': misi ' + k + ' tercatat terlalu cepat'); };`;
module.exports = {
  'wujud-zat-partikel': {suntik: `${TETAP}
    geser(0, 4); await tetap('belum ditekan cukup kuat', 'separuh'); geser(0, 0); await tetap('ditekan pelan lalu dilepas', 'lepas');
    geser(0, 6); await harap('udara tinggal separuh', 'separuh'); geser(0, 10); await harap('ditekan penuh', 'penuh'); tombol('Lepaskan'); await harap('dilepas', 'lepas');`, wadah: `${SENTUH}${TETAP}
    sentuh(0); await tetap('masih satu wadah', 'padat'); sentuh(1); await harap('batu di dua wadah', 'padat');
    tombol('Sirup'); await tetap('sirup baru di satu wadah', 'cair'); sentuh(2); await harap('sirup di dua wadah', 'cair');
    tombol('Gas'); await tetap('gas baru di satu wadah', 'gas'); sentuh(0); await harap('gas di dua wadah', 'gas');`},
  'perubahan-wujud-energi': {botol: `${TETAP}
    geser(0, 9); await tetap('belum 10 menit', 'dingin'); geser(0, 10); await harap('botol dingin', 'dingin');
    tombol('Suhu ruang'); await tetap('waktunya kembali ke 0', 'ruang'); geser(0, 10); await harap('suhu ruang', 'ruang'); tombol('Udara kering'); geser(0, 10); await harap('udara kering', 'kering');`, ubah: `${TETAP}
    tombol('Panaskan'); await tetap('baru mencair', 'naik'); tombol('Panaskan'); await harap('es sampai uap', 'naik'); tombol('Dinginkan'); await tetap('baru mengembun', 'turun'); tombol('Dinginkan'); await harap('uap sampai es', 'turun');
    tombol('Kapur barus'); tombol('Panaskan'); await harap('menyublim', 'sublim'); await tetap('belum didinginkan', 'kristal'); tombol('Dinginkan'); await harap('mengkristal', 'kristal');`},
};
