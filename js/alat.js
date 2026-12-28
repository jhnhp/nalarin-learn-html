/* Alat bantu untuk pelajaran gaya baru: catatan siswa, misi, dan pembuat alat 2D.
   Dimuat sebelum js/pelajaran.js, dan juga di halaman simulasi 3D (dibuat scripts/halaman_sim.js),
   yang tidak memuat js/umum.js. Semua catatan siswa disimpan di perangkatnya sendiri. */
(() => {
  const $$ = (s, e = document) => [...e.querySelectorAll(s)], $1 = (s, e = document) => e.querySelector(s);

  /* ---------- catatan siswa ----------
     {tebak: {<nama>: 1}, buka: {<nama>: 1}, misi: {<nama>: ["sabit", …]}}; di Learn namanya diawali id bab */
  const KUNCI = 'nalarin:latihan';
  const baca = () => { try{ const d = JSON.parse(localStorage.getItem(KUNCI)); return d && typeof d === 'object' ? d : {}; }catch(e){ return {}; } };
  const simpan = (bagian, id, nilai) => { const d = baca(); (d[bagian] = d[bagian] || {})[id] = nilai; try{ localStorage.setItem(KUNCI, JSON.stringify(d)); }catch(e){} };
  const ambil = (bagian, id) => (baca()[bagian] || {})[id];

  const tampil = (e, ya) => { if(e) e.classList.toggle('hidden', !ya); };
  const goyang = e => { e.classList.remove('goyang'); void e.offsetWidth; e.classList.add('goyang'); };
  // "1.250", "1250", "3,5", dan "3.5" dibaca sebagai angka; selain itu NaN
  const angka = s => { const t = String(s).trim().replace(/\s|\u00a0/g, '').replace(/−/g, '-'); if(/^-?[1-9]\d{0,2}(\.\d{3})+$/.test(t)) return +t.replace(/\./g, ''); return /^-?[\d.,]+$/.test(t) ? parseFloat(t.includes(',') ? t.replace(/\./g, '').replace(',', '.') : t) : NaN; };
  // sama bila angkanya sama (koma atau titik), atau hurufnya sama
  const cocok = (isi, kunci) => kunci.split('|').some(k => { const a = angka(isi), b = angka(k); return isNaN(b) ? isi.trim().toLowerCase().replace(/[’`]/g, "'") === k.trim().toLowerCase() : Math.abs(a - b) < 1e-9 + Math.abs(b) * 1e-6; });

  // halaman simulasi tidak memuat js/umum.js, jadi tombol temanya dipasang di sini
  const tema = $1('#theme');
  if(tema && typeof setTheme === 'undefined') tema.onclick = () => { const t = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'; document.documentElement.dataset.theme = t; dispatchEvent(new CustomEvent('tema', {detail: t})); try{ localStorage.setItem('nalarin:theme', t); }catch(e){} };

  /* ---------- misi: di pelajaran dan di halaman simulasi ---------- */
  const lab = document.body.dataset.lab;   // hanya ada di halaman simulasi
  const tandaiMisi = () => $$('[data-lab]').forEach(c => { const s = ambil('misi', c.dataset.lab) || []; $$('[data-misi]', c).forEach(l => l.classList.toggle('sudah', s.includes(l.dataset.misi))); });
  // kabar singkat di atas gambar simulasi saat sebuah misi baru selesai
  let padam; const rayakan = k => { const p = $1('.rayakan'), li = $1(`.misi [data-misi="${k}"]`), lagi = $1('[data-berikutnya]'); if(!p || !li) return; const sisa = $$('.misi [data-misi]').filter(x => !x.classList.contains('sudah')).length;
    p.innerHTML = `<span class="cek">${$1('.cek', li).innerHTML}</span><span><b>${sisa ? 'Misi selesai' : 'Semua misi selesai'}</b>${sisa || !lagi ? $1('span:last-child', li).innerHTML : `<a href="${lagi.getAttribute('href')}">${lagi.textContent}</a>`}</span>`;
    p.classList.add('tampak'); clearTimeout(padam); padam = setTimeout(() => p.classList.remove('tampak'), sisa ? 3200 : 9000); };
  window.Lab = {
    simpan, ambil, tandaiMisi,
    misi(k, nama = lab){ const s = ambil('misi', nama) || [], baru = !s.includes(k); if(baru) simpan('misi', nama, [...s, k]); tandaiMisi(); if(baru && nama === lab) rayakan(k); },
    // dipanggil saat simulasi memperlihatkan jawaban tebakannya
    buktikan(kalimat){
      const k = $1('[data-tebakanku]'); if(!k || k.dataset.selesai) return; k.dataset.selesai = 1; const i = ambil('tebak', k.dataset.tebakanku), benar = +k.dataset.benar; simpan('buka', k.dataset.tebakanku, 1);
      if(i == null) return; const ya = i === benar; tampil(k, true); k.className = 'tebakanku ' + (ya ? 'ok' : 'no'); k.innerHTML = '<b></b> <span></span>';
      k.firstChild.textContent = ya ? 'Tebakanmu benar.' : `Tebakanmu: ${JSON.parse(k.dataset.pilihan)[i]}.`; k.lastChild.textContent = kalimat; k.scrollIntoView({block: 'nearest', behavior: 'smooth'});
    },
  };
  tandaiMisi(); addEventListener('pageshow', tandaiMisi);   // kembali dari halaman simulasi
  if(lab){ const k = $1('[data-tebakanku]'), i = k && ambil('tebak', k.dataset.tebakanku); if(i != null){ tampil(k, true); k.innerHTML = '<b>Tebakanmu:</b> <span></span>'; k.lastChild.textContent = JSON.parse(k.dataset.pilihan)[i]; } }

  // simulasi yang dibuka dari halaman Main simulasi kembali ke sana, bukan ke pelajaran
  const kembali = $1('[data-kembali]'); if(kembali && new URLSearchParams(location.search).get('dari') === 'main'){ kembali.href = '../main.html'; $1('span', kembali).textContent = 'Semua simulasi'; kembali.setAttribute('aria-label', 'Semua simulasi'); }

  /* ---------- alat 2D: tiap skrip di folder alat/ mendaftarkan pembuatnya di sini ---------- */
  const NS = 'http://www.w3.org/2000/svg';
  window.Alat = {
    angka, cocok, goyang, tampil,
    // 1234.5 → "1.234,5"
    tulis: (n, d = 0) => { const t = Math.abs(n).toFixed(d), [a, b] = t.split('.'); return (n < 0 && +t ? '−' : '') + a.replace(/\B(?=(\d{3})+$)/g, '.') + (b ? ',' + b : ''); },
    svg(tag, atribut = {}, induk, teks){ const e = document.createElementNS(NS, tag); for(const k in atribut) e.setAttribute(k, atribut[k]); if(teks != null) e.textContent = teks; if(induk) induk.appendChild(e); return e; },
    el(html){ const t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstElementChild; },
    buat(nama, fn){ $$(`[data-alat="${nama}"]`).forEach(c => { const isi = $1('.alat-isi', c); isi.innerHTML = ''; try{ fn(isi, c); }catch(e){ console.error(e); isi.innerHTML = '<p class="muted">Bagian ini gagal dimuat.</p>'; } }); },
    // keadaan alat setelah digambar ulang, dipakai untuk mencentang misi
    lapor: (isi, k) => isi.dispatchEvent(new CustomEvent('keadaan', {bubbles: true, detail: k})),
    // uji: {kunci misi: keadaan => benar atau tidak}. Dipanggil sesudah buat(). Yang sekadar lewat saat menggeser tidak dihitung.
    misi(nama, uji){ $$(`[data-alat="${nama}"][data-lab]`).forEach(c => { let tunda; c.addEventListener('keadaan', e => { clearTimeout(tunda); tunda = setTimeout(() => { for(const k in uji) if(uji[k](e.detail)) Lab.misi(k, c.dataset.lab); }, 420); }); }); },
    // bidang gambar 360 satuan; isinya diganti lewat innerHTML setiap keadaannya berubah
    bidang(isi, tinggi, label){ const e = Alat.svg('svg', {viewBox: `0 0 360 ${tinggi}`, class: 'bidang', role: 'img', 'aria-label': label}); e.style.cssText = 'max-width:520px;margin:0 auto'; isi.appendChild(e); return e; },
    // panah gaya atau kecepatan sebagai teks SVG; yang terlalu pendek tidak digambar
    panah(x1, y1, x2, y2, warna, tebal = 5){
      const L = Math.hypot(x2 - x1, y2 - y1); if(L < 3) return '';
      const p = Math.min(tebal * 2.6, L * .6), ux = (x2 - x1) / L, uy = (y2 - y1) / L, bx = x2 - ux * p, by = y2 - uy * p, t = p * .62, n = v => v.toFixed(1);
      return `<path d="M${n(x1)} ${n(y1)}L${n(bx + ux * 2)} ${n(by + uy * 2)}" stroke="${warna}" stroke-width="${tebal}"/><path d="M${n(x2)} ${n(y2)}L${n(bx - uy * t)} ${n(by + ux * t)}L${n(bx + uy * t)} ${n(by - ux * t)}Z" fill="${warna}"/>`;
    },
    // panah dengan tepi sewarna kartu, supaya terbaca di atas gambar Blender
    panahTepi(x1, y1, x2, y2, warna, tebal = 5){
      const p = Alat.panah(x1, y1, x2, y2, warna, tebal), tepi = 'var(--surface)';
      return p.replace(/ stroke="[^"]*" stroke-width="[^"]*"/, ` stroke="${tepi}" stroke-width="${tebal + 4}"`).replace(/ fill="[^"]*"/, ` fill="${tepi}" stroke="${tepi}" stroke-width="4" stroke-linejoin="round"`) + p;
    },
    // dua lapis di bidang gambar: render Blender yang dipasang sekali, dan panah serta angka di atasnya yang ditulis ulang
    lapis(s, isi){ const dasar = Alat.svg('g'), atas = Alat.svg('g'); dasar.innerHTML = isi; s.append(dasar, atas); return [dasar, atas]; },
    // satu sikap dari lembar gambar berisi banyak sikap; ganti sikapnya dengan pilihSikap(svg, k)
    sikap: (alamat, w, h, banyak, atribut = '') => `<svg class="sikap" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" ${atribut}><image href="${alamat}" width="${w * banyak}" height="${h}"/></svg>`,
    pilihSikap(e, k){ const [, , w, h] = e.getAttribute('viewBox').split(' '); e.setAttribute('viewBox', `${k * w} 0 ${w} ${h}`); },
    // penggeser berlabel; kata(nilai) menulis keterangannya, ubah() dipanggil saat digeser
    geser(wadah, nama, [min, max, langkah, nilai], kata, ubah){
      const g = Alat.el(`<label><span>${nama}</span><output></output><input type="range" min="${min}" max="${max}" step="${langkah}" value="${nilai}"></label>`), r = $1('input', g), o = $1('output', g), tulis = () => { o.textContent = kata(+r.value); };
      wadah.appendChild(g); tulis(); r.oninput = () => { tulis(); ubah(); };
      return {g, r, get v(){ return +r.value; }, set v(x){ r.value = x; tulis(); }};
    },
    // sederet tombol pilihan; pilih(i) dipanggil saat ditekan. Mengembalikan fungsi untuk menandai pilihan yang aktif.
    segmen(isi, label, nama, pilih){
      const d = Alat.el(`<div class="deret" style="margin-top:0"><span class="segmen" role="group" aria-label="${label}">${nama.map(n => `<button type="button">${n}</button>`).join('')}</span></div>`), b = $$('button', d);
      isi.appendChild(d); const tandai = i => b.forEach((x, j) => x.setAttribute('aria-pressed', i === j)); b.forEach((x, i) => { x.onclick = () => { tandai(i); pilih(i); }; }); return tandai;
    },
    // kotak-kotak angka hasil; mengembalikan fungsi pengisi
    hasil(isi, nama){ const d = Alat.el(`<div class="angka">${nama.map(n => `<div>${n}<b></b></div>`).join('')}</div>`), b = $$('b', d); isi.appendChild(d); return (...t) => t.forEach((x, i) => { b[i].textContent = x; }); },
    // jalankan gerak: fn(detik) setiap gambar baru sampai "lama" detik, lalu selesai(). Mengembalikan fungsi untuk menghentikannya.
    gerakkan(lama, fn, selesai = () => {}){
      let nomor, awal = null; if(matchMedia('(prefers-reduced-motion: reduce)').matches){ fn(lama); selesai(); return () => {}; }
      const detak = kini => { awal ??= kini; const t = Math.min(lama, (kini - awal) / 1000); fn(t); if(t < lama) nomor = requestAnimationFrame(detak); else selesai(); };
      nomor = requestAnimationFrame(detak); return () => cancelAnimationFrame(nomor);
    },
    // seret titik di SVG: fn(x, y) dalam satuan viewBox
    seret(svg, e, fn){ const p = svg.createSVGPoint(), ke = ev => { p.x = ev.clientX; p.y = ev.clientY; const q = p.matrixTransform(svg.getScreenCTM().inverse()); fn(q.x, q.y); };
      e.style.cursor = 'grab'; e.style.touchAction = 'none'; e.addEventListener('pointerdown', ev => { ev.preventDefault(); e.setPointerCapture(ev.pointerId); e.focus && e.focus(); const g = m => ke(m), s = () => { e.removeEventListener('pointermove', g); }; e.addEventListener('pointermove', g); e.addEventListener('pointerup', s, {once: true}); e.addEventListener('pointercancel', s, {once: true}); }); },
  };
})();
