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
  'karakteristik-fase-bulan': {
    malam: `const cari=async(n,k)=>{for(let v=1;v<=30;v++){geser(0,v);if([...document.querySelectorAll('[data-alat="malam"] b')].some(b=>b.textContent===n)){await harap(n,k);return}}throw Error('tidak ketemu '+n)};await kosong('malam ini');await cari('Purnama','purnama');await cari('Bulan baru','baru');const i=document.querySelector('[data-alat="malam"] input[type=date]');i.value='2013-08-17';i.dispatchEvent(new Event('input',{bubbles:true}));await harap('17 Agustus 2013','lahir');`,
  },
  'gerhana-matahari-bulan': {
    pasang: `await kosong('hari ke-4 pukul 03.00');geser(1,23.75);await harap('sampai 23.45','dua');geser(0,15);await harap('hari ke-15','tinggi');geser(0,22);await harap('hari ke-22','rendah');`,
  },
  'struktur-lapisan-bumi': {
    turun: `await kosong('di permukaan');tombol('Ke dasar lubang Kola');await harap('12 km','kola');geser(0,1500);await harap('1.500 km','mantel');geser(0,4000);await harap('4.000 km','cair');geser(0,6371);await harap('pusat Bumi','pusat');`,
    lempeng: `await kosong('mendekat, 0 tahun');geser(0,10);await harap('mendekat 10 juta tahun','gunung');tombol('Menjauh');geser(0,10);await harap('menjauh 10 juta tahun','dasar');tombol('Berpapasan');geser(0,10);await harap('berpapasan 10 juta tahun','sesar');`,
  },
  'gunung-api-mitigasi': {
    gempa: `await kosong('lingkaran 90 km');geser(0,279);await harap('Bandung 279 km','satu');tombol('Semarang');geser(0,180);await harap('Semarang 180 km','dua');tombol('Malang');geser(0,333);await harap('Malang 333 km','pusat');`,
    evakuasi: `await kosong('berangkat menit ke-8, belum jalan');geser(1,15);await harap('menit ke-15','surut');geser(0,2);geser(1,20.5);await harap('berangkat menit ke-2','selamat');geser(0,6);geser(1,24);await harap('berangkat menit ke-6','batas');`,
  },
  'sim/rotasi': {rotasi: `geser('Jam di Jakarta',3.75);await harap('03.45 WIB','terbit');geser('Jam di Jakarta',17);await harap('17.00 WIB','beda');centang('terbalik');geser('Jam di Jakarta',6.5);await harap('terbalik, 06.30 WIB','barat');`},
  'sim/musim': {musim: `geser('Tanggal',172);await harap('22 Juni','pendek');geser('Tanggal',79);await harap('21 Maret','sama');tombol('Tegak');await tunggu(900);for(let i=0;i<8;i++){geser('Tanggal',20+31*i);await tunggu(80);}await harap('poros tegak, delapan bulan','tegak');`},
  'sim/bulan': {bulan: `geser('Hari sejak Bulan baru',4);await harap('hari ke-4','sabit');geser('Hari sejak Bulan baru',14.7);await harap('hari ke-14,7','purnama');geser('Hari sejak Bulan baru',0);await harap('hari ke-0','gelap');centang('tidak berputar');geser('Hari sejak Bulan baru',16);await harap('tidak berputar, hari ke-16','jauh');`},
  'sim/gerhana': {gerhana: `geser('Tanggal di tahun 2028',40);await harap('10 Februari','lolos');geser('Tanggal di tahun 2028',25);await harap('26 Januari','surya');geser('Tanggal di tahun 2028',365);await harap('31 Desember','bulan');tombol('Tidak miring');geser('Tanggal di tahun 2028',70);await harap('11 Maret, tidak miring','datar');`},
};
