/* Alat bab Kalor. Bendanya render Blender, adegannya di contoh/blender/adegan_f11_kalor.py.
   Pelajaran 1-4: sentuh, skala, skalamu, pemanas, joule. Pelajaran 5-7: campur, logamx, kurva, esair.
   Pelajaran 8-10: celah, bimetal, cincin, tumpah, anomali, danau. Pelajaran 11-16: mentega, dinding, sambung, arus, pantai, pancar, wien, termos.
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
  // di laptop, empat penggeser disusun dua-dua supaya pasangannya sebaris
  const kendali = (isi, berpasangan) => { const k = el('<div class="geser"></div>'); if(berpasangan) k.style.gridTemplateColumns = 'repeat(auto-fit,minmax(min(100%,250px),1fr))'; isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el(`<div class="deret">${T.map(([t, , utama]) => `<button type="button" class="btn sm${utama ? ' primary' : ''}">${t}</button>`).join('')}</div>`); isi.appendChild(d); T.forEach(([, fn], i) => { d.children[i].onclick = fn; }); return [...d.children]; };
  const gambar = (n, x, y, w, h, a = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  // kotak ke-k dari lembar gambar berisi beberapa kotak u × v yang berjajar
  const potong = (n, banyak, k, u, v, x, y, w, a = '') => `<svg x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(w * v / u)}" viewBox="${k * u} 0 ${u} ${v}" ${a}><image href="${GAMBAR}${n}.webp" width="${u * banyak}" height="${v}"/></svg>`;
  // grafik kecil: garis bantu, angka sumbu, dan fungsi X, Y untuk menaruh titiknya. tx dan ty = [awal, akhir, jarak angka atau daftar angkanya]
  const angkaSumbu = ([a, b, j]) => Array.isArray(j) ? j : [...Array(Math.floor((b - a) / j + 1e-9) + 1)].map((_, i) => a + i * j);
  const grafik = (x, y, w, h, tx, ty, nx, ny, fx = v => desimal(v), fy = v => desimal(v)) => {
    const X = v => r1(x + (v - tx[0]) / (tx[1] - tx[0]) * w), Y = v => r1(y + h - (v - ty[0]) / (ty[1] - ty[0]) * h); let o = '';
    for(const v of angkaSumbu(ty)) o += `<path d="M${x} ${Y(v)}h${w}" stroke="var(--line)"/>` + kecil(x - 7, Y(v) + 4.5, fy(v), 'end');
    for(const v of angkaSumbu(tx)) o += kecil(X(v), y + h + 17, fx(v));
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
    const a = geser(k, 'Saat es melebur', [-50, 50, 1, 10], v => desimal(v) + '°', segar), b = geser(k, 'Saat air mendidih', [60, 250, 1, 90], v => desimal(v) + '°', segar), c = geser(k, 'Suhu benda', [0, 100, 5, 50], v => v + ' °C', segar), angka = hasil(isi, ['Bagian yang dilalui', 'Di skalamu']), kata = kabar(isi);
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
    const s = bidang(isi, 312, 'Dua pelat pemanas 500 watt, masing-masing memanaskan satu bahan, dan grafik suhunya terhadap waktu. Angkanya ada di bawah gambar.'), k = kendali(isi, true), g = grafik(44, 190, 300, 84, [0, 60, 20], [0, 160, 40], 'waktu (detik)', 'suhu (°C)');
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

  /* ---------- 5. asas Black: air panas dituang ke air dingin, lalu logam yang belum dikenal ---------- */
  buat('campur', isi => {
    const s = bidang(isi, 220, 'Air panas di tangki atas mengalir ke air dingin di bawahnya. Di sebelahnya, dua kotak yang luasnya menunjukkan kalor yang dilepas dan yang diterima. Angkanya ada di bawah gambar.'), k = kendali(isi, true);
    const m1 = geser(k, 'Massa air panas', [100, 400, 50, 200], v => v + ' g', ulang), T1 = geser(k, 'Suhu air panas', [50, 100, 5, 90], v => v + ' °C', ulang), m2 = geser(k, 'Massa air dingin', [100, 400, 50, 300], v => v + ' g', ulang), T2 = geser(k, 'Suhu air dingin', [0, 40, 5, 15], v => v + ' °C', ulang);
    let p = 0, q = 0, henti = () => {}; deret(isi, ['Campurkan', () => { henti(); p = q = 0; henti = gerakkan(3.4, t => { p = Math.min(1, t / 1.4); q = batas((t - 1.2) / 2.2, 0, 1); segar(); }, () => lapor(isi, {m: [m1.v, m2.v], T: akhir()})); }, 1], ['Ulangi', ulang]);
    const angka = hasil(isi, ['Suhu akhir', 'Air panas turun', 'Air dingin naik']), kata = kabar(isi), akhir = () => (m1.v * T1.v + m2.v * T2.v) / (m1.v + m2.v), Y = T => 196 - 1.62 * T;
    function segar(){
      const T = akhir(), a = T1.v - (T1.v - T) * q, b = T2.v + (T - T2.v) * q, kotak = (x, y, w, h, c) => h > .3 ? `<rect x="${x}" y="${r1(y)}" width="${w}" height="${r1(h)}" fill="${c}"/>` : '', h1 = 48 * m1.v / 400 * (1 - p), ha = 58 * m1.v / 800 * p, hb = 58 * m2.v / 800;
      let o = kotak(25, 80 - h1, 100, h1, rupa(T1.v / 100)) + (p && p < 1 ? `<path d="M75 105V${r1(194 - hb - ha)}" stroke="${rupa(T1.v / 100)}" stroke-width="5"/>` : '') + kotak(26, 194 - hb - ha, 98, ha, rupa(a / 100)) + kotak(26, 194 - hb, 98, hb, rupa(b / 100)) + gambar('statif', 0, 0, 150, 210) + gambar('tangki', 0, 12, 150, 96) + gambar('wadah', 10, 118, 130, 90);
      if(p < 1) o += teks(75, 72, T1.v + ' °C') + teks(75, 188, desimal(b, 0) + ' °C'); else o += teks(75, 188, q < 1 ? '…' : (kira(T, 1) === '≈' ? '≈ ' : '') + desimal(T, 1) + ' °C');
      // luas kotak = kapasitas kalor (lebar) x perubahan suhu (tinggi)
      [0, 25, 50, 75, 100].forEach(v => { o += `<path d="M194 ${r1(Y(v))}H354" stroke="var(--line)"/>` + kecil(188, Y(v) + 4.5, v, 'end'); }); o += kecil(158, 20, 'suhu (°C)', 'start'); const w1 = 74 * m1.v / 400, w2 = 74 * m2.v / 400, c = 274;
      o += `<rect x="${r1(c - w1)}" y="${r1(Y(T1.v))}" width="${r1(w1)}" height="${r1(Y(a) - Y(T1.v))}" fill="${J}" fill-opacity=".75"/><path d="M${r1(c - w1)} ${r1(Y(a))}H${c}" stroke="${J}" stroke-width="5"/><rect x="${c}" y="${r1(Y(b))}" width="${r1(w2)}" height="${r1(Y(T2.v) - Y(b))}" fill="${D}" fill-opacity=".75"/><path d="M${c} ${r1(Y(b))}h${r1(w2)}" stroke="${D}" stroke-width="5"/>`;
      if(q === 1) o += `<path d="M194 ${r1(Y(T))}H354" stroke="${U}" stroke-width="2.6"/>`; o += kecil(c - 4, 214, 'panas', 'end', J) + kecil(c + 4, 214, 'dingin', 'start', D);
      s.innerHTML = o; const Q = m1.v * 4.2 * (T1.v - T) / 1000; angka(q === 1 ? desimal(T, 1) + ' °C' : '?', q === 1 ? desimal(T1.v - T, 1) + ' °C' : '?', q === 1 ? desimal(T - T2.v, 1) + ' °C' : '?');
      if(q === 1) kata(`Kedua kotak sama luas: kalor yang dilepas dan yang diterima sama-sama <b>${kira(Q, 1) === '≈' ? 'sekitar ' : ''}${desimal(Q, 1)} kJ</b>.`, 'ok'); else kata(p ? 'Air panas mendingin, air dingin menghangat …' : 'Tebak dulu suhu akhirnya, lalu tekan <b>Campurkan</b>.');
    }
    function ulang(){ henti(); p = q = 0; segar(); }
    segar();
  });
  misi('campur', {tengah: k => k.m[0] === k.m[1], tiga: k => k.m[0] === 3 * k.m[1], mandi: k => Math.abs(k.T - 40) < .05});

  buat('logamx', isi => {
    const L = [['Aluminium', 900], ['Besi', 450], ['Tembaga', 390], ['Perak', 230]], C = [[1, .5], [3, .4], [0, .3]], suhu = (c, m) => (c * m * 100 + 840 * 20) / (c * m + 840); let n = 0, t = 0, pilih = -1, henti = () => {};
    const tandai = segmen(isi, 'Pilih logam', ['Logam A', 'Logam B', 'Logam C'], i => { n = i; ulang(); }), s = bidang(isi, 220, 'Balok logam hitam tergantung di atas kalorimeter berisi air. Suhu akhirnya tertulis setelah logamnya dicelupkan.'); s.style.marginTop = '12px';
    deret(isi, ['Celupkan', () => { henti(); t = 0; henti = gerakkan(3.2, q => { t = q / 3.2; segar(); }); }, 1], ['Angkat lagi', ulang]); const angka = hasil(isi, ['Massa logam', 'Air naik', 'Logam turun']);
    isi.appendChild(el('<p style="margin:14px 0 8px;font-weight:600">Logam apa ini?</p>')); const jawab = segmen(isi, 'Nama logam', L.map(x => x[0]), i => { pilih = i; segar(); if(t === 1) lapor(isi, {n, benar: i === C[n][0]}); }), kata = kabar(isi);
    function segar(){
      const [i, m] = C[n], T = +suhu(L[i][1], m).toFixed(1), turun = batas(t / .3, 0, 1), q = batas((t - .3) / .7, 0, 1), e = 1 - (1 - q) ** 2, Tl = 100 - (100 - T) * e, Ta = 20 + (T - 20) * e, y = 34 + 108 * turun, air = 160 - 9 * turun;
      let o = `<rect x="26" y="${r1(air)}" width="98" height="${r1(194 - air)}" fill="${AIR}" fill-opacity=".5"/><path d="M75 11V${r1(y + 4)}" stroke="#a98a55" stroke-width="2"/>` + gambar('logam-hitam', 53, y, 44, 50) + `<rect x="26" y="${r1(air)}" width="98" height="${r1(194 - air)}" fill="${AIR}" fill-opacity=".35"/>` + gambar('statif', 0, 0, 150, 210) + gambar('wadah', 10, 118, 130, 90) + teks(75, y + 34, 'ABC'[n], 'style="fill:#fff;stroke:none;font-size:16px"');
      const baris = (y, w, a, b) => kecil(172, y, a, 'start') + teks(172, y + 24, b, `style="fill:${w};text-anchor:start;font-size:20px"`); o += baris(40, J, `Logam ${'ABC'[n]}, ${desimal(1000 * m)} g`, desimal(Tl, 1) + ' °C') + baris(108, D, 'Air, 200 g', desimal(Ta, 1) + ' °C') + kecil(172, 176, 'Kalor jenis air', 'start') + kecil(172, 194, '4.200 J/kg·°C', 'start', 'var(--ink)');
      s.innerHTML = o; angka(desimal(m) + ' kg', t === 1 ? desimal(T - 20, 1) + ' °C' : '?', t === 1 ? desimal(100 - T, 1) + ' °C' : '?'); const Q = 840 * (T - 20);
      if(t < 1) kata(t ? 'Tunggu sampai suhunya tidak berubah lagi …' : 'Tekan <b>Celupkan</b>, lalu baca suhunya.'); else if(pilih < 0) kata('Hitung dulu kalor yang diterima air, lalu cari kalor jenis logamnya.');
      else if(pilih === i) kata(`Benar. Air menerima ${desimal(Q, 0)} J, dan ${desimal(Q, 0)} : (${desimal(m)} × ${desimal(100 - T, 1)}) ≈ <b>${L[i][1]}</b>.`, 'ok'); else kata(`Kalau ini ${L[pilih][0].toLowerCase()}, suhu akhirnya ${desimal(suhu(L[pilih][1], m), 1)} °C, bukan ${desimal(T, 1)} °C.`, 'no');
    }
    function ulang(){ henti(); t = 0; pilih = -1; jawab(-1); segar(); }
    tandai(0); segar();
  });
  misi('logamx', {a: k => k.benar && k.n === 0, b: k => k.benar && k.n === 1, c: k => k.benar && k.n === 2});

  /* ---------- 6. dari es sampai uap ---------- */
  // gelas kimia terbelah 110 x 120: bagian dalamnya x + 14 sampai x + 96, dasarnya y + 112
  const pelat = (x, y, daya) => gambar('pemanas', x, y, 130, 46) + `<rect x="${x + 60}" y="${y + 16}" width="60" height="15" rx="3" fill="#1f2a2a"/><text x="${x + 90}" y="${y + 28}" font-size="13" font-weight="700" text-anchor="middle" fill="#ffb765">${daya} W</text>`;
  buat('kurva', isi => {
    const s = bidang(isi, 336, 'Gelas berisi es di atas pelat pemanas, dan grafik suhunya terhadap waktu. Angkanya ada di bawah gambar.'), k = kendali(isi), g = grafik(46, 210, 298, 90, [0, 20, 5], [-20, 120, [0, 100]], 'waktu (menit)', 'suhu (°C)');
    const t = geser(k, 'Waktu', [0, 20, .1, 0], v => desimal(v, 1) + ' menit', segar), P = geser(k, 'Daya pemanas', [250, 1000, 250, 250], v => tulis(v) + ' W', segar), angka = hasil(isi, ['Suhu', 'Wujud', 'Kalor yang masuk']), kata = kabar(isi);
    // 100 g: es naik 20 °C, melebur, air naik 100 °C, menguap; semuanya dalam kJ
    const Q = [4.2, 33.6, 42, 226.8], N = [0, 4.2, 37.8, 79.8, 306.6], keadaan = q => { if(q < N[1]) return [0, -20 + q / .21, 0]; if(q < N[2]) return [1, 0, (q - N[1]) / Q[1]]; if(q < N[3]) return [2, (q - N[2]) / .42, 0]; if(q < N[4]) return [3, 100, (q - N[3]) / Q[3]]; return [4, 100, 1]; };
    let gelembung = 0, detik = 0;
    function segar(){
      const q = P.v * t.v * 60 / 1000, [i, T, f] = keadaan(q), es = i === 0 ? 1 : i === 1 ? 1 - f : 0, air = i === 0 ? 0 : i === 1 ? f : i === 2 ? 1 : i === 3 ? 1 - f : 0, x0 = 30, dasar = 134, h = 52 * air; gelembung = i === 3 ? 1 - f : 0;
      let o = '<defs><filter id="kabut-kurva" x="-.4" y="-.4" width="1.8" height="1.8"><feGaussianBlur stdDeviation="4.5"/></filter></defs>' + g.o + pelat(20, 138, tulis(P.v)); if(h > .5) o += `<rect x="${x0 + 14}" y="${r1(dasar - h)}" width="82" height="${r1(h)}" fill="${i > 1 ? rupa(T / 100) : AIR}" fill-opacity=".5"/>`;
      if(es) [[0, 0], [1, 0], [2, 0], [.5, 1], [1.5, 1]].forEach(([a, b], n) => { const u = 30 * Math.cbrt(es), y = Math.min(dasar - 14 - 25 * b, dasar - h - 6 + 14 * b * 0) - (h ? 2 : 0); o += potong('es-kotak', 4, n % 4, 40, 40, x0 + 29 + 26 * a - u * .6, y - u * .62, u * 1.25); });
      o += '<g class="gelembung"></g>' + gambar('gelas-kimia', x0, 22, 110, 120);
      const NAMA = ['es', 'es dan air', 'air', 'air dan uap', 'uap'], W = [D, U, D, U, J]; o += teks(256, 60, desimal(T, 0) + ' °C', 'style="font-size:34px"') + teks(256, 88, NAMA[i], warna(W[i], 'font-size:17px'));
      const batasT = N.map(v => v * 1000 / P.v / 60), titik = [[0, -20], [batasT[1], 0], [batasT[2], 0], [batasT[3], 100], [batasT[4], 100]].filter(p => p[0] <= 20.001), ujung = keadaan(Math.min(P.v * 1.2, N[4])); if(batasT[4] > 20) titik.push([20, ujung[1]]);
      const lewat = titik.filter(p => p[0] < t.v); if(t.v <= batasT[4]) lewat.push([t.v, T]); o += jalur(g, titik, SAMAR, 'stroke-opacity=".35"') + jalur(g, lewat, J) + bulat(g.X(Math.min(t.v, batasT[4])), g.Y(T), J, 6);
      s.innerHTML = o; didih(detik); angka(desimal(T, 0) + ' °C', NAMA[i], desimal(Math.min(q, N[4]), 1) + ' kJ');
      kata(['Es masih padat, dan suhunya naik.', `Es melebur. Suhunya <b>bertahan di 0 °C</b> walaupun kalor terus masuk.`, 'Semua es sudah menjadi air, dan suhunya naik lagi.', 'Air mendidih. Suhunya <b>bertahan di 100 °C</b>, sebesar apa pun dayanya.', 'Semua airnya sudah menjadi uap.'][i], i === 1 || i === 3 ? 'ok' : ''); lapor(isi, {i, f, t: t.v, q});
    }
    function didih(q){ detik = q; const e = s.querySelector('.gelembung'); if(!e) return; let o = ''; if(gelembung > .03){ const h = 52 * gelembung; for(let n = 0; n < 16; n++){ const a = (q * (.5 + .05 * (n % 5)) + n * .37) % 1; o += `<circle cx="${r1(48 + (n * 31) % 74 + 2 * Math.sin(6 * a + n))}" cy="${r1(132 - a * h)}" r="${r1((1.4 + 2.6 * a))}" fill="#fff" fill-opacity=".85"/>`; } o += '<g filter="url(#kabut-kurva)">'; for(let n = 0; n < 9; n++){ const a = (q * .3 + n / 9) % 1; o += `<circle cx="${r1(56 + 58 * ((n * .37) % 1) + 8 * Math.sin(4 * a + n))}" cy="${r1(128 - h - 108 * a)}" r="${r1(7 + 9 * a)}" fill="var(--muted)" fill-opacity="${(.42 * Math.sin(Math.PI * Math.min(1, a + .12))).toFixed(2)}"/>`; } o += '</g>'; } e.innerHTML = o; }
    segar(); hidup(s, didih);
  });
  misi('kurva', {separuh: k => k.i === 1 && Math.abs(k.f - .5) < .06, cepat: k => k.i === 3 && k.t < 2, habis: k => k.i === 4});

  /* ---------- 7. es dan air ---------- */
  buat('esair', isi => {
    const s = bidang(isi, 262, 'Gelas berisi campuran es dan air. Di bawahnya, satu batang menunjukkan kalor yang bisa dilepas air, dan satu batang lagi kalor yang dibutuhkan es.'), k = kendali(isi, true);
    const e = geser(k, 'Massa es', [50, 400, 50, 100], v => v + ' g', segar), Te = geser(k, 'Suhu es', [-20, 0, 5, 0], v => desimal(v) + ' °C', segar), a = geser(k, 'Massa air', [100, 400, 50, 300], v => v + ' g', segar), Ta = geser(k, 'Suhu air', [5, 90, 5, 60], v => v + ' °C', segar), angka = hasil(isi, ['Suhu akhir', 'Es yang tersisa']), kata = kabar(isi);
    function segar(){
      const Qa = a.v * 4.2 * Ta.v / 1000, Q1 = e.v * 2.1 * -Te.v / 1000, Q2 = e.v * .336, beda = Qa - Q1 - Q2, sisa = beda >= -1e-9 ? 0 : (Q1 + Q2 - Qa) / .336, T = beda > 0 ? beda * 1000 / (4.2 * (e.v + a.v)) : 0, pas = Math.abs(beda) < 1e-9;
      const cair = a.v + e.v - sisa, h = 78 * cair / 800, n = Math.ceil(sisa / 50 - 1e-9), x0 = 30, dasar = 124, skala = 322 / 180; let o = `<rect x="${x0 + 14}" y="${r1(dasar - h)}" width="82" height="${r1(h)}" fill="${rupa(T / 100)}" fill-opacity=".5"/>`;
      for(let i = 0; i < n; i++){ const u = 27 * Math.cbrt(Math.min(1, sisa / 50 - i)), kol = i % 3, br = Math.floor(i / 3); o += potong('es-kotak', 4, i % 4, 40, 40, x0 + 29 + 26 * kol + (br % 2 ? 4 : -3) - u * .6, Math.max(20, dasar - h - 8 + 21 * br) - u * .6, u * 1.25); }
      o += gambar('gelas-kimia', x0, 12, 110, 120) + teks(256, 62, desimal(T, 1) + ' °C', 'style="font-size:32px"') + teks(256, 90, sisa > .05 ? `sisa ${desimal(sisa, 0)} g es` : 'semua es meleleh', warna(sisa > .05 ? D : U, 'font-size:15px'));
      o += kecil(18, 160, `Air bisa memberi ${desimal(Qa, 1)} kJ`, 'start', 'var(--ink)') + `<rect x="18" y="167" width="${r1(Qa * skala)}" height="20" rx="4" fill="${J}"/>` + kecil(18, 211, `Es butuh ${desimal(Q1 + Q2, 1)} kJ`, 'start', 'var(--ink)') + (Q1 ? `<rect x="18" y="218" width="${r1(Q1 * skala)}" height="20" rx="3" fill="${U}"/>` : '') + `<rect x="${r1(18 + Q1 * skala)}" y="218" width="${r1(Q2 * skala)}" height="20" rx="4" fill="${D}"/>`;
      o += Q1 ? kecil(18, 256, 'naik ke 0 °C', 'start', U) + kecil(118, 256, 'meleleh', 'start', D) : kecil(18, 256, 'meleleh', 'start', D);
      s.innerHTML = o; angka(desimal(T, 1) + ' °C', desimal(sisa, 0) + ' g');
      kata(pas ? 'Kalornya <b>pas</b>: semua es meleleh, dan suhunya masih 0 °C.' : beda > 0 ? `Kalornya lebih dari cukup. Sisanya, ${desimal(beda, 1)} kJ, menghangatkan ${tulis(e.v + a.v)} g air dari 0 °C.` : `Kalornya kurang. Sebagian es tersisa, jadi suhunya <b>tetap 0 °C</b>.`, pas ? 'ok' : ''); lapor(isi, {sisa, T, pas});
    }
    segar();
  });
  misi('esair', {sisa: k => k.sisa > .5, pas: k => k.pas, sejuk: k => k.sisa === 0 && k.T >= 5 && k.T <= 10});

  /* ---------- 8. celah jembatan, lalu bilah dua logam ---------- */
  buat('celah', isi => {
    const B = [['Baja', 12], ['Aluminium', 24], ['Invar', .9]]; let n = 0; const tandai = segmen(isi, 'Bahan jembatan', B.map(x => x[0]), i => { n = i; segar(); });
    const s = bidang(isi, 206, 'Sambungan jembatan dilihat dari atas. Dua sisir baja saling mendekat saat ruasnya memanjang. Lebar celahnya tertulis di bawah gambar.'), k = kendali(isi); s.style.marginTop = '12px';
    const T = geser(k, 'Suhu', [10, 60, 1, 20], v => v + ' °C', segar), L = geser(k, 'Panjang satu ruas', [10, 50, 10, 30], v => v + ' m', segar), c = geser(k, 'Celah saat 20 °C', [0, 30, 1, 12], v => v + ' mm', segar), angka = hasil(isi, ['Ruas bertambah', 'Sisa celah']), kata = kabar(isi);
    function segar(){
      // gigi sisirnya 109 x 1,15 satuan; celah digambar 2,4 satuan per milimeter
      const d = B[n][1] * L.v * (T.v - 20) / 1000, sisa = c.v - d, g = Math.max(0, sisa) * 2.4, u = 1.15, gigi = 109 * u, xl = 180 - (gigi + g) / 2, xr = 180 + (gigi + g) / 2, pas = Math.abs(sisa) < .3 && d > 0, w = sisa < -.3 ? 'var(--w-h)' : H;
      let o = `<svg width="360" height="150" viewBox="0 0 360 150"><rect width="360" height="150" fill="#12151c"/><rect width="${r1(Math.max(0, xl - 105 * u))}" height="150" fill="#5a5e69"/><rect x="${r1(xr + 105 * u)}" width="180" height="150" fill="#5a5e69"/>` + potong('sisir', 2, 0, 220, 130, xl - 110 * u, 0, 220 * u) + potong('sisir', 2, 1, 220, 130, xr - 110 * u, 0, 220 * u);
      if(T.v > 20) o += `<path d="M0 0H${r1(xl)}V150H0ZM360 0H${r1(xr)}V150H360Z" fill="#ff7a1a" fill-opacity="${((T.v - 20) / 130).toFixed(2)}"/>`;
      if(sisa < -.3) o += [[xl - 26, -1], [xr + 26, 1]].map(([x, q]) => `<path d="M${r1(x)} 8l${7 * q} 26l${-10 * q} 22l${13 * q} 24l${-9 * q} 26l${8 * q} 34M${r1(x + 4 * q)} 60l${20 * q} 12l${6 * q} 20" fill="none" stroke="#12151c" stroke-width="3.4" stroke-linejoin="round"/>`).join('');
      o += '</svg>'; const a = xl + gigi, t = xr; o += `<path d="M${r1(a)} 150V166M${r1(t)} 150V166" stroke="${w}" stroke-width="2"/>` + (g > 26 ? `<path d="M${r1(a + 3)} 160H${r1(t - 3)}M${r1(a + 9)} 155L${r1(a + 3)} 160L${r1(a + 9)} 165M${r1(t - 9)} 155L${r1(t - 3)} 160L${r1(t - 9)} 165" fill="none" stroke="${w}" stroke-width="2"/>` : '');
      o += teks(batas((a + t) / 2, 60, 290), 190, sisa < -.3 ? 'saling mendorong' : pas ? 'celah tertutup' : `celah ${desimal(Math.max(0, sisa), 1)} mm`, warna(w, 'font-size:16px')); s.innerHTML = o;
      angka(desimal(d, 1) + ' mm', sisa < -.3 ? 'habis' : desimal(Math.max(0, sisa), 1) + ' mm');
      kata(sisa < -.3 ? 'Ruasnya memanjang, tetapi tidak ada tempat lagi. Jalannya bisa <b>melengkung dan retak</b>.' : pas ? 'Celahnya <b>tepat tertutup</b>. Sedikit lebih panas lagi, kedua ruas saling mendorong.' : T.v === 20 ? 'Geser suhunya, lalu perhatikan celah di ujung giginya.' : d > 0 ? `Ruas ${L.v} m ini memanjang ${desimal(d, 1)} mm, jadi celahnya menyempit.` : `Ruas ${L.v} m ini menyusut ${desimal(-d, 1)} mm, jadi celahnya melebar.`, sisa < -.3 ? 'no' : pas ? 'ok' : ''); lapor(isi, {n, d, sisa, T: T.v, L: L.v, pas});
    }
    tandai(0); segar();
  });
  misi('celah', {tutup: k => k.pas, aman: k => k.n === 0 && k.L === 50 && k.T === 60 && k.sisa > -1e-9, tetap: k => k.T >= 55 && Math.abs(k.d) < 3 && k.L === 50});

  const LOGAM = [['Aluminium', 24, '#cfd6e0', '#98a2b3'], ['Kuningan', 19, '#dcae45', '#a87c1f'], ['Tembaga', 17, '#d07c48', '#9a5228'], ['Baja', 12, '#8791a1', '#5c6675'], ['Invar', .9, '#b9ad93', '#857a62']];
  const BATERAI = '<defs><linearGradient id="kilau-baterai" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".3"/><stop offset=".3" stop-color="#fff" stop-opacity=".5"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient></defs><rect x="125" y="26" width="5" height="8" rx="1.2" fill="#aeb6c4"/><rect x="86" y="21" width="40" height="18" rx="3" fill="#3b4352"/><path d="M112 21h11a3 3 0 0 1 3 3v12a3 3 0 0 1-3 3h-11Z" fill="#d98a3a"/><rect x="86" y="21" width="40" height="18" rx="3" fill="url(#kilau-baterai)"/><path d="M91 30h7M115.5 30h7M119 26.5v7" stroke="#fff" stroke-width="2"/>';
  buat('bimetal', isi => {
    const s = bidang(isi, 220, 'Bilah dari dua logam yang direkatkan, dijepit di ujung kirinya. Kalau ujung kanannya menyentuh kontak di atasnya, rangkaian baterainya tersambung dan lampu alarm menyala.'), k = kendali(isi), nama = v => LOGAM[v][0]; s.setAttribute('viewBox', '0 -20 360 240');
    const T = geser(k, 'Suhu', [-40, 140, 5, 20], v => desimal(v) + ' °C', segar), a = geser(k, 'Logam atas', [0, 4, 1, 1], nama, segar), b = geser(k, 'Logam bawah', [0, 4, 1, 3], nama, segar), angka = hasil(isi, ['Bentuk bilah', 'Alarm']), kata = kabar(isi); let detik = 0;
    function segar(){
      // bilah 150 mm setebal 1 mm: kelengkungannya 1,5 x selisih koefisien x perubahan suhu; 1 mm = 1,6 satuan
      const K = 1.5 * (LOGAM[b.v][1] - LOGAM[a.v][1]) * 1e-6 * (T.v - 20) / 1.6, x0 = 58, y0 = 118, P = (l, t) => { const q = K * l, x = Math.abs(K) < 1e-9 ? l : Math.sin(q) / K, y = Math.abs(K) < 1e-9 ? 0 : (1 - Math.cos(q)) / K; return [x0 + x - t * Math.sin(q), y0 - y - t * Math.cos(q)]; };
      const garis = (t, w, tebal) => `<path d="M${[...Array(25)].map((_, i) => P(i * 248 / 24, t).map(r1).join(' ')).join('L')}" fill="none" stroke="${w}" stroke-width="${tebal}"/>`, naik = y0 - P(236, 0)[1], nyala = naik >= 16, [xu, yu] = P(236, 5.5), yk = Math.min(y0 - 21.5, yu), arus = nyala ? J : SAMAR;
      let o = `<path d="M21 50V30H88M128 30H204M240 30H294" fill="none" stroke="${arus}" stroke-width="2.6"/>${BATERAI}`; if(nyala) o += '<circle cx="222" cy="7" r="27" fill="#ff3a20" fill-opacity=".28"/>'; o += potong('alarm', 2, nyala ? 1 : 0, 50, 50, 192, -21, 60);
      o += `<path d="M294 30v6${[...Array(8)].map((_, i) => `L${i % 2 ? 288 : 300} ${r1(36 + (yk - 42) * (i + .5) / 8)}`).join('')}L294 ${r1(yk - 6)}V${r1(yk - 2)}" fill="none" stroke="${arus}" stroke-width="2.4" stroke-linejoin="round"/><circle cx="294" cy="30" r="4.5" fill="${arus}"/><circle cx="294" cy="${r1(yk - 3)}" r="4" fill="${arus}"/>`;
      o += garis(2.8, LOGAM[a.v][3], 6.4) + garis(3, LOGAM[a.v][2], 4.6) + garis(-2.8, LOGAM[b.v][3], 6.4) + garis(-2.6, LOGAM[b.v][2], 4.6) + gambar('dudukan', 0, 48, 70, 170) + '<g class="sumber"></g>';
      const label = (l, t, x) => { const [p, q] = P(l, t), e = 34 * Math.abs(Math.tan(K * l)); return teks(p, q + (t > 0 ? -6 - e : 16 + e), x, 'style="font-size:13px"'); }; o += label(118, 6, nama(a.v)) + label(118, -6, nama(b.v)); s.innerHTML = o; nyalakan(detik);
      const beda = LOGAM[a.v][1] - LOGAM[b.v][1], besar = nama(beda > 0 ? a.v : b.v), arah = !beda || T.v === 20 ? 'lurus' : naik > 0 ? 'ke atas' : 'ke bawah'; angka(arah, nyala ? 'menyala' : 'mati');
      kata(!beda ? 'Kedua logam memuai <b>sama banyak</b>, jadi bilahnya tetap lurus.' : T.v === 20 ? 'Pada 20 °C, kedua logam sama panjang. Ubah suhunya.' : `${besar} ${T.v > 20 ? 'memanjang' : 'menyusut'} lebih banyak, jadi bilahnya melengkung ${arah}.${nyala ? ' <b>Alarmnya menyala.</b>' : ''}`, nyala ? 'ok' : ''); lapor(isi, {T: T.v, nyala, beda});
    }
    // api di bawah bilah saat dipanaskan, es saat didinginkan
    function nyalakan(q){ detik = q; const e = s.querySelector('.sumber'), d = T.v - 20; if(!e) return; if(d > 0){ const u = 22 + 22 * d / 120; e.innerHTML = potong('lidah-api', 4, Math.floor(q * 9) % 4, 40, 60, 134 - u / 2, 218 - u * 1.5, u); } else if(!e.childElementCount && d < 0){ const u = 24 + 14 * -d / 60; e.innerHTML = [0, 1].map(i => potong('es-kotak', 4, i, 40, 40, 110 + i * u * .8, 218 - u, u)).join(''); } }
    segar(); hidup(s, nyalakan);
  });
  misi('bimetal', {api: k => k.nyala && k.T > 20, beku: k => k.nyala && k.T < 20, lurus: k => !k.beda && k.T >= 120});

  /* ---------- 9. bola dan cincin, lalu tangki yang diisi penuh ---------- */
  buat('cincin', isi => {
    const s = bidang(isi, 236, 'Bola kuningan bergantung di atas cincin kuningan. Bola turun melewati cincin kalau garis tengahnya tidak lebih besar daripada lubangnya.'), k = kendali(isi);
    const C = geser(k, 'Suhu cincin', [20, 200, 5, 20], v => v + ' °C', ubah), B = geser(k, 'Suhu bola', [20, 200, 5, 20], v => v + ' °C', ubah), lubang = () => 50 * (1 + 19e-6 * (C.v - 20)), bola = () => 50.05 * (1 + 19e-6 * (B.v - 20)), muat = () => bola() <= lubang();
    // letak bola: 0 di atas, 1 tersangkut di cincin, 2 sudah lolos, 3 tertahan dari bawah
    let di = 0, y = 62, henti = () => {}; const Y = [62, 146, 206, 166]; deret(isi, ['Turunkan bola', turun, 1], ['Angkat bola', angkat]); const angka = hasil(isi, ['Lubang cincin', 'Garis tengah bola']), kata = kabar(isi);
    const pindah = (ke, lama, lalu) => { henti(); const y0 = y; henti = gerakkan(lama, q => { y = y0 + (Y[ke] - y0) * (1 - (1 - Math.min(1, q / lama)) ** 2); gambarkan(); }, () => { y = Y[ke]; di = ke; gambarkan(); lalu(); }); };
    function gambarkan(){
      // pemuaiannya digambar 30 kali lebih besar
      const uc = 1 + (lubang() / 50 - 1) * 30, ub = 1 + (bola() / 50 - 1) * 30, x0 = 150, y0 = 156, cincin = i => potong('cincin', 2, i, 180, 90, x0 - 125 * uc, y0 - 45 * uc, 180 * uc), pc = (C.v - 20) / 180, pb = (B.v - 20) / 180;
      const bara = (a0, a1) => `<path d="M${r1(x0 + 28.5 * uc * Math.cos(a0))} ${r1(y0 - 2 + 11.6 * uc * Math.sin(a0))}A${r1(28.5 * uc)} ${r1(11.6 * uc)} 0 0 1 ${r1(x0 + 28.5 * uc * Math.cos(a1))} ${r1(y0 - 2 + 11.6 * uc * Math.sin(a1))}" fill="none" stroke="#ff4d12" stroke-opacity="${(.62 * pc).toFixed(2)}" stroke-width="${r1(10 * uc)}"/>`;
      let o = '<defs><radialGradient id="bara-bola"><stop offset="0" stop-color="#ffb347"/><stop offset="1" stop-color="#ff3c0a"/></radialGradient></defs>' + cincin(0) + bara(Math.PI, 2 * Math.PI) + `<svg width="360" height="${r1(y)}" viewBox="0 0 360 ${r1(y)}"><path d="M${x0} 0V${r1(Math.max(0, y - 80 * ub))}" stroke="#8b94a5" stroke-width="2.4" stroke-dasharray="4 2"/></svg>` + gambar('bola-rantai', x0 - 30 * ub, y - 90 * ub, 60 * ub, 120 * ub) + `<circle cx="${x0}" cy="${r1(y)}" r="${r1(23 * ub)}" fill="url(#bara-bola)" fill-opacity="${(.62 * pb).toFixed(2)}"/>` + cincin(1) + bara(0, Math.PI);
      o += teks(306, 146, C.v + ' °C', warna(C.v > 20 ? J : 'var(--ink)', 'font-size:18px')) + kecil(306, 164, 'cincin') + teks(230, Math.max(24, y - 6), B.v + ' °C', warna(B.v > 20 ? J : 'var(--ink)', 'font-size:18px')) + kecil(230, Math.max(42, y + 12), 'bola'); s.innerHTML = o; angka(tulis(lubang(), 2) + ' mm', tulis(bola(), 2) + ' mm');
    }
    function pesan(){
      const l = tulis(lubang(), 2), b = tulis(bola(), 2);
      if(di === 0) kata(C.v === 20 && B.v === 20 ? 'Turunkan bolanya dulu, lalu coba panaskan.' : muat() ? 'Lubangnya sekarang cukup besar. Turunkan bolanya.' : 'Bolanya masih lebih besar daripada lubangnya.');
      else if(di === 1) kata(C.v === B.v && C.v > 20 ? 'Sama panas, tetapi tetap tersangkut. Keduanya membesar dengan <b>perbandingan yang sama</b>.' : `Tersangkut: bola ${b} mm, lubang ${l} mm.`, 'no'); else if(di === 2) kata(muat() ? 'Lolos! Logam cincinnya memuai, dan <b>lubangnya ikut membesar</b>.' : 'Lubangnya sekarang lebih kecil daripada bolanya. Coba angkat bolanya.', muat() ? 'ok' : ''); else kata('Bolanya tertahan di bawah. Panaskan lagi cincinnya supaya bisa diangkat.', 'no');
    }
    const kirim = () => lapor(isi, {di, C: C.v, B: B.v});
    function turun(){ if(di !== 0) return; const ke = muat() ? 2 : 1; pindah(ke, ke === 2 ? 1.5 : 1, () => { pesan(); kirim(); }); }
    function angkat(){ if(di === 0) return; const ke = di >= 2 && !muat() ? 3 : 0; pindah(ke, 1, () => { pesan(); kirim(); }); }
    function ubah(){ gambarkan(); if(di === 1 && muat()) return pindah(2, .9, () => { pesan(); kirim(); }); pesan(); }
    gambarkan(); pesan();
  });
  misi('cincin', {lolos: k => k.di === 2, sama: k => k.di === 1 && k.C === k.B && k.C >= 100, jepit: k => k.di === 3});

  buat('tumpah', isi => {
    const Z = [['Bensin', 950, '#e0a83a'], ['Alkohol', 1100, '#8fc7e8'], ['Gliserin', 500, '#c9b7e6']], W = [['Kaca', 9], ['Baja', 12], ['Aluminium', 24]]; let n = 0; const tandai = segmen(isi, 'Cairan', Z.map(z => z[0]), i => { n = i; segar(); });
    const s = bidang(isi, 236, 'Tangki 10 liter terbelah berisi cairan. Cairan yang meluap mengalir ke gelas ukur di sebelahnya. Angkanya ada di bawah gambar.'), k = kendali(isi); s.style.marginTop = '12px';
    const T = geser(k, 'Suhu', [20, 60, 1, 20], v => v + ' °C', segar), w = geser(k, 'Bahan tangki', [0, 2, 1, 1], v => W[v][0], segar), V = geser(k, 'Isi saat 20 °C', [9, 10, .05, 10], v => desimal(v) + ' L', segar), angka = hasil(isi, ['Cairan bertambah', 'Rongga bertambah', 'Yang tumpah']), kata = kabar(isi);
    function segar(){
      // semua volume dalam mililiter; badan tangki memuat 9,5 L, lehernya 0,5 L
      const d = T.v - 20, dc = V.v * Z[n][1] * d / 1000, dw = 10 * 3 * W[w.v][1] * d / 1000, luap = Math.max(0, 1000 * V.v + dc - 10000 - dw), ruang = Math.max(0, 10000 + dw - 1000 * V.v - dc), isiL = 10 * (1 - ruang / (10000 + dw)), x0 = 6, y0 = 84, c = Z[n][2];
      const muka = isiL <= 9.5 ? 112 - 78 * isiL / 9.5 : 34 - 24 * (isiL - 9.5) / .5, badan = Math.max(34, muka); let o = `<g fill="${c}" fill-opacity=".85"><rect x="${x0 + 11}" y="${r1(y0 + badan)}" width="138" height="${r1(112.5 - badan)}"/>` + (muka < 34 ? `<rect x="${x0 + 107}" y="${r1(y0 + muka)}" width="26" height="${r1(34.5 - muka)}"/>` : '') + `<rect x="184" y="${r1(214 - luap * .2)}" width="26" height="${r1(luap * .2)}"/></g>`;
      if(luap > .5) o += `<path d="M${x0 + 120} ${y0 + 9.5}H${x0 + 134}Q${x0 + 139} ${y0 + 10} ${x0 + 139} ${y0 + 16}V${y0 + 28}H${x0 + 152}Q197 ${y0 + 29} 197 ${y0 + 56}V${r1(214 - luap * .2)}" fill="none" stroke="${c}" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>`;
      o += gambar('tangki-bensin', x0, y0, 170, 120) + gambar('gelas-ukur', 172, 106, 50, 120) + [0, 100, 200, 300, 400].map(v => `<path d="M184 ${214 - v * .2}h${v % 200 ? 6 : 10}" stroke="var(--ink)" stroke-width="1.4"/>` + (v % 200 ? '' : kecil(226, 218.5 - v * .2, v, 'start'))).join('') + kecil(226, 121, 'mL', 'start');
      o += `<g stroke="#f2a01c" stroke-width="4" stroke-linecap="round" stroke-opacity="${(.25 + .75 * d / 40).toFixed(2)}">${[...Array(10)].map((_, i) => { const a = Math.PI * i / 5, p = 26, q = 30 + 14 * d / 40; return `<path d="M${r1(306 + p * Math.cos(a))} ${r1(150 + p * Math.sin(a))}L${r1(306 + q * Math.cos(a))} ${r1(150 + q * Math.sin(a))}"/>`; }).join('')}</g><circle cx="306" cy="150" r="19" fill="#f7b733"/>` + teks(306, 213, T.v + ' °C', 'style="font-size:19px"');
      const batang = (y, t, v, w) => kecil(6, y, t, 'start') + `<rect x="150" y="${y - 11}" width="${r1(Math.max(1.5, v * .3))}" height="13" rx="2" fill="${w}"/>` + kecil(158 + v * .3, y, `+${desimal(v, 0)} mL`, 'start', 'var(--ink)'); o += batang(24, `${Z[n][0]} memuai`, dc, H) + batang(52, 'Rongga memuai', dw, H);
      s.innerHTML = o; angka(desimal(dc, 0) + ' mL', desimal(dw, 0) + ' mL', desimal(luap, 0) + ' mL');
      kata(!d ? 'Geser suhunya, dan perhatikan permukaan cairannya.' : luap > .5 ? `Cairannya memuai jauh lebih banyak daripada tangkinya, jadi ${desimal(luap, 0)} mL tumpah.` : `Tidak ada yang tumpah. Masih ada ruang ${desimal(ruang, 0)} mL.`, d && luap <= .5 ? 'ok' : ''); lapor(isi, {n, w: w.v, T: T.v, V: V.v, luap, ruang});
    }
    tandai(0); segar();
  });
  misi('tumpah', {banyak: k => k.luap > 400, aman: k => k.n === 0 && k.T === 60 && k.luap <= .5 && k.ruang < 100, bahan: k => k.n === 0 && k.T === 60 && k.V === 10 && k.w === 2});

  /* ---------- 10. air yang memuai saat didinginkan, dan danau di musim dingin ---------- */
  // massa jenis air (kg/m³) menurut Kell, 1975
  const padat = t => (999.83952 + 16.945176 * t - 7.9870401e-3 * t ** 2 - 46.170461e-6 * t ** 3 + 105.56302e-9 * t ** 4 - 280.54253e-12 * t ** 5) / (1 + 16.87985e-3 * t);
  buat('anomali', isi => {
    const s = bidang(isi, 238, 'Labu penuh air dengan pipa kecil di atasnya, dan grafik massa jenis airnya terhadap suhu. Permukaan air di pipa paling rendah pada 4 °C.'), k = kendali(isi), g = grafik(196, 40, 150, 140, [0, 12, [0, 4, 8, 12]], [999.4, 1000, [999.4, 999.7, 1000]], 'suhu (°C)', 'massa jenis (kg/m³)', v => v, v => desimal(v, 1));
    const T = geser(k, 'Suhu air', [0, 12, .5, 12], v => desimal(v, 1) + ' °C', segar), angka = hasil(isi, ['Volume 1 kg air (mL)', 'Massa jenis (kg/m³)']), kata = kabar(isi), maks = padat(4), Y = t => 92 - 150 * (maks / padat(t) - 1) * 1000, P = [...Array(49)].map((_, i) => [i / 4, padat(i / 4)]);
    function segar(){
      const t = T.v, y = Y(t), c = rupa(t / 14); let o = `<g fill="${c}" fill-opacity=".62"><circle cx="60" cy="174" r="47.5"/><rect x="48.5" y="97" width="23" height="34"/><rect x="56.6" y="${r1(y + 4)}" width="6.8" height="${r1(97 - y)}"/></g>` + gambar('labu', 0, 4, 120, 230);
      o += `<path d="M70 ${r1(Y(4) + 4)}H126" stroke="${U}" stroke-width="2" stroke-dasharray="5 3"/>` + kecil(126, Y(4) - 3, '4 °C', 'end', U) + `<path d="M66 ${r1(y + 4)}H82" stroke="var(--ink)" stroke-width="2.6"/>` + teks(60, 180, desimal(t, 1) + ' °C', 'style="font-size:18px"');
      o += `<text x="196" y="22" font-size="13" font-weight="600" fill="${SAMAR}">massa jenis (kg/m³)</text>` + g.o.replace(/<text x="4"[^>]*>massa jenis \(kg\/m³\)<\/text>/, '') + jalur(g, P, AIR) + bulat(g.X(t), g.Y(padat(t)), J, 6.5); s.innerHTML = o; angka(tulis(1e6 / padat(t), 2), tulis(padat(t), 2));
      kata(t === 4 ? '<b>Paling padat.</b> Dipanaskan atau didinginkan dari sini, airnya memuai.' : t > 4 ? 'Di atas 4 °C, air seperti benda lain: didinginkan, lalu menyusut.' : 'Di bawah 4 °C, air <b>memuai</b> saat didinginkan. Permukaannya naik lagi.', t === 4 ? 'ok' : ''); lapor(isi, {t});
    }
    segar();
  });
  misi('anomali', {padat: k => k.t === 4, kembar: k => k.t === 8});

  // danau sedalam 5 m, 20 lapis; udaranya −10 °C. Mengembalikan keadaan setiap hari: suhu tiap lapis dan tebal es (m)
  const musimDingin = biasa => {
    const n = 20, dz = .25, dt = .005, H = 24.8, udara = -10, L = 917 * 334e3, C = 4.2e6, D = 1.4e-7; let T = Array(n).fill(16), es = 0; const berat = biasa ? t => -t : padat, hari = [[...T, 0]];
    for(let i = 1; i <= Math.round(90 / dt); i++){
      const cair = biasa ? Math.max(0, Math.round((n * dz - es) / dz)) : n;
      if(cair){
        let q = (T[0] - udara) / (1 / H + (biasa ? 0 : es / 2.2)) * dt * 86400; // J/m², lewat es kalau sudah ada
        const beku = (biasa ? Math.max(...T.slice(0, cair)) : T[0]) <= .02;
        if(beku){ es = Math.min(n * dz, es + q / L); q = 0; } T[0] -= q / (C * dz); if(T[0] < 0){ es += -T[0] * C * dz / L; T[0] = 0; }
        const A = [...T]; for(let j = 0; j < cair; j++) T[j] = A[j] + D * dt * 86400 / dz ** 2 * ((j ? A[j - 1] : A[j]) - 2 * A[j] + (j < cair - 1 ? A[j + 1] : A[j]));
        // lapisan yang lebih berat di atas akan turun dan bercampur
        for(let j = 0; j < cair - 1; j++) if(berat(T[j]) > berat(T[j + 1]) + 1e-9){ let a = j, b = j + 1; const rata = () => T.slice(a, b + 1).reduce((x, y) => x + y, 0) / (b - a + 1); while(b < cair - 1 && berat(rata()) > berat(T[b + 1])) b++; while(a > 0 && berat(T[a - 1]) > berat(rata())) a--; T.fill(rata(), a, b + 1); j = b - 1; }
      } else es = n * dz;
      if(i % Math.round(1 / dt) === 0) hari.push([...T, es]);
    }
    return hari;
  };
  buat('danau', isi => {
    const N = ['Air sungguhan', 'Zat biasa'], data = [0, 1].map(i => musimDingin(i)); let n = 0, henti = () => {}, detik = .3; const tandai = segmen(isi, 'Isi danau', N, i => { n = i; henti(); h.v = 0; segar(); });
    const s = bidang(isi, 212, 'Penampang danau di musim dingin. Warnanya menunjukkan suhu tiap lapisan. Esnya muncul di permukaan atau di dasar.'), k = kendali(isi); s.style.marginTop = '12px'; const h = geser(k, 'Hari ke-', [0, 90, 1, 0], v => v, () => { henti(); segar(); });
    deret(isi, ['Jalankan 90 hari', () => { henti(); henti = gerakkan(7, q => { h.v = Math.round(q / 7 * 90); segar(); }); }, 1], ['Ulangi', () => { henti(); h.v = 0; segar(); }]); const angka = hasil(isi, ['Suhu permukaan', 'Suhu dasar', 'Tebal es']), kata = kabar(isi);
    function segar(){
      const d = data[n][h.v], es = d[20], penuh = n === 1 && es > 4.95, sk = 88 / 5, atas = n ? 92 : 92 + es * sk, bawah = n ? 180 - es * sk : 180; let o = '<defs><clipPath id="kolam-danau"><path d="M50 92L99 185H261L310 92Z"/></clipPath></defs><g clip-path="url(#kolam-danau)"><path d="M48 92h264v96h-264Z" fill="#fff"/>';
      for(let j = 0; j < 20; j++) o += `<rect x="48" y="${r1(92 + j * 4.4)}" width="264" height="${j < 19 ? 4.4 : 12}" fill="${rupa(d[j] / 11)}" fill-opacity=".72" shape-rendering="crispEdges"/>`;
      if(es > .02) o += `<rect x="48" y="${r1(n ? bawah : 92)}" width="264" height="${r1(Math.max(2, es * sk) + (n ? 6 : 0))}" fill="#eaf5fc"/><path d="M48 ${r1(n ? bawah : atas)}h264" stroke="#9cc8e6" stroke-width="1.6"/>`;
      o += '<g class="ikan"></g></g>' + gambar('danau', 0, 0, 360, 210); const a = d[0], b = n ? d[Math.max(0, Math.min(19, Math.floor((5 - es) / .25) - 1))] : d[19], putih = 'style="fill:#fff;stroke:#1b2a44;stroke-width:3.4px"'; s.innerHTML = o + (penuh ? teks(180, 142, 'beku seluruhnya', 'style="fill:#1b2a44;stroke:#eaf5fc"') : '') + teks(180, 82, 'permukaan ' + (penuh ? 'beku' : desimal(a, 0) + ' °C'), 'style="font-size:13px"') + teks(180, 200, 'dasar ' + (penuh || (n && es > .02) ? 'beku' : desimal(b, 0) + ' °C'), putih);
      renang(detik); angka(penuh ? 'beku' : n || es < .02 ? desimal(a, 1) + ' °C' : '0 °C', penuh || (n && es > .02) ? 'beku' : desimal(b, 1) + ' °C', desimal(es, 2) + ' m');
      const rata = Math.abs(d[0] - 4) < .35 && Math.abs(d[19] - 4) < .35; kata(!h.v ? 'Udaranya −10 °C, dan danaunya masih 16 °C. Jalankan harinya.' : penuh ? 'Zat biasa membeku <b>dari dasar ke atas</b>. Tidak ada tempat lagi untuk ikan.' : n ? (es > .02 ? 'Zat padatnya lebih berat, jadi tenggelam dan menumpuk di dasar.' : 'Bagian yang dingin selalu turun, jadi seluruh danau mendingin sampai 0 °C.') : es > .02 ? 'Es mengapung dan menyelimuti danau. Di dasar, airnya <b>tetap 4 °C</b>.' : rata ? '<b>Seluruh danau 4 °C.</b> Mulai sekarang, air yang lebih dingin justru mengapung.' : 'Air yang mendingin menjadi lebih berat, lalu turun. Seluruh danau ikut mendingin.', rata && !n && es < .02 ? 'ok' : penuh ? 'no' : ''); lapor(isi, {n, h: h.v, es, rata: rata && !n, penuh});
    }
    function renang(q){ detik = q; const e = s.querySelector('.ikan'), d = data[n][h.v], es = d[20] * 88 / 5, a = n ? 92 : 92 + es, b = n ? 180 - es : 180; if(!e) return; e.innerHTML = b - a < 24 ? '' : [0, 1].map(i => { const f = q * (.32 + .1 * i) + 2.1 * i, x = 180 + (56 - 12 * i) * Math.sin(f), kanan = Math.cos(f) > 0, y = n ? a + (b - a) * (.42 + .22 * i) : b - 30 - 16 * i + 3 * Math.sin(2 * q + i), w = 34; return `<g transform="translate(${r1(x)} ${r1(y)}) scale(${kanan ? 1 : -1} 1)">${potong('ikan', 2, i, 50, 30, -w / 2, -w * .3, w)}</g>`; }).join(''); }
    tandai(0); segar(); hidup(s, renang);
  });
  misi('danau', {empat: k => k.rata, atas: k => !k.n && k.h === 90, dasar: k => k.penuh});

  /* ---------- 11. manik di batang yang dipanaskan, lalu dinding dari satu bahan ---------- */
  // [nama, k (W/m °C), kapasitas kalor tiap m³, warna, warna gelap, warna manik]. Batangnya 30 cm berdiameter 8 mm; pangkalnya 100 °C dan udaranya 27 °C
  const BATANG = [['Tembaga', 390, 3.45e6, '#d58a5a', '#9a5228', '#d9302c'], ['Aluminium', 205, 2.43e6, '#d6dce5', '#98a2b3', '#2f7fd0'], ['Besi', 50, 3.54e6, '#8f99a8', '#5c6675', '#2f9a62'], ['Kaca', .8, 2.1e6, '#c3e6e0', '#7fb3ab', '#8a55c8']], MANIK = [4, 8, 12, 16, 20, 24, 28], LELEH = 35;
  // suhu tiap 0,5 cm, dihitung tiap 0,1 detik dan disimpan tiap 10 detik selama 20 menit; permukaan batangnya didinginkan udara (8 W/m² °C)
  const rambat = ([, k, c]) => { const n = 60, a = k / c * .1 / .005 ** 2, b = 8 * 4 / (c * .008) * .1; let T = Array(n + 1).fill(27); const S = [T]; T = [100, ...T.slice(1)]; for(let i = 1; i <= 12000; i++){ T = T.map((v, j) => j ? v + a * (T[j - 1] - 2 * v + T[j < n ? j + 1 : j - 1]) - b * (v - 27) : 100); if(i % 100 === 0) S.push(T); } return S; };
  buat('mentega', isi => {
    const s = bidang(isi, 274, 'Empat batang tertancap di tangki air mendidih. Di bawah tiap batang ada tujuh manik yang ditempel dengan mentega.'), S = BATANG.map(rambat), jatuh = S.map(a => MANIK.map(p => { const i = a.findIndex(T => T[2 * p] >= LELEH); return i < 0 ? Infinity : i / 6; })), k = kendali(isi);
    let t = 0, henti = () => {}; const h = geser(k, 'Waktu', [0, 20, .5, 0], v => desimal(v, 1) + ' menit', () => { henti(); t = h.v; segar(); }), X = p => 80 + 8.9 * p, Y = i => 47 + 48 * i;
    deret(isi, ['Panaskan', () => { henti(); t = 0; henti = gerakkan(16, q => { t = (q / 16) ** 2 * 20; h.v = Math.round(t * 2) / 2; segar(); }); }, 1], ['Ulangi', () => { henti(); t = h.v = 0; segar(); }]); const angka = hasil(isi, BATANG.map(b => b[0])), kata = kabar(isi);
    const kelereng = (x, y, w) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="6" fill="${w}"/><circle cx="${r1(x - 1.8)}" cy="${r1(y - 2)}" r="1.9" fill="#fff" fill-opacity=".75"/>`;
    function segar(){
      const f = t * 6, i0 = Math.min(119, Math.floor(f)), T = S.map(a => a[i0].map((v, j) => v + (a[i0 + 1][j] - v) * (f - i0)));
      let o = `<defs>${T.map((a, i) => `<linearGradient id="panas-mentega${i}">${[0, 2, 4, 7, 10, 15, 20, 30, 40, 50, 60].map(j => `<stop offset="${(j / 60).toFixed(3)}" stop-color="#ff5a0a" stop-opacity="${batas((a[j] - 27) / 73, 0, 1).toFixed(3)}"/>`).join('')}</linearGradient>`).join('')}</defs><rect x="92" y="262" width="256" height="8" rx="4" fill="#5c6675"/>`, turun = '';
      BATANG.forEach(([nama, , , w, g, m], i) => {
        const y = Y(i); o += `<rect x="74" y="${y - 7}" width="${8.9 * 30 + 6}" height="14" rx="3" fill="${w}" stroke="${g}" stroke-width="1.5"/><rect x="74" y="${y - 7}" width="${8.9 * 30 + 6}" height="14" rx="3" fill="url(#panas-mentega${i})"/><path d="M78 ${y - 3.4}H343" stroke="#fff" stroke-opacity=".55" stroke-width="2"/>` + teks(90, y - 13, nama, warna('var(--ink)', 'font-size:13px;text-anchor:start'));
        MANIK.forEach((p, j) => { const q = jatuh[i][j], x = X(p), lewat = t - q; if(lewat < 0) return o += `<ellipse cx="${r1(x)}" cy="${y + 9}" rx="6.5" ry="4.2" fill="#f2c94c"/>` + kelereng(x, y + 15, m);
          const alas = 255.5 - 11.5 * BATANG.filter((_, n) => jatuh[n][j] < q || (jatuh[n][j] === q && n < i)).length; turun += kelereng(x, Math.min(alas, y + 15 + 4000 * lewat * lewat), m); });
      });
      s.innerHTML = o + gambar('kotak-uap', 0, 14, 80, 210) + turun + kecil(33, 241, '100 °C', 'middle', J); const n = jatuh.map(a => a.filter(q => q <= t).length); angka(...n.map(v => v + '\u00a0manik'));
      kata(t === 0 ? 'Pangkal keempat batang masuk ke air mendidih. Tekan <b>Panaskan</b>.' : n[0] === 7 && n[1] < 7 ? 'Semua manik <b>tembaga</b> sudah jatuh. Aluminium menyusul, dan besi masih jauh.' : t === 20 ? 'Setelah 20 menit, <b>kaca</b> hanya panas di pangkalnya. Manik paling dekat pun belum jatuh.' : n[0] === 0 ? 'Panasnya mulai merambat dari kiri. Mentega meleleh saat batangnya mencapai 35 °C.' : `Panas merambat paling cepat di tembaga: ${n[0]} manik jatuh, sedangkan di besi ${n[2]}.`, n[0] === 7 && n[1] < 7 || t === 20 ? 'ok' : ''); lapor(isi, {n, t});
    }
    segar();
  });
  misi('mentega', {dulu: k => k.n[0] === 7 && k.n[1] < 7, lama: k => k.t === 20});

  const DINDING = [['Besi', 50], ['Kaca', .8], ['Kayu', .13], ['Gabus', .04]], daya = H => H >= 1e4 ? desimal(H / 1000, H < 1e5 ? 1 : 0) + ' kW' : desimal(H, H < 100 ? 1 : 0) + ' W';
  buat('dinding', isi => {
    let n = 1; const tandai = segmen(isi, 'Bahan dinding', DINDING.map(x => x[0]), i => { n = i; segar(); }), s = bidang(isi, 222, 'Penampang dinding di antara udara luar yang panas dan kamar 25 °C, dengan garis suhu yang menurun di dalam dindingnya.'), k = kendali(isi); s.style.marginTop = '12px';
    const L = geser(k, 'Tebal', [1, 20, 1, 10], v => v + ' cm', segar), A = geser(k, 'Luas', [2, 20, 1, 10], v => v + ' m²', segar), T = geser(k, 'Suhu luar', [25, 45, 1, 35], v => v + ' °C', segar), angka = hasil(isi, ['Kalor tiap detik', 'Suhu turun per cm']), kata = kabar(isi);
    function segar(){
      const H = DINDING[n][1] * A.v * (T.v - 25) / (L.v / 100), w = 5 * L.v, x0 = 180 - w / 2, x1 = 180 + w / 2, Y = v => 138 - (v - 25) * 4.6, yL = Y(T.v), tebal = 5 + 2.6 * Math.log10(1 + H);
      let o = `<defs><linearGradient id="udara-dinding"><stop offset="0" stop-color="${rupa((T.v - 17) / 28)}" stop-opacity=".42"/><stop offset=".5" stop-color="${rupa((T.v - 17) / 28)}" stop-opacity=".2"/><stop offset=".5" stop-color="${rupa(.12)}" stop-opacity=".2"/><stop offset="1" stop-color="${rupa(.12)}" stop-opacity=".36"/></linearGradient><clipPath id="tebal-dinding"><rect x="${x0}" y="24" width="${w}" height="150"/></clipPath></defs><rect x="4" y="24" width="352" height="150" rx="10" fill="url(#udara-dinding)"/>`;
      o += `<g clip-path="url(#tebal-dinding)">${potong('dinding', 4, n, 100, 150, x0, 24, 100)}</g><path d="M${x0} 24v150M${x1} 24v150" stroke="#1b2a44" stroke-opacity=".45"/>`;
      o += `<path d="M12 ${r1(yL)}H${x0}L${x1} 138H348" fill="none" stroke="var(--surface)" stroke-width="7" stroke-linejoin="round"/><path d="M12 ${r1(yL)}H${x0}L${x1} 138H348" fill="none" stroke="${U}" stroke-width="3.4" stroke-linejoin="round"/>` + bulat(x0, yL, U) + bulat(x1, 138, U) + teks(60, yL < 50 ? yL + 22 : yL - 11, T.v + ' °C') + teks(300, 127, '25 °C') + kecil(60, 16, 'luar') + kecil(300, 16, 'kamar');
      if(T.v > 25) o += panahTepi(x0 - 34, 160, x1 + 40, 160, J, Math.min(tebal, 13)); s.innerHTML = o + teks(180, 200, 'kalor ' + daya(H) + ' ', warna(J, 'font-size:16px')); const turun = (T.v - 25) / L.v; angka(daya(H), desimal(turun, 2) + ' °C');
      kata(T.v === 25 ? 'Suhunya sama di kedua sisi, jadi <b>tidak ada kalor yang mengalir</b>.' : n === 0 ? 'Besi hampir tidak menahan kalor: <b>62 kali</b> lebih banyak daripada kaca setebal ini.' : n === 3 ? 'Gabus penuh rongga kecil berisi udara, jadi kalornya paling sedikit.' : L.v < 5 ? 'Dindingnya tipis, jadi garis suhunya <b>curam</b> dan kalornya besar.' : 'Garis ungu itu suhu di dalam dinding. Makin landai garisnya, makin sedikit kalornya.', T.v === 25 || n === 3 ? 'ok' : ''); lapor(isi, {H, A: A.v, T: T.v});
    }
    tandai(1); segar();
  });
  misi('dinding', {hemat: k => k.H < 40.01 && k.A === 10 && k.T === 35, ganda: k => Math.abs(k.H - 1600) < 1, nol: k => k.T === 25});

  /* ---------- 12. dua batang yang disambung ---------- */
  const KAWAT = [...BATANG.slice(0, 2), ['Kuningan', 109, 0, '#e2bb5e', '#a87c1f'], BATANG[2], BATANG[3]];
  buat('sambung', isi => {
    const s = bidang(isi, 262, 'Dua batang disambung di antara benda 100 °C dan benda 20 °C, dengan grafik suhu di sepanjang batangnya.'), k = kendali(isi, true), nama = v => KAWAT[v][0];
    const a = geser(k, 'Batang kiri', [0, 4, 1, 0], nama, segar), p = geser(k, 'Panjang kiri', [10, 50, 1, 30], v => v + ' cm', segar), b = geser(k, 'Batang kanan', [0, 4, 1, 3], nama, segar), q = geser(k, 'Panjang kanan', [10, 50, 1, 30], v => v + ' cm', segar), angka = hasil(isi, ['Suhu sambungan', 'Kalor tiap detik']), kata = kabar(isi), g = grafik(46, 104, 260, 112, [0, 100, 20], [0, 100, 50], 'jarak dari ujung panas (cm)', 'suhu (°C)');
    function segar(){
      // penampangnya 4 cm²; hambatan tiap batang R = L / kA
      const R1 = p.v / 100 / KAWAT[a.v][1] / 4e-4, R2 = q.v / 100 / KAWAT[b.v][1] / 4e-4, H = 80 / (R1 + R2), T = 100 - H * R1, xs = g.X(p.v), xu = g.X(p.v + q.v), ys = g.Y(T);
      const batang = (x, u, m) => `<rect x="${r1(x)}" y="30" width="${r1(u)}" height="24" fill="${KAWAT[m][3]}" stroke="${KAWAT[m][4]}" stroke-width="1.5"/>`;
      let o = `<defs><linearGradient id="panas-sambung"><stop offset="0" stop-color="#ff5a0a" stop-opacity=".85"/><stop offset="${(p.v / (p.v + q.v)).toFixed(3)}" stop-color="#ff5a0a" stop-opacity="${((T - 20) / 80 * .85).toFixed(3)}"/><stop offset="1" stop-color="#ff5a0a" stop-opacity="0"/></linearGradient></defs>`;
      o += batang(46, xs - 46, a.v) + batang(xs, xu - xs, b.v) + `<rect x="46" y="30" width="${r1(xu - 46)}" height="24" fill="url(#panas-sambung)"/><path d="M48 36H${r1(xu - 2)}" stroke="#fff" stroke-opacity=".5" stroke-width="2.4"/><rect x="2" y="25" width="46" height="34" rx="7" fill="#e8782a"/><rect x="${r1(xu - 2)}" y="25" width="46" height="34" rx="7" fill="#3f86d6"/><text x="25" y="47" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">100 °C</text><text x="${r1(xu + 21)}" y="47" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">20 °C</text>`;
      o += g.o + `<path d="M${xs} 56V${g.Y(0)}M${xu} 60V${g.Y(0)}" stroke="var(--muted)" stroke-dasharray="4 4"/>` + teks((46 + xs) / 2, 18, nama(a.v), 'style="font-size:13px"') + teks((xs + xu) / 2, xs - 46 < 70 || xu - xs < 70 ? 76 : 18, nama(b.v), 'style="font-size:13px"') + jalur(g, [[0, 100], [p.v, T]], KAWAT[a.v][4]) + jalur(g, [[p.v, T], [p.v + q.v, 20]], KAWAT[b.v][4]) + bulat(xs, ys, U, 6);
      s.innerHTML = o + teks(xs + 9, ys - 8, desimal(T, 1) + ' °C', warna(U, 'text-anchor:start')); angka(desimal(T, 1) + ' °C', desimal(H, H < 1 ? 3 : 1) + ' W'); const d1 = 100 - T, d2 = T - 20, lebih = d1 > d2 ? 'kiri' : 'kanan';
      kata(Math.abs(d1 - d2) < 1 ? 'Suhunya turun <b>sama banyak</b> di kedua batang, karena hambatannya sama.' : `Suhunya turun ${desimal(d1, 1)} °C di kiri dan ${desimal(d2, 1)} °C di kanan. Batang <b>${lebih}</b> lebih sulit dilewati kalor.`, Math.abs(d1 - d2) < 1 ? 'ok' : ''); lapor(isi, {T, H, beda: a.v !== b.v});
    }
    segar();
  });
  misi('sambung', {tengah: k => k.beda && Math.abs(k.T - 60) < .5, tinggi: k => k.T > 95, deras: k => k.H > 60});

  /* ---------- 13. arus air yang dipanaskan, lalu angin di pantai ---------- */
  // Air dua dimensi pada kisi 48 x 28: suhu T (0 dingin, 1 panas), pusaran W, dan fungsi arus P. Air yang lebih panas mendapat gaya apung,
  // lalu P dicari dari persamaan Poisson. P positif berarti berputar searah jarum jam di layar. cara: 0 api di dasar, 1 pemanas di permukaan, 2 es di permukaan
  const airBerarus = cara => {
    const N = 48, M = 28, L = N + 1, n = L * (M + 1), P = new Float32Array(n), u = new Float32Array(n), v = new Float32Array(n), awal = cara === 2 ? .55 : .25; let T = new Float32Array(n).fill(awal), W = new Float32Array(n);
    const ambil = (F, x, y) => { x = batas(x, 0, N - 1e-3); y = batas(y, 0, M - 1e-3); const i = x | 0, j = y | 0, a = x - i, b = y - j, k = j * L + i; return (F[k] * (1 - a) + F[k + 1] * a) * (1 - b) + (F[k + L] * (1 - a) + F[k + L + 1] * a) * b; };
    const langkah = letak => {
      for(let j = 0; j <= M; j++) for(let i = 0; i <= N; i++){ const k = j * L + i; u[k] = j === 0 ? P[k + L] : j === M ? -P[k - L] : (P[k + L] - P[k - L]) / 2; v[k] = i === 0 ? -P[k + 1] : i === N ? P[k - 1] : (P[k - 1] - P[k + 1]) / 2; }
      const T2 = new Float32Array(n), W2 = new Float32Array(n), pusat = N * (.5 + letak * .43);
      for(let j = 0; j <= M; j++) for(let i = 0; i <= N; i++){
        const k = j * L + i, x = i - u[k], y = j - v[k], ki = i ? k - 1 : k + 1, ka = i < N ? k + 1 : k - 1, at = j ? k - L : k + L, ba = j < M ? k + L : k - L, tepi = i === 0 || i === N, dekat = .09 * Math.exp(-(((i - pusat) / 2.8) ** 2));
        let t = ambil(T, x, y) + .015 * (T[ki] + T[ka] + T[at] + T[ba] - 4 * T[k]); const w = ambil(W, x, y) + .08 * (W[ki] + W[ka] + W[at] + W[ba] - 4 * W[k]) - .0048 * (T[ka] - T[ki]);
        if(cara === 0 ? j >= M - 1 : j <= 1 + (cara === 2)) t += dekat * ((cara === 2 ? 0 : 1) - t); if(tepi || j === (cara === 2 ? M : 0)) t += .01 * ((cara === 2 ? .6 : .2) - t);   // ruangannya menghangatkan atau mendinginkan pelan-pelan
        T2[k] = t; W2[k] = tepi || j === 0 || j === M ? 0 : w;
      }
      T = T2; W = W2; for(let q = 0; q < 12; q++) for(let j = 1; j < M; j++) for(let i = 1; i < N; i++){ const k = j * L + i; P[k] += 1.7 * ((P[k - 1] + P[k + 1] + P[k - L] + P[k + L] + W[k]) / 4 - P[k]); }
    };
    // rata-rata fungsi arus di belahan kiri dan kanan, juga suhu lapisan atas dan bawah
    const ringkas = () => { const o = [0, 0, 0, 0]; for(let j = 0; j <= M; j++) for(let i = 0; i <= N; i++){ const k = j * L + i; o[i < N / 2 ? 0 : 1] += P[k] * 2 / n; if(j < 3) o[2] += T[k] / 3 / L; if(j > M - 3) o[3] += T[k] / 3 / L; } return o; };
    return {N, M, langkah, ringkas, suhu: (x, y) => ambil(T, x, y), laju: (x, y) => [ambil(u, x, y), ambil(v, x, y)]};
  };
  buat('arus', isi => {
    const CARA = ['Api bawah', 'Pemanas atas', 'Es atas'], acak = (a, b) => a + Math.random() * (b - a), diam = matchMedia('(prefers-reduced-motion: reduce)').matches; let cara = 0, A, lama, dulu, titikAir, hitung = 0, lalu = '';
    const tandai = segmen(isi, 'Yang dipasang di bak', CARA, i => { cara = i; mulai(); }), s = bidang(isi, 282, 'Bak kaca berisi air dengan butir-butir pewarna yang ikut mengalir. Warna butirnya menunjukkan suhu: biru dingin, jingga panas.'), k = kendali(isi); s.style.marginTop = '12px';
    const x = geser(k, 'Letaknya', [-100, 100, 10, -100], v => v ? Math.abs(v) + '% ke ' + (v < 0 ? 'kiri' : 'kanan') : 'tepat di tengah', () => mulai()), angka = hasil(isi, ['Suhu di atas', 'Suhu di dasar']), kata = kabar(isi), X0 = 27.5, Y0 = 32, U0 = 305, V0 = 174;
    s.innerHTML = `<rect x="${X0}" y="${Y0}" width="${U0}" height="${V0 + 2}" fill="${AIR}" fill-opacity=".2"/><path d="M${X0} ${Y0}h${U0}" stroke="${AIR}" stroke-width="2"/><g></g><g></g><g></g>${gambar('bak', 15, 6, 330, 216)}<g></g>`; const G = [...s.querySelectorAll(':scope > g')];
    G[0].innerHTML = '<circle r="3.8"/>'.repeat(210); G[1].innerHTML = '<path fill="none" stroke="var(--ink)" stroke-opacity=".72" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'.repeat(28); const butir = [...G[0].children], panah = [...G[1].children];
    function mulai(){
      A = airBerarus(cara); lama = 0; dulu = undefined; hitung = 0; titikAir = butir.map(() => [acak(.5, A.N - .5), acak(.5, A.M - .5)]); const px = X0 + U0 * (.5 + x.v / 200 * .86);
      G[2].innerHTML = cara === 1 ? `<path d="M${r1(px)} 4V30" stroke="#6b7484" stroke-width="3.4"/><path d="M${r1(px - 22)} 37h44" stroke="#ff5a14" stroke-width="8" stroke-linecap="round"/><path d="M${r1(px - 20)} 35.4h40" stroke="#ffc27a" stroke-width="2" stroke-linecap="round"/>` : cara === 2 ? potong('es-kotak', 4, 0, 40, 40, px - 33, 12, 38) + potong('es-kotak', 4, 2, 40, 40, px - 3, 12, 38) : '';
      G[3].innerHTML = cara === 0 ? gambar('spiritus', px - 26, 230, 52, 52) + `<g>${potong('lidah-api', 4, 0, 40, 60, px - 12, 208, 24)}</g>` : ''; if(diam) for(let i = 0; i < 900; i++) gerak(); lukis(); kabarkan();
    }
    function gerak(){ A.langkah(x.v / 100); lama += 1 / 60; for(const p of titikAir){ const [a, b] = A.laju(p[0], p[1]); p[0] = batas(p[0] + a, .4, A.N - .4); p[1] = batas(p[1] + b, .4, A.M - .4); if(Math.random() < .002){ p[0] = acak(.5, A.N - .5); p[1] = acak(.5, A.M - .5); } } }
    function lukis(){
      titikAir.forEach(([a, b], i) => { const e = butir[i]; e.setAttribute('cx', r1(X0 + a * U0 / A.N)); e.setAttribute('cy', r1(Y0 + b * V0 / A.M)); e.setAttribute('fill', rupa((A.suhu(a, b) - .16) * 2)); });
      panah.forEach((e, i) => { const a = 3.4 + 6.85 * (i % 7), b = 3.6 + 7 * Math.floor(i / 7), [p, q] = A.laju(a, b), h = Math.hypot(p, q), l = Math.min(24, h * 150); if(l < 4) return e.setAttribute('d', ''); const cx = X0 + a * U0 / A.N, cy = Y0 + b * V0 / A.M, dx = p / h * l / 2, dy = q / h * l / 2, ux = p / h * 4, uy = q / h * 4; e.setAttribute('d', `M${r1(cx - dx)} ${r1(cy - dy)}L${r1(cx + dx)} ${r1(cy + dy)}M${r1(cx + dx - ux - uy * .8)} ${r1(cy + dy - uy + ux * .8)}L${r1(cx + dx)} ${r1(cy + dy)}L${r1(cx + dx - ux + uy * .8)} ${r1(cy + dy - uy - ux * .8)}`); });
    }
    function kabarkan(){
      const [kiri, kanan, atas, bawah] = A.ringkas(), C = t => desimal(5 + 85 * t, 0) + ' °C', kuat = Math.max(Math.abs(kiri), Math.abs(kanan)), dua = kiri * kanan < 0 && Math.min(Math.abs(kiri), Math.abs(kanan)) > .05, putar = kuat > .05; angka(C(atas), C(bawah));
      if(lama < 3) kata(cara === 0 ? 'Air di dekat api memanas dan memuai. Tunggu sebentar.' : cara === 1 ? 'Pemanasnya menghangatkan air di permukaan. Tunggu sebentar.' : 'Es mendinginkan air di permukaan. Tunggu sebentar.');
      else if(cara === 1) kata('Air panas sudah berada di atas, jadi <b>hampir tidak ada arus</b>. Dasarnya tetap dingin.', 'ok');
      else if(!putar) kata(cara === 0 ? 'Air panas mulai <b>naik</b> karena massa jenisnya lebih kecil.' : 'Air dingin mulai <b>turun</b> karena massa jenisnya lebih besar.');
      else kata((cara === 0 ? 'Air panas naik di atas api, dan air dingin turun menggantikannya. ' : 'Air dingin turun di bawah es, dan air hangat naik menggantikannya. ') + (dua ? 'Ada <b>dua putaran</b> yang berlawanan arah.' : `Airnya berputar <b>${kiri + kanan > 0 ? 'searah' : 'berlawanan arah'}</b> jarum jam.`), 'ok');
      const kini = {cara, putar, dua, lawan: kiri + kanan < -.1 && !dua, cukup: lama > 4}, sama = JSON.stringify(kini); if(sama !== lalu){ lalu = sama; lapor(isi, kini); }   // hanya saat berubah, supaya misinya sempat tercentang
    }
    tandai(0); mulai(); if(!diam) hidup(s, q => { dulu ??= q; const m = Math.min(4, Math.round((q - dulu) * 60)); if(m < 1) return; dulu = q; for(let i = 0; i < m; i++) gerak(); lukis(); if(cara === 0 && hitung % 6 === 0) G[3].lastChild.innerHTML = potong('lidah-api', 4, hitung / 6 % 4, 40, 60, X0 + U0 * (.5 + x.v / 200 * .86) - 12, 208, 24); if(++hitung % 20 === 0) kabarkan(); });
  });
  misi('arus', {lawan: k => k.cukup && k.cara === 0 && k.lawan, dua: k => k.cukup && k.dua, dingin: k => k.cukup && k.cara === 2 && k.putar, diam: k => k.cukup && k.cara === 1});

  buat('pantai', isi => {
    const darat = j => 28 + 5 * Math.cos((j - 14) / 12 * Math.PI), laut = j => 28 + .5 * Math.cos((j - 16) / 12 * Math.PI), beda = j => darat(j) - laut(j);
    const s = bidang(isi, 236, 'Pantai dilihat dari samping, dengan suhu darat, suhu laut, dan arah anginnya.'), k = kendali(isi), h = geser(k, 'Jam', [0, 23, 1, 10], v => String(v).padStart(2, '0') + '.00', () => segar()), angka = hasil(isi, ['Darat', 'Laut', 'Angin']), kata = kabar(isi); let garis, arah = 1;
    function segar(){
      const j = h.v, d = beda(j), malam = j < 5 || j > 18, senja = j === 5 || j === 6 || j === 17 || j === 18, kuat = Math.abs(d) / 5.5, tenang = Math.abs(d) < 1, siang = d > 0, q = (malam ? (j + 6) % 24 / 12 : (j - 6) / 12), lx = 30 + 300 * batas(q, 0, 1), ly = 74 - 52 * Math.sin(Math.PI * batas(q, 0, 1)); arah = siang ? 1 : -1;
      const L = malam ? ['#0f1b3d', '#2b3f73'] : senja ? ['#6d86c9', '#f7c08a'] : ['#6db3ea', '#d9eefb'];
      let o = `<defs><linearGradient id="langit-pantai" x2="0" y2="1"><stop offset="0" stop-color="${L[0]}"/><stop offset="1" stop-color="${L[1]}"/></linearGradient><clipPath id="bingkai-pantai"><rect width="360" height="236" rx="12"/></clipPath></defs><g clip-path="url(#bingkai-pantai)"><rect width="360" height="236" fill="url(#langit-pantai)"/>`;
      if(!malam) o += `<circle cx="${r1(lx)}" cy="${r1(ly)}" r="26" fill="#fff3c4" fill-opacity=".45"/><circle cx="${r1(lx)}" cy="${r1(ly)}" r="14" fill="#ffd84d"/>`;
      o += gambar('pantai', 0, 66, 360, 170) + (malam ? '<rect width="360" height="236" fill="#0a1436" fill-opacity=".42"/>' + [[44, 40], [96, 22], [150, 54], [206, 18], [262, 48], [318, 26], [340, 70], [124, 80]].map(([a, b]) => `<circle cx="${a}" cy="${b}" r="1.3" fill="#fff"/>`).join('') + `<circle cx="${r1(lx)}" cy="${r1(ly)}" r="12" fill="#f3f1e2"/><circle cx="${r1(lx - 4)}" cy="${r1(ly - 3)}" r="2.4" fill="#d6d3c0"/><circle cx="${r1(lx + 4)}" cy="${r1(ly + 4)}" r="1.8" fill="#d6d3c0"/>` : senja ? '<rect width="360" height="236" fill="#5a2a3a" fill-opacity=".16"/>' : '');
      // satu putaran udara di atas garis pantai: naik di atas permukaan yang lebih hangat, turun di atas yang lebih dingin
      if(!tenang){ const w = 2.6 + 2.6 * kuat, naik = siang ? 136 : 270, turun = siang ? 270 : 136, p = -arah; o += `<g fill="none" stroke-width="${r1(w)}" stroke-linecap="round" stroke-dasharray="12 9"><path class="alir" d="M${turun} 168H${naik}" stroke="#fff"/><path class="alir" d="M${naik} 160V104" stroke="#ff9a3c"/><path class="alir" d="M${naik} 96H${turun}" stroke="#fff" stroke-opacity=".75"/><path class="alir" d="M${turun} 104V160" stroke="#8fc4ff"/></g>`;
        const kepala = (x, y, a, b, w) => `<path d="M${r1(x - a * 9 - b * 7)} ${r1(y - b * 9 - a * 7)}L${x} ${y}L${r1(x - a * 9 + b * 7)} ${r1(y - b * 9 + a * 7)}" fill="none" stroke="${w}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>`; o += kepala(naik + 2 * p, 168, p, 0, '#fff') + kepala(naik, 102, 0, -1, '#ff9a3c') + kepala(turun, 162, 0, 1, '#8fc4ff'); }
      const putih = 'style="fill:#fff;stroke:#1b2a44;stroke-width:3.4px"'; o += teks(72, 214, 'darat ' + desimal(darat(j), 1) + ' °C', putih) + teks(300, 214, 'laut ' + desimal(laut(j), 1) + ' °C', putih) + teks(203, tenang ? 150 : 140, tenang ? 'tenang' : siang ? 'angin laut' : 'angin darat', 'style="fill:#fff;stroke:#1b2a44;stroke-width:3.4px;font-size:16px"') + '</g>'; s.innerHTML = o; garis = [...s.querySelectorAll('.alir')];
      angka(desimal(darat(j), 1) + ' °C', desimal(laut(j), 1) + ' °C', tenang ? 'tenang' : siang ? 'dari laut' : 'dari darat');
      kata(tenang ? 'Suhu darat dan laut hampir sama, jadi anginnya <b>tenang</b> dan akan berbalik arah.' : siang ? 'Darat lebih panas. Udaranya naik, dan udara dari laut mengisi tempatnya: <b>angin laut</b>.' : 'Darat lebih cepat dingin. Sekarang udara di atas laut yang naik: <b>angin darat</b>.', tenang ? 'ok' : ''); lapor(isi, {j, d, tenang});
    }
    segar(); hidup(s, q => { for(const e of garis || []) e.setAttribute('stroke-dashoffset', r1(-(q * (14 + 7 * Math.abs(beda(h.v)))) % 21)); });
  });
  misi('pantai', {laut: k => k.d > 4.4, tenang: k => k.tenang, nelayan: k => k.d < -4.4});

  /* ---------- 14. dua bola yang memancarkan kalor di ruang hampa ---------- */
  // suhu (K) untuk delapan gambar di bola-pijar.webp. Di bawah sekitar 800 K besi belum berpijar
  const PIJAR = [750, 900, 1200, 1600, 2200, 3200, 4500, 6000];
  // bola bersuhu T berjari-jari r: dua gambar berurutan ditumpuk supaya warnanya berubah halus. e kecil: permukaannya mengilap dan pijarnya lebih redup
  const pijar = (T, x, y, r, e = 1) => {
    const j = Math.max(0, PIJAR.findLastIndex(v => v <= T)), f = j < 7 ? batas((T - PIJAR[j]) / (PIJAR[j + 1] - PIJAR[j]), 0, 1) : 0, satu = (k, o) => o > .01 ? potong('bola-pijar', 8, k, 80, 80, x - r * 1.25, y - r * 1.25, r * 2.5, `opacity="${o.toFixed(2)}"`) : '', nyala = .35 + .65 * e, biru = batas((T - 6000) / 9000, 0, .62);
    return satu(0, 1) + (j ? satu(j, nyala) : '') + satu(j + 1, f * nyala) + (biru ? `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r - .4)}" fill="#6f9bff" fill-opacity="${biru.toFixed(2)}"/>` : '') + (e < 1 ? `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r - .3)}" fill="url(#kilap-pancar)" opacity="${(1 - e).toFixed(2)}"/>` : '');
  };
  const SINAR = [[300, [176, 84, 70]], [800, [226, 74, 44]], [1200, [255, 118, 46]], [1600, [255, 160, 74]], [2400, [255, 206, 146]], [4000, [255, 236, 210]], [6500, [246, 247, 255]], [12000, [178, 202, 255]]];
  const sinar = T => { const j = batas(SINAR.findLastIndex(v => v[0] <= T), 0, SINAR.length - 2), [a, p] = SINAR[j], [b, q] = SINAR[j + 1], f = batas((T - a) / (b - a), 0, 1); return `rgb(${p.map((v, i) => Math.round(v + (q[i] - v) * f)).join(',')})`; };
  // n gelombang yang menjauh dari bola di (x, y): mulai R, sepanjang L, panjang gelombang lam
  const riak = (x, y, R, L, lam, fase, n) => [...Array(n)].map((_, i) => { const a = 2 * Math.PI * (i + .5) / n, c = Math.cos(a), q = Math.sin(a), N = Math.max(10, Math.round(L / .8)); return 'M' + [...Array(N + 1)].map((_, j) => { const d = R + 5 + L * j / N, h = 2.7 * Math.sin(2 * Math.PI * (d / lam - fase)) * Math.min(1, j / 7); return r1(x + c * d - q * h) + ' ' + r1(y + q * d + c * h); }).join('L'); }).join('');
  buat('pancar', isi => {
    const TA = 600, RA = 2, XA = 62, XB = 232, Y = 104, PX = 8, P = (T, r, e) => e * 5.67e-8 * 4 * Math.PI * (r / 100) ** 2 * T ** 4, A = P(TA, RA, 1), panjang = H => batas(3 + 6.6 * Math.log10(H), 6, 32);
    const s = bidang(isi, 252, 'Dua bola logam di ruang hampa. Bola A tetap 600 kelvin. Makin besar daya sebuah bola, makin panjang gelombang yang digambar di sekelilingnya.'), k = kendali(isi);
    const T = geser(k, 'Suhu B', [300, 2400, 100, 600], v => desimal(v, 0) + ' K', segar), r = geser(k, 'Jari-jari B', [1, 8, 1, 2], v => v + ' cm', segar), e = geser(k, 'Emisivitas B', [.1, 1, .05, 1], v => desimal(v), segar), angka = hasil(isi, ['Daya B', 'B dibanding A']), kata = kabar(isi), putih = 'style="fill:#fff;stroke:none"'; let detik = .3;
    s.innerHTML = `<defs><radialGradient id="kilap-pancar" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="#dfe5ee"/><stop offset=".62" stop-color="#7f8a9c"/><stop offset=".8" stop-color="#c9d1de"/><stop offset="1" stop-color="#4a5466"/></radialGradient><radialGradient id="pendar-pancar"><stop offset=".45" stop-color="#ffb060"/><stop offset="1" stop-color="#ff7a20" stop-opacity="0"/></radialGradient></defs><rect width="360" height="252" rx="12" fill="#10182c"/><path fill="none" stroke-linecap="round"/><path fill="none" stroke-linecap="round"/><g></g>`;
    const [gA, gB] = s.querySelectorAll(':scope > path'), g = s.lastChild;
    function gerak(q){ detik = q; [[gA, XA, TA, RA, A], [gB, XB, T.v, r.v, P(T.v, r.v, e.v)]].forEach(([p, x, t, j, H]) => { p.setAttribute('d', riak(x, Y, j * PX, panjang(H), batas(11500 / t, 6, 18), q * 1.5, j > 4 ? 14 : 10)); p.setAttribute('stroke', sinar(t)); p.setAttribute('stroke-width', r1(batas(1.2 + .36 * Math.log10(H), 1.1, 3))); }); }
    function segar(){
      const nama = (x, n, T, r, H) => { const y = Math.min(224, Y + r * PX + panjang(H) + 24); return teks(x, y, `${n}: ${desimal(T, 0)} K`, putih) + teks(x, y + 17, daya(H), putih); }, t = T.v / TA, q = r.v / RA, H = P(T.v, r.v, e.v), n = H / A, K = v => desimal(v, v < .1 ? 4 : v < 100 ? 2 : 0), bola = (x, T, r, e) => (T > 800 ? `<circle cx="${x}" cy="${Y}" r="${r1(r * PX * 1.75 + 6)}" fill="url(#pendar-pancar)" opacity="${batas((T - 800) / 1700 * Math.sqrt(e), 0, .8).toFixed(2)}"/>` : '') + pijar(T, x, Y, r * PX, e);
      g.innerHTML = bola(XA, TA, RA, 1) + bola(XB, T.v, r.v, e.v) + nama(XA, 'A', TA, RA, A) + nama(XB, 'B', T.v, r.v, H); gerak(detik); angka(daya(H), K(n) + ' kali');
      const ubah = [t !== 1 && ['Suhu', t ** 4], q !== 1 && ['Luas', q * q], e.v !== 1 && ['Emisivitas', e.v]].filter(Boolean);
      kata(!ubah.length ? 'Bola B sekarang sama persis dengan bola A.' : ubah.length > 1 ? (T.v > TA && Math.abs(n - 1) < .06 ? 'Lebih panas, tetapi dayanya sama. ' : '') + ubah.map(([a, b]) => `${a}: <b>${K(b)} kali</b>.`).join(' ') + ' Semuanya dikalikan.' : t !== 1 ? `Suhu mutlaknya ${K(t)} kali, jadi dayanya ${K(t)} × ${K(t)} × ${K(t)} × ${K(t)} ${kira(t, 2) === '=' && kira(t ** 4, t < .6 ? 4 : 2) === '=' ? '=' : '≈'} <b>${K(t ** 4)} kali</b>.` : q !== 1 ? `Jari-jarinya ${K(q)} kali, jadi luas dan dayanya ${K(q)} × ${K(q)} = <b>${K(q * q)} kali</b>.` : `Emisivitasnya ${K(e.v)} kali, jadi dayanya juga <b>${K(e.v)} kali</b>.`, ubah.length > 1 && T.v > TA && Math.abs(n - 1) < .06 ? 'ok' : '');
      lapor(isi, {t, q, e: e.v, n});
    }
    segar(); hidup(s, gerak);
  });
  misi('pancar', {suhu: k => k.t === 2 && k.q === 1 && k.e === 1, besar: k => k.q === 4 && k.t === 1 && k.e === 1, samar: k => k.t > 1 && Math.abs(k.n - 1) < .06});

  /* ---------- 15. warna bintang dan puncak pancarannya ---------- */
  // warna yang tampak dari benda hitam bersuhu T kelvin
  const TAMPAK = [[2500, [255, 157, 63]], [3000, [255, 177, 104]], [3600, [255, 199, 141]], [4300, [255, 216, 176]], [5000, [255, 228, 206]], [5800, [255, 241, 230]], [6600, [255, 250, 254]], [8000, [226, 233, 255]], [10000, [202, 217, 255]], [12100, [188, 206, 255]]];
  const tampak = T => { const j = batas(TAMPAK.findLastIndex(v => v[0] <= T), 0, TAMPAK.length - 2), [a, p] = TAMPAK[j], [b, q] = TAMPAK[j + 1], f = batas((T - a) / (b - a), 0, 1); return p.map((v, i) => v + (q[i] - v) * f); };
  const rgb = (c, k = 1, putih = 0) => `rgb(${c.map(v => 255 * (v / 255) ** 1.5).map(v => Math.round((v + (255 - v) * putih) * k)).join(',')})`;   // dikuatkan sedikit supaya bedanya jelas
  buat('wien', isi => {
    const MIRIP = [[2700, 'kawat lampu pijar'], [3600, 'Betelgeuse'], [3900, 'Aldebaran'], [4300, 'Arcturus'], [5800, 'Matahari'], [9900, 'Sirius'], [12100, 'Rigel']], B = 2.9e6, X0 = 14, L = 332, Y0 = 290, TT = 104, LM = 2000, X = l => X0 + l / LM * L;
    // hukum Planck, tingginya dibagi puncaknya sendiri. l dalam nm
    const planck = (l, T) => l ** -5 / (Math.exp(Math.min(600, 1.4388e7 / (l * T))) - 1), acak = i => { const v = Math.sin(i * 127.1 + 3.7) * 43758.5; return v - Math.floor(v); };
    const s = bidang(isi, 328, 'Sebuah bintang, dan di bawahnya grafik kuat pancaran bintang itu untuk panjang gelombang 0 sampai 2.000 nanometer. Daerah cahaya tampak ada di antara 380 dan 750 nanometer.'), k = kendali(isi), T = geser(k, 'Suhu permukaan', [2500, 12100, 100, 4500], v => desimal(v, 0) + ' K', segar), angka = hasil(isi, ['Puncak pancaran', 'Letak puncak']), kata = kabar(isi);
    const PELANGI = [[380, '#4b1a8f'], [430, '#3a36ff'], [480, '#00a8ff'], [510, '#00c96b'], [550, '#7ddc00'], [580, '#ffe000'], [610, '#ff9500'], [650, '#ff3a10'], [750, '#8a0d0d']], daerah = (a, b, w, t, tw) => `<rect x="${r1(X(a))}" y="140" width="${r1(X(b) - X(a))}" height="21" fill="${w}"/><text x="${r1((X(a) + X(b)) / 2)}" y="155" font-size="13" font-weight="700" text-anchor="middle" fill="${tw}">${t}</text>`;
    s.innerHTML = `<defs><linearGradient id="pelangi-wien" gradientUnits="userSpaceOnUse" x1="${r1(X(380))}" x2="${r1(X(750))}" y1="0" y2="0">${PELANGI.map(([l, w]) => `<stop offset="${((l - 380) / 370).toFixed(3)}" stop-color="${w}"/>`).join('')}</linearGradient><clipPath id="bingkai-wien"><rect width="360" height="130" rx="12"/></clipPath><clipPath id="strip-wien"><rect x="${X0}" y="140" width="${L}" height="21" rx="5"/></clipPath><radialGradient id="muka-wien"><stop offset="0"/><stop offset=".55"/><stop offset=".9"/><stop offset="1"/></radialGradient><radialGradient id="pendar-wien"><stop offset=".3"/><stop offset=".48"/><stop offset="1" stop-opacity="0"/></radialGradient></defs>
      <g clip-path="url(#bingkai-wien)"><rect width="360" height="130" fill="#070b18"/>${[...Array(46)].map((_, i) => `<circle cx="${r1(360 * acak(i))}" cy="${r1(130 * acak(i + 90))}" r="${r1(.5 + .9 * acak(i + 200))}" fill="#fff" fill-opacity="${(.3 + .6 * acak(i + 300)).toFixed(2)}"/>`).join('')}<circle cx="180" cy="58" r="104" fill="url(#pendar-wien)"/><circle cx="180" cy="58" r="36" fill="url(#muka-wien)"/></g>
      <g clip-path="url(#strip-wien)">${daerah(0, 380, '#5a4a86', 'UV', '#fff')}${daerah(380, 750, 'url(#pelangi-wien)', 'tampak', '#fff" stroke="#1b2233" stroke-width="3" paint-order="stroke')}${daerah(750, LM, '#6e2a2a', 'inframerah', '#fff')}</g><g></g>`;
    const [pendar, muka] = [...s.querySelectorAll('#pendar-wien stop, #muka-wien stop')].reduce((o, e) => { o[e.parentNode.id === 'pendar-wien' ? 0 : 1].push(e); return o; }, [[], []]), g = s.lastElementChild;
    function segar(){
      const t = T.v, l = B / t, c = tampak(t), letak = l < 380 ? 'ultraungu' : l > 750 ? 'inframerah' : 'tampak', m = MIRIP.find(v => v[0] === t), puncak = planck(2.8978e6 / t, t), P = [...Array(201)].map((_, i) => { const q = 12 + i * (LM - 12) / 200; return [r1(X(q)), r1(Y0 - TT * planck(q, t) / puncak)]; }), garis = 'M' + P.map(p => p.join(' ')).join('L');
      muka.forEach((e, i) => e.setAttribute('stop-color', rgb(c, [1, 1, .93, .74][i], [.75, .25, 0, 0][i]))); pendar.forEach((e, i) => { e.setAttribute('stop-color', rgb(c)); e.setAttribute('stop-opacity', [.85, .42, 0][i]); });
      const x = X(l), y = Y0 - TT, isian = `${garis}L${r1(X(LM))} ${Y0}L${X0} ${Y0}Z`;
      g.innerHTML = teks(180, 119, `${desimal(t, 0)} K${m ? ', mirip ' + m[1] : ''}`, 'style="fill:#fff;stroke:#070b18;stroke-width:4px"') + `<path d="${isian}" fill="var(--muted)" fill-opacity=".16"/><clipPath id="isi-wien"><path d="${isian}"/></clipPath><rect x="${r1(X(380))}" y="${Y0 - TT}" width="${r1(X(750) - X(380))}" height="${TT}" fill="url(#pelangi-wien)" clip-path="url(#isi-wien)"/><path d="M${X0} ${Y0}h${L}" stroke="var(--ink)" stroke-width="1.6"/>`
        + [0, 500, 1000, 1500, 2000].map(v => kecil(X(v), Y0 + 17, desimal(v, 0), v ? v === LM ? 'end' : 'middle' : 'start')).join('') + `<path d="${garis}" fill="none" stroke="var(--ink)" stroke-width="2.6" stroke-linejoin="round"/><path d="M${r1(x)} ${r1(y)}V${Y0}" stroke="${U}" stroke-width="2.4" stroke-dasharray="5 4"/>` + bulat(x, y, U, 5.5) + teks(x, y - 10, desimal(l, 0) + ' nm', warna(U)) + kecil(X0 + L, Y0 + 33, 'panjang gelombang (nm)', 'end');
      angka(desimal(l, 0) + ' nm', letak); const warnanya = t < 4000 ? 'jingga' : t < 5200 ? 'kuning' : t < 7700 ? 'putih' : 'putih kebiruan';
      kata(letak === 'inframerah' ? `Puncaknya di <b>inframerah</b>, yang tidak terlihat. Dari cahaya tampak, merahnya paling kuat, jadi bintangnya tampak <b>${warnanya}</b>.` : letak === 'ultraungu' ? `Puncaknya di <b>ultraungu</b>. Dari cahaya tampak, birunya paling kuat, jadi bintangnya tampak <b>${warnanya}</b>.` : `Puncaknya di <b>cahaya tampak</b>. ${t < 5200 ? 'Merahnya lebih kuat daripada birunya' : 'Semua warna terpancar hampir sama kuat'}, jadi bintangnya tampak <b>${warnanya}</b>.`); lapor(isi, {t, l});
    }
    segar();
  });
  misi('wien', {matahari: k => Math.abs(k.l - 500) < 10.5, infra: k => k.l > 760, ultra: k => k.l < 375});

  /* ---------- 16. termos yang dirakit sendiri ---------- */
  // 0,5 kg air di ruangan 28 °C. Daya bocor (watt) lewat udara di celah dinding, radiasi di antara kedua dinding, dan mulut botol. Kalau isinya lebih dingin daripada ruangan, nilainya negatif
  const bocor = (T, hampa, perak, tutup) => {
    const R = 28, d = T - R, A = .0345, K = T + 273, L = R + 273, celah = hampa ? 0 : 4 * A, sinar = 5.67e-8 * (K * K + L * L) * (K + L) * (perak ? .01 : .85) * A, seri = .45 / (celah + sinar + .45), uap = Math.max(0, 610.94 * Math.exp(17.625 * T / (T + 243)) - 2650);
    return [celah * seri * d, sinar * seri * d, .026 * d + (tutup ? .003 * d : 1.39e-3 * (16 * d + .041 * uap))];
  };
  buat('termos', isi => {
    const PELINDUNG = ['Celah hampa', 'Lapisan perak', 'Tutup gabus'], pakai = [false, false, false], JALAN = ['udara di celah', 'radiasi', 'mulut botol'], x0 = 22, y0 = 38, X = x => r1(x0 + (x + 6) * 10), Y = z => r1(y0 + (11 - z) * 10); let es = 0;
    const tandai = segmen(isi, 'Isi termos', ['Air panas 90 °C', 'Air es 4 °C'], i => { es = i; segar(); }), s = bidang(isi, 266, 'Penampang termos berisi setengah liter air di ruangan 28 °C, grafik suhunya selama 6 jam, dan kalor yang bocor lewat tiga jalan.'); s.style.marginTop = '12px';
    const baris = el(`<div class="deret">${PELINDUNG.map((n, i) => `<label class="saklar"><input type="checkbox" value="${i}"> <span>${n}</span></label>`).join('')}</div>`); isi.appendChild(baris); baris.querySelectorAll('input').forEach((e, i) => { e.onchange = () => { pakai[i] = e.checked; segar(); }; });
    const k = kendali(isi), jam = geser(k, 'Waktu', [0, 6, .5, 0], v => desimal(v, 1) + ' jam', segar), angka = hasil(isi, ['Suhu sekarang', 'Setelah 6 jam']), kata = kabar(isi), GRAFIK = [[0, 100, 50], [0, 40, 20]].map(t => grafik(202, 34, 150, 100, [0, 6, 2], t, 'waktu (jam)', ''));
    const kanan = P => P.map(([x, z]) => `${X(x)} ${Y(z)}`), bentuk = P => 'M' + [...kanan(P), ...kanan([...P].reverse().map(([x, z]) => [-x, z]))].join('L') + 'Z', LUAR = [[4.6, -9.4], [4.6, 5.15], [2.16, 7.45], [2.16, 10]], DALAM = [[3.4, -8.2], [3.4, 4.6], [1.72, 6.25], [1.72, 10]], lapis = (n, a = '') => potong('termos-alat', 3, n, 120, 220, x0, y0, 120, a);
    s.innerHTML = `<g></g><path d="${bentuk(LUAR)}${bentuk(DALAM)}" fill-rule="evenodd"/><g class="udara"></g><path d="${bentuk([[3.05, -7.85], [3.05, 3.2]])}"/><g></g>${lapis(0)}<g></g><g fill="none" stroke-linecap="round" stroke-linejoin="round"></g><g></g>`;
    const [kurva, udara, uapnya, tambahan, panah, tulisan] = s.querySelectorAll(':scope > g'), [celah, air] = s.querySelectorAll(':scope > path[d$="Z"]'); udara.innerHTML = '<circle r="2.1"/>'.repeat(36); const butir = [...udara.children]; let F = [0, 0, 0], T = 90, detik = 0;
    const kepala = (x, y, a) => `M${r1(x - 6 * a)} ${r1(y - 5)}L${r1(x)} ${r1(y)}L${r1(x - 6 * a)} ${r1(y + 5)}`, ombak = (a, y, b, y2, fase, h = 3) => 'M' + [...Array(29)].map((_, i) => r1(a + (b - a) * i / 28) + ' ' + r1(y + (y2 - y) * i / 28 + h * Math.sin((i / 28 * 3 - fase) * 2 * Math.PI) * Math.min(1, i / 4, (28 - i) / 4))).join('L');
    function gerak(q){
      detik = q; const arah = Math.sign(F[0]) || 1, kuat = Math.abs(F[0]);
      butir.forEach((e, i) => { if(pakai[0]) return; let p = (i / 18 + q * .05 * (.4 + kuat / 8)) % 1; const kiri = i < 18 ? 1 : -1, naik = p < .5, u = naik ? p * 2 : 2 - p * 2; e.setAttribute('cx', X(kiri * (naik === arah > 0 ? 3.72 : 4.28))); e.setAttribute('cy', Y(-8.9 + 13.2 * u)); e.setAttribute('fill', naik ? '#f08c30' : '#367cd6'); });
      // kiri: kalor yang dibawa udara di celah; kanan: radiasi, yang dipantulkan lapisan perak
      let o = ''; const w = v => r1(batas(1.6 + .55 * Math.abs(v), 1.6, 6)), ke = F[1] >= 0 ? 1 : -1;
      if(!pakai[0]) for(const z of [2, -5]) o += arah > 0 ? `<path d="M${X(-5.1)} ${Y(z)}H${X(-7.4)}${kepala(X(-7.5), Y(z), -1)}" stroke="${J}" stroke-width="${w(F[0] / 1.6)}"/>` : `<path d="M${X(-7.6)} ${Y(z)}H${X(-5.4)}${kepala(X(-5.3), Y(z), 1)}" stroke="${J}" stroke-width="${w(F[0] / 1.6)}"/>`;
      const [mulai, dinding] = ke > 0 ? [-2.2, 2.9] : [7.5, 5.2], [asal, ujung] = ke > 0 ? [3.3, 7.2] : [7.5, 3.6];
      for(const z of pakai[1] ? [2, -6] : [2.6, -1.8, -6.2]) o += pakai[1] ? `<path d="${ombak(X(mulai), Y(z + .9), X(dinding), Y(z), q * 1.4, 2.4)}" stroke="${ke > 0 ? '#fff' : J}" stroke-width="2"/><path d="${ombak(X(dinding), Y(z), X(mulai), Y(z - .9), q * 1.4, 2.4)}${kepala(X(mulai - .3 * ke), Y(z - .9), -ke)}" stroke="${ke > 0 ? '#fff' : J}" stroke-width="2"/>` : `<path d="${ombak(X(asal), Y(z), X(ujung), Y(z), q * 1.4)}${kepala(X(ujung + .3 * ke), Y(z), ke)}" stroke="${J}" stroke-width="${w(F[1] / 2.6)}"/>`;
      if(!pakai[2] && F[2] > .6) for(const d of [-10, 0, 10]) o += `<path d="M${[...Array(13)].map((_, i) => r1(x0 + 60 + d + 2.6 * Math.sin(i / 12 * 7 - q * 2.4)) + ' ' + r1(y0 + 6 - i * 3)).join('L')}" stroke="var(--muted)" stroke-opacity="${batas(F[2] / 9, .15, .75).toFixed(2)}" stroke-width="3.4"/>`;
      panah.innerHTML = o;
    }
    function segar(){
      const P = [[0, es ? 4 : 90]]; for(let i = 1, t = P[0][1]; i <= 360; i++){ t -= bocor(t, ...pakai).reduce((a, b) => a + b) * 60 / 2100; if(i % 10 === 0) P.push([i / 60, t]); }
      const n = Math.round(jam.v * 6), akhir = P[36][1]; T = P[n][1]; F = bocor(T, ...pakai);
      celah.setAttribute('fill', pakai[0] ? '#141b33' : '#cfe6f3'); celah.setAttribute('fill-opacity', pakai[0] ? .9 : .75); udara.setAttribute('visibility', pakai[0] ? 'hidden' : 'visible'); air.setAttribute('fill', rupa((T - 4) / 86)); air.setAttribute('fill-opacity', '.86'); tambahan.innerHTML = (pakai[1] ? lapis(1) : '') + (pakai[2] ? lapis(2) : '');
      const g = GRAFIK[es]; kurva.innerHTML = g.o + kecil(178, 21, 'suhu (°C)', 'start') + `<path d="M202 ${g.Y(28)}h150" stroke="${D}" stroke-width="1.4" stroke-dasharray="4 4"/>` + kecil(352, g.Y(28) + (es ? -7 : 15), 'ruangan', 'end', D) + jalur(g, P, U) + bulat(g.X(jam.v), g.Y(T), U);
      const besar = F.map(Math.abs); tulisan.innerHTML = teks(x0 + 60, Y(-3.6), desimal(T, 0) + ' °C', 'style="fill:#fff;stroke:#5b2410;stroke-opacity:.45;font-size:16px"') + JALAN.map((n, i) => `<rect x="184" y="${188 + 26 * i}" width="${r1(Math.max(2, 168 * Math.min(1, besar[i] / 10)))}" height="21" rx="4" fill="${J}" fill-opacity=".34"/>` + kecil(190, 203 + 26 * i, n, 'start', 'var(--ink)') + kecil(352, 203 + 26 * i, besar[i] < .1 ? 'hampir 0' : desimal(besar[i], 1) + ' W', 'end', 'var(--ink)')).join('');
      angka(desimal(T, 0) + ' °C', desimal(akhir, 0) + ' °C'); const m = besar.indexOf(Math.max(...besar)), semua = pakai.every(Boolean), arah = es ? 'masuk' : 'keluar';
      kata(semua ? `Ketiga jalannya tertutup. Setelah 6 jam airnya masih <b>${desimal(akhir, 0)} °C</b>.` : [`Kalor paling banyak ${arah} lewat <b>udara di celah</b>. Udaranya berputar sambil membawa kalor.`, `Kalor paling banyak ${arah} lewat <b>radiasi</b>. Kaca bening tidak memantulkannya.`, es ? 'Kalor paling banyak masuk lewat <b>mulut botol</b> dan leher kacanya.' : 'Kalor paling banyak keluar lewat <b>mulut botol</b>, terbawa uap air.'][m], semua ? 'ok' : ''); gerak(detik); lapor(isi, {es, akhir, banyak: pakai.filter(Boolean).length});
    }
    tandai(0); segar(); hidup(s, gerak);
  });
  misi('termos', {panas: k => !k.es && k.akhir > 70, dua: k => !k.es && k.banyak === 2 && k.akhir > 50, dingin: k => k.es && k.akhir < 12});
})();
