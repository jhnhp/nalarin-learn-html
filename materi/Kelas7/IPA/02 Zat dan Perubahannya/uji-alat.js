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
  'titik-leleh-titik-didih': {kurva: `${TETAP}
    tombol('Nyalakan kompor'); await tunggu(700); await tetap('es belum habis', 'cair'); tombol('Api besar'); await harap('api diubah saat es mencair', 'api'); await tunggu(2200); await harap('es habis', 'cair'); await tetap('belum mendidih', 'didih'); await tunggu(5200); await harap('mendidih', 'didih');`, suhu: `${TETAP}
    geser(0, 35); await tetap('0 °C', 'galium'); geser(0, 42); await harap('35 °C', 'galium'); geser(0, 90); await tetap('950 °C', 'emas'); geser(0, 97); await harap('1.300 °C', 'emas'); geser(0, 10); await tetap('-200 °C', 'oksigen'); geser(0, 12); await harap('-190 °C', 'oksigen');`},
  'konsep-massa-jenis': {detektif: `${SENTUH}${TETAP}
    const ukur = async (i, t) => { if(i) sentuh(i); await tunggu(80); tombol('Celupkan'); await tunggu(1500); tombol(t); await tunggu(80); };
    await ukur(0, 'tembaga 8'); await tetap('jawaban salah', 'emas'); tombol('emas 19'); await harap('emas asli', 'emas'); await ukur(1, 'tembaga 8'); await harap('tembaga disepuh', 'sepuh'); await tetap('baru dua benda', 'semua');
    await ukur(2, 'aluminium'); await ukur(3, 'perak'); await ukur(4, 'besi'); await harap('lima benda', 'semua');`, potong: `${TETAP}
    const pilih = (i, j) => akar.querySelectorAll('[role="group"]')[i].querySelectorAll('button')[j].click();
    pilih(0, 0); await tetap('belum dipotong', 'pilah'); tombol('Potong dua'); await tetap('baru sekali', 'potong'); tombol('Potong dua'); await harap('dipotong dua kali', 'potong');
    pilih(0, 0); pilih(0, 0); await tetap('jawaban salah', 'pilah'); pilih(0, 1); pilih(0, 0); pilih(0, 1); pilih(0, 0); pilih(0, 1); await harap('enam sifat', 'pilah');`},
  'fenomena-terapung-tenggelam': {kolam: `${SENTUH}${TETAP}
    sentuh(5); await tetap('besi di air', 'besi'); tombol('Raksa'); await harap('besi di raksa', 'besi'); sentuh(2); await tetap('es di raksa', 'es'); tombol('Air'); await harap('es di air', 'es');
    sentuh(3); await tetap('kentang di air tawar', 'kentang'); geser(0, 300); await tetap('kentang terapung', 'kentang'); geser(0, 130); await harap('kentang melayang', 'kentang');`, lapis: `${SENTUH}${TETAP}
    sentuh(10); for(const i of [2, 0]){ sentuh(i); await tunggu(1000); } await tetap('urutannya salah', 'lima'); tombol('Kosongkan'); for(const i of [0, 1, 2, 3, 4]){ sentuh(i); await tunggu(1000); } await harap('lima lapis', 'lima');
    for(const i of [10, 11, 12]){ sentuh(i); await tunggu(1000); } await tetap('baru tiga benda', 'empat'); sentuh(13); await harap('empat benda', 'empat');`},
  'perubahan-fisika-kimia': {zoom: `${SENTUH}${TETAP}
    const coba = async (i, t) => { if(i) sentuh(i); await tunggu(60); tombol('Jalankan'); await tunggu(2100); tombol(t); await tunggu(60); };
    await coba(0, 'Zatnya tetap'); tombol('Ada zat baru'); await coba(2, 'Ada zat baru'); await tetap('baru dua', 'kimia'); await coba(4, 'Ada zat baru'); await harap('tiga perubahan kimia', 'kimia');
    await coba(1, 'Zatnya tetap'); await coba(3, 'Zatnya tetap'); await tetap('baru dua', 'fisika'); await coba(5, 'Zatnya tetap'); await harap('tiga perubahan fisika', 'fisika');`, tanda: `${SENTUH}${TETAP}
    const coba = async (i, t) => { if(i) sentuh(i); await tunggu(60); tombol('Mulai'); await tunggu(3700); tombol(t); await tunggu(60); };
    await coba(0, 'gas baru'); await coba(1, 'gas baru'); await tetap('air mendidih bukan zat baru', 'tipu'); tombol('tidak ada zat baru'); await coba(4, 'tidak ada zat baru'); await harap('dua penipu', 'tipu');
    await coba(2, 'gumpalan'); await coba(3, 'warna baru'); await tetap('baru tiga', 'asli'); await coba(5, 'suhu naik sendiri'); await harap('empat tanda', 'asli');`},
  'pengantar-unsur-senyawa-campuran': {kotak: `${TETAP}
    tombol('Campuran'); for(const t of ['Unsur', 'Senyawa', 'Campuran', 'Senyawa', 'Unsur', 'Campuran']){ tombol(t); await tunggu(40); } await tetap('baru dua unsur', 'unsur');
    tombol('Unsur'); await harap('tiga unsur', 'unsur'); tombol('Senyawa'); await harap('tiga senyawa', 'senyawa'); tombol('Campuran'); await harap('tiga campuran', 'campuran');`, listrik: `${TETAP}
    geser(0, 8); await tetap('baru 8 mL', 'dua'); geser(0, 14); await harap('14 mL dan 7 mL', 'dua'); tombol('Dekatkan api'); await tetap('baru satu gas', 'uji'); tombol('Masukkan bara'); await harap('kedua gas diuji', 'uji');`},
  'asam-basa-indikator': {indikator: `${SENTUH}${TETAP}
    const pilih = (i, n) => { for(let k = 0; k < n; k++) sentuh(i); };
    tombol('Lakmus merah'); pilih(0, 1); pilih(1, 1); pilih(2, 3); pilih(3, 2); pilih(4, 3); tombol('Periksa'); await tetap('air garam masih salah', 'golong'); pilih(1, 1); tombol('Periksa'); await harap('lima larutan digolongkan', 'golong');
    tombol('Pakai indikator ini'); await tetap('lakmus tidak bisa', 'teliti'); tombol('Kunyit'); tombol('Pakai indikator ini'); await tetap('kunyit tidak bisa', 'teliti'); tombol('Kol ungu'); await tetap('belum dipakai', 'teliti'); tombol('Pakai indikator ini'); await harap('kol ungu', 'teliti');`, netral: `${TETAP}
    for(let i = 0; i < 3; i++) tombol('5 tetes'); for(let i = 0; i < 4; i++) tombol('Tetes basa'); await tetap('baru 19 tetes', 'netral'); tombol('Tetes basa'); await harap('20 tetes', 'netral'); await tetap('masih netral', 'lewat'); tombol('Tetes basa'); await harap('21 tetes', 'lewat');
    tombol('Encerkan'); tombol('Encerkan'); await tetap('sudah bercampur basa', 'encer'); tombol('Ulangi'); tombol('Encerkan'); await tetap('baru 10 kali', 'encer'); tombol('Encerkan'); await harap('100 kali', 'encer');`},
  'kromatografi': {kroma: `${TETAP}
    tombol('Celupkan'); await tunggu(4500); await harap('garis terendam', 'tenggelam'); await tetap('gagal terpisah', 'pisah'); tombol('Kertas baru'); geser(0, 1.5); tombol('Celupkan'); await tunggu(4500); await harap('terpisah', 'pisah');
    geser(1, 3.5); await tetap('bukan di noda', 'rf'); geser(1, 4.8); await harap('noda merah diukur', 'rf'); tombol('kuning + biru'); await tetap('jawaban salah', 'isi'); tombol('merah + biru'); await harap('isi sirup', 'isi');`},
};
