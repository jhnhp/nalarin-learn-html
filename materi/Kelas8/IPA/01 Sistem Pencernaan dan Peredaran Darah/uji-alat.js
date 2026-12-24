/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
// menunggu sampai sebuah syarat terpenuhi
const sampai = syarat => `for(let i=0;i<900;i++){await tunggu(60);if(${syarat})break}`;
const tombolIni = nama => `$$("button").find(b=>b.textContent.trim()===${JSON.stringify(nama)})`;
// menekan tombol, lalu menunggu sampai tombol penanda bisa ditekan lagi (gerakannya selesai)
const tekan = (nama, penanda = nama) => `tombol(${JSON.stringify(nama)});await tunggu(80);${sampai(`${tombolIni(penanda)}&&!${tombolIni(penanda)}.disabled`)}`;
module.exports = {
  'nutrisi-uji-makanan': {
    uji: `tombol('Mangkuk biru');${tekan('Lugol')}tombol('Mangkuk hijau');${tekan('Lugol')}await harap('lugol di kedua bakso','bakso');tombol('Pisang mentah');${tekan('Lugol')}tombol('Pisang matang');${tekan('Lugol')}${tekan('Benedict', 'Panaskan')}${tekan('Panaskan', 'Lugol')}await harap('kedua pisang','pisang');tombol('Susu');${tekan('Benedict', 'Panaskan')}${tekan('Panaskan', 'Lugol')}${tekan('Biuret')}${tekan('Kertas buram')}await harap('susu','tiga');`},
};
