// Langkah untuk menyelesaikan misi setiap alat, dijalankan contoh/uji/cek.js
const SENTUH = `const sentuh = i => { const g = akar.querySelector('.bidang [data-i="' + i + '"]'); if(!g) throw new Error('tidak ada bagian ' + i); g.dispatchEvent(new MouseEvent('click', {bubbles: true})); };`;
const TETAP = `const tetap = async (n, k) => { await tunggu(550); if(misi().includes(k)) L.push(n + ': misi ' + k + ' tercatat terlalu cepat'); };`;
module.exports = {
  'sains-dan-cabang': {tabung: `${SENTUH}${TETAP}
    sentuh(0); await harap('merah ditarik, model B gugur', 'tarik'); await tetap('model A belum gugur', 'beda');
    tombol('biru'); sentuh(2); await tunggu(300); sentuh(0); await harap('biru ditahan, merah ditarik', 'beda');
    tombol('Intip isinya'); await harap('isi tabung', 'intip');`, cabang: `${TETAP}
    tombol('Kimia'); await tetap('jawaban salah', 'tiga');
    for(const t of ['Geologi', 'Astronomi', 'Fisika']){ tombol(t); await tunggu(80); } await harap('tiga cabang', 'tiga'); await tetap('baru tiga', 'enam');
    for(const t of ['Biologi', 'Kimia', 'Ekologi']){ tombol(t); await tunggu(80); } await harap('enam cabang', 'enam');`},
  'laboratorium-keselamatan': {bahaya: `${SENTUH}${TETAP}
    for(const i of [10, 11, 12, 13]) sentuh(i); await tetap('bagian yang aman', 'tiga');
    for(const i of [0, 1, 2]) sentuh(i); await harap('tiga bahaya', 'tiga'); await tetap('baru tiga', 'enam');
    for(const i of [3, 4, 5]) sentuh(i); await harap('enam bahaya', 'enam');`, rak: `${SENTUH}${TETAP}
    sentuh(4); for(const i of [0, 3, 6]) sentuh(i); await tetap('baru tiga alat', 'empat');
    sentuh(2); await harap('empat alat', 'empat');
    for(const i of [7, 1, 5, 4]) sentuh(i); await harap('delapan alat', 'semua');`},
  'besaran-pokok-turunan': {rakit: `${TETAP}
    const rakit = async (...t) => { for(const x of t){ tombol(x); await tunggu(60); } };
    await rakit('× m', '× kg'); await tetap('satuan salah', 'dua'); tombol('Hapus'); await rakit('× m'); tombol('Lanjut');
    await rakit('× m', '× m', '× m'); await harap('luas dan volume', 'dua'); tombol('Lanjut');
    await rakit('× m', ': s'); tombol('Lanjut'); await rakit(': m', ': m', ': m', '× kg'); await harap('empat satuan', 'empat'); tombol('Lanjut');
    await rakit('× m', ': s', ': s'); tombol('Lanjut'); await rakit('× kg', '× m', ': s', ': s'); await harap('enam satuan', 'enam');`, tangga: `${TETAP}
    geser(0, 2); tombol('Jalan'); await tunggu(1500); await tetap('berhenti di dam', 'panjang'); geser(0, 1); tombol('Jalan'); await harap('1,6 km', 'panjang');
    tombol('Massa'); geser(0, -3); tombol('Jalan'); await harap('750 g', 'massa');
    tombol('Waktu'); geser(0, 2); tombol('Jalan'); await harap('1,5 jam', 'waktu');`},
  'satuan-luas-volume-kecepatan': {kubik: `
    geser(0, 10); await tunggu(500); geser(0, 19); await harap('satu lapis', 'lapis');
    geser(0, 22); await harap('empat lapis', 'sebagian');
    geser(0, 28); await harap('sepuluh lapis', 'penuh');`, laju: `
    tombol('Jalankan'); await kosong('18 km/jam');
    geser(0, 36); tombol('Jalankan'); await harap('36 km/jam', 'sepuluh');
    geser(0, 90); tombol('Jalankan'); await harap('90 km/jam', 'dualima');`},
  'pengukuran-panjang-massa-waktu': {batu: `${TETAP}
    tombol('Catat volumenya'); await tetap('mata terlalu tinggi', 'air');
    geser(0, 40); tombol('Catat volumenya'); await harap('40 mL', 'air');
    tombol('Celupkan batu'); await tunggu(2300); geser(0, 110); await harap('mata di atas', 'tinggi');
    geser(0, 58); tombol('Catat volumenya'); await harap('58 mL', 'batu');`, neraca: `
    geser(0, 100); geser(1, 50); geser(2, 6.3); await harap('apel 156,3 g', 'apel');
    tombol('Batu'); geser(1, 40); geser(2, 7.5); await harap('batu 47,5 g', 'batu');
    tombol('Mangga'); geser(0, 300); geser(1, 10); geser(2, 2.8); await harap('mangga 312,8 g', 'mangga');`, reaksi: `${TETAP}
    const b = akar.querySelector('button.btn'), tekan = () => b.dispatchEvent(new PointerEvent('pointerdown', {bubbles: true}));
    tekan(); await tunggu(200); tekan(); await tetap('ditekan sebelum hijau', 'satu');
    for(let i = 0; i < 5; i++){ tekan(); while(b.textContent !== 'Tekan!') await tunggu(30); await tunggu(200); tekan(); if(!i) await harap('satu kali', 'satu'); await tunggu(60); } await harap('lima kali', 'lima');`},
  'jangka-sorong-mikrometer': {sorong: `${TETAP}
    geser(0, 7); geser(1, 8); tombol('Periksa'); await tetap('skala utama salah', 'kopi');
    geser(0, 6); tombol('Periksa'); await harap('biji kopi 6,8 mm', 'kopi');
    tombol('Kancing'); geser(0, 17); geser(1, 4); tombol('Periksa'); await harap('kancing 17,4 mm', 'kancing');
    tombol('Tutup botol'); geser(0, 28); geser(1, 6); tombol('Periksa'); await harap('tutup botol 28,6 mm', 'tutup');`, mikrometer: `${TETAP}
    geser(0, 1); geser(1, 12); tombol('Periksa'); await tetap('garis setengah milimeter terlewat', 'kawat');
    geser(0, 1.5); tombol('Periksa'); await harap('kawat 1,62 mm', 'kawat');
    tombol('Karton'); geser(1, 38); tombol('Periksa'); await harap('karton 0,38 mm', 'karton');
    tombol('Manik'); geser(0, 4); geser(1, 27); tombol('Periksa'); await harap('manik 4,27 mm', 'manik');`},
  'merancang-percobaan-variabel': {parasut: `
    tombol('Lepaskan'); await harap('lebih lebar dan lebih berat', 'tipu');
    geser(1, 10); tombol('Lepaskan'); await harap('hanya lebar', 'lebar');
    geser(0, 30); geser(1, 40); tombol('Lepaskan'); await harap('hanya beban', 'beban');`, pilah: `${TETAP}
    tombol('Kontrol'); for(const t of ['Bebas', 'Terikat', 'Kontrol', 'Kontrol']){ tombol(t); await tunggu(60); } await tetap('baru empat kartu', 'teh');
    tombol('Kontrol'); await harap('percobaan teh', 'teh');
    tombol('Bola'); for(const t of ['Terikat', 'Kontrol', 'Bebas', 'Kontrol', 'Kontrol']){ tombol(t); await tunggu(60); } await harap('percobaan bola', 'bola');`},
  'penyajian-data-grafik': {titik: `${TETAP}
    tombol('Pasang titik'); for(const [w, t] of [[20, 1.6], [30, 2.3], [40, 3.1], [50, 3.8]]){ geser(0, w); geser(1, t); tombol('Pasang titik'); await tunggu(60); } await tetap('baru empat titik', 'lima');
    geser(0, 60); geser(1, 4.5); tombol('Pasang titik'); await harap('lima titik', 'lima');
    geser(0, 45); geser(1, 4); tombol('Jawab'); await tetap('jauh dari garis', 'baca');
    geser(1, 3.4); tombol('Jawab'); await harap('45 cm', 'baca');`},
  'menarik-kesimpulan-laporan': {buang: `${SENTUH}${TETAP}
    for(const i of [1, 3, 6]) sentuh(i); await tetap('rata-rata belum 2 cm', 'naik'); sentuh(8); await harap('empat data turun dibuang', 'naik');
    tombol('Kembalikan'); await harap('semua data kembali', 'jujur');
    for(const i of [0, 2, 5, 7]) sentuh(i); await harap('empat data naik dibuang', 'turun');`, simpul: `${TETAP}
    tombol('Bertentangan'); tombol('Didukung'); tombol('Melebihi'); await tetap('baru dua', 'tiga');
    tombol('Bertentangan'); await harap('tiga pernyataan', 'tiga');
    for(const t of ['Didukung', 'Melebihi', 'Bertentangan']){ tombol(t); await tunggu(60); } await harap('enam pernyataan', 'enam');`},
};
