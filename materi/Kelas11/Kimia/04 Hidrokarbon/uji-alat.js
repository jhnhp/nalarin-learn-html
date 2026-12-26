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
  'menguji-karbon-dan-hidrogen': {
    'uji-bakar': `akar.scrollIntoView(); const bakar = async () => { tombol('Bakar'); for(let i = 0; i < 40 && !/Apa isi/.test(akar.textContent); i++) await tunggu(200); }; await bakar(); tombol('Keduanya'); await harap('lilin', 'keduanya'); tombol('Zat B'); await bakar(); tombol('Karbon saja'); await harap('arang', 'karbon'); tombol('Zat C'); await bakar(); tombol('Hidrogen saja'); await harap('gas hidrogen', 'hidrogen');`,
  },
  'klasifikasi-hidrokarbon': {
    'enam-karbon': `geser(0, 2); await harap('heksadiena', 'tak'); tombol('Cincin'); geser(0, 0); await harap('sikloheksana', 'cincin'); geser(0, 3); await harap('benzena', 'aromatik');`,
  },
  'alkana-deret-homolog-tatanama': {
    deret: `geser(0, 8); await harap('oktana', 'delapan'); geser(0, 4); await harap('butana', 'gas'); geser(0, 10); await harap('dekana', 'massa');`,
  },
  'tata-nama-alkana': {
    alamat: `${KT} kt('a5'); kt('a0'); await harap('2-metilheksana', 'arah'); tombol('Molekul 2'); kt('a6'); kt('a0'); await harap('3-metilheksana', 'belok'); tombol('Molekul 3'); kt('a0'); kt('a7'); await harap('Benar', 'etil');`,
  },
  'tata-nama-alkana-banyak-cabang': {
    perakit: `${KT} kt('a2'); kt('t4,2'); kt('t5,2'); kt('a1'); kt('t2,1'); kt('a3'); kt('t4,1'); await harap('2,4-dimetilpentana', 'kembar'); tombol('Mulai lagi'); kt('a2'); kt('t4,2'); kt('t5,2'); kt('a1'); kt('t2,1'); kt('a2'); kt('t3,3'); kt('t3,4'); await harap('3-etil-2-metilpentana', 'campur'); tombol('Mulai lagi'); kt('a2'); kt('t4,2'); kt('t5,2'); kt('t6,2'); kt('a2'); kt('t3,1'); kt('a2'); kt('t3,3'); kt('t3,4'); await harap('3-etil-3-metilheksana', 'sulit');`,
  },
};
