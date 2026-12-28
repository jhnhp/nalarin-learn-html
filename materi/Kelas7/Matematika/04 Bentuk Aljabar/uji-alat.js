// Langkah untuk menyelesaikan misi setiap alat, dijalankan contoh/uji/cek.js
const KARTU = `const kartu = async (...t) => { for(const x of t){ [...akar.querySelectorAll('.deret button')].find(b => b.textContent.trim() === x).click(); await tunggu(60); } };`;
const PUTAR = `const putar = async v => { geser(0, v); tombol('Masukkan bola'); await tunggu(1900); };`;
module.exports = {
  'dari-pola-ke-aljabar': {stik: `
    for(const n of [2, 3, 4]){ geser(0, n); await tunggu(120); } geser(1, 2); await tunggu(600); if(misi().includes('aturan')) L.push('misi aturan tercatat padahal aturannya 2n');
    geser(2, 1); await harap('aturan 2n + 1', 'aturan');
    geser(0, 9); await harap('9 segitiga', 'sembilan');
    tombol('Rumah'); for(const n of [2, 3, 5]){ geser(0, n); await tunggu(120); } geser(1, 4); geser(2, 1); await harap('aturan 4n + 1', 'rumah');`},
  'unsur-unsur-aljabar': {kantong: `
    geser(0, 2); geser(1, 7); await harap('2 kantong dan 7 lepas', 'susun');
    tombol('Lihat isinya'); geser(2, 6); await harap('isinya 6', 'isi');
    tombol('Kantong tertutup'); geser(0, 1); geser(1, 5); await harap('1 kantong dan 5 lepas', 'satu');`, pilah: `${KARTU}
    await kartu('Angka'); await tunggu(500); if(misi().length) L.push('misi tercatat padahal jawabannya salah');
    await kartu('x²', 'x', 'Angka', 'x', 'xy', 'x²'); await harap('enam suku', 'kuadrat');
    await kartu('xy'); await harap('suku −5yx', 'balik');
    await kartu('Angka', 'x²'); await harap('sembilan suku', 'semua');`},
  'penjumlahan-pengurangan-aljabar': {ubin: `
    const isi = async n => { for(let i = 0; i < n; i++){ tombol('Isi satu lubang'); await tunggu(1100); } };
    tombol('Gabungkan'); await isi(3); await harap('2x + 3', 'tambah');
    tombol('Soal 2'); tombol('Gabungkan'); await tunggu(500); if(misi().includes('kurang')) L.push('misi kurang tercatat padahal ubinnya belum dibalik');
    tombol('Balik ubin bawah'); tombol('Gabungkan'); await isi(3); await harap('2x + 5', 'kurang');
    tombol('Soal 3'); tombol('Balik ubin bawah'); tombol('Gabungkan'); await isi(2); await harap('−6', 'habis');`},
  'perkalian-distributif-tunggal': {kolam: `
    geser(0, 4); geser(1, 2); await harap('4(x + 2)', 'buat');
    for(const x of [3, 7]){ geser(2, x); await tunggu(200); } await harap('tiga nilai x', 'tetap');
    geser(0, 3); geser(1, 5); await harap('3x + 15', 'kebalikan');`, tepi: `
    tombol('Cara 2'); await tunggu(150); tombol('Cara 3'); await harap('tiga cara', 'tiga');
    geser(0, 3); await harap('22 ubin', 'jumlah');`},
  'perkalian-dua-suku-model-luas': {kebun: `
    geser(0, 3); geser(1, 2); await harap('(x + 3)(x + 2)', 'empat');
    tombol('Dekatkan petak yang sejenis'); await tunggu(1300); await harap('petak didekatkan', 'kumpul');
    geser(0, 4); geser(1, 5); await harap('(x + 4)(x + 5)', 'cari');`},
  'kuadrat-suku-dua': {kuadrat: `
    geser(0, 5); await harap('(x + 5)²', 'lima');
    akar.querySelectorAll('.segmen button')[1].click(); await harap('x² + 25', 'hilang');
    geser(0, 4); await harap('dua papan 4x', 'delapan');`, selisih: `
    tombol('Potong dan tempel'); await tunggu(1500); await harap('7² − 3²', 'tempel');
    geser(0, 10); geser(1, 3); tombol('Potong dan tempel'); await tunggu(1500); await harap('10² − 3²', 'sepuluh');
    geser(0, 8); geser(1, 4); tombol('Potong dan tempel'); await tunggu(1500); await harap('12 × 4', 'balik');`},
  'faktorisasi-fpb-aljabar': {susun: `
    geser(0, 3); await harap('3(2x + 1)', 'satu');
    akar.querySelectorAll('.segmen button')[1].click(); geser(0, 2); await harap('2(2x + 5)', 'dua');
    akar.querySelectorAll('.segmen button')[2].click(); geser(0, 2); await tunggu(600); if(misi().includes('tiga')) L.push('misi tiga tercatat padahal barisnya belum terbanyak');
    geser(0, 4); await harap('4(2x + 3)', 'tiga');`},
  'substitusi-nilai-aljabar': {mesin: `${PUTAR}
    await putar(-5); await harap('x = −5', 'negatif');
    await putar(2); await putar(-4); await harap('dua masukan dengan keluaran 8', 'kembar');
    akar.querySelectorAll('.segmen button')[1].click(); await putar(5); await harap('keluaran 11', 'balik');`},
  'pemodelan-matematis-aljabar': {trik: `
    const main = async () => { for(let i = 0; i < 5; i++){ tombol('Langkah berikutnya'); await tunggu(80); } await tunggu(500); };
    await main(); await harap('trik sampai habis', 'habis');
    geser(0, 11); await main(); geser(0, 17); await main(); await harap('tiga bilangan awal', 'coba');
    geser(1, 12); await main(); await harap('hasilnya 10', 'ubah');`, kamus: `${KARTU}
    await kartu('3', 'n', '−', '4', 'Periksa'); await harap('3n − 4', 'kurang');
    tombol('Soal 2'); await kartu('2', '×', 'n', '+', '6', 'Periksa'); await tunggu(500); if(misi().includes('kurung')) L.push('misi kurung tercatat padahal tanpa kurung');
    for(let i = 0; i < 5; i++) await kartu('Hapus satu'); await kartu('2', '(', 'n', '+', '6', ')', 'Periksa'); await harap('2(n + 6)', 'kurung');
    tombol('Soal 3'); await kartu('n', '+', 'n', '−', '3', 'Periksa'); await harap('n + n − 3', 'umur');`}
};
