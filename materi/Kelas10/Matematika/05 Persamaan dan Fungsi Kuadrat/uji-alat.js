/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
module.exports = {
  'definisi-persamaan-kuadrat': {kolam: `geser(0,2);await harap('lebar 2 m','sepuluh');geser(0,4);await harap('lebar 4 m','duadelapan');`,
    pilah: `for(const t of ['Kuadrat','Bukan','Kuadrat','Bukan','Bukan','Kuadrat']){tombol(t);await tunggu(60);if(t!=='x')try{if($$('button').some(b=>b.textContent==='Berikutnya'&&!b.parentNode.classList.contains('hidden')))tombol('Berikutnya')}catch(e){}await tunggu(60)}await harap('enam persamaan','habis','bersih');`},
  'metode-faktorisasi-aljabar': {ubin: `for(const [n,p,q,k] of [[0,5,2,'satu'],[1,6,2,'dua'],[2,3,3,'tiga']]){$$('.segmen button')[n].click();geser(0,p);geser(1,q);await harap('ubin '+k,k)}`,
    pasangan: `for(const [n,p,q,k] of [[0,5,-3,'satu'],[1,-4,-5,'dua'],[2,4,-7,'tiga']]){$$('.segmen button')[n].click();geser(0,p);geser(1,q);await harap('pasangan '+k,k)}`},
  'melengkapkan-kuadrat-sempurna': {lengkapi: `for(const [b,k] of [[10,'sepuluh'],[5,'ganjil'],[12,'enam']]){geser(0,b);tombol('Isi');await harap('b = '+b,k)}`},
  'rumus-kuadrat-abc-dan-diskriminan': {abc: `geser(0,1);geser(1,-3);geser(2,-10);await harap('x2 - 3x - 10','limadua');geser(1,6);geser(2,9);await harap('x2 + 6x + 9','sama');geser(0,2);geser(1,3);geser(2,-2);await harap('2x2 + 3x - 2','takbulat');`},
  'diskriminan': {mancur: `geser(0,2.4);await harap('2,4 m','duaenam');geser(0,3.2);await harap('3,2 m','satu');geser(0,4);await harap('4 m','nol');`},
  'teorema-vieta-jumlah-kali-akar': {'dua-akar': `geser(0,3);geser(1,-3);await harap('3 dan -3','lawan');geser(1,0);await harap('3 dan 0','nol');geser(1,-4);await harap('3 dan -4','target');`},
  'persamaan-kuadrat-dalam-cerita': {bingkai: `geser(0,1);await harap('1 cm','seluruh');geser(0,3);await harap('3 cm','sama');`},
  'pengantar-fungsi-kuadrat-parabola': {parabola: `geser(0,-1);geser(2,4);await harap('-x2 + 4','bawah');geser(0,1);geser(1,4);await harap('x2 + 4x + 4','singgung');geser(0,0);await harap('a = 0','lurus');`},
  'sumbu-simetri-dan-titik-puncak': {lipat: `for(const t of [4,3,2,0,-2]){geser(0,t);await tunggu(40)}await harap('lima ketinggian','lima');geser(0,-5);await harap('puncak pertama','satu');$$('.segmen button')[1].click();geser(0,6);await harap('puncak kedua','dua');`},
  'menentukan-rumus-fungsi-kuadrat': {cocok: `for(const [n,a,h,k,m] of [[0,-.25,0,4,'lengkung'],[1,.2,1,1,'gantung'],[2,.5,-1,0,'antena']]){$$('.segmen button')[n].click();geser(0,a);geser(1,h);geser(2,k);await harap(m,m)}`},
  'aplikasi-optimasi-maksimum-minimum': {kandang: `geser(0,10);await tunggu(60);geser(0,20);await harap('10 m dan 20 m','dua');geser(0,15);await harap('15 m','besar');`, jus: `geser(0,2);await harap('naik 2 kali','maks');geser(0,12);await harap('naik 12 kali','nol');`,
    lempar: `geser(0,30);geser(1,0);await harap('30 m/s dari tanah','empatlima');geser(0,20);geser(2,15);await harap('20 m/s, batas 15 m','dua');`},
};
