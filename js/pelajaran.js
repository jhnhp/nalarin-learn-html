/* Tombol di halaman pelajaran: daftar pelajaran di HP, contoh berlangkah, cek pemahaman,
   simulasi, video, cetak, dan kotak gaya baru (tebakan, tab, contoh bertahap). HTML-nya dibuat js/blok.js. Berkas ini dipakai bab.html dan
   semua halaman jadi di belajar/ (dibuat scripts/bangun.js). */

const {tampil, goyang, cocok} = Alat;   // js/alat.js

// contoh soal: buka langkah berikutnya; jawaban muncul bersama langkah terakhir
function langkahBerikut(btn){
  const kartu = btn.closest('.example'), langkah = [...kartu.querySelectorAll('.steps > li')];
  const n = langkah.findIndex(li => li.classList.contains('hidden'));
  tampil(langkah[n], true);
  if(n < 0 || n === langkah.length - 1){ tampil(kartu.querySelector('.ans'), true); btn.remove(); }
  else btn.querySelector('span').textContent = 'Langkah ' + (n + 2);
}

// cek pemahaman: siswa mencoba sampai benar
function pilihJawaban(opt){
  const kartu = opt.closest('.check'), benar = 'benar' in opt.dataset;
  if(kartu.querySelector('.opt.right')) return;
  opt.classList.add(benar ? 'right' : 'wrong');
  if(!benar) goyang(opt);
  tampil(kartu.querySelector('.fb.no'), !benar);
  tampil(kartu.querySelector('.fb.ok'), benar);
}

function putarVideo(btn){
  const f = mk('iframe'), mulai = +btn.dataset.mulai;
  f.src = `https://www.youtube-nocookie.com/embed/${btn.dataset.video}?autoplay=1&rel=0${mulai ? '&start=' + mulai : ''}`;
  f.title = btn.querySelector('.vt span').textContent || 'Video';
  f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture'; f.allowFullscreen = true;
  btn.replaceWith(f);
}

function cetakRangkuman(kartu){
  kartu.classList.add('is-printing-target');
  document.body.classList.add('print-cheatsheet-only');
  const selesai = () => {
    kartu.classList.remove('is-printing-target');
    document.body.classList.remove('print-cheatsheet-only');
    removeEventListener('afterprint', selesai);
  };
  addEventListener('afterprint', selesai);
  setTimeout(() => { print(); setTimeout(selesai, 1200); }, 100);
}

// simulasi dimuat dengan tema yang sedang aktif; pergantian tema diurus setTheme di js/umum.js
function pasangSimulasi(){
  document.querySelectorAll('iframe.simframe[data-src]').forEach(f => {
    f.src = f.dataset.src + '?theme=' + document.documentElement.dataset.theme;
    f.removeAttribute('data-src');
  });
}
// simulasi boleh meminta tinggi sendiri: parent.postMessage({simHeight: 600}, '*')
addEventListener('message', e => {
  if(e.origin !== location.origin || !e.data || !Number.isFinite(e.data.simHeight)) return;
  const height = Math.max(240, Math.min(2000, Math.round(e.data.simHeight)));
  document.querySelectorAll('iframe.simframe').forEach(f => { if(f.contentWindow === e.source) f.style.height = height + 'px'; });
});

// simulasi yang punya misi memberi kabar saat satu misi selesai: parent.postMessage({misi: 'kunci'}, '*')
addEventListener('message', e => {
  if(e.origin !== location.origin || !e.data || typeof e.data.misi !== 'string') return;
  document.querySelectorAll('.sim[data-lab] iframe.simframe').forEach(f => { const c = f.closest('.sim'); if(f.contentWindow === e.source && [...c.querySelectorAll('[data-misi]')].some(l => l.dataset.misi === e.data.misi)) Lab.misi(e.data.misi, c.dataset.lab); });
});

