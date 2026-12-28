// Langkah untuk menyelesaikan misi setiap alat, dijalankan contoh/uji/cek.js
const KETUK = `const ketuk = async (nama, i, ms = 900) => { akar.querySelector('[data-' + nama + '="' + i + '"]').dispatchEvent(new MouseEvent('click', {bubbles: true})); await tunggu(ms); };`;
module.exports = {
  'definisi-bilangan-rasional': {zum: `${KETUK}
    await ketuk('sela', 4); await ketuk('sela', 7); await harap('3,47 sampai 3,48', 'antara');
    for(const i of [2, 5, 9]) await ketuk('sela', i); await harap('lima kali diperbesar', 'dalam');
    tombol('−1 sampai 0'); await ketuk('sela', 3); await harap('−0,7 sampai −0,6', 'negatif');`, letak: `
    geser(0, 3); geser(1, -5); await harap('−5/3', 'kiri');
    geser(0, 4); geser(1, -4); await harap('−4/4', 'bulat');
    for(const q of [2, 4, 6]){ geser(0, q); geser(1, -q / 2); await tunggu(500); } await harap('−1/2 dengan tiga penyebut', 'sama');`},
  'pecahan-senilai-sederhana': {cokelat: `
    geser(0, 4); tombol('Belah tiap potong jadi 4'); await tunggu(700); await harap('2/3 = 8/12', 'dua');
    tombol('18/30'); geser(0, 6); tombol('Gabung tiap 6 potong'); await harap('18/30 = 3/5 sekali gabung', 'sekali');
    tombol('24/36'); geser(0, 4); tombol('Gabung tiap 4 potong'); geser(0, 3); tombol('Gabung tiap 3 potong'); await harap('24/36 = 2/3', 'paling');`, sela: `
    geser(0, 6); await harap('1/2 dan 2/3 per enam', 'pas');
    tombol('1/4, 1/3'); geser(0, 12); await tunggu(500); if(misi().includes('isi')) L.push('misi isi tercatat padahal belum ada bilangan di antaranya');
    geser(0, 24); await harap('7/24 di antara 1/4 dan 1/3', 'isi');
    tombol('−1/3, −1/6'); geser(0, 12); await harap('−3/12 di tengah', 'tengah');`},
  'konversi-antar-bentuk': {nampan: `
    geser(0, 7); await harap('7 lubang', 'tujuh'); geser(0, 45); await harap('45 lubang', 'pecahan'); geser(0, 150); await harap('150 lubang', 'lebih');`},
  'desimal-berhenti-berulang': {roda: `
    geser(1, 7); tombol('Sampai ketahuan'); await tunggu(4200); await harap('1 : 7', 'tujuh');
    for(const q of [2, 4, 5]){ geser(1, q); tombol('Sampai ketahuan'); await tunggu(1500); } await harap('penyebut 2, 4, dan 5 berhenti', 'henti');
    geser(1, 13); tombol('Sampai ketahuan'); await tunggu(4200); await harap('1 : 13', 'panjang');`},
  'membandingkan-mengurutkan': {banding: `
    geser(1, 4); geser(0, 3); geser(3, 5); geser(2, 3); await harap('3/4 dan 3/5', 'tiga');
    geser(1, 7); geser(0, 5); geser(3, 10); geser(2, 7); await harap('5/7 dan 7/10', 'tipis');
    tombol('Negatif'); await harap('−5/7 dan −7/10', 'negatif');`, urut: `${KETUK}
    for(const i of [0, 2, 1]) await ketuk('kartu', i, 60); await harap('soal 1', 'satu');
    tombol('Soal 2'); for(const i of [3, 1, 0, 2]) await ketuk('kartu', i, 60); await harap('soal 2', 'dua');
    tombol('Soal 3'); for(const i of [2, 3, 0, 1]) await ketuk('kartu', i, 60); await harap('soal 3', 'tiga');`},
  'penjumlahan-pengurangan-pecahan': {tuang: `
    tombol('Tuang keduanya'); await tunggu(2100); if(misi().includes('baca')) L.push('misi baca tercatat dengan skala yang belum pas');
    geser(0, 6); await harap('1/2 + 1/3 = 5/6', 'baca');
    tombol('1/4 + 1/6'); tombol('Tuang keduanya'); await tunggu(2100); geser(0, 12); await harap('1/4 + 1/6 = 5/12', 'kecil');
    tombol('2/3 + 3/4'); tombol('Tuang keduanya'); await tunggu(2100); await harap('2/3 + 3/4 = 17/12', 'lebih');`},
  'perkalian-pembagian-pecahan': {luas: `
    geser(1, 3); geser(0, 2); geser(3, 4); geser(2, 3); await harap('2/3 dari 3/4', 'separuh');
    geser(1, 2); geser(0, 1); geser(3, 2); geser(2, 1); await tunggu(500); geser(1, 4); geser(3, 3); geser(2, 3); await harap('1/2 × 1/2 dan 1/4 × 3/3', 'dua');
    geser(1, 5); geser(0, 3); geser(3, 4); geser(2, 4); await harap('3/5 × 4/4', 'satu');`, takar: `
    geser(0, 3); geser(1, 4); await harap('2 : 2/3 = 3', 'tiga');
    geser(0, 1); await harap('1 : 2/3 = 1 1/2', 'separuh');
    geser(0, 0); geser(1, 6); await harap('1/2 : 1', 'kurang');`},
  'operasi-bilangan-desimal': {koma: `${KETUK}
    await ketuk('celah', 2, 60); await harap('10,08', 'satu');
    tombol('0,6 × 0,35'); await ketuk('celah', 1, 60); await harap('0,210', 'kecil');
    tombol('7,2 : 0,15'); await ketuk('celah', 3, 60); await harap('48', 'bagi');`, kurs: `
    geser(0, 12.5); await harap('12,5 ringgit', 'ke'); geser(0, 25); await harap('25 ringgit', 'dari');
    tombol('Yen'); geser(0, 200); await harap('200 yen', 'yen');`},
  'penerapan-bilangan-rasional': {bagian: `
    geser(0, 5); geser(1, 1); await harap('diskon 50% lalu 20%', 'pasang');
    geser(0, 1); geser(1, 5); await harap('diskon 20% lalu 50%', 'tukar');
    geser(0, 5); geser(1, 5); await harap('dua kali 50%', 'seperempat');`, keran: `
    geser(0, 4); geser(1, 12); tombol('Buka keran'); await tunggu(3300); await harap('keran 4 jam dan 12 jam', 'bersama');
    geser(0, 6); geser(1, 12); tombol('Buka keran'); await tunggu(3300); await harap('keran 6 jam dan 12 jam', 'empat');`}
};
