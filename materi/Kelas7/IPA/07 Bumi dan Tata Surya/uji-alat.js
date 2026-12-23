/* Langkah menyelesaikan misi tiap alat dan lab, dijalankan oleh `node contoh/uji/cek.js learn "Kelas7/IPA/07"`. */
const TEKAN = `const tekan=n=>{const g=[...document.querySelectorAll('.bidang [data-i]')].find(x=>x.getAttribute('aria-label')===n);if(!g)throw Error('tidak ada '+n);g.dispatchEvent(new MouseEvent('click',{bubbles:true}))};`;
module.exports = {
  'sistem-tata-surya': {
    mundur: `await kosong('1 November');geser(0,80);await harap('20 Januari','mundur');geser(0,111);await harap('20 Februari','dekat');geser(0,151);geser(0,200);await harap('20 Mei','maju');`,
    venus: `await kosong('letak awal');geser(0,15);await harap('sabit','sabit');geser(0,170);await harap('hampir penuh','penuh');tombol('Bumi di pusat');for(let v=0;v<=360;v+=15)geser(0,v);await harap('satu putaran','buntu');`,
  },
  'karakteristik-planet': {
    skala: `${TEKAN}await kosong('Bumi');tombol('Merica');tekan('Jupiter');await tunggu(900);await kosong('merica');tombol('Kelereng');await harap('Jupiter','jupiter');tekan('Matahari');await harap('Matahari','matahari');tekan('Uranus');await tunggu(1500);tekan('Neptunus');await harap('Neptunus','jauh');`,
    umur: `await kosong('baru lahir');geser(0,12);await harap('12 tahun','jupiter');geser(0,29.5);await harap('29,5 tahun','saturnus');geser(0,84);await harap('84 tahun','uranus');`,
  },
  'benda-langit-lain': {
    jatuh: `await kosong('di 120 km');geser(0,32);await harap('pasir di 88 km','nyala');tombol('Kerikil');geser(0,85);await harap('kerikil di 35 km','habis');tombol('Bongkah');geser(0,120);await harap('bongkah di tanah','sampai');`,
    komet: `await kosong('sedang mendekat');geser(0,180);await harap('paling dekat','panjang');geser(0,219);await harap('menjauh','depan');geser(0,330);await harap('jauh','beku');`,
  },
  'revolusi-musim': {
    kabisat: `await kosong('tahun 0');geser(0,124);await harap('124 tahun tanpa kabisat','sebulan');tombol('Tiap 4 tahun');geser(0,200);await tunggu(600);geser(0,385);await harap('385 tahun, tiap 4 tahun','empat');tombol('Sekarang');geser(0,400);await harap('400 tahun aturan sekarang','tepat');`,
  },
  'sim/rotasi': {rotasi: `geser('Jam di Jakarta',3.75);await harap('03.45 WIB','terbit');geser('Jam di Jakarta',17);await harap('17.00 WIB','beda');centang('terbalik');geser('Jam di Jakarta',6.5);await harap('terbalik, 06.30 WIB','barat');`},
  'sim/musim': {musim: `geser('Tanggal',172);await harap('22 Juni','pendek');geser('Tanggal',79);await harap('21 Maret','sama');tombol('Tegak');await tunggu(900);for(let i=0;i<8;i++){geser('Tanggal',20+31*i);await tunggu(80);}await harap('poros tegak, delapan bulan','tegak');`},
};
