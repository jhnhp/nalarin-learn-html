/* Langkah untuk menyelesaikan setiap misi di bab ini, dijalankan contoh/uji/cek.js learn. Tidak ikut terbit di situs. */
const urut = (...j) => `for(const t of ${JSON.stringify(j)}){tombol(t);await tunggu(60);const l=$$('button').find(b=>b.textContent==='Berikutnya'&&!b.closest('.hidden'));if(l)l.click();await tunggu(60)}`;
module.exports = {
  'unsur-unsur-lingkaran-lanjut': {panggung: `for(const p of [-60,0,60]){geser(0,p);await tunggu(60)}await harap('tiga kursi','tiga');geser(1,70);await harap('busur 70 derajat','tigalima');geser(1,180);await harap('busur 180 derajat','siku');`},
  'teorema-thales': {'pusat-meja': `tombol('Tarik garis penghubung');await harap('satu garis','garis');geser(0,75);geser(1,-10);tombol('Tarik garis penghubung');await harap('dua garis','pusat');`,
    karang: `geser(0,40);geser(1,1);await harap('tepat di lingkaran','siku');geser(1,.8);await harap('di dalam lingkaran','tumpul');geser(1,1.2);for(let q=20;q<=160;q+=5){geser(0,q);await tunggu(20)}await harap('mengelilingi karang','aman');`},
  'busur-juring-dan-segi-empat-tali-busur': {juring: `geser(0,36);await harap('36 derajat','sepuluh');geser(0,57);await harap('57 derajat','sejari');geser(1,10);await tunggu(60);geser(1,20);await harap('jari-jari dua kali','empat');`},
  'garis-singgung-lingkaran': {'putar-garis': `geser(0,90);await harap('90 derajat','satu');geser(0,60);await harap('60 derajat','sepuluh');`,
    cakrawala: `geser(0,8);await harap('8 m','sepuluh');geser(0,31);await harap('31 m','duapuluh');`},
  'dua-garis-singgung': {satelit: `geser(0,2);await harap('dua kali jari-jari','enampuluh');geser(0,6.6);await harap('6,6 kali jari-jari','geostasioner');geser(0,7);await harap('paling jauh','terjauh');`},
  'segi-empat-garis-singgung': {bingkai: `geser(0,0);geser(1,10);geser(2,10);await harap('sisi miring sejajar','rata');geser(1,24);geser(2,-24);await harap('kedua sisi samping mengerucut','timpang');`},
  'kedudukan-dua-lingkaran': {sabuk: `tombol('Lurus');geser(0,5);geser(1,5);await harap('rol sama besar','sama');tombol('Menyilang');geser(0,7);geser(1,2);geser(2,15);await harap('menyilang 12 cm','duabelas');geser(2,9);await harap('rol bersentuhan','habis');`,
    'dua-lingkaran': `for(const [d,k] of [[9,'empat'],[8,'tiga'],[2,'satu'],[1,'nol']]){geser(0,d);await harap('jarak pusat '+d,k)}`},
  'tali-busur-dan-apotema': {pecahan: `tombol('Tarik kedua garis sumbu');await harap('garis sumbu','pusat');geser(0,230);await harap('titik A digeser','tetap');geser(2,125);await harap('jangka pas','utuh');`,
    'kincir-air': `for(const [t,k] of [[.5,'tiga'],[1,'empat'],[2.5,'lima']]){geser(0,t);await harap('terendam '+t+' m',k)}`},
  'segi-empat-tali-busur': {taplak: `tombol('C');geser(0,-10);tombol('D');geser(0,10);await harap('persegi panjang','siku');tombol('C');geser(0,0);tombol('B');geser(0,30);tombol('D');geser(0,-20);await harap('sudut 60 derajat','enampuluh');geser(1,30);await harap('ujung D ditarik','lepas');`},
  'teorema-ptolemeus': {'tiga-tiang': `geser(0,270);await harap('di tengah dua tiang','kembar');geser(0,30);await harap('di seberang tiang lain','lain');`,
    ptolemeus: `tombol('B');geser(0,-10);await harap('persegi panjang','persegi');geser(1,30);await harap('titik D ditarik','lepas');`},
  'persamaan-lingkaran-pusat-asal': {menara: `for(const [a,b,r,k] of [[0,0,3,'asal'],[-2,1,3,'target'],[1,1,5,'semua']]){geser(0,a);geser(1,b);geser(2,r);await harap('pusat ('+a+', '+b+')',k)}`},
  'bentuk-umum-persamaan-lingkaran': {'bentuk-umum': `geser(0,-6);geser(1,-4);geser(2,9);await harap('lubang yang diminta','cocok');geser(2,13);await harap('C 13','titik');geser(2,20);await harap('C 20','hilang');`},
  'kedudukan-titik-terhadap-lingkaran': {rumah: urut('Pada lingkaran', 'Di dalam', 'Di luar', 'Di dalam', 'Di luar', 'Pada lingkaran') + `await harap('enam rumah','habis','bersih');`,
    jalan: `for(const [k,m] of [[30,'satu'],[40,'nol'],[0,'pusat']]){geser(0,k);await harap('k '+k,m)}`},
  'garis-singgung-pada-titik-lingkaran': {martil: `geser(0,3);tombol('Lepaskan');await tunggu(1400);await harap('titik (0, 5)','datar');geser(0,11);tombol('Lepaskan');await tunggu(1400);await harap('titik (4, -3)','kena');`},
};
