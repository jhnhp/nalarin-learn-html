/* Alat bab Kesebangunan: busur yang diputar dan sudut di antara jarum jam. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, hasil, seret} = Alat;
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
})();
