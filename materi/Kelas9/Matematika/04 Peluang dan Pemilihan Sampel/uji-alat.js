// Langkah untuk menyelesaikan misi setiap alat, dijalankan contoh/uji/cek.js
module.exports = {
  'percobaan-ruang-sampel-kejadian': {kejadian: `
    geser(0, 6); await harap('lebih dari 6', 'mustahil');
    geser(0, 0); await harap('lebih dari 0', 'pasti');
    geser(0, 4); await tunggu(150); tombol('Kurang dari'); geser(0, 3); await tunggu(500); if(misi().includes('dua')) L.push('misi dua tercatat padahal baru dua kejadian');
    tombol('Faktor dari'); geser(0, 5); await harap('tiga kejadian beranggota dua', 'dua');`},
  'teknik-mendaftar-ruang-sampel': {pohon: `
    tombol('+ Roda 3 warna'); await harap('koin lalu roda', 'enam');
    tombol('+ Koin'); await harap('koin, roda, koin', 'duabelas');
    tombol('Hapus tahap'); tombol('Hapus tahap'); await tunggu(100); tombol('+ Koin'); tombol('+ Koin'); await harap('tiga koin', 'delapan');`},
  'peluang-teoretis-klasik': {toples: `
    geser(0, 1); geser(1, 3); await harap('1 merah dan 3 kuning', 'seperempat'); if(misi().includes('lain')) L.push('misi lain tercatat padahal baru satu isi');
    geser(0, 3); geser(1, 9); await harap('3 merah dan 9 kuning', 'lain');
    geser(0, 2); geser(1, 1); await harap('2 merah dan 1 kuning', 'dua');`},
  'dua-dadu': {balap: `
    geser(0, 7); for(let i = 0; i < 40 && !(misi().includes('lima') && misi().includes('menang')); i++){ tombol(i ? 'Langsung balapan lagi' : 'Lempar sampai'); for(let k = 0; k < 90; k++){ await tunggu(120); if([...akar.querySelectorAll('button')].some(b => b.textContent === 'Langsung balapan lagi' && !b.disabled)) break; } await tunggu(450); }
    await harap('lima balapan, perahu 7 menang', 'satu', 'menang', 'lima');`, tabel: `
    const ketuk = async f => { for(let a = 1; a < 7; a++) for(let b = 1; b < 7; b++) if(f(a, b)){ akar.querySelector('[data-t="' + a + b + '"]').dispatchEvent(new MouseEvent('click', {bubbles: true})); await tunggu(15); } };
    await ketuk((a, b) => a + b === 9); await tunggu(500); if(misi().length) L.push('sel yang salah ikut dihitung');
    await ketuk((a, b) => a + b === 8); await harap('jumlah 8', 'delapan');
    tombol('Kurang dari 5'); await ketuk((a, b) => a + b < 5); await harap('kurang dari 5', 'lima');
    tombol('Kembar atau'); await ketuk((a, b) => a === b || a + b === 8); await harap('kembar atau jumlah 8', 'gabung');`},
  'peluang-kejadian-komplemen': {kupon: `
    const ketuk = s => akar.querySelector(s).dispatchEvent(new MouseEvent('click', {bubbles: true}));
    ketuk('[data-k="6"]'); ketuk('[data-b="7"]'); await tunggu(500); if(misi().length) L.push('baris ke-8 langsung dianggap benar');
    ketuk('[data-t="70"]'); await tunggu(50); ketuk('[data-t="80"]'); await harap('19 kupon berangka 7', 'tujuh');
    tombol('Balik semua'); await harap('81 kupon tanpa angka 7', 'tanpa');
    tombol('Hapus semua'); ketuk('[data-k="4"]'); ketuk('[data-k="9"]'); tombol('Balik semua'); await harap('bukan kelipatan 5', 'lima');`},
  'dua-kali-mengambil': {laci: `
    geser(0, 1); geser(1, 3); await harap('1 hitam dan 3 putih', 'setengah');
    geser(0, 1); geser(1, 2); await harap('1 hitam dan 2 putih', 'duapertiga');
    tombol('Dikembalikan'); geser(0, 4); geser(1, 4); await harap('dikembalikan, 4 dan 4', 'dikembalikan');`},
  'peluang-empiris-hukum-bilangan-besar': {lempar: `
    tombol('+100'); await tunggu(1700); if(misi().length) L.push('misi gelas tercatat sebelum 200 lemparan');
    tombol('+100'); await tunggu(1300); await harap('200 lemparan gelas', 'gelas');
    tombol('Koin'); for(let i = 0; i < 30 && !misi().includes('meleset'); i++){ tombol('Ulangi'); tombol('+10'); await tunggu(1700); } await harap('10 lemparan koin yang tidak 5 banding 5', 'meleset');
    tombol('Ulangi'); for(let i = 0; i < 3; i++){ tombol('+1.000'); await tunggu(1300); } await harap('3.000 lemparan koin', 'dekat');`},
  'frekuensi-harapan-kejadian': {bazar: `
    tombol('Jalankan 100'); await harap('100 hari dengan stok 20', 'seratus'); if(misi().includes('aman')) L.push('stok 20 dianggap aman');
    geser(2, 30); await harap('stok 30', 'aman');
    geser(0, 2); geser(1, 120); await harap('harapan 30', 'tigapuluh');`},
  'metode-pemilihan-sampel-dan-bias': {sampel: `
    geser(0, 30); for(let i = 0; i < 5; i++){ tombol('Ambil sampel'); await tunggu(60); } await harap('5 sampel acak', 'acak');
    tombol('Ukur semua'); tombol('Klub basket'); geser(0, 40); tombol('Ambil sampel'); await harap('40 anggota klub', 'basket');
    tombol('Acak'); geser(0, 5); for(let i = 0; i < 80 && !misi().includes('kecil'); i++){ tombol('Ambil sampel'); await tunggu(480); } await harap('sampel kecil yang meleset', 'kecil');`},
  'estimasi-karakteristik-populasi': {kolam: `
    for(let q = 0; q < 14 && !misi().includes('dekat'); q++){ if(q) tombol('Kolam baru'); await tunggu(60); geser(0, 80); geser(1, 80); tombol('Tandai'); await tunggu(1900); for(let i = 0; i < 5; i++){ tombol('Tangkap lagi'); await tunggu(1050); } await tunggu(500); tombol('Kuras'); await tunggu(600); }
    await harap('lima taksiran, lalu dikuras', 'duga', 'ulang', 'dekat');`}
};
