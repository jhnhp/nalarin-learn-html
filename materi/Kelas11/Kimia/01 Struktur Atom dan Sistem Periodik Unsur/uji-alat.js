/* Langkah yang menyelesaikan setiap misi alat 2D. Dijalankan node contoh/uji/cek.js learn. */
// menunggu animasinya selesai, bukan waktu tetap, supaya tetap lolos di komputer yang sibuk
const usai = `await tunggu(100);for(let i=0;i<50&&/Lihat apa/.test(akar.querySelector('.kabar').textContent);i++)await tunggu(200);`;
const tembak = "tombol('Tembakkan');await tunggu(2800);", nuklida = (z, n) => `akar.querySelector('[data-z="${z}"][data-n="${n}"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));`;
module.exports = {
  'sinar-katode-dan-elektron': {sinar: `geser(0,100);await harap('sinar','tertarik');geser(1,5);await harap('sinar','lurus');tombol('Besi');geser(1,6);await tunggu(500);tombol('Platina');geser(1,4);await harap('sinar','tiga')`},
  'percobaan-lempeng-emas-dan-inti-atom': {tembak: `${tembak}await harap('tembak','lurus');${tembak}${tembak}await harap('tembak','balik');tombol('Aluminium');${tembak}tombol('Tembaga');${tembak}tombol('Perak');${tembak}await harap('tembak','logam')`},
  'proton-neutron-dan-notasi-atom': {selidik: `${usai}tombol('Proton');${usai}tombol('Misterius');${usai}await harap('selidik','pelat');tombol('Timbal');${usai}await harap('selidik','timbal');tombol('Parafin');${usai}await harap('selidik','parafin')`},
  'isotop-isobar-dan-isoton': {nuklida: `${nuklida(6, 6)}${nuklida(6, 8)}await harap('nuklida','isotop');${nuklida(6, 8)}${nuklida(7, 7)}await harap('nuklida','isobar');${nuklida(1, 2)}${nuklida(2, 2)}await harap('nuklida','isoton')`},
};
