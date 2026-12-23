/* Perilaku kotak-kotak di halaman contoh. Semua catatan siswa disimpan di perangkatnya sendiri. */
(() => {
  const $$ = (s, e = document) => [...e.querySelectorAll(s)], $1 = (s, e = document) => e.querySelector(s);
  const KUNCI = 'nalarin:contoh';
  const baca = () => { try{ return JSON.parse(localStorage.getItem(KUNCI)) || {}; }catch(e){ return {}; } };
  const simpan = (bagian, id, nilai) => { const d = baca(); (d[bagian] = d[bagian] || {})[id] = nilai; try{ localStorage.setItem(KUNCI, JSON.stringify(d)); }catch(e){} };
  const ambil = (bagian, id) => (baca()[bagian] || {})[id];
  const tampil = (e, ya = true) => e && e.classList.toggle('hidden', !ya);
  const goyang = e => { e.classList.remove('goyang'); void e.offsetWidth; e.classList.add('goyang'); };
  const angka = s => { const t = String(s).trim().replace(/\s|\u00a0/g, '').replace(/−/g, '-'); if(/^-?[1-9]\d{0,2}(\.\d{3})+$/.test(t)) return +t.replace(/\./g, ''); return /^-?[\d.,]+$/.test(t) ? parseFloat(t.includes(',') ? t.replace(/\./g, '').replace(',', '.') : t) : NaN; };
  // sama bila angkanya sama (koma atau titik), atau hurufnya sama
  const cocok = (isi, kunci) => kunci.split('|').some(k => { const a = angka(isi), b = angka(k); return isNaN(b) ? isi.trim().toLowerCase().replace(/[’`]/g, "'") === k.trim().toLowerCase() : Math.abs(a - b) < 1e-9 + Math.abs(b) * 1e-6; });

  /* ---------- tema ---------- */
  const tema = $1('#theme'), pasang = t => { document.documentElement.dataset.theme = t; dispatchEvent(new CustomEvent('tema', {detail: t})); };
  if(tema) tema.onclick = () => { const t = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'; pasang(t); try{ localStorage.setItem('nalarin:theme', t); }catch(e){} };

  /* ---------- daftar bagian ---------- */
  const menu = $1('#menu-btn'); if(menu) menu.onclick = () => document.body.classList.toggle('side-open');
  document.addEventListener('click', e => { if(document.body.classList.contains('side-open') && !e.target.closest('.side,#menu-btn') || e.target.closest('.side a')) document.body.classList.remove('side-open'); });
  const bagian = $$('.bagian');
  if(bagian.length){
    const tanda = () => { const y = innerHeight * .35; let k = bagian[0]; bagian.forEach(b => { if(b.getBoundingClientRect().top < y) k = b; }); $$('.side .isi a').forEach(a => a.classList.toggle('on', a.hash === '#' + k.id)); };
    addEventListener('scroll', tanda, {passive: true}); tanda();
  }

  /* ---------- cek pemahaman dan contoh ---------- */
  $$('.check').forEach(c => $$('.opt', c).forEach(o => o.onclick = () => {
    const benar = 'benar' in o.dataset; o.classList.add(benar ? 'right' : 'wrong'); if(!benar) goyang(o);
    tampil($1('.fb.no', c), !benar); tampil($1('.fb.ok', c), benar); if(benar) $$('.opt', c).forEach(x => x.disabled = true); else o.disabled = true;
  }));
  $$('.example').forEach(c => { const b = $1('[data-lanjut]', c); if(b) b.onclick = () => {
    const n = $1('.steps > li.hidden', c); if(n) n.classList.remove('hidden');
    if(!$1('.steps > li.hidden', c)){ tampil($1('.ans', c)); b.remove(); } else $1('span', b).textContent = 'Langkah berikutnya'; }; });

  /* ---------- tebak ---------- */
  $$('.tebak').forEach(c => {
    const id = c.dataset.tebak, p = $$('.opt', c), ket = $1('.simpan', c), hasil = i => { tampil($1('.buka', c)); $$('[data-hasil]', c).forEach(h => tampil(h, h.dataset.hasil === String(+(i === +c.dataset.benar)))); };
    const pilih = (i, baru) => {
      p.forEach((o, n) => o.setAttribute('aria-pressed', n === i)); if(baru) simpan('tebak', id, i);
      ket.innerHTML = 'Tebakanmu disimpan. Buktikan di bagian berikutnya, atau <button type="button">lihat jawabannya sekarang</button>.';
      $1('button', ket).onclick = () => { hasil(i); simpan('buka', id, 1); tampil(ket, false); };
      if(ambil('buka', id)){ hasil(i); tampil(ket, false); }
    };
    p.forEach((o, i) => o.onclick = () => { if(baru(id)) pilih(i, true); }); const lama = ambil('tebak', id); if(lama != null) pilih(lama, false);
    function baru(id){ return !ambil('buka', id); }
  });

  /* ---------- misi: di pelajaran dan di halaman simulasi ---------- */
  const lab = document.body.dataset.lab;
  // kabar singkat di atas gambar simulasi saat sebuah misi baru selesai
  let padam; const rayakan = k => { const p = $1('.rayakan'), li = $1(`.misi [data-misi="${k}"]`), lagi = $1('[data-berikutnya]'); if(!p || !li) return; const sisa = $$('.misi [data-misi]').filter(x => !x.classList.contains('sudah')).length;
    p.innerHTML = `<span class="cek">${$1('.cek', li).innerHTML}</span><span><b>${sisa ? 'Misi selesai' : 'Semua misi selesai'}</b>${sisa || !lagi ? $1('span:last-child', li).innerHTML : `<a href="${lagi.getAttribute('href')}">${lagi.textContent}</a>`}</span>`;
    p.classList.add('tampak'); clearTimeout(padam); padam = setTimeout(() => p.classList.remove('tampak'), sisa ? 3200 : 9000); };
  const tandaiMisi = () => $$('[data-lab]').forEach(c => { const s = ambil('misi', c.dataset.lab) || []; $$('[data-misi]', c).forEach(l => l.classList.toggle('sudah', s.includes(l.dataset.misi))); });
  const Lab = window.Lab = {
    simpan, ambil,
    misi(k){ const s = ambil('misi', lab) || [], baru = !s.includes(k); if(baru) simpan('misi', lab, [...s, k]); tandaiMisi(); if(lab) $$('[data-misi]').forEach(l => l.classList.toggle('sudah', (ambil('misi', lab) || []).includes(l.dataset.misi))); if(baru) rayakan(k); },
    // dipanggil saat simulasi memperlihatkan jawaban tebakannya
    buktikan(kalimat){
      const k = $1('[data-tebakanku]'); if(!k || k.dataset.selesai) return; k.dataset.selesai = 1; const i = ambil('tebak', k.dataset.tebakanku), benar = +k.dataset.benar; simpan('buka', k.dataset.tebakanku, 1);
      if(i == null) return; const ya = i === benar; tampil(k); k.className = 'tebakanku ' + (ya ? 'ok' : 'no'); k.innerHTML = '<b></b> <span></span>';
      k.firstChild.textContent = ya ? 'Tebakanmu benar.' : `Tebakanmu: ${JSON.parse(k.dataset.pilihan)[i]}.`; k.lastChild.textContent = kalimat; k.scrollIntoView({block: 'nearest', behavior: 'smooth'});
    },
  };
  // simulasi yang dibuka dari halaman Main simulasi kembali ke sana, bukan ke pelajaran
  const kembali = $1('[data-kembali]'); if(kembali && new URLSearchParams(location.search).get('dari') === 'main'){ kembali.href = '../main.html'; $1('span', kembali).textContent = 'Semua simulasi'; kembali.setAttribute('aria-label', 'Semua simulasi'); }
  if(lab){ $$('[data-misi]').forEach(l => l.classList.toggle('sudah', (ambil('misi', lab) || []).includes(l.dataset.misi)));
    const k = $1('[data-tebakanku]'), i = k && ambil('tebak', k.dataset.tebakanku); if(i != null){ tampil(k); k.innerHTML = '<b>Tebakanmu:</b> <span></span>'; k.lastChild.textContent = JSON.parse(k.dataset.pilihan)[i]; } }
  else { tandaiMisi(); addEventListener('pageshow', () => tandaiMisi()); }

  /* ---------- tab dan contoh bertahap ---------- */
  const isiBenar = (inp, wajib) => { const v = inp.value.trim(); if(!v){ inp.classList.remove('ok', 'no'); return wajib ? false : null; } const ya = cocok(v, inp.dataset.jawab); inp.classList.toggle('ok', ya); inp.classList.toggle('no', !ya); return ya; };
  $$('.tahap').forEach(t => { const c = t.parentElement, b = $$('button', t), p = $$(':scope > [role=tabpanel]', c), ke = i => { b.forEach((x, n) => x.setAttribute('aria-selected', n === i)); p.forEach((x, n) => tampil(x, n === i)); };
    b.forEach((x, i) => x.onclick = () => ke(i)); $$('[data-lanjut-tahap]', c).forEach((x, i) => x.onclick = () => { ke(i + 1); t.scrollIntoView({block: 'nearest'}); }); });
  $$('.steps .isian').forEach(i => { i.onchange = () => { if(isiBenar(i) === false) goyang(i); }; i.oninput = () => i.classList.remove('no'); });
  $$('.bertahap [data-periksa]').forEach(b => { const p = b.closest('[role=tabpanel]'), inp = $1('.isian.besar', p), periksa = () => {
      const ya = isiBenar(inp, true), no = $1('.fb.no', p), khusus = $$('[data-keliru]', p).find(t => cocok(inp.value, t.dataset.keliru)), umum = $1('[data-umum]', no); umum.dataset.asli = umum.dataset.asli || umum.innerHTML;
      umum.innerHTML = khusus ? khusus.innerHTML : umum.dataset.asli; tampil(no, !ya); tampil($1('.fb.ok', p), ya); if(!ya) goyang(inp); };
    b.onclick = periksa; inp.onkeydown = e => { if(e.key === 'Enter') periksa(); }; });

  /* ---------- bacaan ---------- */
  $$('.bacaan').forEach(c => {
    const cip = $$('.cip', c), pesan = $1('.pesan', c), skor = $1('.skor', c); let kini = null; const kenal = Object.fromEntries(cip.map(x => [x.dataset.k, x.textContent]));
    const kabar = (t, jenis) => { pesan.innerHTML = t; pesan.className = 'pesan ' + jenis; }, hitung = () => { const n = cip.filter(x => x.classList.contains('sudah')).length; skor.textContent = `${n} dari ${cip.length}`; return n === cip.length; };
    const pilih = x => { kini = x; cip.forEach(y => y.setAttribute('aria-pressed', y === x)); }; cip.forEach(x => x.onclick = () => { if(!x.classList.contains('sudah')){ pilih(x); kabar('', ''); } });
    $$('.bidik', c).forEach(b => { b.onclick = () => {
      if(b.classList.contains('kena')) return; if(!kini) return kabar('Pilih dulu salah satu tombol di atas teks.', 'no');
      if(b.dataset.k !== kini.dataset.k){ goyang(b); return kabar(`Itu bukan jawaban untuk “${kini.textContent}”. Coba baca lagi.`, 'no'); }
      $$(`.bidik[data-k="${b.dataset.k}"]`, c).forEach(z => { z.classList.add('kena'); z.dataset.nama = kenal[b.dataset.k]; z.removeAttribute('role'); z.tabIndex = -1; });
      const t = $1(`[data-catatan="${b.dataset.k}"]`, c); kini.classList.add('sudah'); const habis = hitung(); kabar((t ? t.innerHTML : 'Benar.') + (habis ? ' Semua sudah ketemu.' : ''), 'ok'); pilih(cip.find(x => !x.classList.contains('sudah')) || null);
    }; b.onkeydown = e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); b.onclick(); } }; });
    hitung(); pilih(cip[0]);
  });

  /* ---------- tulis ---------- */
  $$('.tulis').forEach(c => { const t = $1('textarea', c), id = c.dataset.tulis, k = $1('[data-kata]', c), s = $1('[data-status]', c), hitung = () => k.textContent = (t.value.match(/\S+/g) || []).length + ' kata';
    t.value = ambil('tulis', id) || ''; hitung(); let j; t.oninput = () => { hitung(); s.textContent = ''; clearTimeout(j); j = setTimeout(() => { simpan('tulis', id, t.value); s.textContent = 'Tersimpan di perangkat ini'; }, 400); }; });

  /* ---------- rumpang ---------- */
  $$('.rumpang').forEach(c => { const b = $1('[data-periksa-rumpang]', c), skor = $1('.skor', c); $$('.isian', c).forEach(i => i.oninput = () => i.classList.remove('ok', 'no'));
    b.onclick = () => { let n = 0; const semua = $$('li', c); semua.forEach(li => { const ya = $$('.isian', li).every(i => isiBenar(i, true)); n += ya; const p = $1('.petunjuk', li); if(p) tampil(p, !ya && $$('.isian', li).some(i => i.value.trim())); }); skor.textContent = `${n} dari ${semua.length} benar`; }; });

  /* ---------- susun ---------- */
  $$('.susun .soal').forEach(c => { const kunci = c.dataset.kalimat.split(' '), atas = $1('.hasilnya', c), bawah = $1('.kata', c);
    const acak = kunci.map((k, i) => ({k, i})).sort((a, b) => ((a.i * 5 + 2) % kunci.length - (b.i * 5 + 2) % kunci.length) || b.i - a.i);
    acak.forEach(({k}) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = k; b.onclick = () => { if(atas.classList.contains('ok')) return; (b.parentElement === bawah ? atas : bawah).appendChild(b);
      atas.classList.remove('no'); if(!bawah.children.length){ const ya = [...atas.children].map(x => x.textContent).join(' ') === kunci.join(' '); atas.classList.add(ya ? 'ok' : 'no'); if(!ya) goyang(atas); } }; bawah.appendChild(b); }); });

  /* ---------- peta argumen ---------- */
  $$('.argumen').forEach(c => { let pilih = null; const kartu = $$('.kartu button', c), pesan = $1('.pesan', c);
    kartu.forEach(k => k.onclick = () => { pilih = k; kartu.forEach(x => x.setAttribute('aria-pressed', x === k)); pesan.textContent = ''; pesan.className = 'pesan'; });
    $$('.slot', c).forEach(s => s.onclick = () => { if(s.classList.contains('isi')) return; const n = s.parentElement.dataset.n; if(!pilih){ pesan.textContent = 'Choose an evidence card first.'; pesan.className = 'pesan no'; return; }
      if(pilih.dataset.n !== n){ goyang(s); pesan.textContent = 'That evidence is about something else. Read the reason again.'; pesan.className = 'pesan no'; return; }
      s.classList.add('isi'); $1('span', s).innerHTML = pilih.innerHTML; tampil($1('.ket', s.parentElement)); pilih.disabled = true; pilih.setAttribute('aria-pressed', false); pilih = null; const sisa = kartu.filter(x => !x.disabled).length; pesan.textContent = sisa ? 'Correct.' : 'Correct. The map is complete.'; pesan.className = 'pesan ok'; }); });

  /* ---------- pilihan tanpa jawaban salah ---------- */
  $$('[data-peran]').forEach(c => $$('.opt', c).forEach(o => o.onclick = () => { $$('.opt', c).forEach(x => { x.setAttribute('aria-pressed', x === o); tampil(x.nextElementSibling, x === o); }); dispatchEvent(new CustomEvent('peran', {detail: $$('.opt', c).indexOf(o)})); }));

  /* ---------- alat 2D: tiap skrip di aset/alat/ mendaftarkan pembuatnya di sini ---------- */
  const NS = 'http://www.w3.org/2000/svg';
  window.Alat = {
    angka, cocok, goyang,
    // 1234.5 → "1.234,5"
    tulis: (n, d = 0) => { const t = Math.abs(n).toFixed(d), [a, b] = t.split('.'); return (n < 0 && +t ? '−' : '') + a.replace(/\B(?=(\d{3})+$)/g, '.') + (b ? ',' + b : ''); },
    svg(tag, atribut = {}, induk, teks){ const e = document.createElementNS(NS, tag); for(const k in atribut) e.setAttribute(k, atribut[k]); if(teks != null) e.textContent = teks; if(induk) induk.appendChild(e); return e; },
    el(html){ const t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstElementChild; },
    buat(nama, fn){ $$(`[data-alat="${nama}"]`).forEach(c => { const isi = $1('.alat-isi', c); isi.innerHTML = ''; try{ fn(isi, c); }catch(e){ console.error(e); isi.innerHTML = '<p class="muted">Bagian ini gagal dimuat.</p>'; } }); },
    // keadaan alat setelah digambar ulang; aset/main.js memakainya untuk mencentang misi
    lapor: (isi, k) => isi.dispatchEvent(new CustomEvent('keadaan', {bubbles: true, detail: k})),
    // seret titik di SVG: fn(x, y) dalam satuan viewBox
    seret(svg, e, fn){ const p = svg.createSVGPoint(), ke = ev => { p.x = ev.clientX; p.y = ev.clientY; const q = p.matrixTransform(svg.getScreenCTM().inverse()); fn(q.x, q.y); };
      e.style.cursor = 'grab'; e.style.touchAction = 'none'; e.addEventListener('pointerdown', ev => { ev.preventDefault(); e.setPointerCapture(ev.pointerId); e.focus && e.focus(); const g = m => ke(m), s = () => { e.removeEventListener('pointermove', g); }; e.addEventListener('pointermove', g); e.addEventListener('pointerup', s, {once: true}); e.addEventListener('pointercancel', s, {once: true}); }); },
  };
})();
