/* bab.html: membaca materi/<bab>/bab.json lalu menampilkannya. Dipakai untuk pratinjau di komputer
   sendiri dan untuk alamat lama. Di situs hasil bangun, halaman ini hanya meneruskan ke halaman jadinya.
   Bentuk tiap blok ada di js/blok.js, tombol-tombolnya di js/pelajaran.js. */

const BAB = P.get('bab') || '';

loadKatalog().then(async kat => {
  // Hanya izinkan ID bab yang terdaftar di katalog; jangan jadikan query URL
  // sebagai path file bebas.
  const meta = (Array.isArray(kat.bab) ? kat.bab : []).find(x => x && x.id === BAB);
  if(!meta) throw new Error('ID bab tidak terdaftar');
  if('jadi' in document.documentElement.dataset){
    const l = meta.lessons.find(x => x.id === P.get('p')) || meta.lessons[0];
    return location.replace(babUrl(meta.id, l.id));
  }
  const [r, buku] = await Promise.all([
    fetch('materi/' + enc(meta.id) + '/bab.json', {cache: 'no-cache'}),
    fetch('buku.json', {cache: 'no-cache'}).then(x => x.json()).then(x => x.buku || []).catch(() => []),
  ]);
  if(!r.ok){
    // scripts/bangun.js --lihat mengirim letak kesalahan di berkas .md
    if((r.headers.get('content-type') || '').startsWith('text/plain')){ $('side').classList.add('hidden'); $('lesson').innerHTML = `<div class="card galat"><b>Ada yang perlu diperbaiki</b><pre>${esc(await r.text())}</pre></div>`; return; }
    throw new Error(r.status);
  }
  render({...await r.json(), id: meta.id, kelas: meta.kelas, mapel: meta.mapel, no: meta.no,
    kuis: (meta.kuis || []).filter(k => k && typeof k.path === 'string'),
    buku: buku.find(k => 'Kelas ' + k.kelas === meta.kelas && k.mapel === meta.mapel)});   // bab TKA tidak punya buku
}).catch(e => {
  console.error(e);
  $('side').classList.add('hidden');
  showError($('lesson'), 'Bab ini tidak ditemukan. <a href="index.html">Pilih bab dari beranda</a>.');
});

function render(b){
  b.lessons = Array.isArray(b.lessons) ? b.lessons : [];
  const idx = Math.max(0, b.lessons.findIndex(l => l.id === P.get('p')));
  document.body.dataset.mapel = b.mapel || '';
  document.title = Blok.judulHalaman(b, b.lessons[idx]);
  if(b.kuis[0]) $('nav-kuis').href = kuisLink(b.kuis);
  $('side').innerHTML = Blok.samping(b, idx);
  $('lesson').innerHTML = Blok.pelajaran(b, idx);
  pasangSimulasi();
  pasangJejak();
  rapikanRumus($('lesson'));
}

// rumus: \( ... \) atau $ ... $ di dalam baris, \[ ... \] atau $$ ... $$ di baris sendiri
const PEMBATAS = [['\\[', '\\]', true], ['$$', '$$', true], ['\\(', '\\)', false], ['$', '$', false]]
  .map(([left, right, display]) => ({left, right, display}));
function rapikanRumus(el){
  const go = () => {
    if(!window.renderMathInElement) return;
    renderMathInElement(el, {delimiters: PEMBATAS, throwOnError: false});
    el.querySelectorAll('.katex-html').forEach(satukanRuas);
  };
  if(window.renderMathInElement) go(); else addEventListener('load', go, {once: true});
}
// potongan satu ruas rumus disatukan, supaya rumus panjang turun baris setelah = dulu (lihat Blok.ruas)
function satukanRuas(rumus){
  const potong = [...rumus.children].filter(x => x.classList.contains('base'));
  const hubung = x => [...x.children].filter(c => !c.classList.contains('mspace')).pop().classList.contains('mrel');
  Blok.ruas(potong.map(hubung)).forEach(([awal, akhir], i) => {
    if(i) potong[awal].before(mk('wbr'));
    if(akhir - awal > 1){ const r = mk('span', 'ruas'); potong[awal].before(r); r.append(...potong.slice(awal, akhir)); }
  });
}
