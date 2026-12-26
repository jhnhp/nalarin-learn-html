/* Cara menyelesaikan misi tiap alat, dijalankan contoh/uji/cek.js. */
module.exports = {
  'kestabilan-atom-oktet-duplet': {
    stabil: `tombol('Lepas 1'); await harap('kalium', 'kalium'); $$('.segmen button')[4].click(); tombol('Terima 1'); tombol('Terima 1'); await harap('belerang', 'belerang'); $$('.segmen button')[0].click(); tombol('Lepas 1'); await harap('litium', 'litium');`,
  },
};
