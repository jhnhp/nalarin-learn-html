/* Alat bab Kesebangunan: busur yang diputar dan sudut di antara jarum jam. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil, seret} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');   // render Blender, adegannya di contoh/blender/adegan_kesebangunan.py
  const di = (cx, cy, r, a) => [cx + r * Math.cos(a * Math.PI / 180), cy - r * Math.sin(a * Math.PI / 180)].map(v => v.toFixed(1)).join(' ');
  const jenis = a => a === 0 || a === 360 ? 'berimpit' : a < 90 ? 'lancip' : a === 90 ? 'siku-siku' : a < 180 ? 'tumpul' : a === 180 ? 'lurus' : 'refleks';
  // satu batang dari lembar bilah-dan-jarum: porosnya 20 satuan dari kiri dan 10 satuan dari atas
  const batang = k => `<g class="batang"><svg x="-20" y="-10" width="160" height="20" viewBox="0 ${20 * k} 160 20"><image href="${GAMBAR}bilah-dan-jarum.webp" width="160" height="80"/></svg></g>`;
  // busur sudut dari arah a sebesar b, berlawanan arah jarum jam
  const lengkung = (cx, cy, r, a, b, warna) => b <= 0 ? '' : b >= 360 ? `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${warna}" fill-opacity=".22" stroke="${warna}" stroke-width="3"/>`
    : `<path d="M${cx} ${cy}L${di(cx, cy, r, a)}A${r} ${r} 0 ${b > 180 ? 1 : 0} 0 ${di(cx, cy, r, a + b)}Z" fill="${warna}" fill-opacity=".22"/><path d="M${di(cx, cy, r, a)}A${r} ${r} 0 ${b > 180 ? 1 : 0} 0 ${di(cx, cy, r, a + b)}" fill="none" stroke="${warna}" stroke-width="3"/>`;

  /* ---------- 1. busur satu lingkaran ---------- */
  buat('busur', isi => {
    const CX = 180, CY = 150, TINTA = '#14203f', s = bidang(isi, 300, 'Busur derajat satu lingkaran dengan dua bilah. Besar dan jenis sudutnya tertulis di bawah gambar.');
    let skala = '';
    for(let a = 0; a < 360; a += 5) skala += `<path d="M${di(CX, CY, 138, a)}L${di(CX, CY, a % 30 ? a % 10 ? 133 : 129 : 125, a)}" stroke="${TINTA}" stroke-width="${a % 30 ? 1 : 2}"/>`;
    for(let a = 0; a < 360; a += 30){ const [x, y] = di(CX, CY, 111, a).split(' '); skala += `<text x="${x}" y="${+y + 4.5}" font-size="13" font-weight="600" fill="${TINTA}" text-anchor="middle">${a}</text>`; }
    const [dasar, atas] = lapis(s, `<image href="${GAMBAR}busur-lingkaran.webp" width="360" height="300"/>${skala}<g class="isi"></g>${batang(0)}${batang(1)}`), [diam, putar] = dasar.querySelectorAll('.batang'), daerah = dasar.querySelector('.isi');
    diam.setAttribute('transform', `translate(${CX} ${CY}) scale(.78)`);
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const g = geser(kot, 'Bukaan bilah jingga', [0, 360, 1, 35], v => v + '°', gambar), isiAngka = hasil(isi, ['Besar sudut', 'Jenis']);
    s.style.touchAction = 'pan-y'; putar.style.cursor = 'grab';
    // yang diputar siswa bisa melewati 0 atau 360; di sana nilainya ditahan supaya tidak melompat
    seret(s, putar, (x, y) => { const a = (Math.round(Math.atan2(CY - y, x - CX) * 180 / Math.PI) + 360) % 360; if(Math.abs(a - g.v) < 180){ g.v = a; gambar(); } else if(g.v > 180 && g.v !== 360){ g.v = 360; gambar(); } else if(g.v && g.v <= 180){ g.v = 0; gambar(); } });
    function gambar(){
      const a = g.v; putar.setAttribute('transform', `translate(${CX} ${CY}) rotate(${-a}) scale(.78)`); daerah.innerHTML = lengkung(CX, CY, 46, 0, a, '#c2570c');
      const t = a > 28 ? di(CX, CY, 68, a / 2).split(' ') : null; atas.innerHTML = t ? `<text x="${t[0]}" y="${+t[1] + 6}" font-size="17" font-weight="800" fill="${TINTA}" text-anchor="middle" stroke="#fffdf7" stroke-width="4" paint-order="stroke" pointer-events="none">${a}°</text>` : '';
      isiAngka(a + '°', jenis(a)); lapor(isi, {a});
    }
    gambar();
  });
  misi('busur', {siku: k => k.a === 90, tumpul: k => k.a === 125, refleks: k => k.a === 270});

  /* ---------- 2. jarum jam ---------- */
  buat('jarum-jam', isi => {
    const CX = 180, CY = 130, s = bidang(isi, 260, 'Jam dinding. Waktu serta sudut di antara kedua jarumnya tertulis di bawah gambar.'); let angka = '';
    for(let i = 0; i < 60; i++) angka += `<path d="M${di(CX, CY, 100, i * 6)}L${di(CX, CY, i % 5 ? 96 : 92, i * 6)}" stroke="#2a2f3d" stroke-width="${i % 5 ? 1 : 2.4}"/>`;
    for(let i = 1; i <= 12; i++){ const [x, y] = di(CX, CY, 80, 90 - 30 * i).split(' '); angka += `<text x="${x}" y="${+y + 5.5}" font-size="16" font-weight="700" fill="#2a2f3d" text-anchor="middle">${i}</text>`; }
    const [dasar] = lapis(s, `<image href="${GAMBAR}jam-dinding.webp" x="50" width="260" height="260"/>${angka}<g class="isi"></g>${batang(2)}${batang(3)}`), [pendek, panjang] = dasar.querySelectorAll('.batang'), daerah = dasar.querySelector('.isi');
    const pukul = t => `${Math.floor(t / 60) || 12}.${String(t % 60).padStart(2, '0')}`, kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const g = geser(kot, 'Waktu', [0, 715, 5, 180], pukul, gambar), isiAngka = hasil(isi, ['Pukul', 'Sudut', 'Jenis']);
    function gambar(){
      const t = g.v, a = t / 2, b = t % 60 * 6, maju = (b - a + 360) % 360, sudut = Math.min(maju, 360 - maju);   // derajat dari angka 12, searah jarum jam
      pendek.setAttribute('transform', `translate(${CX} ${CY}) rotate(${a - 90})`); panjang.setAttribute('transform', `translate(${CX} ${CY}) rotate(${b - 90})`);
      daerah.innerHTML = lengkung(CX, CY, 38, 90 - (maju <= 180 ? b : a), sudut, '#c2570c'); isiAngka(pukul(t), tulis(sudut, sudut % 1 ? 1 : 0) + '°', jenis(sudut)); lapor(isi, {t, sudut});
    }
    gambar();
  });
  misi('jarum-jam', {setengah: k => k.t === 210, lurus: k => k.sudut === 180, sama: k => k.sudut === 75 && k.t !== 210});

  /* ---------- 3. gunting ---------- */
  const TINTA = '#14203f', angkaTepi = (x, y, t, warna = TINTA, tepi = '#fffdf7') => `<text x="${x}" y="${+y + 6}" font-size="16" font-weight="800" fill="${warna}" text-anchor="middle" stroke="${tepi}" stroke-width="4" paint-order="stroke" pointer-events="none">${t}</text>`;
  buat('gunting', isi => {
    const CX = 180, CY = 118, s = bidang(isi, 236, 'Gunting yang bisa dibuka. Besar keempat sudut di porosnya tertulis pada gambar.');
    const belah = k => `<g class="belah"><svg x="-100" y="-30" width="200" height="60" viewBox="0 ${60 * k} 200 60"><image href="${GAMBAR}belahan-gunting.webp" width="200" height="120"/></svg></g>`;
    const [dasar, atas] = lapis(s, belah(0) + belah(1)), b = dasar.querySelectorAll('.belah');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const g = geser(kot, 'Bukaan gunting', [10, 150, 1, 50], v => v + '°', gambar), isiAngka = hasil(isi, ['Sudut biru', 'Sudut jingga', 'Jumlahnya']);
    function gambar(){
      const a = g.v, h = a / 2; b[0].setAttribute('transform', `translate(${CX} ${CY}) rotate(${-h})`); b[1].setAttribute('transform', `translate(${CX} ${CY}) rotate(${h})`);
      const garis = q => `<path d="M${di(CX, CY, 116, q)}L${di(CX, CY, 116, q + 180)}" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="4 4"/>`, tulisan = (q, t, w) => { const [x, y] = di(CX, CY, 56, q).split(' '); return angkaTepi(x, y, t, w, 'var(--surface)'); };
      atas.innerHTML = garis(h) + garis(-h) + [[-h, a, 'd'], [h, 180 - a, 'j'], [180 - h, a, 'd'], [180 + h, 180 - a, 'j']].map(([q, l, w]) => lengkung(CX, CY, 30, q, l, `var(--w-${w})`) + tulisan(q + l / 2, l + '°', `var(--w-${w})`)).join('');
      isiAngka(a + '°', 180 - a + '°', '180°'); lapor(isi, {a});
    }
    gambar();
  });
  misi('gunting', {empatpuluh: k => k.a === 40, lima: k => k.a === 30, sama: k => k.a === 90});

  /* ---------- 4. satu bilah membagi sudut siku-siku atau sudut lurus ---------- */
  buat('pasangan', isi => {
    let penuh = 90; const pilih = segmen(isi, 'Sudut yang dibagi', ['Penyiku (90°)', 'Pelurus (180°)'], i => { penuh = i ? 180 : 90; g.r.max = penuh - 5; if(g.v > penuh - 5) g.v = penuh - 5; g.v = g.v; gambar(); });
    const s = bidang(isi, 220, 'Dua bilah biru dan satu bilah jingga yang membagi sudutnya. Besar kedua bagian tertulis pada gambar.');
    const [dasar, atas] = lapis(s, `<image href="${GAMBAR}meja.webp" width="360" height="220"/><g class="isi"></g>${batang(0)}${batang(0)}${batang(1)}`), b = dasar.querySelectorAll('.batang'), daerah = dasar.querySelector('.isi');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const g = geser(kot, 'Letak bilah jingga', [5, 85, 1, 25], v => v + '°', gambar), isiAngka = hasil(isi, ['Bagian pertama', 'Bagian kedua', 'Jumlahnya']);
    s.style.touchAction = 'pan-y'; seret(s, b[2], (x, y) => { const a = Math.atan2(182 - y, x - cx()) * 180 / Math.PI; g.v = Math.max(5, Math.min(penuh - 5, Math.round(a < -90 ? 180 : a))); gambar(); });
    const cx = () => penuh === 90 ? 118 : 180;
    function gambar(){
      const a = g.v, x = cx(), y = 182, w = (q, t) => { const [u, v] = di(x, y, 80, q).split(' '); return angkaTepi(u, v, t); };
      [0, penuh, a].forEach((q, i) => b[i].setAttribute('transform', `translate(${x} ${y}) rotate(${-q})`));
      daerah.innerHTML = lengkung(x, y, 58, 0, a, '#2f62d9') + lengkung(x, y, 50, a, penuh - a, '#c2570c'); atas.innerHTML = w(a / 2, a + '°') + w((a + penuh) / 2, penuh - a + '°');
      isiAngka(a + '°', penuh - a + '°', penuh + '°'); lapor(isi, {a: Math.min(a, penuh - a), penuh});
    }
    pilih(0); gambar();
  });
  misi('pasangan', {penyiku: k => k.penuh === 90 && k.a === 30, pelurus: k => k.penuh === 180 && k.a === 36});

  /* ---------- 5. tiga sudut segitiga disobek ---------- */
  buat('sobek', isi => {
    const A = [85, 132], B = [255, 132], O = [170, 206], C = [140, 38], W = ['#2f62d9', '#e08a1e', '#2f9e6b'], R = 32; let luar = 0;
    const pilih = segmen(isi, 'Sudut yang disusun', ['Sudut dalam', 'Sudut luar'], i => { luar = i; if(i) t.v = 0; gambar(); });
    const s = bidang(isi, 220, 'Segitiga kertas ABC. Ketiga sudutnya bisa disobek dan disusun; besarnya tertulis di bawah gambar.');
    const [, atas] = lapis(s, `<image href="${GAMBAR}meja.webp" width="360" height="220"/>`), titik = Alat.svg('g', {tabindex: '-1'}, s);
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const p = geser(kot, 'Letak titik C', [40, 320, 5, 140], () => '', () => { C[0] = p.v; gambar(); }), t = geser(kot, 'Sobek dan susun', [0, 100, 5, 0], v => v + '%', gambar), isiAngka = hasil(isi, ['Sudut A', 'Sudut B', 'Sudut C', 'Jumlah']);
    seret(s, titik, (x, y) => { C[0] = Math.round(Math.max(40, Math.min(320, x))); C[1] = Math.round(Math.max(22, Math.min(92, y))); p.v = C[0]; gambar(); });
    const potong = (pusat, awal, besar, warna, tuju, putar, q) => { const x = pusat[0] + (tuju[0] - pusat[0]) * q, y = pusat[1] + (tuju[1] - pusat[1]) * q, a = awal - putar * q; return `<path d="M${x} ${y}L${di(x, y, R, a)}A${R} ${R} 0 0 0 ${di(x, y, R, a + besar)}Z" fill="${warna}" stroke="#fffdf7" stroke-width="1.5"/>`; };
    function gambar(){
      const q = t.v / 100, der = (y, x) => Math.atan2(y, x) * 180 / Math.PI, a = Math.round(der(A[1] - C[1], C[0] - A[0])), b = Math.round(der(B[1] - C[1], B[0] - C[0])), c = 180 - a - b, tuju = luar ? B : O;
      const nama = (x, y, n) => angkaTepi(x, y, n);
      atas.innerHTML = `<path d="M${A}L${B}L${C}Z" fill="#fbf8ef" stroke="#c9b48c"/>` + (luar ? `<path d="M${B}H345" stroke="${TINTA}" stroke-width="2.5"/>` : `<path d="M60 ${O[1]}H280" stroke="${TINTA}" stroke-width="2.5"/>`)
        + (q ? [[A, 0, a], [C, 180 + a, c], ...(luar ? [] : [[B, 180 - b, b]])].map(([m, d, l]) => `<path d="M${m}L${di(m[0], m[1], R, d)}A${R} ${R} 0 0 0 ${di(m[0], m[1], R, d + l)}Z" fill="#b98a55" opacity=".55"/>`).join('') : '')
        + potong(B, 180 - b, b, W[2], luar ? B : O, 0, q) + potong(A, 0, a, W[0], tuju, 0, q) + potong(C, 180 + a, c, W[1], tuju, 180, q) + nama(A[0] - 14, A[1] + 4, 'A') + nama(B[0] + (luar ? 0 : 14), B[1] + (luar ? 18 : 4), 'B') + (luar ? angkaTepi(318, 96, `luar ${180 - b}°`) : '');
      titik.innerHTML = `<circle cx="${C[0]}" cy="${C[1]}" r="20" fill="transparent"/><circle cx="${C[0]}" cy="${C[1]}" r="6" fill="#fffdf7" stroke="${TINTA}" stroke-width="2.5"/>` + nama(C[0] + 18, C[1] - 6, 'C');
      isiAngka(a + '°', b + '°', c + '°', luar ? `A + C = ${a + c}°` : '180°'); lapor(isi, {q, luar, besar: Math.max(a, b, c)});
    }
    pilih(0); gambar();
  });
  misi('sobek', {dalam: k => !k.luar && k.q === 1, tumpul: k => !k.luar && k.q === 1 && k.besar > 90, luar: k => k.luar === 1 && k.q === 1});
})();
