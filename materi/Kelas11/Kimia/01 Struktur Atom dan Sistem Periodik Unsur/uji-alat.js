/* Langkah yang menyelesaikan setiap misi alat 2D. Dijalankan node contoh/uji/cek.js learn. */
module.exports = {
  'sinar-katode-dan-elektron': {sinar: `geser(0,100);await harap('sinar','tertarik');geser(1,5);await harap('sinar','lurus');tombol('Besi');geser(1,6);await tunggu(500);tombol('Platina');geser(1,4);await harap('sinar','tiga')`},
};
