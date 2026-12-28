/* Alat 2D bab Sistem Persamaan Linear Dua Variabel: belanja, susul, titik, dua-garis, timbang, eliminasi, penyebut, perahu, tukar. */
(() => {
  const {svg: S, el, tulis, buat, lapor, misi, seret} = Alat;
  const ganti = (e, o) => { for(const k in o) e.setAttribute(k, o[k]); return e; };
  const bidang = (isi, w, h, ket, maks = 520) => { const s = S('svg', {viewBox: `0 0 ${w} ${h}`, class: 'bidang', role: 'img', 'aria-label': ket}); s.style.maxWidth = maks + 'px'; s.style.margin = '0 auto'; isi.appendChild(s); return s; };
  const geser = (nama, min, max, langkah, nilai) => el(`<label><span>${nama}</span><output></output><input type="range" min="${min}" max="${max}" step="${langkah}" value="${nilai}"></label>`);
  const kotak = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (html, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = html; }; };
  // tombol − dan + untuk satu bilangan
  const TOMBOL = 'width:40px;height:40px;padding:0;justify-content:center;font-size:19px';
  const naikTurun = (nama, min, max, nilai, saat, ket = nama) => { const e = el(`<div style="display:flex;align-items:center;gap:8px"><b style="font-size:15px">${nama}</b><button type="button" class="btn sm" style="${TOMBOL}" aria-label="Kurangi ${ket}">−</button><output style="min-width:28px;text-align:center;font-weight:800;font-size:18px"></output><button type="button" class="btn sm" style="${TOMBOL}" aria-label="Tambah ${ket}">+</button></div>`);
    const [a, b] = e.querySelectorAll('button'), o = e.querySelector('output'), atur = v => { e.nilai = Math.max(min, Math.min(max, v)); o.textContent = tulis(e.nilai); a.disabled = e.nilai === min; b.disabled = e.nilai === max; a.style.opacity = a.disabled ? .45 : 1; b.style.opacity = b.disabled ? .45 : 1; };
    atur(nilai); e.atur = atur; a.onclick = () => { atur(e.nilai - 1); saat(); }; b.onclick = () => { atur(e.nilai + 1); saat(); }; return e; };
  const segmen = (ket, daftar, saat) => { const e = el(`<span class="segmen" role="group" aria-label="${ket}">${daftar.map((d, i) => `<button type="button" aria-pressed="${!i}">${d}</button>`).join('')}</span>`), t = [...e.querySelectorAll('button')]; e.pilih = i => t.forEach((x, j) => x.setAttribute('aria-pressed', i === j)); t.forEach((x, i) => x.onclick = () => { e.pilih(i); saat(i); }); return e; };
  // 2x − 3y, tanpa menulis koefisien 1 atau suku 0
  const suku = (k, h, awal) => !k ? '' : (awal ? (k < 0 ? '−' : '') : k < 0 ? ' − ' : ' + ') + (Math.abs(k) === 1 ? '' : tulis(Math.abs(k))) + `<i>${h}</i>`;
  const ruas = (a, b, x = 'x', y = 'y') => (suku(a, x, true) + suku(b, y, !a)) || '0';

  // bidang koordinat: petak satuan K, titik asal di (X, Y)
  function kisi(s, {x0, x1, y0, y1, K, X, Y, nx = 'x', ny = 'y', tiap = 1}){
    const px = x => X + x * K, py = y => Y - y * K, g = S('g', {}, s);
    for(let x = x0; x <= x1; x++) S('line', {x1: px(x), x2: px(x), y1: py(y0), y2: py(y1), stroke: 'var(--line)', 'stroke-width': 1}, g);
    for(let y = y0; y <= y1; y++) S('line', {x1: px(x0), x2: px(x1), y1: py(y), y2: py(y), stroke: 'var(--line)', 'stroke-width': 1}, g);
    S('line', {x1: px(x0), x2: px(x1) + 8, y1: py(0), y2: py(0), stroke: 'var(--ink)', 'stroke-width': 1.8}, g); S('line', {x1: px(0), x2: px(0), y1: py(y0), y2: py(y1) - 8, stroke: 'var(--ink)', 'stroke-width': 1.8}, g);
    const t = {'font-size': 13.2, fill: 'var(--muted)'};
    for(let x = x0; x <= x1; x++) if(x && x % tiap === 0) S('text', {x: px(x), y: py(0) + 16, 'text-anchor': 'middle', ...t}, g, tulis(x));
    for(let y = y0; y <= y1; y++) if(y && y % tiap === 0) S('text', {x: px(0) - 7, y: py(y) + 4.5, 'text-anchor': 'end', ...t}, g, tulis(y));
    S('text', {x: px(0) - 7, y: py(0) + 16, 'text-anchor': 'end', ...t}, g, '0');
    S('text', {x: px(x1) + 8, y: py(0) - 7, 'text-anchor': 'end', 'font-size': 13.5, 'font-weight': 700, fill: 'var(--ink)'}, g, nx); S('text', {x: px(0) + 7, y: py(y1) - 2, 'font-size': 13.5, 'font-weight': 700, fill: 'var(--ink)'}, g, ny);
    return {px, py};
  }
  // ujung garis ax + by = c di dalam bingkai
  function ujung(a, b, c, {x0, x1, y0, y1}){
    const p = [], catat = (x, y) => { if(x >= x0 - 1e-9 && x <= x1 + 1e-9 && y >= y0 - 1e-9 && y <= y1 + 1e-9 && !p.some(q => Math.hypot(q[0] - x, q[1] - y) < 1e-6)) p.push([x, y]); };
    if(b) [x0, x1].forEach(x => catat(x, (c - a * x) / b)); if(a) [y0, y1].forEach(y => catat((c - b * y) / a, y)); return p.length > 1 ? [p[0], p[p.length - 1]] : null;
  }
  const garis = (g, u, {px, py}) => u ? ganti(g, {x1: px(u[0][0]), y1: py(u[0][1]), x2: px(u[1][0]), y2: py(u[1][1]), visibility: 'visible'}) : g.setAttribute('visibility', 'hidden');

  /* ---------- 1. belanja sampai uangnya pas ---------- */
  buat('belanja', isi => {
    const UANG = 24, JUS = 4, ROTI = 3, ketemu = [];
    const s = bidang(isi, 360, 330, 'Bidang koordinat. Mendatar banyak jus, tegak banyak roti. Titiknya mengikuti isi keranjang', 440), k = kisi(s, {x0: 0, x1: 8, y0: 0, y1: 8, K: 36, X: 42, Y: 304, nx: 'jus', ny: 'roti'});
    const g = S('line', {stroke: 'var(--c)', 'stroke-width': 3, 'stroke-linecap': 'round', visibility: 'hidden'}, s), lap = S('g', {}, s), kini = S('circle', {r: 9, stroke: 'var(--ink)', 'stroke-width': 2.4, 'fill-opacity': .35}, s);
    const der = el('<div class="deret" style="justify-content:center;gap:12px 26px"></div>'); isi.appendChild(der);
    const segar = () => {
      const x = a.nilai, y = b.nilai, n = JUS * x + ROTI * y, pas = n === UANG; ganti(kini, {cx: k.px(x), cy: k.py(y), fill: pas ? 'var(--ok)' : 'var(--warn)'});
      if(pas && !ketemu.some(p => p[0] === x)){ ketemu.push([x, y]); S('circle', {cx: k.px(x), cy: k.py(y), r: 6, fill: 'var(--ok)'}, lap); }
      const semua = ketemu.length === 3; if(semua) garis(g, [[0, 8], [6, 0]], k);
      const hitung = `${x} jus dan ${y} roti: Rp${tulis(n * 1000)}.`;
      kabar(semua ? `<b>Ketiganya ketemu:</b> ${ketemu.map(p => `(${p[0]}, ${p[1]})`).join(', ')}. Perhatikan, semuanya terletak di satu garis lurus.` : pas ? `<b>Pas!</b> ${hitung} Titik (${x}, ${y}) ditandai. Masih ada ${3 - ketemu.length} pasangan lain.` : `${hitung} ${n < UANG ? `Masih sisa Rp${tulis((UANG - n) * 1000)}.` : `Uangnya kurang Rp${tulis((n - UANG) * 1000)}.`}`, pas ? 'ok' : n > UANG ? 'no' : '');
      lapor(isi, {n: ketemu.length});
    };
    const a = naikTurun('Jus', 0, 8, 1, segar), b = naikTurun('Roti', 0, 8, 1, segar); der.append(a, b); const kabar = kotak(isi); segar();
  });
  misi('belanja', {satu: k => k.n >= 1, semua: k => k.n === 3});

  /* ---------- 2. kakak bersepeda menyusul adik yang berjalan ---------- */
  buat('susul', isi => {
    const s = bidang(isi, 360, 372, 'Di atas: posisi adik dan kakak di jalan. Di bawah: grafik jarak terhadap waktu', 520), WA = 'var(--ok)', WK = 'var(--c)';
    const X0 = 50, KX = 24, Y0 = 344, KY = 21.5, px = t => X0 + t * KX, py = m => Y0 - m / 100 * KY, jl = m => 28 + m / 1100 * 304;
    // jalan
    S('rect', {x: 14, y: 34, width: 332, height: 30, rx: 8, fill: 'var(--line-2)'}, s); S('line', {x1: 22, x2: 338, y1: 49, y2: 49, stroke: 'var(--surface)', 'stroke-width': 2, 'stroke-dasharray': '9 8'}, s);
    S('text', {x: 18, y: 99, 'font-size': 13.2, fill: 'var(--muted)'}, s, 'rumah'); S('text', {x: 344, y: 84, 'text-anchor': 'end', 'font-size': 13.2, fill: 'var(--muted)'}, s, '1.100 m');
    const orang = (w, h, y, dy) => { const g = S('g', {}, s); S('circle', {r: 9, cy: y, fill: w, stroke: 'var(--surface)', 'stroke-width': 2}, g); S('text', {y: y + dy, 'text-anchor': 'middle', 'font-size': 13, 'font-weight': 700, fill: 'var(--ink)'}, g, h); return g; };
    const kk = orang(WK, 'Kakak', 57, 24), ad = orang(WA, 'Adik', 41, -15);
    // grafik
    for(let t = 0; t <= 12; t++){ S('line', {x1: px(t), x2: px(t), y1: Y0, y2: py(1100), stroke: 'var(--line)'}, s); if(t % 3 === 0) S('text', {x: px(t), y: Y0 + 17, 'text-anchor': 'middle', 'font-size': 13.2, fill: 'var(--muted)'}, s, t); }
    for(let m = 0; m <= 1100; m += 100){ S('line', {x1: X0, x2: px(12), y1: py(m), y2: py(m), stroke: 'var(--line)'}, s); if(m && m % 300 === 0) S('text', {x: X0 - 6, y: py(m) + 4.5, 'text-anchor': 'end', 'font-size': 13.2, fill: 'var(--muted)'}, s, m); }
    S('line', {x1: X0, x2: px(12) + 8, y1: Y0, y2: Y0, stroke: 'var(--ink)', 'stroke-width': 1.8}, s); S('line', {x1: X0, x2: X0, y1: Y0, y2: py(1100) - 6, stroke: 'var(--ink)', 'stroke-width': 1.8}, s);
    S('text', {x: X0 + 7, y: py(1100) + 5, 'font-size': 13, 'font-weight': 700, fill: 'var(--ink)'}, s, 'jarak (m)'); S('text', {x: px(12) + 6, y: Y0 - 7, 'text-anchor': 'end', 'font-size': 13, 'font-weight': 700, fill: 'var(--ink)'}, s, 'menit');
    const tegak = S('line', {stroke: 'var(--muted)', 'stroke-width': 1.6, 'stroke-dasharray': '5 4'}, s), la = S('path', {fill: 'none', stroke: WA, 'stroke-width': 3.4, 'stroke-linecap': 'round'}, s), lk = S('path', {fill: 'none', stroke: WK, 'stroke-width': 3.4, 'stroke-linecap': 'round', 'stroke-linejoin': 'round'}, s), pa = S('circle', {r: 6, fill: WA}, s), pk = S('circle', {r: 6, fill: WK}, s), temu = S('circle', {r: 13, fill: 'none', stroke: 'var(--ink)', 'stroke-width': 2.4}, s);
    const kot = el('<div class="geser"></div>'), g = geser('Waktu sejak adik berangkat', 0, 12, .5, 2), r = g.querySelector('input'); kot.appendChild(g); isi.appendChild(kot); const kabar = kotak(isi);
    const segar = () => {
      const t = +r.value, a = 60 * t, b = Math.max(0, 180 * (t - 6)); g.querySelector('output').textContent = tulis(t, t % 1 ? 1 : 0) + ' menit';
      ad.setAttribute('transform', `translate(${jl(a)} 0)`); kk.setAttribute('transform', `translate(${jl(b)} 0)`);
      la.setAttribute('d', `M${px(0)} ${py(0)}L${px(t)} ${py(a)}`); lk.setAttribute('d', t > 6 ? `M${px(6)} ${py(0)}L${px(t)} ${py(b)}` : ''); ganti(pa, {cx: px(t), cy: py(a)}); ganti(pk, {cx: px(t), cy: py(b)}); ganti(tegak, {x1: px(t), x2: px(t), y1: Y0, y2: py(1100)});
      ganti(temu, {cx: px(9), cy: py(540), visibility: t === 9 ? 'visible' : 'hidden'}); const d = tulis(Math.abs(a - b));
      kabar(t === 9 ? '<b>Tersusul.</b> Di menit ke-9 keduanya sama-sama 540 m dari rumah. Di grafik, kedua garisnya berpotongan di (9, 540).' : t < 6 ? `Adik sudah ${tulis(a)} m dari rumah. Kakak belum berangkat.` : t === 6 ? 'Kakak baru berangkat. Adik sudah 360 m di depan.' : a > b ? `Adik ${tulis(a)} m, kakak ${tulis(b)} m. Kakak masih tertinggal ${d} m.` : `Kakak sudah di depan. Selisihnya ${d} m.`, t === 9 ? 'ok' : '');
      lapor(isi, {t});
    };
    r.oninput = segar; segar();
  });
  misi('susul', {jauh: k => k.t === 6, temu: k => k.t === 9});

  /* ---------- 2b. satu titik diuji ke dua persamaan ---------- */
  buat('titik', isi => {
    const B = {x0: -1, x1: 8, y0: -1, y1: 7}, s = bidang(isi, 360, 330, 'Dua garis di bidang koordinat dan satu titik yang bisa digeser', 460), k = kisi(s, {...B, K: 36, X: 58, Y: 276});
    garis(S('line', {stroke: 'var(--c)', 'stroke-width': 3}, s), ujung(1, 2, 8, B), k); garis(S('line', {stroke: 'var(--warn)', 'stroke-width': 3}, s), ujung(1, -1, -1, B), k);
    const t = S('circle', {r: 11, stroke: 'var(--ink)', 'stroke-width': 2.4, tabindex: 0, role: 'slider', 'aria-label': 'Titik. Geser dengan tombol panah'}, s); let x = 5, y = 5;
    const nilai = el('<div class="angka"><div><span style="color:var(--ink)">Garis biru: <i>x</i> + 2<i>y</i> = 8</span><b data-a></b></div><div><span style="color:var(--ink)">Garis jingga: <i>x</i> − <i>y</i> = −1</span><b data-b></b></div></div>'); isi.appendChild(nilai); const kabar = kotak(isi);
    const segar = () => { const a = x + 2 * y, b = x - y, p = a === 8, q = b === -1; ganti(t, {cx: k.px(x), cy: k.py(y), fill: p && q ? 'var(--ok)' : p || q ? 'color-mix(in srgb,var(--warn) 55%,var(--surface))' : 'var(--surface)', 'aria-valuetext': `(${x}, ${y})`});
      nilai.querySelector('[data-a]').textContent = tulis(a) + (p ? ' ✓' : ' ✗'); nilai.querySelector('[data-b]').textContent = tulis(b) + (q ? ' ✓' : ' ✗');
      kabar(p && q ? `<b>(${x}, ${y}) memenuhi keduanya.</b> Hanya titik potong yang begitu.` : p || q ? `(${tulis(x)}, ${tulis(y)}) memenuhi garis ${p ? 'biru' : 'jingga'} saja.` : `(${tulis(x)}, ${tulis(y)}) tidak memenuhi satu pun.`, p && q ? 'ok' : ''); lapor(isi, {p, q}); };
    const pindah = (u, v) => { x = Math.max(B.x0, Math.min(B.x1, Math.round(u))); y = Math.max(B.y0, Math.min(B.y1, Math.round(v))); segar(); };
    seret(s, t, (u, v) => pindah((u - 58) / 36, (276 - v) / 36)); t.addEventListener('keydown', e => { const d = {ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1]}[e.key]; if(d){ e.preventDefault(); pindah(x + d[0], y + d[1]); } }); segar();
  });
  misi('titik', {satu: k => k.p !== k.q, dua: k => k.p && k.q});

  /* ---------- 3. garis kedua yang koefisiennya diubah ---------- */
  buat('dua-garis', isi => {
    const B = {x0: -2, x1: 7, y0: -3, y1: 5}, s = bidang(isi, 360, 318, 'Garis biru tetap, garis jingga berubah mengikuti bilangannya', 460), k = kisi(s, {...B, K: 35, X: 92, Y: 196});
    const g1 = S('line', {stroke: 'var(--c)', 'stroke-width': 7, 'stroke-opacity': .55}, s), g2 = S('line', {stroke: 'var(--warn)', 'stroke-width': 3}, s), t = S('circle', {r: 7.5, fill: 'var(--ok)', stroke: 'var(--surface)', 'stroke-width': 2}, s); garis(g1, ujung(1, 2, 6, B), k);
    const per = el('<p style="text-align:center;font-size:18px;font-weight:700;margin-top:8px"></p>'), der = el('<div class="deret" style="justify-content:center;gap:12px 26px"></div>'); isi.append(per, der);
    const segar = () => {
      if(!a.nilai && !b.nilai) a.atur(1);
      const p = a.nilai, q = b.nilai, r = c.nilai, D = 2 * p - q; garis(g2, ujung(p, q, r, B), k); per.innerHTML = `<span style="color:color-mix(in srgb,var(--c) 85%,var(--ink))"><i>x</i> + 2<i>y</i> = 6</span> &nbsp;dan&nbsp; ${ruas(p, q)} = ${tulis(r)}`;
      let keadaan; if(D){ const x = (2 * r - 6 * q) / D, y = (6 * p - r) / D, f = n => tulis(n, Number.isInteger(n) ? 0 : 2), tampak = x >= B.x0 && x <= B.x1 && y >= B.y0 && y <= B.y1, bulat = [x, y].every(n => Number.isInteger(+n.toFixed(2) * 1) || Math.abs(n * 100 - Math.round(n * 100)) < 1e-9); ganti(t, {cx: k.px(x), cy: k.py(y), visibility: tampak ? 'visible' : 'hidden'}); keadaan = 'satu'; kabar(`<b>Satu penyelesaian</b>, ${bulat ? '' : 'kira-kira '}(${f(x)}; ${f(y)})${tampak ? '' : ', di luar gambar'}.`); lapor(isi, {keadaan, x, y}); }
      else { t.setAttribute('visibility', 'hidden'); const sama = 6 * p === r; keadaan = sama ? 'berimpit' : 'sejajar'; kabar(sama ? `<b>Berimpit.</b> ${p === 1 ? 'Persamaannya sama persis.' : `Persamaan kedua adalah persamaan pertama dikali ${tulis(p)}.`} Setiap titik di garis itu adalah penyelesaian.` : `<b>Sejajar.</b> Ruas kirinya ${p === 1 ? 'sama' : tulis(p) + ' kali'}, tetapi ruas kanannya tidak. Tidak ada penyelesaian.`, sama ? 'ok' : 'no'); lapor(isi, {keadaan, p}); }
    };
    const a = naikTurun('<i>x</i>', -4, 4, 1, segar, 'koefisien x'), b = naikTurun('<i>y</i>', -4, 6, -1, segar, 'koefisien y'), c = naikTurun('Kanan', -12, 18, 3, segar, 'ruas kanan'); der.append(a, b, c); const kabar = kotak(isi); segar();
  });
  misi('dua-garis', {titik: k => k.keadaan === 'satu' && k.x === 2 && k.y === 2, sejajar: k => k.keadaan === 'sejajar', berimpit: k => k.keadaan === 'berimpit' && k.p !== 1});

  /* ---------- 4. melon di timbangan ditukar jeruk yang senilai ---------- */
  buat('timbang', isi => {
    const s = bidang(isi, 360, 210, 'Timbangan setimbang. Kiri buah, kanan anak timbangan', 480);
    S('path', {d: 'M150 196h60M180 196V60', stroke: 'var(--ink)', 'stroke-width': 6, 'stroke-linecap': 'round', fill: 'none'}, s); S('path', {d: 'M70 60H290', stroke: 'var(--ink)', 'stroke-width': 6, 'stroke-linecap': 'round'}, s); S('circle', {cx: 180, cy: 60, r: 7, fill: 'var(--c)'}, s);
    for(const x of [84, 276]){ S('path', {d: `M${x} 60L${x - 62} 150M${x} 60L${x + 62} 150`, stroke: 'var(--muted)', 'stroke-width': 1.8}, s); S('path', {d: `M${x - 70} 150h140q-8 16 -28 16h-84q-20 0 -28 -16z`, fill: 'var(--line-2)', stroke: 'var(--ink)', 'stroke-width': 1.8}, s); }
    const kiri = S('g', {}, s), kanan = S('g', {}, s);
    const jeruk = (x, y) => { S('circle', {cx: x, cy: y, r: 11, fill: 'color-mix(in srgb,#f08a24 82%,var(--surface))', stroke: 'var(--ink)', 'stroke-width': 1.4}, kiri); S('path', {d: `M${x} ${y - 11}q5 -6 8 -3`, stroke: 'var(--ok)', 'stroke-width': 3, fill: 'none', 'stroke-linecap': 'round'}, kiri); };
    const melon = (x, y) => { S('circle', {cx: x, cy: y, r: 25, fill: 'color-mix(in srgb,#8fbf5a 80%,var(--surface))', stroke: 'var(--ink)', 'stroke-width': 1.6}, kiri); for(const d of [-13, 0, 13]) S('path', {d: `M${x} ${y - 25}Q${x + d * 1.7} ${y} ${x} ${y + 25}`, stroke: 'color-mix(in srgb,#3f7a2c 70%,var(--surface))', 'stroke-width': 1.8, fill: 'none'}, kiri); };
    const anak = g => { kanan.replaceChildren(); S('path', {d: 'M246 150l7 -42h46l7 42z', fill: 'color-mix(in srgb,var(--muted) 45%,var(--surface))', stroke: 'var(--ink)', 'stroke-width': 1.6}, kanan); S('text', {x: 276, y: 135, 'text-anchor': 'middle', 'font-size': 14, 'font-weight': 700, fill: 'var(--ink)'}, kanan, g); };
    const TAHAP = [
      {g: () => { melon(56, 125); [100, 124].forEach(x => jeruk(x, 139)); jeruk(112, 118); }, k: '1.600 g', e: '<i>m</i> + 3<i>j</i> = 1.600', t: 'Ada dua macam buah, jadi berat jeruk belum bisa dihitung. Padahal kita tahu 1 melon seberat 5 jeruk.', b: 'Ganti melon dengan 5 jeruk'},
      {g: () => { [39, 63, 87, 111, 129].slice(0, 4).forEach(x => jeruk(x + 3, 139)); [54, 78, 102].forEach(x => jeruk(x, 118)); jeruk(78, 97); }, k: '1.600 g', e: '5<i>j</i> + 3<i>j</i> = 1.600', t: '<b>Tetap setimbang</b>, karena penggantinya sama berat. Sekarang isinya hanya jeruk: 8 buah.', b: 'Bagi delapan'},
      {g: () => jeruk(84, 139), k: '200 g', e: '<i>j</i> = 200', t: 'Satu jeruk 200 g. Tinggal melonnya.', b: 'Tukar lagi menjadi melon'},
      {g: () => melon(84, 125), k: '1.000 g', e: '<i>m</i> = 5 × 200 = 1.000', t: '<b>Selesai.</b> Melon 1.000 g dan jeruk 200 g. Periksa: 1.000 + 3 × 200 = 1.600.', b: 'Ulangi'}];
    const per = el('<p style="text-align:center;font-size:19px;font-weight:700;margin-top:6px"></p>'), der = el('<div class="deret" style="justify-content:center"><button type="button" class="btn primary sm"></button></div>'); isi.append(per, der); const kabar = kotak(isi); let i = 0;
    const segar = () => { const x = TAHAP[i]; kiri.replaceChildren(); x.g(); anak(x.k); per.innerHTML = x.e; der.firstChild.textContent = x.b; kabar(x.t, i === 3 ? 'ok' : ''); lapor(isi, {i}); }; der.firstChild.onclick = () => { i = (i + 1) % 4; segar(); }; segar();
  });
  misi('timbang', {ganti: k => k.i >= 1, selesai: k => k.i === 3});

  /* ---------- 5. dua persamaan dikali, lalu dijumlah atau dikurang ---------- */
  buat('eliminasi', isi => {
    const SOAL = [[[2, 3, 31], [2, 5, 41]], [[3, 2, 19], [1, -2, 1]], [[2, 3, 16], [5, 2, 18]]]; let n = 0, op = 1, m = [1, 1];
    const atas = el('<div class="deret" style="margin-top:0"></div>'); atas.appendChild(segmen('Sistem persamaan', ['Dua struk', 'Beda tanda', 'Belum sama'], i => { n = i; m.fill(1); A.atur(1); B.atur(1); op = i === 1 ? -1 : 1; O.pilih(op < 0 ? 1 : 0); segar(); })); isi.appendChild(atas);
    const t = el('<div style="margin-top:14px;font-size:19px;font-weight:700;font-variant-numeric:tabular-nums"></div>'), der = el('<div class="deret" style="gap:12px 24px"></div>'); isi.append(t, der);
    const A = naikTurun('Atas ×', 1, 6, 1, () => { m[0] = A.nilai; segar(); }, 'pengali persamaan atas'), B = naikTurun('Bawah ×', 1, 6, 1, () => { m[1] = B.nilai; segar(); }, 'pengali persamaan bawah'); const O = segmen('Operasi', ['Jumlahkan', 'Kurangkan'], i => { op = i ? -1 : 1; segar(); }); der.append(A, B, O); const kabar = kotak(isi);
    const sel = (k, h, awal, nol) => `<span style="text-align:right${nol ? ';color:var(--muted);text-decoration:line-through' : ''}">${k || nol ? suku(k || 1, h, awal).trim() || '' : ''}</span>`;
    const baris = ([a, b, c], tebal) => `${a ? sel(a, 'x', true) : `<span style="text-align:right;color:var(--muted)">${tebal ? '0' : ''}</span>`}${b ? sel(b, 'y', !a && !tebal) : `<span style="text-align:right;color:var(--muted)">${tebal ? '+ 0' : ''}</span>`}<span>=</span><span style="text-align:right">${tulis(c)}</span>`;
    const segar = () => {
      const [p, q] = SOAL[n], P = p.map(v => v * m[0]), Q = q.map(v => v * m[1]), R = P.map((v, i) => v + op * Q[i]), hx = !R[0] && R[1], hy = !R[1] && R[0];
      t.innerHTML = `<div style="display:grid;grid-template-columns:auto auto auto auto;gap:8px 12px;justify-content:center;align-items:baseline">${baris(P)}${baris(Q)}<span style="grid-column:1/-1;border-top:2px solid var(--ink);text-align:right;font-size:14px;color:var(--muted);line-height:1.6">${op < 0 ? 'atas − bawah' : 'atas + bawah'}</span>${baris(R, true)}</div>`;
      const h = hx ? 'y' : 'x', nil = hx ? R[2] / R[1] : hy ? R[2] / R[0] : 0;
      kabar(hx || hy ? `<b><i>${hx ? 'x' : 'y'}</i> hilang.</b> Tersisa ${ruas(R[0], R[1])} = ${tulis(R[2])}, jadi <i>${h}</i> = ${tulis(nil)}.` : 'Kedua huruf masih ada. Ubah pengalinya atau operasinya.', hx || hy ? 'ok' : ''); lapor(isi, {n, hx, hy, op});
    }; segar();   // operasi awalnya sengaja yang belum menghilangkan apa pun
  });
  misi('eliminasi', {kurang: k => k.n === 0 && (k.hx || k.hy), tambah: k => k.n === 1 && (k.hx || k.hy), kali: k => k.n === 2 && (k.hx || k.hy)});

  /* ---------- 6. pengali yang menghapus semua penyebut ---------- */
  buat('penyebut', isi => {
    const fpb = (a, b) => b ? fpb(b, a % b) : a, pecahan = (a, b, h) => { const g = fpb(a, b), p = a / g, q = b / g; return q === 1 ? `${p === 1 ? '' : p}<i>${h}</i>` : `<span style="display:inline-grid;text-align:center;vertical-align:middle;line-height:1.15;margin:0 3px"><span style="border-bottom:2px solid var(--ink);padding:0 5px">${p === 1 ? '' : p}<i>${h}</i></span><span>${q}</span></span>`; };
    const per = el('<p style="text-align:center;font-size:24px;font-weight:700;min-height:66px;display:flex;align-items:center;justify-content:center;gap:9px"></p>'); isi.appendChild(per); const kot = el('<div class="geser"></div>'), g = geser('Kedua ruas dikali', 1, 24, 1, 2), r = g.querySelector('input'); kot.appendChild(g); isi.appendChild(kot); const kabar = kotak(isi);
    const segar = () => { const k = +r.value, a = k % 4 === 0, b = k % 6 === 0; g.querySelector('output').textContent = k; per.innerHTML = `<span>${pecahan(k, 4, 'x')}</span><span>+</span><span>${pecahan(k, 6, 'y')}</span><span>= ${tulis(4 * k)}</span>`;
      kabar(a && b ? `<b>Bersih.</b> ${k === 12 ? 'Dan 12 adalah pengali terkecil: KPK dari 4 dan 6.' : 'Tetapi ada pengali yang lebih kecil.'}` : a ? 'Suku <i>x</i> sudah bulat, suku <i>y</i> belum.' : b ? 'Suku <i>y</i> sudah bulat, suku <i>x</i> belum.' : 'Keduanya masih pecahan.', a && b ? 'ok' : ''); lapor(isi, {k}); }; r.oninput = segar; segar();
  });
  misi('penyebut', {satu: k => (k.k % 4 === 0) !== (k.k % 6 === 0), kecil: k => k.k === 12});

  /* ---------- 7. 15 perahu untuk 74 orang ---------- */
  buat('perahu', isi => {
    const s = bidang(isi, 360, 176, 'Lima belas perahu, sebagian kecil dan sebagian besar', 520), g = S('g', {}, s); S('rect', {x: 0, y: 0, width: 360, height: 176, rx: 12, fill: 'color-mix(in srgb,#4aa3d8 18%,var(--surface))'}, s); s.appendChild(g);
    const kot = el('<div class="geser"></div>'), gs = geser('Perahu yang ditukar menjadi besar', 0, 15, 1, 3), r = gs.querySelector('input'); kot.appendChild(gs); isi.appendChild(kot);
    const nilai = el('<div class="angka"><div>Perahu kecil (4 orang)<b data-a></b></div><div>Perahu besar (6 orang)<b data-b></b></div><div>Tempat duduk<b data-c></b></div></div>'); isi.appendChild(nilai); const kabar = kotak(isi);
    const segar = () => { const b = +r.value, a = 15 - b, n = 4 * a + 6 * b; gs.querySelector('output').textContent = b; g.replaceChildren();
      for(let i = 0; i < 15; i++){ const x = 38 + i % 5 * 71, y = 36 + Math.floor(i / 5) * 55, besar = i < b, w = besar ? 31 : 22, o = besar ? 6 : 4; for(let j = 0; j < o; j++) S('circle', {cx: x + (j - (o - 1) / 2) * 9, cy: y - 5, r: 4, fill: 'var(--ink)'}, g); S('path', {d: `M${x - w} ${y}h${2 * w}q-5 14 -14 14h${-2 * w + 28}q-9 0 -14 -14z`, fill: besar ? 'var(--warn)' : 'var(--c)', stroke: 'var(--ink)', 'stroke-width': 1.4, 'stroke-linejoin': 'round'}, g); }
      nilai.querySelector('[data-a]').textContent = a; nilai.querySelector('[data-b]').textContent = b; nilai.querySelector('[data-c]').textContent = n;
      kabar(n === 74 ? '<b>Pas 74 orang.</b> Delapan perahu kecil dan tujuh perahu besar.' : n < 74 ? `Masih kurang ${74 - n} tempat duduk. Setiap perahu kecil yang ditukar menambah 2 tempat.` : `Kelebihan ${n - 74} tempat duduk.`, n === 74 ? 'ok' : ''); lapor(isi, {b}); }; r.oninput = segar; segar();
  });
  misi('perahu', {kecil: k => k.b === 0, pas: k => k.b === 7});

  /* ---------- 8. dua angka yang ditukar tempatnya ---------- */
  buat('tukar', isi => {
    const s = bidang(isi, 360, 150, 'Bilangan dua angka dan bilangan setelah angkanya ditukar', 460), K = {};
    const kartu = (x, w, k) => { S('rect', {x, y: 34, width: 52, height: 68, rx: 10, fill: `color-mix(in srgb,${w} 22%,var(--surface))`, stroke: w, 'stroke-width': 2.4}, s); K[k] = S('text', {x: x + 26, y: 81, 'text-anchor': 'middle', 'font-size': 36, 'font-weight': 800, fill: 'var(--ink)'}, s); };
    kartu(24, 'var(--c)', 'a'); kartu(82, 'var(--warn)', 'b'); kartu(226, 'var(--warn)', 'c'); kartu(284, 'var(--c)', 'd'); S('path', {d: 'M150 68h56m-12 -9l12 9l-12 9', stroke: 'var(--ink)', 'stroke-width': 2.4, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round'}, s);
    S('text', {x: 79, y: 22, 'text-anchor': 'middle', 'font-size': 13.5, 'font-weight': 700, fill: 'var(--muted)'}, s, 'semula'); S('text', {x: 281, y: 22, 'text-anchor': 'middle', 'font-size': 13.5, 'font-weight': 700, fill: 'var(--muted)'}, s, 'ditukar'); K.e = S('text', {x: 79, y: 126, 'text-anchor': 'middle', 'font-size': 14, fill: 'var(--ink)'}, s); K.f = S('text', {x: 281, y: 126, 'text-anchor': 'middle', 'font-size': 14, fill: 'var(--ink)'}, s);
    const kot = el('<div class="geser"></div>'), gp = geser('Angka puluhan', 1, 9, 1, 5), gs = geser('Angka satuan', 1, 9, 1, 3); kot.append(gp, gs); isi.appendChild(kot); const kabar = kotak(isi);
    const segar = () => { const p = +gp.querySelector('input').value, q = +gs.querySelector('input').value, d = 9 * (p - q); gp.querySelector('output').textContent = p; gs.querySelector('output').textContent = q; K.a.textContent = K.d.textContent = p; K.b.textContent = K.c.textContent = q; K.e.textContent = `10 × ${p} + ${q}`; K.f.textContent = `10 × ${q} + ${p}`;
      kabar(`${10 * p + q} − ${10 * q + p} = <b>${tulis(d)}</b>, yaitu 9 × ${p - q < 0 ? `(${tulis(p - q)})` : p - q}. Jumlah angkanya ${p + q}.`); lapor(isi, {p, q}); }; kot.oninput = segar; segar();
  });
  misi('tukar', {enam: k => 9 * (k.p - k.q) === 36, teka: k => k.p === 7 && k.q === 2});
})();
