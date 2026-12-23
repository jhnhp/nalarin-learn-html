/* Alat bab Transformasi Fungsi. Bendanya render Blender, adegannya di contoh/blender/adegan_m11_transformasi.py.
   keluarga, naik, samping, gapura, cermin, cermin-tegak, regang, pegas, urutan, voli, luruh.
   Arti warnanya tetap: kelabu putus-putus fungsi asal, biru hasilnya, jingga titik yang diikuti, hijau garis bantu (cermin, asimtot, sasaran). */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)', ASAL = `stroke-dasharray="6 5" stroke-width="2.6"`;
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t.replace(/ = /g, '\u00a0=\u00a0'); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const judul = isi => { const j = el('<div style="font:800 20px var(--display);margin:10px 0 8px;min-height:1.3em"></div>'); isi.appendChild(j); return j; };
  const suku = k => k ? (k < 0 ? ' − ' : ' + ') + desimal(Math.abs(k)) : '', dalam = h => h ? `x${suku(-h)}` : 'x', kurung = h => h ? `(${dalam(h)})` : 'x', titikT = (x, y) => `(${desimal(x)}${Number.isInteger(x) && Number.isInteger(y) ? ',' : ';'}\u00a0${desimal(y)})`;
  const arah = (v, plus, minus) => v ? `${desimal(Math.abs(v))} satuan ke ${v > 0 ? plus : minus}` : '';

  // bidang koordinat: (cx, cy) letak titik asal, ux dan uy panjang satu satuan. Kurvanya terputus di tempat fungsinya tidak punya nilai.
  const kisi = ({cx, cy, ux, uy = ux, x: [x0, x1], y: [y0, y1], lx = 1, ly = 1, lt = lx, nx = 'x', ny = 'y', dy = -8}) => {
    const X = a => r1(cx + a * ux), Y = b => r1(cy - b * uy), T = (x, y, t, a = 'middle') => teks(x, y, t, warna(SAMAR, `font-size:13px;font-weight:600;text-anchor:${a}`)); let o = '', label = '';
    for(let i = Math.ceil(x0 / lx) * lx; i <= x1 + 1e-9; i += lx) o += `<path d="M${X(i)} ${Y(y0)}V${Y(y1)}" stroke="var(--line-2)"/>`;
    for(let j = Math.ceil(y0 / ly) * ly; j <= y1 + 1e-9; j += ly) o += `<path d="M${X(x0)} ${Y(j)}H${X(x1)}" stroke="var(--line-2)"/>`;
    o += `<path d="M${X(x0)} ${Y(0)}H${X(x1) + 8}M${X(0)} ${Y(y0)}V${Y(y1) - 8}" stroke="var(--ink)" stroke-width="1.8"/>`;
    for(let i = Math.ceil(x0 / lt) * lt; i <= x1 + 1e-9; i += lt) if(i || x0 >= 0) label += T(X(i), Y(0) + 16, tulis(i));
    for(let j = Math.ceil(y0 / ly) * ly; j <= y1 + 1e-9; j += ly) if(j && (ly > 1 || uy >= 17 || j % 2 === 0)) label += T(X(0) - 6, Y(j) + 4.5, tulis(j), 'end');
    label += T(X(x1) + 7, Y(0) + dy, nx, 'end') + T(X(0) + 8, Y(y1) + 3, ny, 'start');
    const potong = isi => { const u = X(x0), v = Y(y1), l = r1(X(x1) - u), t = r1(Y(y0) - v); return `<svg x="${u}" y="${v}" width="${l}" height="${t}" viewBox="${u} ${v} ${l} ${t}">${isi}</svg>`; };
    const kurva = (f, w, a = '', p = x0, q = x1) => { let d = '', pena = false; for(let i = 0; i <= 480; i++){ const x = p + (q - p) * i / 480, y = f(x); if(!Number.isFinite(y) || Math.abs(y) > 60){ pena = false; continue; } d += (pena ? 'L' : 'M') + (cx + x * ux).toFixed(1) + ' ' + (cy - y * uy).toFixed(1); pena = true; } return potong(`<path d="${d}" fill="none" stroke="${w}" stroke-width="3.6" stroke-linejoin="round" ${a}/>`); };
    const di = (a, b) => a >= x0 - .01 && a <= x1 + .01 && b >= y0 - .01 && b <= y1 + .01;
    return {o, label, X, Y, kurva, potong, di, titik: (a, b, w, r = 6) => di(a, b) ? `<circle cx="${X(a)}" cy="${Y(b)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>` : '',
      // nama titik, digeser ke dalam kalau dekat tepi
      nama: (a, b, t, w, dy = -12) => di(a, b) ? teks(Math.max(34, Math.min(326, X(a))), Math.max(16, Y(b) + dy), t, warna(w)) : '',
      datar: (b, w, a = '') => `<path d="M${X(x0)} ${Y(b)}H${X(x1)}" stroke="${w}" stroke-width="2.4" ${a}/>`, tegak: (c, w, a = '') => `<path d="M${X(c)} ${Y(y0)}V${Y(y1)}" stroke="${w}" stroke-width="2.4" ${a}/>`};
  };
  const PUTUS = 'stroke-dasharray="7 5"', akar = x => x < 0 ? NaN : Math.sqrt(x);

  /* ---------- 1. enam fungsi dasar ---------- */
  buat('keluarga', isi => {
    const S = [['x', x => x, 'Garis lurus. Setiap x naik 1, y ikut naik 1.'], ['x²', x => x * x, 'Parabola. Kiri dan kanannya sama tinggi.'], ['|x|', Math.abs, 'Berbentuk V. Nilainya jarak x dari nol.'], ['√x', akar, 'Mulai dari titik asal, lalu naik makin landai ke kanan.'], ['2ˣ', x => 2 ** x, 'Selalu positif. Setiap x naik 1, nilainya berlipat dua.'], ['1/x', x => x === 0 ? NaN : 1 / x, 'Dua cabang yang tidak pernah menyentuh kedua sumbu.']];
    const K = kisi({cx: 180, cy: 150, ux: 26, x: [-6, 6], y: [-4, 5]}); let n = 0; const pilih = segmen(isi, 'Pilih fungsi', S.map(q => q[0]), i => { n = i; segar(); }), j = judul(isi), s = bidang(isi, 268, 'Grafik fungsi dasar yang dipilih, dengan satu titik yang bisa digeser'), k = kendali(isi), g = geser(k, 'x', [-4, 4, 1, 2], v => tulis(v), segar), kata = kabar(isi);
    function segar(){
      const [nama, f, ciri] = S[n], x = g.v, y = f(x), ada = Number.isFinite(y); j.textContent = 'y = ' + nama;
      s.innerHTML = K.o + K.kurva(f, D) + K.label + (ada ? (K.di(x, y) ? `<path d="M${K.X(x)} ${K.Y(0)}V${K.Y(y)}" stroke="${J}" stroke-width="2" ${PUTUS}/>` : '') + K.titik(x, y, J, 7) : K.tegak(x, J, PUTUS));
      kata(ada ? `Untuk x = ${tulis(x)}, nilainya <b>${desimal(y, 4)}</b>${K.di(x, y) ? '' : ', di luar gambar'}. ${ciri}` : `Untuk x = ${tulis(x)}, fungsinya <b>tidak punya nilai</b>. ${nama === '√x' ? 'Akar bilangan negatif bukan bilangan real.' : 'Pembagian dengan nol tidak terdefinisi.'}`); lapor(isi, {nama, x, ada});
    }
    pilih(0); segar();
  });
  misi('keluarga', {akar: k => k.nama === '√x' && !k.ada, nol: k => k.nama === '1/x' && !k.ada, kecil: k => k.nama === '2ˣ' && k.x === -4});

  /* ---------- 2. naik dan turun: untaian lampu y = ¼x², panjangnya 8 satuan ---------- */
  buat('naik', isi => {
    const S = [['Untaian lampu', x => x * x / 4, '¼x²', [4, 4]], ['2ˣ', x => 2 ** x, '2ˣ', [1, 2]]], K = kisi({cx: 180, cy: 172, ux: 20, x: [-8, 8], y: [-4, 8], lt: 2}); let n = 0; const pilih = segmen(isi, 'Pilih fungsi', S.map(q => q[0]), i => { n = i; segar(); }), j = judul(isi), s = bidang(isi, 262, 'Grafik yang bisa dinaikkan dan diturunkan'), k = kendali(isi), g = geser(k, 'k', [-4, 4, 1, 1], v => tulis(v), segar), kata = kabar(isi);
    function segar(){
      const [, f, nama, [p, q]] = S[n], v = g.v, h = x => f(x) + v, rentang = n ? [-8, 8] : [-4, 4]; j.textContent = `y = ${nama}${suku(v)}`;
      s.innerHTML = K.o + (n ? '' : K.potong(gambar('untaian', K.X(-5), K.Y(5 + v), 200, 120))) + K.kurva(f, SAMAR, ASAL, ...rentang) + (n ? K.datar(v, H, PUTUS) : '') + K.kurva(h, D, n ? '' : 'stroke-opacity=".55" stroke-width="2.4"', ...rentang) + K.label + (v ? `<path d="M${K.X(p)} ${K.Y(q)}V${K.Y(q + v)}" stroke="${J}" stroke-width="2.4"/>` : '') + K.titik(p, q, SAMAR, 5) + K.titik(p, q + v, J, 7) + (n ? '' : K.titik(0, v, J, 7));
      kata((v ? `Semua titik pindah <b>${arah(v, 'atas', 'bawah')}</b>. ` : 'Belum digeser. ') + (n ? `Garis hijau adalah asimtotnya, sekarang di <b>y = ${tulis(v)}</b>.` : `Titik terendahnya setinggi <b>${tulis(v)}</b>, kedua ujungnya setinggi <b>${tulis(4 + v)}</b>.`)); lapor(isi, {n, v});
    }
    pilih(0); segar();
  });
  misi('naik', {tiga: k => k.n === 0 && k.v === 3, satu: k => k.n === 0 && k.v === -3, asimtot: k => k.n === 1 && k.v === -2});

  /* ---------- 3. kanan dan kiri ---------- */
  buat('samping', isi => {
    const S = [['x²', x => x * x, h => h ? `(${dalam(h)})²` : 'x²', [2, 4]], ['√x', akar, h => h ? `√(${dalam(h)})` : '√x', [4, 2]]], K = kisi({cx: 180, cy: 156, ux: 22, x: [-7, 7], y: [-1, 6]}); let n = 0; const pilih = segmen(isi, 'Pilih fungsi', S.map(q => 'y = ' + q[0]), i => { n = i; segar(); }), j = judul(isi), s = bidang(isi, 184, 'Grafik yang bisa digeser ke kanan dan ke kiri'), k = kendali(isi), g = geser(k, 'h', [-5, 5, 1, 1], v => tulis(v), segar), kata = kabar(isi);
    function segar(){
      const [, f, tulisan, [p, q]] = S[n], h = g.v; j.textContent = 'y = ' + tulisan(h);
      s.innerHTML = K.o + K.kurva(f, SAMAR, ASAL) + K.kurva(x => f(x - h), D) + K.label + (h && K.di(p + h, q) ? `<path d="M${K.X(p)} ${K.Y(q)}H${K.X(p + h)}" stroke="${J}" stroke-width="2.4"/>` : '') + K.titik(p, q, SAMAR, 5) + K.titik(p + h, q, J, 7) + K.titik(h, 0, J, 7);
      kata(h ? `Isi kurungnya, ${dalam(h)}, bernilai nol saat <b>x = ${tulis(h)}</b>. Ke sanalah ${n ? 'pangkal' : 'puncak'} grafiknya pindah: <b>${arah(h, 'kanan', 'kiri')}</b>.` : 'Belum digeser.'); lapor(isi, {n, h});
    }
    pilih(0); segar();
  });
  misi('samping', {empat: k => k.n === 0 && k.h === 4, lewat: k => k.n === 0 && k.h === -3, akar: k => k.n === 1 && k.h === -2});

  /* ---------- 4. gapura y = 4 − x² yang dipindahkan; satu satuan = 22 ---------- */
  buat('gapura', isi => {
    const S = [[-4, 1], [3, 2], [4, -3]], K = kisi({cx: 180, cy: 150, ux: 22, x: [-7, 7], y: [-4, 6]}), f = x => Math.abs(x) <= 2.001 ? 4 - x * x : NaN; let n = 0; const pilih = segmen(isi, 'Pilih tempat', ['Tempat 1', 'Tempat 2', 'Tempat 3'], i => { n = i; segar(); }), j = judul(isi), s = bidang(isi, 246, 'Gapura parabola yang dipindahkan ke tempat bertanda hijau'), k = kendali(isi), a = geser(k, 'h', [-5, 5, 1, 0], v => tulis(v), segar), b = geser(k, 'k', [-4, 2, 1, 0], v => tulis(v), segar), kata = kabar(isi);
    function segar(){
      const h = a.v, v = b.v, [p, q] = S[n], pas = h === p && v === q; j.textContent = `y = f(${dalam(h)})${suku(v)}`;
      const hasil = x => f(x - h) + v, kaki = (u, w, c, g = '') => `<path d="M${K.X(u - 2)} ${K.Y(w)}H${K.X(u + 2)}" stroke="${c}" stroke-width="2.4" ${g}/>`;
      s.innerHTML = K.o + K.kurva(f, SAMAR, ASAL) + kaki(p, q, H, PUTUS) + K.kurva(x => f(x - p) + q, H, 'stroke-width="3" ' + PUTUS) + gambar('gapura', K.X(h - 3), K.Y(5 + v), 132, 132) + K.kurva(hasil, D, 'stroke-width="2.6"') + K.label + K.titik(0, 4, SAMAR, 5) + K.titik(h, 4 + v, J, 7);
      kata(pas ? `Pas. Puncaknya pindah dari (0, 4) ke <b>${titikT(h, 4 + v)}</b>.` : `Puncaknya sekarang di ${titikT(h, 4 + v)}. Sasarannya ${titikT(p, 4 + q)}.`, pas ? 'ok' : ''); lapor(isi, {n, pas});
    }
    pilih(0); segar();
  });
  misi('gapura', {satu: k => k.n === 0 && k.pas, dua: k => k.n === 1 && k.pas, tiga: k => k.n === 2 && k.pas});

  /* ---------- 5. cermin mendatar y = c ---------- */
  buat('cermin', isi => {
    const S = [['(x + 1)² + 2', x => (x + 1) ** 2 + 2, c => `−(x + 1)²${suku(2 * c - 2)}`, [-2, -1, 1]], ['2ˣ', x => 2 ** x, c => `−2ˣ${suku(2 * c)}`, [0, 1, 2]]], K = kisi({cx: 180, cy: 148, ux: 26, uy: 17, x: [-6, 6], y: [-7, 8]}); let n = 0; const pilih = segmen(isi, 'Pilih fungsi', S.map(q => 'y = ' + q[0]), i => { n = i; segar(); }), j = judul(isi), s = bidang(isi, 276, 'Grafik dan bayangannya terhadap cermin mendatar'), k = kendali(isi), g = geser(k, 'Letak cermin (c)', [-1, 4, 1, 1], v => 'y = ' + tulis(v), segar), kata = kabar(isi);
    function segar(){
      const [, f, tulisan, P] = S[n], c = g.v, b = x => 2 * c - f(x); j.textContent = 'y = ' + tulisan(c);
      s.innerHTML = K.o + K.kurva(f, SAMAR, ASAL) + K.kurva(b, D) + K.datar(c, H, 'stroke-width="4"') + K.label + P.map(x => K.di(x, b(x)) ? `<path d="M${K.X(x)} ${K.Y(f(x))}V${K.Y(b(x))}" stroke="${J}" stroke-width="2" ${PUTUS}/>` + K.titik(x, f(x), SAMAR, 5) + K.titik(x, b(x), J, 6.5) : '').join('');
      const x = P[1], d = f(x) - c; kata(`Titik ${titikT(x, f(x))} ${d ? `berjarak ${tulis(Math.abs(d))} dari cermin. Bayangannya sama jauh di sisi lain, di <b>${titikT(x, b(x))}</b>.` : 'tepat di cermin, jadi tidak pindah.'}${n ? ` Asimtot bayangannya y = ${tulis(2 * c)}.` : ''}`); lapor(isi, {n, c});
    }
    pilih(0); segar();
  });
  misi('cermin', {sumbu: k => k.n === 0 && k.c === 0, sentuh: k => k.n === 0 && k.c === 2, asimtot: k => k.n === 1 && k.c === 3});

  /* ---------- 6. cermin tegak x = c ---------- */
  buat('cermin-tegak', isi => {
    const S = [['√x', akar, c => `√(${c ? desimal(2 * c) + ' − x' : '−x'})`, [1, 4]], ['2ˣ', x => 2 ** x, c => c ? `2<sup>${desimal(2 * c)} − x</sup>` : '2⁻ˣ', [1, 2]], ['x² − 3', x => x * x - 3, c => c ? `(${desimal(2 * c)} − x)² − 3` : '(−x)² − 3', [1, 2]]], K = kisi({cx: 180, cy: 128, ux: 24, x: [-7, 7], y: [-4, 5]}); let n = 0; const pilih = segmen(isi, 'Pilih fungsi', S.map(q => 'y = ' + q[0]), i => { n = i; segar(); }), j = judul(isi), s = bidang(isi, 232, 'Grafik dan bayangannya terhadap cermin tegak'), k = kendali(isi), g = geser(k, 'Letak cermin (c)', [-3, 3, 1, 1], v => 'x = ' + tulis(v), segar), kata = kabar(isi);
    function segar(){
      const [, f, tulisan, P] = S[n], c = g.v, b = x => f(2 * c - x), sama = n === 2 && !c; j.innerHTML = 'y = ' + tulisan(c);
      s.innerHTML = K.o + K.kurva(b, D) + K.kurva(f, sama ? 'var(--ink)' : SAMAR, ASAL) + K.tegak(c, H, 'stroke-width="4"') + K.label + P.map(x => K.di(2 * c - x, f(x)) ? `<path d="M${K.X(x)} ${K.Y(f(x))}H${K.X(2 * c - x)}" stroke="${J}" stroke-width="2" ${PUTUS}/>` + K.titik(x, f(x), SAMAR, 5) + K.titik(2 * c - x, f(x), J, 6.5) : '').join('');
      kata(sama ? 'Bayangannya <b>menimpa grafik asalnya</b>. Fungsi seperti ini disebut fungsi genap.' : `Titik ${titikT(P[0], f(P[0]))} pindah ke <b>${titikT(2 * c - P[0], f(P[0]))}</b>. Tingginya tetap.`, sama ? 'ok' : ''); lapor(isi, {n, c});
    }
    pilih(0); segar();
  });
  misi('cermin-tegak', {turun: k => k.n === 1 && k.c === 0, pangkal: k => k.n === 0 && k.c === 2, genap: k => k.n === 2 && k.c === 0});

  /* ---------- 7. peregangan tegak: f(x) = ½x² − 2 ---------- */
  buat('regang', isi => {
    const f = x => x * x / 2 - 2, K = kisi({cx: 180, cy: 132, ux: 28, uy: 17, x: [-5, 5], y: [-7, 7]}), j = judul(isi), s = bidang(isi, 262, 'Grafik yang bisa ditarik ke atas dan ke bawah dari sumbu x'), k = kendali(isi), g = geser(k, 'a', [-3, 3, .5, 1.5], v => desimal(v), segar), kata = kabar(isi);
    function segar(){
      const a = g.v, h = x => a * f(x), P = [-3, -1, 0, 1, 3]; j.textContent = `y = ${a === 1 ? '' : a === -1 ? '−' : a ? desimal(a) + ' · ' : ''}${a ? 'f(x)' : '0'}`;
      s.innerHTML = K.o + K.kurva(f, SAMAR, ASAL) + K.kurva(h, D) + K.label + P.map(x => K.di(x, h(x)) && Math.abs(h(x) - f(x)) * 17 > 4 ? `<path d="M${K.X(x)} ${K.Y(f(x))}V${K.Y(h(x))}" stroke="${J}" stroke-width="2.4"/>` : '').join('') + P.map(x => K.titik(x, f(x), SAMAR, 4) + K.titik(x, h(x), J, 6)).join('') + K.titik(-2, 0, H, 7.5) + K.titik(2, 0, H, 7.5);
      kata(a ? `Titik (0, −2) pindah ke <b>${titikT(0, -2 * a)}</b>. Kedua titik hijau <b>tidak bergerak</b>${a < 0 ? ', dan grafiknya terbalik' : ''}.` : 'Semua nilainya dikali nol, jadi yang tersisa hanya garis mendatar.'); lapor(isi, {a});
    }
    segar();
  });
  misi('regang', {dalam: k => k.a === 3, pipih: k => k.a === .5, balik: k => k.a === -2});

  /* ---------- 8. peregangan mendatar: pegas sepanjang 4 satuan, f(x) = 2x − ½x² ---------- */
  buat('pegas', isi => {
    const S = [['½', .5], ['1', 1], ['2', 2], ['4', 4]], K = kisi({cx: 26, cy: 118, ux: 36, uy: 36, x: [0, 8.6], y: [0, 2.6]}), f = x => x < 0 || x > 4.0001 ? NaN : 2 * x - x * x / 2; let n = 1; const pilih = segmen(isi, 'Pilih b', S.map(q => 'b = ' + q[0]), i => { n = i; segar(); }), j = judul(isi), s = bidang(isi, 190, 'Lengkung yang ditarik atau dimampatkan mendatar, dengan pegas di bawahnya'), kata = kabar(isi);
    function segar(){
      const [nama, b] = S[n], L = 4 / b; j.textContent = `y = f(${b === 1 ? '' : nama}x)`;
      s.innerHTML = K.o + K.kurva(f, SAMAR, ASAL, 0, 4) + K.kurva(x => f(b * x), D, '', 0, L) + K.label + gambar('pegas', K.X(0), 146, L * 36, 36, 'preserveAspectRatio="none"') + `<path d="M${K.X(L)} ${K.Y(0)}V186" stroke="${J}" stroke-width="2" ${PUTUS}/>` + K.titik(2, 2, SAMAR, 5) + K.titik(L / 2, 2, J, 7) + K.titik(L, 0, J, 7) + K.nama(b === 4 ? 1.35 : L / 2, 2, titikT(L / 2, 2), J);
      kata(b === 1 ? 'Ini panjang asalnya. Ujungnya di x = 4 dan puncaknya di (2, 2).' : `Setiap x menjadi <b>${b > 1 ? 'x : ' + nama : '2 kali x'}</b>, jadi lengkungnya ${b > 1 ? 'lebih sempit' : 'lebih lebar'}. Tingginya tetap 2.`); lapor(isi, {b});
    }
    pilih(1); segar();
  });
  misi('pegas', {dua: k => k.b === 2, delapan: k => k.b === .5, setengah: k => k.b === 4});

  /* ---------- 9. mesin urutan: y = a(bx − d)² + k, dimulai dari x² ---------- */
  buat('urutan', isi => {
    const T = [['Tarik tegak × 2', q => ({...q, a: q.a * 2, k: q.k * 2})], ['Naik 3', q => ({...q, k: q.k + 3})], ['Cermin sumbu x', q => ({...q, a: -q.a, k: -q.k})], ['Kanan 2', q => ({...q, d: q.d + 2 * q.b})], ['Mampat mendatar ½', q => ({...q, b: q.b * 2})]];
    const S = [['2x² + 6', x => 2 * x * x + 6], ['−x² + 3', x => 3 - x * x], ['(2x − 2)²', x => (2 * x - 2) ** 2]], K = kisi({cx: 180, cy: 172, ux: 26, uy: 13, x: [-6, 6], y: [-6, 12], ly: 2}); let n = 0, langkah = [];
    const pilih = segmen(isi, 'Pilih sasaran', S.map((q, i) => 'Sasaran ' + (i + 1)), i => { n = i; langkah = []; segar(); }), j = judul(isi), s = bidang(isi, 264, 'Grafik hasil beberapa langkah dan grafik sasarannya'), tombol = el(`<div class="deret" style="flex-wrap:wrap">${T.map(t => `<button type="button" class="btn sm">${t[0]}</button>`).join('')}<button type="button" class="btn sm">Ulangi</button></div>`); isi.appendChild(tombol); const kata = kabar(isi), B = [...tombol.children];
    const tulisan = ({a, b, d, k}) => { const i = b === 1 ? kurung(d) : `(${b}x${suku(-d)})`; return `${a === 1 ? '' : a === -1 ? '−' : desimal(a)}${i}²${suku(k)}`; };
    B.forEach((t, i) => { t.onclick = () => { if(i === T.length) langkah = []; else if(langkah.length < 4) langkah.push(i); segar(); }; });
    function segar(){
      const q = langkah.reduce((p, i) => T[i][1](p), {a: 1, b: 1, d: 0, k: 0}), g = x => q.a * (q.b * x - q.d) ** 2 + q.k, t = S[n][1], pas = [-2, 0, 1, 3].every(x => Math.abs(g(x) - t(x)) < 1e-9); j.textContent = 'y = ' + tulisan(q); B.slice(0, -1).forEach(b => { b.disabled = langkah.length >= 4; });
      s.innerHTML = K.o + K.kurva(g, D) + K.kurva(t, H, 'stroke-width="3" ' + PUTUS) + K.label + K.titik(q.d / q.b, q.k, J, 7);
      kata(`Sasaran: <b>y = ${S[n][0]}</b>. ` + (pas ? 'Tepat. ' : langkah.length === 4 ? 'Sudah empat langkah. Tekan Ulangi. ' : '') + (langkah.length ? 'Langkahmu: ' + langkah.map(i => T[i][0].toLowerCase()).join(', lalu ') + '.' : 'Mulai dari y = x², lalu pilih langkahnya.'), pas ? 'ok' : ''); lapor(isi, {n, pas});
    }
    pilih(0); segar();
  });
  misi('urutan', {satu: k => k.n === 0 && k.pas, dua: k => k.n === 1 && k.pas, tiga: k => k.n === 2 && k.pas});

  /* ---------- 10. lintasan bola voli; 1 m = 26 satuan, net di x = 6 ---------- */
  buat('voli', isi => {
    const S = [['Umpan', -.25, 4, 5, [0, 1, 2, 4, 6, 8]], ['Servis pelan', -.1, 5, 4, [0, 2, 4, 6, 8, 10]], ['Dari kanan', -.2, 8, 4, [4, 5, 6, 8, 10, 11]]], K = kisi({cx: 26, cy: 178, ux: 26, x: [0, 12], y: [0, 6], nx: 'x (m)', ny: 'y (m)'}); let n = 0; const pilih = segmen(isi, 'Pilih lemparan', S.map(q => q[0]), i => { n = i; segar(); }), j = judul(isi), s = bidang(isi, 204, 'Lapangan voli dari samping, dengan titik-titik letak bola dan parabola yang bisa diatur'), [, atas] = lapis(s, gambar('lapangan', 0, 0, 360, 204)), k = kendali(isi), a = geser(k, 'a', [-.5, 0, .05, -.05], v => desimal(v), segar), h = geser(k, 'h', [0, 10, 1, 2], v => tulis(v), segar), t = geser(k, 'k', [0, 6, 1, 3], v => tulis(v), segar), kata = kabar(isi);
    // latarnya foto siang hari, jadi warna grafiknya tetap warna terang walaupun temanya gelap
    atas.style.cssText = '--ink:#0a0f2c;--muted:#3f4768;--surface:#fff;--line-2:rgba(10,15,44,.15);--w-d:#2447f9;--w-s:#0f8f7a;--w-j:#d98200';
    function segar(){
      const [p, q, r] = [a.v, h.v, t.v], [, A, B, C, P] = S[n], pas = Math.abs(p - A) < 1e-9 && q === B && r === C; j.textContent = `y = ${Math.abs(p) < 1e-9 ? tulis(r) : `${desimal(p)}${q ? `(x${suku(-q)})²` : 'x²'}${suku(r)}`}`;
      atas.innerHTML = K.o + K.kurva(x => p * (x - q) ** 2 + r, pas ? H : D) + K.label + P.map(x => `<circle cx="${K.X(x)}" cy="${K.Y(A * (x - B) ** 2 + C)}" r="6.5" fill="#f7d154" stroke="#2f62d9" stroke-width="2.4"/>`).join('') + K.titik(q, r, J, 6);
      kata(pas ? `Kurvanya melewati semua letak bola. Di atas net, x = 6, bolanya setinggi <b>${desimal(A * (6 - B) ** 2 + C)} m</b>.` : q === B && r === C ? 'Puncaknya sudah tepat. Sekarang atur a.' : 'Titik jingga adalah puncak kurvamu. Taruh di letak bola yang tertinggi.', pas ? 'ok' : ''); lapor(isi, {n, pas});
    }
    pilih(0); segar();
  });
  misi('voli', {umpan: k => k.n === 0 && k.pas, servis: k => k.n === 1 && k.pas, kanan: k => k.n === 2 && k.pas});

  /* ---------- 11. meluruh dan tumbuh: y = A · c^(t/T) + k; datanya rekaan ---------- */
  buat('luruh', isi => {
    const S = [{nama: 'Obat', c: .5, A: 200, T: 4, k: 0, G: {cx: 44, cy: 176, ux: 14.8, uy: .64, x: [0, 20], y: [0, 240], lx: 4, ly: 40, nx: 't (jam)', ny: 'mg', dy: 34}}, {nama: 'Teh', c: .5, A: 50, T: 15, k: 30, G: {cx: 44, cy: 176, ux: 4.93, uy: 1.7, x: [0, 60], y: [0, 90], lx: 15, ly: 10, nx: 't (menit)', ny: '°C', dy: 34}}, {nama: 'Bakteri', c: 2, A: 40, T: 3, k: 0, G: {cx: 44, cy: 176, ux: 24.6, uy: .22, x: [0, 12], y: [0, 700], lx: 3, ly: 100, nx: 't (jam)', ny: 'ribu sel', dy: 34}}];
    let n = 0; const pilih = segmen(isi, 'Pilih data', S.map(q => q.nama), i => { n = i; segar(); }), j = judul(isi), s = bidang(isi, 218, 'Titik data dan kurva eksponen yang bisa diatur'), k = kendali(isi), a = geser(k, 'A (tarik tegak)', [10, 240, 10, 100], v => tulis(v), segar), T = geser(k, 'T (tarik mendatar)', [1, 20, 1, 8], v => tulis(v), segar), u = geser(k, 'k (geser tegak)', [0, 40, 10, 0], v => tulis(v), segar), kata = kabar(isi);
    function segar(){
      const q = S[n], K = kisi(q.G), f = (A, B, C) => t => A * q.c ** (t / B) + C, g = f(a.v, T.v, u.v), benar = f(q.A, q.T, q.k), pas = a.v === q.A && T.v === q.T && u.v === q.k; j.innerHTML = `y = ${tulis(a.v)} · ${q.c === 2 ? '2' : '(½)'}<sup>t/${tulis(T.v)}</sup>${suku(u.v)}`;
      // kurvanya dipotong kisi pada |y| > 60, jadi di sini digambar dalam satuan ly
      const L = kisi({...q.G, uy: q.G.uy * q.G.ly, y: q.G.y.map(v => v / q.G.ly), ly: 1}); s.innerHTML = K.o + (u.v ? K.datar(u.v, H, PUTUS) : '') + L.kurva(t => g(t) / q.G.ly, pas ? H : D) + K.label + [0, 1, 2, 3, 4].map(i => i * q.G.lx).map(t => K.titik(t, benar(t), J, 6.5)).join('');
      kata(pas ? 'Kurvanya melewati semua titik data.' : `Di t = 0 kurvamu bernilai <b>${desimal(g(0))}</b>, datanya <b>${desimal(benar(0))}</b>. Bagian eksponennya ${q.c === 2 ? 'berlipat dua' : 'tinggal separuh'} setiap ${tulis(T.v)} ${q.nama === 'Teh' ? 'menit' : 'jam'}.`, pas ? 'ok' : ''); lapor(isi, {n, pas});
    }
    pilih(0); segar();
  });
  misi('luruh', {obat: k => k.n === 0 && k.pas, teh: k => k.n === 1 && k.pas, bakteri: k => k.n === 2 && k.pas});
})();
