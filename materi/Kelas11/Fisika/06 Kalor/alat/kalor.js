/* Alat bab Kalor. Bendanya render Blender, adegannya di contoh/blender/adegan_f11_kalor.py.
   Pelajaran 1-4: sentuh, skala, skalamu, pemanas, joule.
   Warna: jingga benda panas dan kalor, biru benda dingin, ungu suhu akhir, hijau pertambahan ukuran. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, panahTepi} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', AIR = '#4fa6d8';
  const r1 = v => +v.toFixed(1), batas = (v, a, b) => Math.max(a, Math.min(b, v)), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); }, kurung = v => v < 0 ? `(${desimal(v)})` : desimal(v), kira = (v, maks = 2) => Math.abs(v - +v.toFixed(maks)) < 1e-9 ? '=' : '≈';
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle', w = SAMAR) => teks(x, y, t, warna(w, `font-size:13px;font-weight:600;text-anchor:${a}`));
  // angka dan satuannya, juga hitungan pendek, pindah baris bersama-sama
  const rapat = t => t.replace(/ ([=≈+−×:]) /g, '\u00a0$1\u00a0').replace(/(\d) (°C|°F|K|J|kJ|W|kg|g|cm|mm|m|menit|detik)(?![\wÀ-ÿ])/g, '$1\u00a0$2');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el(`<div class="deret">${T.map(([t, , utama]) => `<button type="button" class="btn sm${utama ? ' primary' : ''}">${t}</button>`).join('')}</div>`); isi.appendChild(d); T.forEach(([, fn], i) => { d.children[i].onclick = fn; }); return [...d.children]; };
  const gambar = (n, x, y, w, h, a = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  // kotak ke-k dari lembar gambar berisi beberapa kotak u × v yang berjajar
  const potong = (n, banyak, k, u, v, x, y, w, a = '') => `<svg x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(w * v / u)}" viewBox="${k * u} 0 ${u} ${v}" ${a}><image href="${GAMBAR}${n}.webp" width="${u * banyak}" height="${v}"/></svg>`;
  // grafik kecil: garis bantu, angka sumbu, dan fungsi X, Y untuk menaruh titiknya. tx dan ty = [awal, akhir, jarak angka]
  const grafik = (x, y, w, h, tx, ty, nx, ny, fx = v => desimal(v), fy = v => desimal(v)) => {
    const X = v => r1(x + (v - tx[0]) / (tx[1] - tx[0]) * w), Y = v => r1(y + h - (v - ty[0]) / (ty[1] - ty[0]) * h); let o = '';
    for(let v = ty[0]; v <= ty[1] + 1e-9; v += ty[2]) o += `<path d="M${x} ${Y(v)}h${w}" stroke="var(--line)"/>` + kecil(x - 7, Y(v) + 4.5, fy(v), 'end');
    for(let v = tx[0]; v <= tx[1] + 1e-9; v += tx[2]) o += kecil(X(v), y + h + 17, fx(v));
    return {X, Y, o: o + `<path d="M${x} ${y}V${y + h}H${x + w}" fill="none" stroke="var(--ink)" stroke-width="1.6"/>` + kecil(4, y - 11, ny, 'start') + kecil(x + w, y + h + 33, nx, 'end')};
  };
  const jalur = (g, P, w, a = '') => P.length > 1 ? `<path d="M${P.map(([p, q]) => g.X(p) + ' ' + g.Y(q)).join('L')}" fill="none" stroke="${w}" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round" ${a}/>` : '';
  const bulat = (x, y, w, r = 5) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  // warna benda dari dingin (0) sampai panas (1): biru, ungu, jingga
  const W = [[54, 124, 214], [140, 98, 200], [240, 140, 48]], rupa = (t, gelap = 1) => { t = batas(t, 0, 1) * 2; const i = Math.min(1, Math.floor(t)), f = t - i; return `rgb(${W[i].map((v, j) => Math.round((v + (W[i + 1][j] - v) * f) * gelap)).join(',')})`; };
  // gerak terus-menerus selama alatnya tampak di layar; satu gambar diam kalau siswa memilih mengurangi gerak
  const hidup = (s, fn) => { let n = 0, awal; if(matchMedia('(prefers-reduced-motion: reduce)').matches) return fn(.3); const detak = kini => { awal ??= kini; fn((kini - awal) / 1000); n = requestAnimationFrame(detak); }; new IntersectionObserver(([e]) => { cancelAnimationFrame(n); if(e.isIntersecting) n = requestAnimationFrame(detak); }).observe(s); };

  /* ---------- 1. dua balok yang disentuhkan ---------- */
  buat('sentuh', isi => {
    const s = bidang(isi, 284, 'Dua balok logam dengan partikel yang bergetar, dan grafik suhu keduanya terhadap waktu. Angkanya ada di bawah gambar.'), k = kendali(isi);
    const a = geser(k, 'Suhu awal A', [0, 100, 5, 80], v => v + ' °C', ulang), b = geser(k, 'Suhu awal B', [0, 100, 5, 20], v => v + ' °C', ulang), g = grafik(44, 168, 300, 78, [0, 10, 5], [0, 100, 50], 'waktu (menit)', 'suhu (°C)');
    const LAMA = 10, TAU = 1.9, suhu = t => { const m = (a.v + b.v) / 2, e = (Math.exp(-t / TAU) - Math.exp(-LAMA / TAU)) / (1 - Math.exp(-LAMA / TAU)); return [m + (a.v - m) * e, m + (b.v - m) * e]; }; let t = 0, rapatkan = 0, detik = .3, henti = () => {}, jalan = false;
    s.innerHTML = `<defs><radialGradient id="kilau-sentuh" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset=".45" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity=".28"/></radialGradient></defs>${g.o}<g class="balok"></g><g class="atas"></g>`;
    const [balok, atas] = s.querySelectorAll('g'); balok.innerHTML = [0, 1].map(() => `<g><rect y="34" width="112" height="92" rx="9" stroke-width="2.5"/>${[...Array(20)].map(() => '<circle r="7.4"/><circle r="7.4" fill="url(#kilau-sentuh)"/>').join('')}</g>`).join(''); const B = [...balok.children];
    deret(isi, ['Sentuhkan', sentuhkan, 1], ['Pisahkan', ulang]); const angka = hasil(isi, ['Suhu A', 'Suhu B', 'Selisih']), kata = kabar(isi);
    const letak = i => i ? 212 - 32 * rapatkan : 36 + 32 * rapatkan;
    function getar(q){ detik = q; const T = suhu(t); B.forEach((e, i) => { const x0 = letak(i), kuat = .55 + 3.3 * Math.sqrt(T[i] / 100), C = e.children; e.firstChild.setAttribute('x', r1(x0)); for(let n = 0; n < 20; n++){ const f = 1.7 * n + 5 * i, x = r1(x0 + 16 + 20 * (n % 5) + kuat * Math.sin(17 * q + f) * Math.cos(5.3 * q + 2 * f)), y = r1(46.5 + 22.4 * Math.floor(n / 5) + kuat * Math.cos(19 * q + 1.3 * f)); for(const c of [C[2 * n + 1], C[2 * n + 2]]){ c.setAttribute('cx', x); c.setAttribute('cy', y); } } }); }
    function segar(){
      const T = suhu(t), beda = a.v - b.v, w = beda ? beda > 0 ? [J, D] : [D, J] : [U, U], d = T[0] - T[1], P = [0, 1].map(i => [...Array(41)].map((_, n) => t * n / 40).map(x => [x, suhu(x)[i]]));
      B.forEach((e, i) => { const c = rupa(T[i] / 100); e.firstChild.setAttribute('fill', c.replace(')', ',.2)').replace('rgb', 'rgba')); e.firstChild.setAttribute('stroke', c); e.querySelectorAll('circle:not([fill^=url])').forEach(p => p.setAttribute('fill', c)); });
      let o = teks(letak(0) + 56, 24, 'A') + teks(letak(1) + 56, 24, 'B');
      if(rapatkan === 1 && Math.abs(d) > .6){ const p = 26 + Math.abs(d) * .16, y = 80; o += panahTepi(180 - Math.sign(d) * p, y, 180 + Math.sign(d) * p, y, J, 5 + Math.abs(d) * .06) + teks(180, y - 17, 'kalor'); }
      o += (beda ? jalur(g, P[0], w[0]) + jalur(g, P[1], w[1]) + bulat(g.X(t), g.Y(T[0]), w[0]) + bulat(g.X(t), g.Y(T[1]), w[1]) : jalur(g, P[0], U) + bulat(g.X(t), g.Y(T[0]), U));
      if(Math.abs(d) > 14 || !beda) o += beda ? [0, 1].map(i => teks(t > 8 ? 334 : g.X(t) + 13, g.Y(T[i]) + 5, i ? 'B' : 'A', warna(w[i]))).join('') : teks(g.X(t) + (t > 8 ? 0 : 22), g.Y(T[0]) - 9, 'A, B', warna(U));
      atas.innerHTML = o; getar(detik); angka(desimal(T[0], 0) + ' °C', desimal(T[1], 0) + ' °C', desimal(Math.abs(d), 0) + ' °C'); const dari = beda > 0 ? ['A', 'B'] : ['B', 'A'];
      if(!rapatkan) kata(beda ? `Partikel ${dari[0]} bergetar lebih kuat, jadi suhunya lebih tinggi. Tekan <b>Sentuhkan</b>.` : 'Getaran partikelnya sama kuat. Tekan <b>Sentuhkan</b>.');
      else if(!beda) kata('Suhunya sudah sama, jadi <b>tidak ada kalor yang mengalir</b>.', 'ok'); else if(t < LAMA) kata(`Kalor mengalir dari ${dari[0]} ke ${dari[1]}, dari yang panas ke yang dingin.`);
      else kata(`Keduanya ${desimal(T[0])} °C, dan kalor berhenti mengalir. Inilah <b>kesetimbangan termal</b>.`, 'ok');
    }
    function sentuhkan(){ if(jalan) return; t = rapatkan = 0; jalan = true; henti = gerakkan(5.4, q => { rapatkan = Math.min(1, q / .4); t = batas((q - .4) / 5 * LAMA, 0, LAMA); segar(); }, () => { jalan = false; lapor(isi, {beda: a.v - b.v}); }); }
    function ulang(){ henti(); jalan = false; t = rapatkan = 0; segar(); }
    segar(); hidup(s, getar);
  });
  misi('sentuh', {kanan: k => k.beda > 0, kiri: k => k.beda < 0, diam: k => k.beda === 0});

  /* ---------- 2. empat termometer di benda yang sama, lalu skala buatan sendiri ---------- */
  // papan termometer 82 x 250: pipa di x + 22, pusat bola cairan di y + 226. Garis = [[tinggi dari y, angka, warna], …]; yang berwarna diberi garis putus sampai ke angkanya
  const papan = (x, y, nama, isiCair, garis, w = '#d8362b') => `${gambar('termometer', x, y, 82, 250)}<path d="M${x + 22} ${y + 226}V${r1(y + isiCair)}" stroke="${w}" stroke-width="6.5" stroke-linecap="round"/><circle cx="${x + 22}" cy="${y + 226}" r="8.6" fill="${w}"/>${garis.map(([v, t, c]) => `<path d="${c ? `M${x - 6} ${r1(y + v)}h44` : `M${x + 32} ${r1(y + v)}h5`}" stroke="${c || '#4a5262'}" stroke-width="1.8" ${c ? 'stroke-dasharray="5 3"' : ''}/><text x="${x + 42}" y="${r1(y + v + 4.6)}" font-size="13" font-weight="${c ? 700 : 600}" fill="${c ? c === D ? '#1f4fc4' : '#a85a00' : '#2b2f38'}">${t}</text>`).join('')}<text x="${x + 54}" y="${y + 28}" font-size="14" font-weight="700" text-anchor="middle" fill="#2b2f38">${nama}</text>`;
  buat('skala', isi => {
    const s = bidang(isi, 256, 'Empat termometer berskala Celsius, Reamur, Fahrenheit, dan Kelvin di benda yang sama. Permukaan cairannya sama tinggi, angkanya berbeda.'), k = kendali(isi), Y = c => 206 - (c + 40) * .66;
    const S = [['°C', c => c], ['°R', c => .8 * c], ['°F', c => 1.8 * c + 32], ['K', c => c + 273]];
    const g = geser(k, 'Suhu benda', [-40, 200, 1, 25], v => desimal(v) + ' °C', segar), angka = hasil(isi, ['Celsius', 'Reamur', 'Fahrenheit', 'Kelvin']), kata = kabar(isi);
    function segar(){
      const c = g.v; s.innerHTML = S.map(([n, f], i) => papan(6 + 89 * i, 3, n, Y(c), [-40, 0, 50, 100, 150, 200].map(v => [Y(v), tulis(f(v)), v === 0 ? D : v === 100 ? J : '']))).join('');
      const n = S.map(([, f]) => f(c)); angka(...n.map((v, i) => desimal(v, 1) + '\u00a0' + S[i][0]));
      kata(c === -40 ? 'Di sini Celsius dan Fahrenheit menunjukkan <b>angka yang sama</b>.' : c === 160 ? 'Di sini angka Fahrenheit tepat <b>dua kali</b> angka Celsius.' : c === 177 ? 'Inilah suhu 350 °F di resep tadi.' : c === 0 ? '<b>Es melebur.</b> Angkanya 0 °C, 0 °R, 32 °F, dan 273 K.' : c === 100 ? '<b>Air mendidih.</b> Angkanya 100 °C, 80 °R, 212 °F, dan 373 K.' : 'Angka yang sebaris menunjukkan suhu yang sama. Biru: <b>es melebur</b>. Jingga: <b>air mendidih</b>.', [-40, 0, 100, 160, 177].includes(c) ? 'ok' : ''); lapor(isi, {c});
    }
    segar();
  });
  misi('skala', {tetap: k => k.c === 100, kue: k => k.c === 177, dobel: k => k.c === 160, sama: k => k.c === -40});

  buat('skalamu', isi => {
    const s = bidang(isi, 256, 'Termometer Celsius dan termometer berskala buatanmu, berdampingan. Garis es melebur dan air mendidihnya sama tinggi.'), k = kendali(isi), Y = p => 196 - 150 * p;
    const a = geser(k, 'Angkamu saat es melebur', [-50, 50, 1, 10], v => desimal(v) + '°', segar), b = geser(k, 'Angkamu saat air mendidih', [60, 250, 1, 90], v => desimal(v) + '°', segar), c = geser(k, 'Suhu benda', [0, 100, 5, 50], v => v + ' °C', segar), angka = hasil(isi, ['Bagian yang dilalui', 'Di skalamu']), kata = kabar(isi);
    function segar(){
      const p = c.v / 100, x = a.v + p * (b.v - a.v), T = [[0, D], [.25], [.5], [.75], [1, J]]; let o = '';
      o += papan(84, 3, '°C', Y(p), T.map(([t, w]) => [Y(t), tulis(100 * t), w])) + papan(244, 3, 'kamu', Y(p), T.map(([t, w]) => [Y(t), desimal(a.v + t * (b.v - a.v), 1), w]));
      o += [[0, D, 'es', 'melebur'], [1, J, 'air', 'mendidih']].map(([t, w, n, m]) => `<path d="M6 ${3 + Y(t)}H78M170 ${3 + Y(t)}H238" stroke="${w}" stroke-width="1.8" stroke-dasharray="5 3"/>` + kecil(6, 3 + Y(t) - 22, n, 'start', w) + kecil(6, 3 + Y(t) - 7, m, 'start', w)).join('');
      if(p) o += `<path d="M204 ${3 + Y(0)}V${r1(3 + Y(p))}" stroke="${U}" stroke-width="7" stroke-linecap="butt"/>`;
      o += teks(204, 3 + Y(p) - 9, tulis(100 * p) + '%', warna(U));
      s.innerHTML = o; angka(tulis(100 * p) + '%', desimal(x, 2) + '°');
      kata(`Angkamu: ${desimal(a.v)} + ${desimal(p)} × (${desimal(b.v)} − ${kurung(a.v)}) = <b>${desimal(x)}</b>`); lapor(isi, {a: a.v, b: b.v, c: c.v, x});
    }
    segar();
  });
  misi('skalamu', {seperempat: k => k.c === 25, fahrenheit: k => k.a === 32 && k.b === 212, nol: k => Math.abs(k.x) < 1e-9 && k.c > 0});

  /* ---------- 3. dua pelat pemanas yang sama ---------- */
  const BAHAN = [['Air', 4200], ['Kayu', 1760], ['Aluminium', 900], ['Kaca', 840], ['Besi', 450], ['Tembaga', 390], ['Perak', 230]];
  buat('pemanas', isi => {
    const s = bidang(isi, 312, 'Dua pelat pemanas 500 watt, masing-masing memanaskan satu bahan, dan grafik suhunya terhadap waktu. Angkanya ada di bawah gambar.'), k = kendali(isi), g = grafik(44, 190, 300, 84, [0, 60, 20], [0, 160, 40], 'waktu (detik)', 'suhu (°C)');
    const P = ['kiri', 'kanan'].map((n, i) => ({n, b: geser(k, `Bahan ${n}`, [0, 6, 1, i ? 0 : 4], v => BAHAN[v][0], ulang), m: geser(k, `Massa ${n}`, [1, 4, .5, 1], v => desimal(v) + ' kg', ulang)}));
    let t = 0, henti = () => {}; deret(isi, ['Panaskan 60 detik', () => { henti(); t = 0; henti = gerakkan(3, q => { t = q * 20; segar(); }, () => lapor(isi, {jadi: 1, C: P.map(C), sama: P[0].b.v === P[1].b.v})); }, 1], ['Ulangi', ulang]);
    const angka = hasil(isi, ['Kapasitas kiri', 'Kapasitas kanan', 'Suhu kiri naik', 'Suhu kanan naik']), kata = kabar(isi), C = p => BAHAN[p.b.v][1] * p.m.v, naik = p => 500 * t / C(p), w = [J, U];
    function segar(){
      let o = g.o; P.forEach((p, i) => { const x = 92 + 176 * i, u = 64 * Math.cbrt(p.m.v); o += gambar('pemanas', x - 65, 96, 130, 46) + potong('bahan', 7, p.b.v, 60, 60, x - u / 2, 102 - u * .945, u); if(t && t < 60) o += [-22, 0, 22].map(d => panahTepi(x + d, 100, x + d, 80, J, 4)).join(''); o += teks(x, 156, `${BAHAN[p.b.v][0]} ${desimal(p.m.v)} kg`, warna(w[i])); });
      P.forEach((p, i) => { o += jalur(g, [[0, 25], [t, 25 + naik(p)]], w[i], i ? 'stroke-dasharray="9 7"' : '') + bulat(g.X(t), g.Y(25 + naik(p)), w[i]); }); s.innerHTML = o;
      angka(tulis(C(P[0])) + ' J/°C', tulis(C(P[1])) + ' J/°C', desimal(naik(P[0]), 1) + ' °C', desimal(naik(P[1]), 1) + ' °C'); const [c, d] = P.map(C), beda = c - d;
      if(t < 60) kata(t ? 'Kedua pelat memberi 500 J setiap detik.' : 'Kedua pelat sama-sama 500 W. Mana yang lebih cepat panas?'); else kata(beda ? `Kalor yang masuk sama, 30.000 J. Yang ${beda < 0 ? 'kiri' : 'kanan'} naik ${desimal(Math.max(c, d) / Math.min(c, d), 1)} kali lebih banyak karena kapasitas kalornya lebih kecil.` : 'Kapasitas kalornya sama, jadi kenaikan suhunya <b>sama</b>.', beda ? '' : 'ok');
    }
    function ulang(){ henti(); t = 0; segar(); }
    segar();
  });
  misi('pemanas', {dua: k => k.jadi && Math.abs(Math.max(...k.C) / Math.min(...k.C) - 2) < 1e-9, imbang: k => k.jadi && !k.sama && k.C[0] === k.C[1], kapas: k => k.jadi && k.C.includes(1800)});

  /* ---------- 4. alat Joule ---------- */
  buat('joule', isi => {
    const s = bidang(isi, 236, 'Dua beban turun dan memutar kincir di dalam bejana berisi air. Kenaikan suhu airnya tertulis di bawah gambar.'), k = kendali(isi);
    const m = geser(k, 'Massa kedua beban', [2, 26, 1, 10], v => v + ' kg', ulang), h = geser(k, 'Tinggi jatuh', [.4, 2, .1, 1], v => desimal(v) + ' m', ulang), a = geser(k, 'Massa air', [.5, 6, .5, 3], v => desimal(v) + ' kg', ulang);
    let n = 0, turun = 0, putar = 0, henti = () => {}; deret(isi, ['Jatuhkan 1 kali', () => jatuh(1), 1], ['5 kali', () => jatuh(5)], ['Ulangi', ulang]); const angka = hasil(isi, ['Usaha sekali jatuh', 'Sudah jatuh', 'Suhu air naik']), kata = kabar(isi), W = () => m.v * 10 * h.v, naik = x => x * W() / (a.v * 4200);
    function segar(){
      const u = 26 + 22 * Math.cbrt(m.v / 26), y0 = 62, yb = y0 + 118 * turun * h.v / 2, air = 222 - 40 - 50 * a.v / 6; const basah = a => `<rect x="124.5" y="${r1(air)}" width="111" height="${r1(213.5 - air)}" fill="${AIR}" fill-opacity="${a}"/>`; let o = basah(.45);
      o += [-1, 1].map(q => { const x = 180 + q * 115, xt = x + q * 13.5; return `<path d="M${180 + q * 12} ${52 + 12 * turun}L${x} 40.5A13.5 13.5 0 0 ${q > 0 ? 1 : 0} ${xt} 54V${r1(yb + 3)}" fill="none" stroke="#a98a55" stroke-width="2.4"/>${gambar('beban', xt - u / 2, yb, u, u * 1.15)}`; }).join('');
      o += potong('kincir', 8, Math.floor(putar * 8) % 8, 100, 90, 130, 124, 100) + basah(.3) + gambar('alat-joule', 0, 3, 360, 230);
      s.innerHTML = o; const T = naik(n); angka(tulis(W()) + ' J', n + ' kali', desimal(T, 2) + ' °C');
      kata(n ? `${n} × ${tulis(W())} J = ${tulis(n * W())} J, dan 1 °C butuh ${desimal(a.v)} × 4.200 = ${tulis(a.v * 4200)} J.` : 'Beban turun, tali memutar kincir, lalu kincir mengaduk air.', T >= 1 ? 'ok' : '');
    }
    function jatuh(x){ henti(); const n0 = n, p0 = putar; henti = gerakkan(x > 1 ? 3 : 1.6, q => { const L = x > 1 ? 3 : 1.6, f = q / L * x; turun = q >= L ? 0 : f % 1; putar = p0 + f * 3; n = n0 + Math.floor(f + 1e-9); segar(); }, () => { n = n0 + x; turun = 0; segar(); lapor(isi, {n, T: naik(n), m: m.v, h: h.v, a: a.v}); }); }
    function ulang(){ henti(); n = turun = 0; segar(); }
    segar();
  });
  misi('joule', {satu: k => k.T >= 1, hemat: k => k.T >= 1 && k.n <= 5, asli: k => k.m === 26 && Math.abs(k.h - 1.6) < 1e-9 && k.a === 6 && k.n === 20});
})();
