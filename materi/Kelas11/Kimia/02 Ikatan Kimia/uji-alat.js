/* Cara menyelesaikan misi tiap alat, dijalankan contoh/uji/cek.js. */
module.exports = {
  'kestabilan-atom-oktet-duplet': {
    stabil: `tombol('Lepas 1'); await harap('kalium', 'kalium'); $$('.segmen button')[4].click(); tombol('Terima 1'); tombol('Terima 1'); await harap('belerang', 'belerang'); $$('.segmen button')[0].click(); tombol('Lepas 1'); await harap('litium', 'litium');`,
  },
  'ikatan-ion-elektrovalen': {
    serah: `const sg = $$('.segmen'), pilih = (a, b) => sg[a].children[b].click(), jalan = async (l, n, x, y, k) => { pilih(0, l); pilih(1, n); geser(0, x); geser(1, y); tombol('Pindahkan'); await tunggu(1500); await harap(k, k); }; await jalan(2, 0, 1, 2, 'satudua'); await jalan(1, 2, 2, 1, 'duasatu'); await jalan(3, 3, 3, 2, 'tigadua');`,
  },
  'sifat-senyawa-ion': {
    kisi: `geser(0, 100); await tunggu(500); await harap('hadap', 'hadap');`,
    hantar: `for(const [i, k] of [[1, 'leleh'], [2, 'larut'], [3, 'gula']]){ $$('.segmen button')[i].click(); await harap(k, k); }`,
  },
  'ikatan-kovalen-tunggal-rangkap': {
    dekat: `geser(0, 74); await harap('74 pm', 'lembah'); geser(0, 30); await harap('30 pm', 'tolak');`,
    rangkap: `for(const [n, h, k] of [[1, 3, 'tunggal'], [2, 2, 'dua'], [3, 1, 'tiga']]){ geser(0, n); geser(1, h); await harap(k, k); }`,
  },
  'struktur-lewis': {
    lewis: `const atom = (i, n) => { for(let k = 0; k < n; k++) $$('[data-atom]')[i].onclick(); }, ikat = (i, n) => { for(let k = 0; k < n; k++) $$('[data-ikatan]')[i].onclick(); }; atom(0, 1); atom(1, 3); atom(2, 3); atom(3, 3); await harap('NF3', 'nf3'); $$('.segmen button')[1].click(); ikat(0, 1); atom(1, 2); await harap('CH2O', 'ch2o'); $$('.segmen button')[2].click(); ikat(1, 2); atom(2, 1); await harap('HCN', 'hcn');`,
  },
  'ikatan-kovalen-koordinasi-dan-penyimpangan': {
    sumbang: `geser(0, 0); geser(1, 100); await harap('koordinasi', 'boron'); $$('.segmen button')[1].click(); geser(0, 50); geser(1, 100); await harap('koordinasi', 'hidronium'); $$('.segmen button')[2].click(); geser(1, 100); await harap('Metana', 'gagal');`,
  },
  'penyimpangan-oktet': {
    muat: `$$('.segmen button')[1].click(); geser(0, 3); await harap('kurang', 'kurang'); $$('.segmen button')[5].click(); geser(0, 6); await harap('lebih', 'lebih'); $$('.segmen button')[3].click(); geser(0, 5); await harap('hanya muat', 'batas');`,
  },
  'kepolaran-ikatan': {
    tarik: `geser(0, 3); geser(1, 4); await harap('Atomnya berbeda', 'nonpolar'); geser(0, 1); geser(1, 7); await harap('klorin', 'klorin'); geser(0, 0); await harap('pindah', 'pindah');`,
  },
  'ikatan-logam-lautan-elektron': {
    tempa: `geser(0, 100); await harap('tidak pecah', 'tembaga'); $$('.segmen button')[1].click(); geser(0, 100); await harap('timah', 'perunggu'); $$('.segmen button')[2].click(); geser(0, 60); await harap('Pecah', 'garam');`,
    arus: `geser(0, 3); await harap('terang', 'nyala'); geser(1, 520); await harap('redup', 'redup');`,
  },
  'jenis-ikatan-dan-sifat-zat': {
    misteri: `const sg = $$('.segmen'); for(const [i, j] of [[0, 0], [1, 2], [2, 1], [3, 3]]){ sg[0].children[i].click(); tombol('Listrik'); tombol('Pukul'); await tunggu(700); sg[1].children[j].click(); if(!i) await harap('Zat A adalah', 'satu'); } await harap('Zat D adalah', 'empat');`,
  },
  'sim/bentuk': {bentuk: `geser(0, 4); await harap('Tetrahedron', 'tetra'); geser(0, 2); await harap('Linear', 'lurus'); geser(1, 2); await harap('AX₂E₂', 'sempit');`},
  'bentuk-molekul-lima-enam-pasang': {
    cabut: `const ketuk = i => akar.querySelector('[data-i="' + i + '"]').onclick(); ketuk(2); await harap('jungkat', 'jungkat'); ketuk(3); await harap('huruf T', 'huruft'); $$('.segmen button')[1].click(); ketuk(0); ketuk(1); await harap('segi empat datar', 'datar');`,
  },
  'teori-hibridisasi-orbital': {
    hibrid: `geser(0, 2); await harap('segitiga datar', 'tiga'); geser(0, 1); await harap('linear', 'sisa'); geser(1, 2); await harap('oktahedron', 'enam');`,
  },
  'kepolaran-senyawa-kovalen': {
    dipol: `const ketuk = i => akar.querySelector('[data-i="' + i + '"]').onclick(); ketuk(0); await harap('CHF₃', 'ganti'); ketuk(1); await harap('CH₂F₂', 'dua'); $$('.segmen button')[4].click(); await harap('bengkok', 'sama');`,
  },
  'gaya-antarmolekul-van-der-waals': {
    london: `akar.scrollIntoView(); $$('.segmen button')[4].click(); await harap('paling besar', 'xenon'); for(let i = 0; i < 60 && !/Kedua awan/.test(akar.textContent); i++){ if(/Gerakkan/.test(akar.textContent)) tombol('Gerakkan'); await tunggu(170); tombol('Bekukan'); await tunggu(30); } await harap('Kedua awan', 'sesaat');`,
    didih: `geser(0, 25); await harap('Suhu kamar', 'tiga'); geser(0, 200); await harap('Semuanya gas', 'semua'); geser(0, -200); await harap('cair', 'fluorin');`,
  },
  'gaya-dipol-dan-kelarutan': {
    pasangan: `geser(0, 0); await harap('paling kuat', 'kuat'); geser(0, 180); await harap('mendorong', 'tolak'); $$('.segmen button')[1].click(); geser(0, 300); await harap('ke mana pun', 'imbas');`,
    larut: `tombol('Larut di atas'); await harap('Tebakanmu benar', 'iodin'); $$('.segmen button')[1].click(); tombol('Larut di bawah'); await harap('Tebakanmu benar', 'terusi');`,
  },
  'ikatan-hidrogen-dan-anomali-air': {
    ramal: `$$('.segmen button')[0].click(); geser(0, -150); tombol('Buka'); await harap('patuh', 'patuh'); $$('.segmen button')[2].click(); geser(0, -80); tombol('Buka'); await harap('paling besar', 'lonjak');`,
    pegang: `const ketuk = q => akar.querySelector(q).onclick(); for(const q of ['[data-h="218"]', '[data-h="322"]', '[data-e="130"]', '[data-e="50"]']){ ketuk(q); await tunggu(550); } await harap('Empat tetangga', 'empat'); $$('.segmen button')[3].click(); ketuk('[data-h="45"]'); await harap('lepas lagi', 'gagal');`,
  },
};
