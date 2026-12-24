/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'teori-kinetik-tekanan-energi': {molekul: `geser(0,40);await harap('40 molekul','sering');geser(0,20);geser(1,600);await harap('600 K','panas');geser(0,30);geser(1,300);geser(2,9);await harap('30 molekul, 9 L','tetap');`},
  'suhu-dan-kecepatan-molekul': {balap: `geser(0,300);geser(1,300);await harap('Helium 300 K','energi');tombol('Oksigen');geser(0,280);geser(1,320);await harap('Oksigen 320 K','laju');geser(0,800);await harap('Nitrogen 800 K','dobel');`},
};
