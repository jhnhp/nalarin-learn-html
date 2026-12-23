/* Langkah menyelesaikan misi tiap alat, dijalankan oleh `node contoh/uji/cek.js learn "Teorema Pythagoras"`. */
module.exports = {
  'sejarah-pembuktian-luas': {lemari: `geser(0,90);await harap('tersangkut di 2,45 m','macet');if(misi().includes('tegak'))L.push('lemari tegak di kamar 2,45 m');tombol('2,60 m');geser(0,90);await harap('tegak di 2,60 m','tegak');`, persegi: `geser(2,85);await tunggu(500);if(misi().length)L.push('85 derajat dianggap pas');geser(2,90);await harap('sudut 90','pas');`, 'geser-segitiga': `geser(0,300);await harap('digeser penuh','geser');`},
  'menghitung-hipotenusa-sisi-tegak': {putar: `const t=j=>akar.querySelector('[data-t="'+j+'"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));t(0);await tunggu(450);if(misi().length)L.push('sisi siku-siku dianggap benar');for(let i=0;i<3;i++){t(2);await tunggu(80);if(i<2)tombol('Segitiga berikutnya');await tunggu(80);}await harap('tiga sisi miring','tiga');`},
  'tripel-pythagoras': {tali: `geser(0,4);geser(1,3);await harap('3, 4, 5','siku');geser(1,4);await harap('4, 4, 4','sama');`},
  'kebalikan-teorema-pythagoras': {sudut: `geser(0,14);await tunggu(450);if(misi().length)L.push('c = 14 dianggap siku');geser(0,15);await harap('c = 15','siku');geser(0,5);await harap('c = 5','lancip');geser(0,20);await harap('c = 20','tumpul');`},
  'segitiga-istimewa-30-60-90': {belah: `geser(1,100);await harap('terbelah','buka');geser(0,14);await harap('sisi 14','tujuh');`},
  'penerapan-pythagoras-2d-3d': {layar: `geser(0,111);geser(1,62);await harap('50 inci lebar','lebar');geser(0,90);geser(1,90);await harap('50 inci persegi','persegi');`},
  'diagonal-ruang': {kotak: `await tunggu(450);if(misi().length)L.push('misi selesai sebelum digeser');geser(0,6);geser(1,6);geser(2,7);await harap('6, 6, 7','sebelas');await harap('6, 6, 7','bulat');`},
};
