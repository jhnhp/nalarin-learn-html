/* Langkah yang menyelesaikan setiap misi alat 2D. Dijalankan node contoh/uji/cek.js learn. */
// menunggu animasinya selesai, bukan waktu tetap, supaya tetap lolos di komputer yang sibuk
const usai = `await tunggu(100);for(let i=0;i<50&&/Lihat apa/.test(akar.querySelector('.kabar').textContent);i++)await tunggu(200);`;
const unsur = u => `akar.querySelector('[data-u="${u}"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));`, lompat = n => `akar.querySelector('[data-n="${n}"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));await tunggu(1500);`;
const titik = n => `for(let i=0;i<60;i++){await tunggu(150);const t=/^([\\d.]+) elektron/.exec(akar.querySelector('.kabar').textContent);if(t&&+t[1].replace('.','')>=${n})break}`;
const tembak = "tombol('Tembakkan');await tunggu(2800);", nuklida = (z, n) => `akar.querySelector('[data-z="${z}"][data-n="${n}"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));`;
module.exports = {
  'sinar-katode-dan-elektron': {sinar: `geser(0,100);await harap('sinar','tertarik');geser(1,5);await harap('sinar','lurus');tombol('Besi');geser(1,6);await tunggu(500);tombol('Platina');geser(1,4);await harap('sinar','tiga')`},
  'percobaan-lempeng-emas-dan-inti-atom': {tembak: `${tembak}await harap('tembak','lurus');${tembak}${tembak}await harap('tembak','balik');tombol('Aluminium');${tembak}tombol('Tembaga');${tembak}tombol('Perak');${tembak}await harap('tembak','logam')`},
  'proton-neutron-dan-notasi-atom': {selidik: `${usai}tombol('Proton');${usai}tombol('Misterius');${usai}await harap('selidik','pelat');tombol('Timbal');${usai}await harap('selidik','timbal');tombol('Parafin');${usai}await harap('selidik','parafin')`},
  'isotop-isobar-dan-isoton': {nuklida: `${nuklida(6, 6)}${nuklida(6, 8)}await harap('nuklida','isotop');${nuklida(6, 8)}${nuklida(7, 7)}await harap('nuklida','isobar');${nuklida(1, 2)}${nuklida(2, 2)}await harap('nuklida','isoton')`},
  'spektrum-dan-tingkat-energi': {sidik: `${unsur('Natrium')}await harap('sidik','kuning');${unsur('Natrium')}${unsur('Hidrogen')}${unsur('Helium')}await harap('sidik','matahari');tombol('Lampu jalan');${unsur('Natrium')}await tunggu(500);tombol('Reklame');${unsur('Neon')}await harap('sidik','lampu')`,
    tangga: `${lompat(3)}${lompat(2)}await harap('tangga','merah');for(const n of [4,5,6]){akar.querySelector('[data-n="'+n+'"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));await tunggu(1400);${lompat(2)}}await harap('tangga','empat');${lompat(1)}await harap('tangga','uv')`},
  'kegagalan-bohr-ke-mekanika-gelombang': {celah: `tombol('1 elektron');${titik(1)}await harap('celah','satu');tombol('+5.000');${titik(3000)}await harap('celah','pola');tombol('Satu celah');tombol('+5.000');${titik(3000)}await harap('celah','tutup')`},
  'sim/awan-orbital': {'awan-orbital': `for(let b=28;b<=40;b++){geser('Bola',b);await tunggu(60);if(/batas orbitalnya/.test(document.body.textContent))break}await harap('90% titik 1s','batas');tombol('3s');centang('Belah');await harap('3s dibelah','kosong');tombol('3d');for(const m of [0,1,2,3,4]){geser('Arah',m);await tunggu(700)}await harap('lima orbital 3d','lima')`},
  'empat-bilangan-kuantum': {alamat: `geser(0,2);geser(1,1);geser(2,0);await harap('alamat','tengah');geser(1,3);await harap('alamat','mustahil');geser(0,4);await harap('alamat','lorong')`},
};
