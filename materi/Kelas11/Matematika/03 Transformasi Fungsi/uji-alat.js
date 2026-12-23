/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
const pilih = i => `$$('.segmen button')[${i}].click();`, atur = (...v) => v.map((x, i) => `geser(${i},${x});`).join('');
module.exports = {
  'tinjauan-fungsi-induk': {keluarga: `${pilih(3)}geser(0,-1);await harap('akar x negatif','akar');${pilih(5)}geser(0,0);await harap('1/x di nol','nol');${pilih(4)}geser(0,-4);await harap('2^x di -4','kecil');`},
  'translasi-vertikal-fungsi': {naik: `geser(0,3);await harap('k = 3','tiga');geser(0,-3);await harap('k = -3','satu');${pilih(1)}geser(0,-2);await harap('asimtot -2','asimtot');`},
  'translasi-horizontal-fungsi': {samping: `geser(0,4);await harap('h = 4','empat');geser(0,-3);await harap('h = -3','lewat');${pilih(1)}geser(0,-2);await harap('akar h = -2','akar');`},
  'kombinasi-translasi-dua-arah': {gapura: [[-4, 1, 'satu'], [3, 2, 'dua'], [4, -3, 'tiga']].map(([h, k, m], i) => `${pilih(i)}${atur(h, k)}await harap('tempat ${i + 1}','${m}');`).join('')},
  'refleksi-terhadap-sumbu-x': {cermin: `geser(0,0);await harap('c = 0','sumbu');geser(0,2);await harap('c = 2','sentuh');${pilih(1)}geser(0,3);await harap('asimtot 6','asimtot');`},
  'refleksi-terhadap-sumbu-y': {'cermin-tegak': `geser(0,2);await harap('c = 2','pangkal');${pilih(1)}geser(0,0);await harap('2^x','turun');${pilih(2)}await harap('x2 - 3','genap');`},
  'dilatasi-vertikal-fungsi': {regang: `geser(0,3);await harap('a = 3','dalam');geser(0,.5);await harap('a = 0,5','pipih');geser(0,-2);await harap('a = -2','balik');`},
  'dilatasi-horizontal-fungsi': {pegas: `${pilih(2)}await harap('b = 2','dua');${pilih(0)}await harap('b = 1/2','delapan');${pilih(3)}await harap('b = 4','setengah');`},
  'hierarki-urutan-transformasi': {urutan: `${pilih(0)}tombol('Naik 3');tombol('Tarik tegak');await harap('naik lalu tarik','satu');${pilih(1)}tombol('Cermin sumbu x');tombol('Naik 3');await harap('cermin lalu naik','dua');${pilih(2)}tombol('Kanan 2');tombol('Mampat');await harap('kanan lalu mampat','tiga');`},
  'dari-grafik-ke-rumus': {voli: [[-.25, 4, 5, 'umpan'], [-.1, 5, 4, 'servis'], [-.2, 8, 4, 'kanan']].map(([a, h, k, m], i) => `${pilih(i)}${atur(a, h, k)}await harap('${m}','${m}');`).join('')},
  'memodelkan-tumbuh-dan-meluruh': {luruh: [[200, 4, 0, 'obat'], [50, 15, 30, 'teh'], [40, 3, 0, 'bakteri']].map(([a, t, k, m], i) => `${pilih(i)}${atur(a, t, k)}await harap('${m}','${m}');`).join('')},
};
