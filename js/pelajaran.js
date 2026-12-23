/* Tombol di halaman pelajaran: daftar pelajaran di HP, contoh berlangkah, cek pemahaman,
   simulasi, video, dan cetak. HTML-nya dibuat js/blok.js. Berkas ini dipakai bab.html dan
   semua halaman jadi di belajar/ (dibuat scripts/bangun.js). */

const tampil = (el, ya) => { if(el) el.classList.toggle('hidden', !ya); };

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

document.addEventListener('click', e => {
  const samping = document.body.classList;
  if(e.target.closest('#menu-btn')) return samping.toggle('side-open');
  if(samping.contains('side-open') && !e.target.closest('.side')) samping.remove('side-open');
  const b = e.target.closest('button'); if(!b) return;
  if(b.matches('.opt')) pilihJawaban(b);
  else if('lanjut' in b.dataset) langkahBerikut(b);
  else if('video' in b.dataset) putarVideo(b);
  else if('cetak' in b.dataset) cetakRangkuman(b.closest('.cheatsheet-card'));
  else if('penuh' in b.dataset){ const f = b.closest('.sim').querySelector('iframe'); (f.requestFullscreen || f.webkitRequestFullscreen || (() => {})).call(f); }
});

pasangSimulasi();
