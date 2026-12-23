/* Alat bab Kesebangunan: kunci yang ditumpuk, foto yang ditarik, luas, garis tinggi, bayangan, dan cermin. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil, seret} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');   // render Blender, adegannya di contoh/blender/adegan_kesebangunan.py
  const D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', TINTA = '#14203f', r1 = v => +v.toFixed(1), poligon = (P, w, isi = .16, t = 2.5) => `<path d="M${P.map(p => p.map(r1).join(' ')).join('L')}Z" fill="${w}" fill-opacity="${isi}" stroke="${w}" stroke-width="${t}" stroke-linejoin="round"/>`;
  const kata = (x, y, t, lain = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" fill="var(--ink)" text-anchor="middle" stroke="var(--surface)" stroke-width="4" paint-order="stroke" ${lain}>${t}</text>`, garis = (a, b, w, t = 2.5, putus = '') => `<path d="M${a.map(r1).join(' ')}L${b.map(r1).join(' ')}" stroke="${w}" stroke-width="${t}" stroke-linecap="round" stroke-dasharray="${putus}"/>`;

  /* ---------- 1. menutup bayangan kunci ---------- */
  // garis tepi kunci, sama dengan KUNCI di adegan Blender-nya
  const KUNCI = [...Array(41).keys()].map(i => { const a = (13 + 334 * i / 40) * Math.PI / 180; return [-40 + 20 * Math.cos(a), -20 * Math.sin(a)]; }).concat([[22, 4.5], [22, 15], [31, 15], [31, 9], [37, 9], [37, 19], [47, 19], [47, 4.5], [56, 4.5], [60, 0], [56, -4.5]]);
  const BAYANGAN = [{a: 60, balik: 0, s: 1}, {a: 135, balik: 1, s: 1}, {a: 40, balik: 0, s: 1.18}];
  buat('tumpuk', isi => {
    let n = 0, balik = 0; const S = 1.05, mulai = [80, 110], tuju = [250, 110], letak = (x, y, a, b, k) => `translate(${r1(x)} ${r1(y)}) rotate(${-a}) scale(${k} ${b ? -k : k})`;
    const pilihB = segmen(isi, 'Bayangan', ['Bayangan 1', 'Bayangan 2', 'Bayangan 3'], i => { n = i; gambar(); }), s = bidang(isi, 220, 'Kunci di kiri dan bayangannya di kanan. Di bawah gambar tertulis apakah keduanya tepat saling menutup.');
    const [dasar, atas] = lapis(s, `<path class="bayang" d="M${KUNCI.map(p => p.map(r1).join(' ')).join('L')}Z" fill="var(--muted)" fill-opacity=".28" stroke="var(--ink)" stroke-width="1.6" stroke-dasharray="4 3" vector-effect="non-scaling-stroke"/><g class="kunci"><image href="${GAMBAR}kunci.webp" x="-65" y="-25" width="130" height="50" opacity=".9"/></g>`), bayang = dasar.querySelector('.bayang'), kunci = dasar.querySelector('.kunci');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const g = geser(kot, 'Geser', [0, 100, 5, 0], v => v + '%', gambar), p = geser(kot, 'Putar', [0, 355, 5, 0], v => v + '°', gambar), pilihK = segmen(isi, 'Membalik kunci', ['Tidak dibalik', 'Dibalik'], i => { balik = i; gambar(); }), isiAngka = hasil(isi, ['Tepat menutup?']);
    function gambar(){
      const b = BAYANGAN[n], q = g.v / 100, x = mulai[0] + (tuju[0] - mulai[0]) * q, searah = q === 1 && p.v === b.a && balik === b.balik, pas = searah && b.s === 1;
      bayang.setAttribute('transform', letak(...tuju, b.a, b.balik, S * b.s)); kunci.setAttribute('transform', letak(x, mulai[1], p.v, balik, S)); atas.innerHTML = pas ? kata(180, 22, 'Pas! Keduanya kongruen.', 'style="fill:var(--w-s)"') : searah ? kata(180, 22, 'Sudah searah, tetapi ukurannya berbeda.') : '';
      isiAngka(pas ? 'Ya' : searah ? 'Tidak akan pernah' : 'Belum'); lapor(isi, {n, pas, searah});
    }
    pilihB(0); pilihK(0); gambar();
  });
  misi('tumpuk', {satu: k => k.n === 0 && k.pas, dua: k => k.n === 1 && k.pas, tiga: k => k.n === 2 && k.searah});

  /* ---------- 2. foto ---------- */
  const foto = (x, y, w, h) => `<rect x="${x - 3}" y="${y - 3}" width="${w + 6}" height="${h + 6}" rx="2" fill="#fffdf7" stroke="var(--line)"/><image href="${GAMBAR}pemandangan.webp" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="none"/>`;
  buat('tiga-foto', isi => {
    bidang(isi, 168, 'Foto A 5 kali 4 sentimeter. Foto B lebih lebar tetapi sama tingginya, jadi gepeng. Foto C lebih lebar dan lebih tinggi.').innerHTML = foto(12, 48, 70, 56) + foto(98, 48, 118, 56) + foto(228, 14, 126, 100.8) + kata(47, 140, 'A') + kata(157, 140, 'B') + kata(291, 140, 'C');
  });
  buat('foto', isi => {
    const U = 17, X = 116, Y = 12, s = bidang(isi, 200, 'Foto asli 5 kali 4 sentimeter di kiri, dan foto yang bisa ditarik di kanan. Ukurannya tertulis di bawah gambar.');
    const [dasar, atas] = lapis(s, foto(12, Y, 5 * U, 4 * U) + kata(54, Y + 4 * U + 24, '5 × 4') + `<g class="besar">${foto(X, Y, 1, 1)}</g>`), besar = dasar.querySelector('.besar'), [tepi, gbr] = besar.children, titik = Alat.svg('g', {}, s);
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const cm = v => tulis(v, v % 1 ? 1 : 0) + ' cm', L = geser(kot, 'Lebar', [2.5, 13.5, .5, 9], cm, gambar), T = geser(kot, 'Tinggi', [2, 10, .5, 5], cm, gambar), isiAngka = hasil(isi, ['Lebar menjadi', 'Tinggi menjadi', 'Bentuknya']);
    seret(s, titik, (x, y) => { const b = v => Math.round(v * 2) / 2; L.v = Math.max(2.5, Math.min(13.5, b((x - X) / U))); T.v = Math.max(2, Math.min(10, b((y - Y) / U))); gambar(); });
    function gambar(){
      const w = L.v * U, h = T.v * U, a = L.v / 5, b = T.v / 4, sama = Math.abs(a - b) < 1e-9; gbr.setAttribute('width', w); gbr.setAttribute('height', h); tepi.setAttribute('width', w + 6); tepi.setAttribute('height', h + 6);
      titik.innerHTML = `<circle cx="${X + w}" cy="${Y + h}" r="20" fill="transparent"/><circle cx="${X + w}" cy="${Y + h}" r="7" fill="var(--w-d)" stroke="#fffdf7" stroke-width="2.5"/>`;
      const kali = v => tulis(v, Number.isInteger(+(v * 10).toFixed(6)) ? 1 : 3).replace(/,?0+$/, '') + ' kali'; isiAngka(kali(a), kali(b), sama ? 'sebangun' : 'gepeng'); atas.innerHTML = ''; lapor(isi, {l: L.v, sama});
    }
    gambar();
  });
  misi('foto', {gepeng: k => !k.sama, dua: k => k.sama && k.l === 10, koma: k => k.sama && k.l === 7.5});

  /* ---------- 3. luas segitiga yang diperbesar ---------- */
  buat('luas', isi => {
    const s = bidang(isi, 206, 'Segitiga yang diperbesar dan tersusun dari ubin segitiga. Banyak ubinnya tertulis di bawah gambar.'), kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const g = geser(kot, 'Faktor skala', [1, 5, 1, 2], v => v + ' kali', gambar), isiAngka = hasil(isi, ['Sisi', 'Banyak ubin (luas)', 'Hitungannya']);
    function gambar(){
      const k = g.v, a = 42, t = 36, titik = x => (i, j) => [x + i * a + j * a * .35, 194 - j * t], T = titik(120), A = titik(24); let o = '';
      for(let j = 0; j < k; j++) for(let i = 0; i < k - j; i++){ o += poligon([T(i, j), T(i + 1, j), T(i, j + 1)], D, .3, 1.8); if(i < k - j - 1) o += poligon([T(i + 1, j), T(i + 1, j + 1), T(i, j + 1)], J, .3, 1.8); }
      s.innerHTML = poligon([A(0, 0), A(1, 0), A(0, 1)], D, .3, 1.8) + kata(46, 146, 'asli') + o; isiAngka(k + ' kali', k * k, `${k} × ${k} = ${k * k}`); lapor(isi, {k});
    }
    gambar();
  });
  misi('luas', {tiga: k => k.k === 3, enambelas: k => k.k === 4});

  /* ---------- 4. garis tinggi ke sisi miring ---------- */
  buat('garis-tinggi', isi => {
    const U = 15.5, X = 25, Y = 180, s = bidang(isi, 206, 'Segitiga siku-siku ABC dengan garis tinggi AD. Panjang BD, DC, dan AD tertulis di bawah gambar.'), kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const g = geser(kot, 'Panjang BD', [1, 19, 1, 6], v => v + ' cm', gambar), isiAngka = hasil(isi, ['BD', 'DC', 'AD', 'BD × DC']);
    function gambar(){
      const d = g.v, h = Math.sqrt(d * (20 - d)), B = [X, Y], C = [X + 20 * U, Y], K = [X + d * U, Y], A = [K[0], Y - h * U], u = (p, q) => { const l = Math.hypot(q[0] - p[0], q[1] - p[1]); return [(q[0] - p[0]) / l, (q[1] - p[1]) / l]; }, siku = (p, a, b, t = 10) => { const e = u(p, a), f = u(p, b); return `<path d="M${r1(p[0] + e[0] * t)} ${r1(p[1] + e[1] * t)}l${r1(f[0] * t)} ${r1(f[1] * t)}l${r1(-e[0] * t)} ${r1(-e[1] * t)}" fill="none" stroke="var(--ink)" stroke-width="1.6"/>`; };
      s.innerHTML = poligon([B, K, A], D, .28) + poligon([K, C, A], J, .28) + siku(A, B, C) + siku(K, A, C) + kata(A[0], A[1] - 8, 'A') + kata(B[0] - 11, B[1] + 5, 'B') + kata(C[0] + 11, C[1] + 5, 'C') + kata(K[0], K[1] + 18, 'D');
      isiAngka(d + ' cm', 20 - d + ' cm', tulis(h, Number.isInteger(h) ? 0 : 2) + ' cm', `${d} × ${20 - d} = ${d * (20 - d)}`); lapor(isi, {d, h});
    }
    gambar();
  });
  misi('garis-tinggi', {sama: k => k.d === 10, delapan: k => k.h === 8});

  /* ---------- 5. bayangan: 20 satuan = 1 meter ---------- */
  buat('bayangan', isi => {
    const s = bidang(isi, 220, 'Tongkat dan pohon dengan bayangannya. Panjang kedua bayangan tertulis di bawah gambar.'), [, atas] = lapis(s, `<image href="${GAMBAR}bayangan.webp" width="360" height="220"/>`), kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const m = v => tulis(v, 1).replace(/,0$/, '') + ' m', g = geser(kot, 'Bayangan tongkat', [.6, 2, .1, 1.5 * .8], m, gambar), isiAngka = hasil(isi, ['Tinggi tongkat', 'Bayangan tongkat', 'Bayangan pohon']);
    function gambar(){
      const b = +g.v.toFixed(1), Y = 185, segitiga = (x, h) => { const u = x + h * b / 1.5 * 20, t = Y - h * 20, dx = 26 * b / 1.5; return garis([x, Y], [u, Y], TINTA, 6) + garis([x - dx, t - 26], [u, Y], J, 2.5, '6 5') + kata((x + u) / 2, Y + 27, m(h * b / 1.5)); };
      atas.innerHTML = segitiga(24, 1.5) + segitiga(130, 6); isiAngka('1,5 m', m(b), m(4 * b)); lapor(isi, {b});
    }
    gambar();
  });
  misi('bayangan', {satu: k => k.b === 1, sama: k => k.b === 1.5});

  /* ---------- 6. cermin: 28 satuan = 1 meter ---------- */
  buat('cermin', isi => {
    const s = bidang(isi, 230, 'Pengamat, cermin di tanah, dan tiang bendera. Di bawah gambar tertulis apakah puncak tiang terlihat di cermin.'), U = 28, X = 96, Y = 200;
    const [dasar, atas] = lapis(s, `<image href="${GAMBAR}cermin-dan-tiang.webp" width="360" height="230"/><g class="orang"><image href="${GAMBAR}pengamat.webp" x="-20" y="-55" width="40" height="60"/></g>`), orang = dasar.querySelector('.orang');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const m = v => tulis(v, 1).replace(/,0$/, '') + ' m', g = geser(kot, 'Jarak pengamat ke cermin', [1, 3, .1, 2.8], m, gambar), isiAngka = hasil(isi, ['Tinggi mata', 'Jarak ke cermin', 'Di cermin terlihat']);
    function gambar(){
      const d = +g.v.toFixed(1), x = X - d * U, h = .75 * d, pas = Math.abs(h - 1.5) < .001; orang.setAttribute('transform', `translate(${r1(x)} ${Y})`);
      atas.innerHTML = garis([320, 32], [X, Y], J, 2.5, '6 5') + garis([X, Y], [x, Y - h * U], J, 2.5, '6 5') + `<circle cx="${r1(x)}" cy="${Y - 1.5 * U}" r="4" fill="${pas ? H : 'var(--surface)'}" stroke="var(--ink)" stroke-width="1.5"/>` + kata(208, 222, '8 m') + kata((x + X) / 2, 222, m(d));
      isiAngka('1,5 m', m(d), pas ? 'puncak tiang' : h > 1.5 ? 'bagian bawah tiang' : 'langit'); lapor(isi, {pas});
    }
    gambar();
  });
  misi('cermin', {tepat: k => k.pas});
})();
