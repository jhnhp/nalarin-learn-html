/* Cara menyelesaikan misi tiap alat, dijalankan contoh/uji/cek.js. */
module.exports = {
  'teori-tumbukan-dan-energi-aktivasi': {
    tumbuk: `geser(1, 9); tombol('Tumbukkan'); await tunggu(2100); await harap('cepat, O di depan', 'cepat'); geser(0, 0); geser(1, 4); tombol('Tumbukkan'); await tunggu(2700); await harap('arah tepat, lambat', 'pelan'); geser(1, 9); tombol('Tumbukkan'); await tunggu(2600); await harap('arah tepat, cepat', 'jadi'); tombol('100'); await tunggu(2400); await harap('100 acak', 'acak');`,
    pilah: `const b = $$('.alat-isi button').filter(x => x.querySelector('svg')); b[0].click(); b[4].click(); tombol('Periksa'); await harap('dua yang efektif', 'semua');`,
  },
  'energi-aktivasi': {
    lintas: `geser(0, 100); tombol('Tumbukkan'); await tunggu(5200); await harap('100 kurang', 'gagal'); geser(0, 132); tombol('Tumbukkan'); await tunggu(5200); await harap('132 pas', 'pas'); $$('.segmen button')[1].click(); geser(0, 358); tombol('Tumbukkan'); await tunggu(5200); await harap('358 balik', 'balik');`,
    ukur: `const b = $$('.segmen button'); b[2].click(); b[6].click(); await harap('energi aktivasi', 'ea'); b[1].click(); b[7].click(); await harap('entalpi B', 'dh'); b[4].click(); b[6].click(); await harap('balik', 'balik');`,
  },
  'konsep-laju-reaksi': {
    suntik: `akar.scrollIntoView(); tombol('Mulai'); for(let i = 0; i < 40 && !/mL : /.test(akar.textContent); i++) await tunggu(500); await harap('selesai', 'jalan'); geser(1, 30); await harap('30 detik pertama', 'cepat'); geser(1, 210); geser(0, 150); await harap('mendatar', 'nol');`,
  },
  'laju-dan-koefisien': {
    kotak: `akar.scrollIntoView(); tombol('Mulai'); for(let i = 0; i < 40 && !/habis bersamaan/.test(akar.textContent); i++) await tunggu(500); await harap('habis', 'habis'); geser(0, 5); await harap('10 NH3', 'sepuluh'); tombol('2 reaksi'); geser(0, 1); await harap('6 H2', 'enam');`,
  },
  'faktor-konsentrasi-dan-luas-permukaan': {
    silang: `for(const [v, teks] of [[2, '60'], [4, '30'], [6, '20']]){ geser(0, v); tombol('Tuang'); for(let i = 0; i < 30 && $$('.angka b')[0].textContent !== teks; i++) await tunggu(400); } await harap('tiga konsentrasi', 'tiga', 'dua', 'cepat');`,
    sesak: `for(const v of [10, 20, 40]){ geser(0, v); tombol('Hitung'); await tunggu(1000); for(let i = 0; i < 30 && /Menghitung/.test(akar.textContent); i++) await tunggu(500); } await harap('10, 20, 40', 'dua', 'banyak');`,
  },
  'luas-permukaan-sentuh': {
    potong: `tombol('2'); await harap('dua kali', 'dua'); tombol('4'); await harap('64 kubus', 'enam'); tombol('8'); await harap('terbesar', 'besar');`,
    balon: `tombol('Tuangkan'); for(let i = 0; i < 40 && !/sama besar/.test(akar.textContent); i++) await tunggu(400); await harap('selesai', 'selesai'); geser(0, 25); await harap('selisih', 'selisih');`,
  },
  'faktor-suhu-persamaan-arrhenius': {
    sebaran: `geser(0, 175); await harap('rata-rata 1,5 kali', 'setengah'); geser(0, 325); await harap('30 molekul', 'tiga');`,
    adil: `const b = $$('button').filter(x => x.querySelector('svg')); b[2].click(); b[4].click(); await harap('suhu', 'suhu'); tombol('Konsentrasi'); b[1].click(); b[5].click(); await harap('konsentrasi', 'konsentrasi'); tombol('Bentuk'); b[4].click(); b[1].click(); await harap('bentuk', 'bentuk');`,
  },
  'menghitung-pengaruh-suhu': {
    tangga: `geser(0, 70); await harap('8 kali', 'delapan'); geser(0, 60); await harap('4 menit', 'empat'); geser(0, 10); await harap('128 menit', 'dingin');`,
  },
  'faktor-katalis-profil-energi': {
    busa: `akar.scrollIntoView(); const selesai = async teks => { for(let i = 0; i < 40 && !teks.test(akar.textContent); i++) await tunggu(400); }; geser(0, 0); tombol('Tunggu'); await selesai(/sangat lambat/); await harap('tanpa KI', 'tanpa'); geser(0, 1); tombol('Tuang'); await selesai(/penuh dalam/); await harap('12 detik', 'cepat'); tombol('Timbang'); await harap('ditimbang', 'timbang');`,
    jalan: `akar.scrollIntoView(); for(const [nama, kunci] of [['Tanpa', 'tanpa'], ['Iodida', 'iodida'], ['Katalase', 'katalase']]){ tombol(nama); tombol('Lewatkan'); for(let i = 0; i < 30 && $$('.angka b')[1].textContent === '?'; i++) await tunggu(400); await harap(nama, kunci); }`,
  },
  'enzim-dan-katalis-industri': {
    enzim: `for(const i of [0, 2, 4, 6, 8]){ geser(0, i); tombol('Ukur'); await tunggu(150); } await harap('lima suhu', 'lima', 'terbaik', 'rusak');`,
    konverter: `geser(0, 45); await harap('putus', 'putus'); geser(0, 100); await harap('kosong lagi', 'kosong');`,
  },
  'hukum-laju-dan-orde-reaksi': {
    kali: `for(const [a, b, m] of [[2, 1, 'no'], [1, 2, 'oksigen'], [2, 3, 'duabelas']]){ geser(0, a); geser(1, b); tombol('Campurkan'); for(let i = 0; i < 40 && !akar.innerHTML.includes('kali</b>'); i++) await tunggu(400); await harap('misi ' + m, m); }`,
  },
  'karakteristik-orde-0-1-2': {
    bentuk: `for(const [nama, m] of [['NH₃', 'datar'], ['N₂O₅', 'lurus'], ['NO₂', 'lengkung']]){ tombol(nama); for(const c of [1, 2, 4]){ geser(0, c); await tunggu(100); tombol('Ukur laju'); await tunggu(400); for(let i = 0; i < 40 && akar.textContent.includes('Menghitung:'); i++) await tunggu(250); } await harap('misi ' + m, m); }`,
  },
  'menentukan-orde-dari-data-eksperimen': {
    banding: `const B = $$('button').filter(b => (b.getAttribute('aria-label') || '').startsWith('Percobaan')), orde = i => $$('.segmen button')[i].click(); B[0].click(); B[2].click(); await harap('pasangan NO', 'pasangan'); orde(1); await tunggu(100); orde(2); await harap('orde NO', 'no'); B[2].click(); B[1].click(); orde(1); await harap('orde hidrogen', 'hidrogen');`,
  },
  'tetapan-laju-dan-satuannya': {
    kunci: `tombol('Ukur laju'); geser(0, 8); tombol('Ukur laju'); await harap('k tetap', 'tetap'); geser(1, 1); tombol('Ukur laju'); await harap('suhu lain', 'suhu'); geser(1, 3); tombol('Ukur laju'); await harap('k terbesar', 'besar');`,
    satuan: `for(const [i, m] of [[1, 'satu'], [2, 'dua'], [3, 'tiga']]){ $$('.segmen button')[i].click(); tombol('Coret'); await tunggu(900); await harap('orde ' + i, m); }`,
  },
  'mekanisme-reaksi-dan-tahap-penentu': {
    antre: `for(const [V, m] of [[[60, 20, 40], 'aduk'], [[40, 40, 40], 'empat'], [[20, 40, 40], 'lain']]){ V.forEach((v, i) => geser(i, v)); tombol('Jalankan'); for(let i = 0; i < 40 && !akar.textContent.includes('roti jadi.'); i++) await tunggu(250); await harap('misi ' + m, m); }`,
    estafet: `for(const [c, d, m] of [[1, 1, 'jadi'], [1, 3, 'co'], [3, 1, 'no2']]){ geser(0, c); geser(1, d); tombol('Jalankan'); for(let i = 0; i < 60 && $$('.angka b')[1].textContent === '?'; i++) await tunggu(250); await harap('misi ' + m, m); }`,
  },
};
