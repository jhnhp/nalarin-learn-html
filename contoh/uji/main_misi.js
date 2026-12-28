/* Langkah untuk menyelesaikan setiap misi di Main simulasi, dijalankan di dalam halamannya oleh cek.js.
   Simulasi baru di aset/main.js wajib ditambah langkahnya di sini.
   Keadaan awal harus kosong, dan tombol contoh cepat tidak boleh langsung menyelesaikan misi. */
const MAIN = require('../aset/main.js').map(x => x.id);
const BANTU = `let akar=document,lab=document.body.dataset.lab;const tunggu=ms=>new Promise(r=>setTimeout(r,ms)),$=(s,e=akar)=>e.querySelector(s),$$=(s,e=akar)=>[...e.querySelectorAll(s)];
const geser=(i,v)=>{const r=typeof i==='number'?$$('input[type=range]')[i]:$$('label').find(l=>l.textContent.includes(i)).querySelector('input');r.value=v;r.dispatchEvent(new Event('input',{bubbles:true}))};
const tombol=(t,n=0)=>{const b=$$('button').filter(x=>x.textContent.trim().startsWith(t))[n];if(!b)throw new Error('tidak ada tombol '+t);b.click()};
const centang=t=>$$('input[type=checkbox]').find(c=>c.closest('label').textContent.includes(t)).click();
const misi=()=>((JSON.parse(localStorage.getItem('nalarin:latihan')||'{}').misi||{})[lab]||[]);
const L=[];const harap=async(n,...k)=>{for(let i=0;i<40&&!k.every(x=>misi().includes(x));i++)await tunggu(150);const kurang=k.filter(x=>!misi().includes(x));if(kurang.length)L.push(n+': belum tercentang '+kurang.join(', '))};
const kosong=async n=>{await tunggu(600);if(misi().length)L.push(n+': sudah tercentang '+misi().join(', '))};`;
const LANGKAH = {
  lemari: `geser(0,90);await harap('dorong ke 90 derajat','macet');tombol('2,60');geser(0,74);await harap('2,60 m di 74 derajat','puncak');geser(0,90);await harap('2,60 m di 90 derajat','berdiri');`,
  persegi: `geser(2,100);await harap('100 derajat','tumpul');geser(2,90);await harap('90 derajat','siku');geser(0,3);geser(1,4);await harap('3-4-5','lima');`,
  'geser-segitiga': `geser(0,300);await harap('digeser penuh','dua');geser(0,0);await harap('dikembalikan','balik');`,
  ubin: `const g=$$('svg g[role=button]'),k=(e,t,n=1)=>{for(let i=0;i<n;i++)e.dispatchEvent(new KeyboardEvent('keydown',{key:t,bubbles:true}))};for(const t of ['Diputar','Terbalik','Gepeng','Ubin tadi']){tombol(t);await kosong('contoh cepat '+t)}
    k(g[0],'ArrowDown');await harap('(3,0) dan (1,2)','enam');k(g[0],'ArrowLeft');k(g[0],'ArrowUp');k(g[1],'ArrowLeft',2);await harap('(2,1) dan (-1,2)','persegi');k(g[0],'ArrowLeft',2);k(g[1],'ArrowRight',2);k(g[1],'ArrowDown',2);await harap('(0,1) dan (1,0)','cermin');`,
  pasar: `for(const t of ['Menjelang','Hujan','Lebaran +','Hari biasa']){tombol(t);await kosong('contoh cepat '+t)}geser(0,25);geser(1,-25);await harap('+25 dan -25','mahal');geser(0,0);geser(1,25);await harap('0 dan +25','murah');geser(1,0);centang('Patok');geser(2,50);await harap('patokan 50','kurang');`,
  potong: `geser(0,1);await harap('berita sisa satu','satu');tombol('Cerita');await harap('cerita sisa satu','cerita');`,
  redaktur: `[1,0,1,1,0].forEach((v,i)=>$$('.pilah')[i].querySelector('[data-v="'+v+'"]').click());await harap('semua tepat','kutipan','semua');`,
  bedah: `const kt=w=>$$('.kt').find(x=>x.textContent===w).click();kt('food stall');await harap('food stall','warung');tombol('Kata kerja');['took','was','brought','left','sat'].forEach(kt);await harap('lima kata','tak');kt('did not go');await harap('did not go','negatif');`,
  kadar: `for(const [t,v,m] of [['Cerita',0,'satu'],['Dua',1,'dua'],['Andaikan',2,'banyak']]){tombol(t);geser(0,v);await harap(t,m)}`,
  fisika: `tombol('Air',1);await harap('air','cair');tombol('Raksa');geser('Kemiringan',60);await harap('miring 60','miring');geser('Kemiringan',0);geser('Ketinggian',3676);await harap('3.676 m','gunung');`,
  kimia: `const [kiri,kanan]=$$('.segmen'),pasang=(s,n)=>$$('button',s).find(b=>b.textContent.trim()===n).click();pasang(kiri,'Tembaga');pasang(kanan,'Perak');await harap('tembaga dan perak','tembaga');centang('garam');await harap('tanpa jembatan garam','garam');tombol('Ulang');await tunggu(300);pasang(kiri,'Seng');pasang(kanan,'Tembaga');await harap('seng dan tembaga','volt');`,
  biologi: `$$('details').forEach(d=>d.open=true);tombol('Inti sel');await harap('inti sel','inti');tombol('Mitokondria');await harap('mitokondria','energi');tombol('Mulai');for(let i=0;i<4;i++){await tunggu(150);$$('.btn.primary')[0].click()}for(let i=0;i<3;i++)await harap(i<2?'':'insulin keluar','kirim');L.splice(0,L.length,...L.filter(x=>x[0]!==':'));`,
  ipa: `geser(0,4);await harap('hari ke-4','sabit');geser(0,14.8);await harap('hari ke-14,8','purnama');geser(0,0);await harap('hari ke-0','gelap');`,
};
const alat = id => { if(!LANGKAH[id]) return `'langkah untuk "${id}" belum ditulis di uji/main_misi.js'`;
  return `(async()=>{${BANTU} localStorage.removeItem('nalarin:latihan');await kosong('keadaan awal');try{${LANGKAH[id]}}catch(e){L.push('GALAT '+e.message)}const s=$$('.misi [data-misi]'),n=s.filter(x=>x.classList.contains('sudah')).length;L.push((L.length||n!==s.length?'KURANG ':'LENGKAP ')+n+' dari '+s.length);return L.join('\\n')})()`; };
