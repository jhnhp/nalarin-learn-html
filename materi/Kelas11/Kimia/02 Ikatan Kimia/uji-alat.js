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
};