/* ---------- kotak gaya baru ---------- */
// tebakan disimpan, tetapi jawabannya baru terbuka setelah dibuktikan di simulasi atau diminta siswa
function pasangTebak(kartu){
  const id = kartu.dataset.tebak, pilihan = [...kartu.querySelectorAll('.opt')], ket = kartu.querySelector('.simpan');
  const hasil = i => { tampil(kartu.querySelector('.buka'), true); kartu.querySelectorAll('[data-hasil]').forEach(h => tampil(h, h.dataset.hasil === String(+(i === +kartu.dataset.benar)))); tampil(ket, false); };
  const pilih = i => {
    pilihan.forEach((o, n) => o.setAttribute('aria-pressed', n === i));
    if(Lab.ambil('buka', id)) return hasil(i);
    ket.innerHTML = 'Tebakanmu disimpan. Buktikan di bagian berikutnya, atau <button type="button">lihat jawabannya sekarang</button>.';
    ket.querySelector('button').onclick = () => { Lab.simpan('buka', id, 1); hasil(i); };
  };
  pilihan.forEach((o, i) => o.onclick = () => { if(Lab.ambil('buka', id)) return; Lab.simpan('tebak', id, i); pilih(i); });
  const lama = Lab.ambil('tebak', id); if(pilihan[lama]) pilih(lama);
  else if(Lab.ambil('buka', id)) Lab.simpan('buka', id, 0);   // simulasinya dibuka sebelum menebak
}
function pasangTab(baris){
  const kartu = baris.parentElement, tab = [...baris.querySelectorAll('button')], isi = [...kartu.querySelectorAll(':scope > [role=tabpanel]')];
  const ke = i => { tab.forEach((x, n) => x.setAttribute('aria-selected', n === i)); isi.forEach((x, n) => tampil(x, n === i)); };
  tab.forEach((x, i) => x.onclick = () => ke(i));
  kartu.querySelectorAll('[data-lanjut-tahap]').forEach((x, i) => x.onclick = () => { ke(i + 1); baris.scrollIntoView({block: 'nearest'}); });
}
// true atau false bila sudah diisi; kolom kosong hanya dihitung salah bila wajib
function isianBenar(kolom, wajib){
  const isi = kolom.value.trim();
  if(!isi){ kolom.classList.remove('ok', 'no'); return wajib ? false : null; }
  const ya = cocok(isi, kolom.dataset.jawab); kolom.classList.toggle('ok', ya); kolom.classList.toggle('no', !ya); return ya;
}
function pasangPeriksa(tombol){
  const panel = tombol.closest('[role=tabpanel]'), kolom = panel.querySelector('.isian.besar'), belum = panel.querySelector('.fb.no'), petunjuk = belum.querySelector('[data-umum]'), umum = petunjuk.innerHTML;
  const periksa = () => {
    const ya = isianBenar(kolom, true), khusus = [...panel.querySelectorAll('[data-keliru]')].find(t => cocok(kolom.value, t.dataset.keliru));
    petunjuk.innerHTML = khusus ? khusus.innerHTML : umum; if(khusus && typeof rapikanRumus === 'function') rapikanRumus(petunjuk);
    tampil(belum, !ya); tampil(panel.querySelector('.fb.ok'), ya); if(!ya) goyang(kolom);
  };
  tombol.onclick = periksa; kolom.onkeydown = e => { if(e.key === 'Enter') periksa(); };
}
function pasangKotak(){
  document.querySelectorAll('.tebak').forEach(pasangTebak);
  document.querySelectorAll('.tahap').forEach(pasangTab);
  document.querySelectorAll('.steps .isian').forEach(i => { i.onchange = () => { if(isianBenar(i) === false) goyang(i); }; i.oninput = () => i.classList.remove('no'); });
  document.querySelectorAll('.bertahap [data-periksa]').forEach(pasangPeriksa);
  Lab.tandaiMisi();
}

// jejak belajar: pelajaran selesai bila siswa sampai di bagian bawah, paling cepat 10 detik setelah halaman dibuka
const DETIK_MINIMAL = 10;
function pasangJejak(){
  const daftar = document.querySelector('#side ol[data-bab]'), aktif = daftar && daftar.querySelector('a.on'), pager = document.querySelector('.pager');
  if(!aktif || !pager) return;
  const bab = daftar.dataset.bab, p = aktif.dataset.p, tautan = [...daftar.querySelectorAll('a[data-p]')];
  const tampilkan = () => {
    const sudah = Jejak.selesai(bab, tautan.map(a => a.dataset.p));
    tautan.filter(a => sudah.includes(a.dataset.p)).forEach(centang);
    const lama = document.querySelector('#side .maju'); if(lama) lama.remove();
    if(sudah.length) daftar.before(bilahMaju(sudah.length, tautan.length));
    if(sudah.includes(p) && !document.querySelector('.tanda')) pager.after(mk('p', 'tanda', '✓ Pelajaran ini sudah selesai kamu baca'));
    return sudah.includes(p);
  };
  Jejak.buka(bab, p);
  if(tampilkan() || !window.IntersectionObserver) return;
  const mulai = performance.now(); let tunggu = 0;
  const amati = new IntersectionObserver(([x]) => {
    clearTimeout(tunggu);
    if(x.isIntersecting) tunggu = setTimeout(() => { amati.disconnect(); Jejak.tandai(bab, p); tampilkan(); if(window.Analitik) Analitik.catat('pelajaran_selesai', {bab, pelajaran: p}); }, Math.max(0, DETIK_MINIMAL * 1000 - (performance.now() - mulai)));
  });
  amati.observe(pager);
}

document.addEventListener('click', e => {
  const samping = document.body.classList;
  if(e.target.closest('#menu-btn')) return samping.toggle('side-open');
  if(samping.contains('side-open') && !e.target.closest('.side')) samping.remove('side-open');
  const b = e.target.closest('button'); if(!b) return;
  if(b.matches('.check .opt')) pilihJawaban(b);
  else if('lanjut' in b.dataset) langkahBerikut(b);
  else if('video' in b.dataset) putarVideo(b);
  else if('cetak' in b.dataset) cetakRangkuman(b.closest('.cheatsheet-card'));
  else if('penuh' in b.dataset){ const f = b.closest('.sim').querySelector('iframe'); (f.requestFullscreen || f.webkitRequestFullscreen || (() => {})).call(f); }
});

pasangSimulasi();
pasangKotak();
pasangJejak();