/* Alat dan simulasi di pelajaran Learn. Langkahnya di materi/<bab>/uji-alat.js:
   {'<id pelajaran>' atau 'sim/<nama>': {'<nama alat>': 'langkah'}}. Tiap halaman dibuka di peramban yang catatannya masih kosong. */
const learn = langkah => `(async()=>{${BANTU}${Object.entries(langkah).map(([nama, js]) => `
  {const kotak=document.querySelector('[data-alat="${nama}"],.sim[data-lab$="/${nama}"]');lab=(kotak||document.body).dataset.lab;akar=kotak||document;
  const bingkai=kotak&&kotak.querySelector('iframe');if(bingkai){bingkai.scrollIntoView();for(let i=0;i<60&&!(bingkai.contentDocument&&bingkai.contentDocument.querySelector('.read *'));i++)await tunggu(150);akar=bingkai.contentDocument}await kosong('${nama}, keadaan awal');try{${js}}catch(e){L.push('GALAT ${nama} '+e.message)}
  const s=[...(kotak||document).querySelectorAll('.misi [data-misi]')],n=s.filter(x=>x.classList.contains('sudah')).length;if(n!==s.length||!n)L.push('${nama}: '+n+' dari '+s.length+' misi');}`).join('')}
  return L.length?L.join('\\n')+'\\nKURANG':'LENGKAP'})()`;
module.exports = {MAIN, alat, learn};
