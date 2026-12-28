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
  'alkena-dan-alkuna-tatanama': {
    'lepas-h': `tombol('Rangkap dua'); await harap('etena', 'etena'); geser(0, 6); await harap('1-', 'alkena'); tombol('Rangkap tiga'); geser(0, 5); await harap('pentuna', 'alkuna');`,
  },
  'tata-nama-alkena-alkuna': {
    'alamat-rangkap': `${KT} kt('a4'); kt('a0'); await harap('4-metil-2-pentena', 'alkena'); tombol('Molekul 2'); kt('a3'); kt('a0'); await harap('3-metil-1-butuna', 'alkuna'); tombol('Molekul 3'); kt('a0'); kt('a5'); await tunggu(500); kt('a7'); kt('a5'); await harap('3-etil-1-heksena', 'memuat');`,
  },
  'benzena-hidrokarbon-aromatik': {
    cincin: `geser(1, 154); await harap('terlalu besar', 'tunggal'); geser(0, 134); geser(1, 134); await harap('terlalu kecil', 'rangkap'); geser(0, 139); geser(1, 139); await harap('Cocok', 'cocok');`,
  },
  'keisomeran-struktur': {
    'cari-isomer': `${KT} const lagi = async (...k) => { tombol('Mulai lagi'); k.forEach(kt); await tunggu(60); tombol('Simpan'); await tunggu(520); }; await lagi('a2', 't5,2'); await lagi('a2', 't4,3'); await harap('dibelokkan', 'kembar'); await lagi('a1', 't3,1'); await harap('Lengkap', 'empat'); tombol('C₅H₁₂'); await lagi('a2', 't5,2', 't6,2'); await lagi('a2', 't5,2', 'a1', 't3,1'); await lagi('a1', 't3,1', 'a1', 't3,3'); await harap('Lengkap', 'lima');`,
  },
  'isomer-posisi-gugus-fungsi': {
    hubungan: `const jawab = async k => { tombol(k); await tunggu(520); tombol('Pasangan berikutnya'); }; await jawab('Posisi'); await jawab('Rangka'); await jawab('Gugus fungsi'); tombol('Molekul sama'); await tunggu(700); await harap('dibelokkan', 'posisi', 'rangka', 'gugus', 'sama');`,
  },
  'keisomeran-geometri-cis-trans': {
    gugus: `${KT} kt('0'); kt('3'); await harap('trans-2-butena', 'trans'); kt('0'); tombol('Tukar'); kt('2'); await harap('cis-3-heksena', 'cis'); kt('0'); kt('3'); kt('3'); await harap('2-etil-1-butena', 'tanpa');`,
  },
  'titik-didih-hidrokarbon': {
    didih: `geser(0, -179); await harap('metana dan propana', 'titan'); geser(0, -5); await harap('butana', 'pisah'); geser(0, 120); await harap('dekana', 'sisa');`,
  },
  'pembakaran-hidrokarbon': {
    kompor: `geser(0, 10); await harap('sempurna', 'pas'); geser(0, 7); await harap('CO', 'co'); geser(0, 4); await harap('jelaga', 'jelaga');`,
  },
  'reaksi-substitusi': {
    cahaya: `const tabrak = async n => { for(let i = 0; i < n; i++){ tombol('Tabrakkan'); for(let j = 0; j < 40 && /mendekat/.test(akar.textContent); j++) await tunggu(80); await tunggu(500); } }; await tabrak(1); await harap('memantul', 'gelap'); tombol('Terang'); await tabrak(1); await harap('klorometana', 'satu'); await tabrak(3); await harap('tetraklorometana', 'empat');`,
  },
  'reaksi-adisi': {
    brom: `const tetes = async n => { for(let i = 0; i < n; i++){ tombol('Teteskan'); await tunggu(100); for(let j = 0; j < 40 && $$('button').find(b => /Teteskan/.test(b.textContent)).disabled; j++) await tunggu(80); } }; await tetes(4); tombol('Alkena'); await harap('alkena', 'alkena'); tombol('Zat B'); await tetes(1); tombol('Alkana'); await harap('alkana', 'alkana'); tombol('Zat C'); await tetes(7); tombol('Alkuna'); await harap('alkuna', 'alkuna');`,
  },
  'aturan-markovnikov': {
    markov: `${KT} kt('0'); await harap('klorobutana', 'butena'); tombol('2-metilpropena'); kt('0'); await harap('metilpropana', 'cabang'); tombol('HBr + peroksida'); kt('1'); await harap('membalik', 'balik');`,
  },
  'reaksi-eliminasi': {
    cabut: `${KT} kt('1'); await harap('propena', 'air'); tombol('2-bromobutana'); kt('3'); await harap('tidak bersebelahan', 'jauh'); tombol('Mulai lagi'); kt('2'); await harap('butena', 'hbr');`,
  },
  'sim/putar': {putar: `geser('Putar separuh kanan', 120); await harap('menahan', 'kunci'); tombol('Menyala'); geser('Putar separuh kanan', 180); tombol('Mati'); await harap('trans', 'ubah'); tombol('Butana'); geser('Putar separuh kanan', 180); await harap('tetap', 'bebas');`},
};
