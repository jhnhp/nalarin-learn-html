/* Cara menyelesaikan misi tiap alat, dijalankan contoh/uji/cek.js. kt menekan bagian gambar menurut data-k-nya. */
const KT = `const kt = k => { const e = $('[data-k="' + k + '"]'); if(!e) throw new Error('tidak ada bagian ' + k); e.dispatchEvent(new MouseEvent('click', {bubbles: true})); };`;
module.exports = {
  'kekhasan-atom-karbon': {
    tangan: `${KT} kt('h0,1,0'); kt('h1,1,0'); kt('i0'); await harap('C3H6', 'sasaran'); tombol('Mulai lagi'); kt('h0,1,0'); kt('i0'); kt('i0'); await harap('rangkap tiga', 'tiga'); tombol('Mulai lagi'); kt('h0,1,0'); kt('h0,-1,0'); kt('h0,0,-1'); await harap('bercabang', 'cabang');`,
  },
  'menuliskan-struktur-karbon': {
    garis: `geser(0, 7); geser(1, 16); tombol('Periksa'); await harap('rantai', 'rantai'); tombol('Rangkap'); geser(0, 6); geser(1, 12); tombol('Periksa'); await harap('rangkap', 'rangkap'); tombol('Limonena'); geser(0, 10); geser(1, 16); tombol('Periksa'); await harap('limonena', 'limonena');`,
  },
  'atom-karbon-primer-sampai-kuartener': {
    derajat: `${KT} kt('a1'); kt('t3,1'); kt('a1'); kt('t3,3'); await harap('kuartener', 'empat'); tombol('Mulai lagi'); kt('a1'); kt('t3,1'); kt('a2'); kt('t5,2'); kt('t6,2'); await harap('3 primer', 'target'); tombol('Mulai lagi'); kt('a1'); kt('t3,1'); kt('a2'); kt('t5,2'); kt('a2'); kt('t4,3'); await harap('4 primer', 'kembar');`,
  },
};
