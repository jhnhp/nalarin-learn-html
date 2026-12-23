/* Hanya untuk halaman contoh: penanda bagian di samping, dan kotak bahasa serta ekonomi yang belum dipasang di Learn.
   Perilaku kotak lainnya ada di js/pelajaran.js dan js/alat.js. */
(() => {
  const $$ = (s, e = document) => [...e.querySelectorAll(s)], $1 = (s, e = document) => e.querySelector(s);
  const {goyang} = Alat, {simpan, ambil} = Lab, tampil = (e, ya = true) => Alat.tampil(e, ya);

  /* ---------- daftar bagian ---------- */
  document.addEventListener('click', e => { if(e.target.closest('.side a')) document.body.classList.remove('side-open'); });
  const bagian = $$('.bagian');
  if(bagian.length){
    const tanda = () => { const y = innerHeight * .35; let k = bagian[0]; bagian.forEach(b => { if(b.getBoundingClientRect().top < y) k = b; }); $$('.side .isi a').forEach(a => a.classList.toggle('on', a.hash === '#' + k.id)); };
    addEventListener('scroll', tanda, {passive: true}); tanda();
  }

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
    b.onclick = () => { let n = 0; const semua = $$('li', c); semua.forEach(li => { const ya = $$('.isian', li).every(i => isianBenar(i, true)); n += ya; const p = $1('.petunjuk', li); if(p) tampil(p, !ya && $$('.isian', li).some(i => i.value.trim())); }); skor.textContent = `${n} dari ${semua.length} benar`; }; });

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
})();
