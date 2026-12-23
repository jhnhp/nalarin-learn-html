/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'tinjauan-domain-kodomain-range': {masukan: `geser(0,1);await harap('x = 1','nol');$$('.segmen button')[1].click();geser(0,-4);await harap('x = -4','kecil');$$('.segmen button')[2].click();geser(0,3);await harap('x = 3','besar');`},
  'operasi-aljabar-fungsi': {sablon: `for(const [x,k] of [[8,'rugi'],[12,'impas'],[22,'untung']]){geser(0,x);await harap(x+' kaus',k)}`, gelombang: `geser(0,1);await harap('satu gelombang','keras');geser(0,.5);await harap('setengah gelombang','senyap');`},
  'perkalian-pembagian-fungsi': {patungan: `for(const [n,k] of [[30,'enamlima'],[16,'seratus'],[0,'kosong']]){geser(0,n);await harap(n+' orang',k)}`, redam: `geser(0,0);await harap('k = 0','tanpa');geser(0,1);geser(1,2);await harap('k = 1, t = 2','satu');`},
  'konsep-komposisi-fungsi': {'dua-mesin': `geser(0,3);await harap('2(3 + 5)','enambelas');$$('.segmen button')[1].click();geser(0,-1);await harap('masukan -1','sama');geser(0,2);tombol('Tukar');await harap('2 kuadrat + 3','tujuh');`},
};
