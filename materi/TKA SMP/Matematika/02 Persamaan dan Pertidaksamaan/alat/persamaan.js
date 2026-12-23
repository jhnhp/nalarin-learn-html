/* Tiga alat untuk TKA SMP bab Persamaan dan Pertidaksamaan: balik (tanda berbalik), duagaris (SPLDV), parkir (cerita). */
(() => {
  const {svg: S, el, tulis, buat, misi, lapor} = Alat;
  const geser = (nama, min, max, langkah, nilai) => el(`<label><span>${nama}</span><output></output><input type="range" min="${min}" max="${max}" step="${langkah}" value="${nilai}"></label>`);
  const bidang = (isi, w, h, ket, lebar = 560) => { const s = S('svg', {viewBox: `0 0 ${w} ${h}`, class: 'bidang', role: 'img', 'aria-label': ket}, isi); s.style.maxWidth = lebar + 'px'; s.style.margin = '0 auto'; return s; };
  const kendali = (isi, ...g) => { const k = el('<div class="geser"></div>'); g.forEach(x => k.appendChild(x)); isi.appendChild(k); return k; };
  const nilai = g => +g.querySelector('input').value, keluar = (g, t) => { g.querySelector('output').textContent = t; };
  const ubin = (isi, ...nama) => { const k = el(`<div class="angka">${nama.map(n => `<div>${n}<b></b></div>`).join('')}</div>`); isi.appendChild(k); return [...k.querySelectorAll('b')]; };
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (html, jenis = '') => { if(k.innerHTML !== html) k.innerHTML = html; k.className = 'kabar ' + jenis; }; };
  const teks = (s, x, y, t, a = {}) => S('text', {x, y, 'font-size': 13, fill: 'var(--ink)', ...a}, s, t);
  const atur = (e, a) => { for(const k in a) e.setAttribute(k, a[k]); };

  /* ---------- 2 dan 5 dikali bilangan yang sama ---------- */
  buat('balik', isi => {
    const X = v => 180 + v * 15.5, s = bidang(isi, 360, 132, 'Garis bilangan dari negatif 10 sampai 10 dengan hasil kali 2 dan 5');
    S('line', {x1: X(-10.5), y1: 84, x2: X(10.5), y2: 84, stroke: 'var(--line-2)', 'stroke-width': 3, 'stroke-linecap': 'round'}, s);
    for(let v = -10; v <= 10; v++){ S('line', {x1: X(v), y1: v % 5 ? 80 : 76, x2: X(v), y2: v % 5 ? 88 : 92, stroke: 'var(--ink)', 'stroke-width': 1.2}, s); if(v % 5 === 0) teks(s, X(v), 112, tulis(v), {'text-anchor': 'middle', 'font-size': 14}); }
    const titik = [['var(--c)', 28], ['var(--warn)', 54]].map(([w, y]) => ({g: S('line', {y1: y + 4, y2: 84, stroke: w, 'stroke-width': 2}, s), b: S('circle', {cy: 84, r: 7, fill: w, stroke: 'var(--surface)', 'stroke-width': 2}, s), t: teks(s, 0, y, '', {'text-anchor': 'middle', 'font-weight': 700, fill: w})}));
    const g = geser('Dikali dengan', -2, 2, .5, 1), k = kendali(isi, g), [t] = ubin(isi, 'Perbandingan sekarang'), kata = kabar(isi);
    const segar = () => { const n = nilai(g), a = 2 * n, b = 5 * n, d = v => tulis(v, Number.isInteger(v) ? 0 : 1);
      [a, b].forEach((v, i) => { const p = titik[i]; atur(p.g, {x1: X(v), x2: X(v)}); atur(p.b, {cx: X(v)}); atur(p.t, {x: X(v)}); p.t.textContent = `${i ? 5 : 2} × ${n < 0 ? `(${d(n)})` : d(n)} = ${d(v)}`; });
      keluar(g, d(n)); t.textContent = `${d(a)} ${a < b ? '<' : a > b ? '>' : '='} ${d(b)}`;
      kata(n > 0 ? 'Pengalinya positif. Urutannya tetap: yang dari 2 masih di kiri.' : n < 0 ? 'Pengalinya negatif. Keduanya pindah ke seberang nol dan urutannya bertukar.' : 'Dikali nol, keduanya menjadi sama. Itu sebabnya kita tidak pernah mengalikan kedua sisi dengan nol.', n < 0 ? 'ok' : '');
      lapor(isi, {n}); };
    k.oninput = segar; segar();
  });
  misi('balik', {tukar: k => k.n < 0, sama: k => k.n === 0});

  /* ---------- x + y = 6 dan garis y = mx + c ---------- */
  buat('duagaris', isi => {
    const U = 27, X = v => 60 + v * U, Y = v => 262 - v * U, s = bidang(isi, 360, 322, 'Bidang koordinat dengan garis x + y = 6 dan garis yang bisa diatur', 460);
    const klip = 'klip-duagaris'; const p = S('clipPath', {id: klip}, S('defs', {}, s)); S('rect', {x: X(-2), y: Y(9), width: 11 * U + 0, height: 11 * U}, p);
    for(let v = -2; v <= 9; v++){ S('line', {x1: X(v), y1: Y(-2), x2: X(v), y2: Y(9), stroke: v ? 'var(--line)' : 'var(--ink)', 'stroke-width': v ? 1 : 1.6}, s); S('line', {x1: X(-2), y1: Y(v), x2: X(9), y2: Y(v), stroke: v ? 'var(--line)' : 'var(--ink)', 'stroke-width': v ? 1 : 1.6}, s);
      if(v && v % 2 === 0){ teks(s, X(v), Y(0) + 16, tulis(v), {'text-anchor': 'middle'}); teks(s, X(0) - 6, Y(v) + 5, tulis(v), {'text-anchor': 'end'}); } }
    const gr = S('g', {'clip-path': `url(#${klip})`}, s), L = (m, c) => ({x1: X(-3), y1: Y(-3 * m + c), x2: X(10), y2: Y(10 * m + c)});
    const biru = S('line', {stroke: 'var(--c)', 'stroke-width': 4}, gr); S('line', {...L(-1, 6), stroke: 'var(--warn)', 'stroke-width': 2.6}, gr);
    const titik = S('circle', {r: 6.5, fill: 'var(--ok)', stroke: 'var(--surface)', 'stroke-width': 2}, gr);
    const gm = geser('Kemiringan garis biru', -3, 3, 1, 2), gc = geser('Memotong sumbu tegak di', -2, 8, 1, -1), k = kendali(isi, gm, gc), [t1, t2] = ubin(isi, 'Garis biru', 'Titik potong'), kata = kabar(isi);
    const segar = () => { const m = nilai(gm), c = nilai(gc), sejajar = m === -1, x = (6 - c) / (m + 1), y = 6 - x, d = v => tulis(v, Math.abs(v - Math.round(v)) < 1e-9 ? 0 : 2);
      atur(biru, L(m, c)); keluar(gm, tulis(m)); keluar(gc, tulis(c)); titik.style.display = sejajar ? 'none' : ''; if(!sejajar) atur(titik, {cx: X(x), cy: Y(y)});
      t1.textContent = 'y = ' + (m ? (m === 1 ? 'x' : m === -1 ? '−x' : tulis(m) + 'x') + (c ? (c > 0 ? ' + ' : ' − ') + Math.abs(c) : '') : tulis(c)); t2.textContent = sejajar ? (c === 6 ? 'tak hingga' : 'tidak ada') : `(${d(x)}${Number.isInteger(x) ? ',' : ';'} ${d(y)})`;
      kata(!sejajar ? `Tepat satu penyelesaian.${x < -2 || x > 9 || y > 9 || y < -2 ? ' Titiknya di luar gambar.' : ''}` : c === 6 ? 'Kedua garis berimpit. Setiap titik di garis itu memenuhi kedua persamaan.' : 'Kemiringannya sama, tetapi letaknya berbeda. Keduanya tidak pernah bertemu.', sejajar ? 'no' : '');
      lapor(isi, {m, c, x, y, sejajar}); };
    k.oninput = segar; segar();
  });
  misi('duagaris', {potong: k => !k.sejajar && Math.abs(k.x - 2) < 1e-9, sejajar: k => k.sejajar && k.c !== 6, berimpit: k => k.sejajar && k.c === 6});

  /* ---------- 24 kendaraan: motor atau mobil ---------- */
  buat('parkir', isi => {
    const s = bidang(isi, 360, 176, 'Dua puluh empat kendaraan di tempat parkir'), kotak = [];
    for(let i = 0; i < 24; i++){ const x = 8 + i % 6 * 58, y = 6 + Math.floor(i / 6) * 42, g = S('g', {transform: `translate(${x} ${y})`}, s);
      S('rect', {width: 53, height: 38, rx: 6, fill: 'var(--surface-2)'}, g);
      const mobil = S('g', {}, g); S('path', {d: 'M9 25v-6l6-2 4-7h14l6 7 6 2v6Z', fill: 'color-mix(in srgb,var(--c) 45%,var(--surface))', stroke: 'var(--c)', 'stroke-width': 1.5, 'stroke-linejoin': 'round'}, mobil);
      const motor = S('g', {}, g); S('path', {d: 'M16 25l7-9h8l6 9M31 16l-2-5h-4M20 20h13', fill: 'none', stroke: 'var(--warn)', 'stroke-width': 2.4, 'stroke-linecap': 'round', 'stroke-linejoin': 'round'}, motor);
      for(const x of [13, 20, 34, 41]) S('circle', {cx: x, cy: 27, r: 3.2, fill: 'var(--ink)'}, mobil); for(const x of [16, 37]) S('circle', {cx: x, cy: 27, r: 4.4, fill: 'none', stroke: 'var(--ink)', 'stroke-width': 2.2}, motor);
      kotak.push([mobil, motor]); }
    const g = geser('Banyak mobil', 0, 24, 1, 14), k = kendali(isi, g), [t1, t2] = ubin(isi, 'Mobil dan motor', 'Jumlah roda'), kata = kabar(isi);
    const segar = () => { const n = nilai(g), roda = 4 * n + 2 * (24 - n); kotak.forEach(([a, b], i) => { a.style.display = i < n ? '' : 'none'; b.style.display = i < n ? 'none' : ''; });
      keluar(g, n); t1.textContent = `${n} dan ${24 - n}`; t2.textContent = roda;
      kata(roda === 66 ? 'Pas. Sembilan mobil dan lima belas motor memenuhi kedua syarat.' : `Kendaraannya sudah 24, tetapi rodanya ${roda > 66 ? 'kelebihan' : 'kurang'} ${Math.abs(roda - 66)}.${n === 0 ? ' Semuanya motor, jadi tidak bisa lebih sedikit lagi.' : ''}`, roda === 66 ? 'ok' : '');
      lapor(isi, {n, roda}); };
    k.oninput = segar; segar();
  });
  misi('parkir', {tepat: k => k.roda === 66, motor: k => k.n === 0});
})();
