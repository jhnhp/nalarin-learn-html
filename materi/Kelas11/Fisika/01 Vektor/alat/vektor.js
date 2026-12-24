/* Alat bab Vektor. Bendanya render Blender, adegannya di contoh/blender/adegan_f11_vektor.py.
   Pelajaran 1-4: petunjuk, pilah, kembar, formasi, sungai, urutan, ban, tiga-gaya.
   Warna: biru gaya atau vektor pertama, jingga vektor kedua atau perpindahan, hijau kecepatan, ungu resultan.
   Sudut selalu diukur dari sumbu x positif (kanan), berlawanan arah jarum jam. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, panah, panahTepi, tampil, goyang} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', TINTA = 'var(--ink)', SAMAR = 'var(--muted)', BURUK = 'var(--bad)';
  const r1 = v => +v.toFixed(1), rad = a => a * Math.PI / 180, der = a => a * 180 / Math.PI, cos = a => Math.cos(rad(a)), sin = a => Math.sin(rad(a)), arah = (x, y) => (der(Math.atan2(y, x)) + 360) % 360;
  const desimal = (v, maks = 1) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const gambar = (n, x, y, w, h, a = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  // gambar yang dipusatkan di (x, y) lalu diputar sejauh a derajat berlawanan arah jarum jam
  const putar = (n, x, y, w, h, a, lain = '') => `<g transform="translate(${r1(x)} ${r1(y)}) rotate(${r1(-a)})">${gambar(n, -w / 2, -h / 2, w, h, lain)}</g>`;
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, bulat = (x, y, w, r = 5) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  const garis = (d, w, tebal = 2, a = '') => `<path d="${d}" fill="none" stroke="${w}" stroke-width="${tebal}" ${a}/>`, putus = (d, w, tebal = 2) => garis(d, 'var(--surface)', tebal + 3, 'opacity=".75"') + garis(d, w, tebal, 'stroke-dasharray="6 5"');
  // busur sudut dari a0 ke a1 (derajat, berlawanan arah jarum jam)
  const busur = (x, y, r, a0, a1, w = TINTA, tebal = 2) => Math.abs(a1 - a0) < 1 ? '' : garis(`M${r1(x + r * cos(a0))} ${r1(y - r * sin(a0))}A${r} ${r} 0 ${Math.abs(a1 - a0) > 180 ? 1 : 0} ${a1 > a0 ? 0 : 1} ${r1(x + r * cos(a1))} ${r1(y - r * sin(a1))}`, 'var(--surface)', tebal + 3) + garis(`M${r1(x + r * cos(a0))} ${r1(y - r * sin(a0))}A${r} ${r} 0 ${Math.abs(a1 - a0) > 180 ? 1 : 0} ${a1 > a0 ? 0 : 1} ${r1(x + r * cos(a1))} ${r1(y - r * sin(a1))}`, w, tebal);
  // hitungan seperti "R = 5 N" pindah baris bersama-sama, tidak patah di tengahnya
  const rapat = t => t.replace(/ ([=≈+−×:]) /g, '\u00a0$1\u00a0').replace(/(\d) (km|cm|m\/s|m|N·m|N|J|s|kg)\b/g, '$1\u00a0$2');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el(`<div class="deret">${T.map(([t]) => `<button type="button" class="btn sm">${t}</button>`).join('')}</div>`); isi.appendChild(d); T.forEach(([, fn], i) => { d.children[i].onclick = fn; }); return [...d.children]; };
  const latar = (n, w, h) => gambar(n, 0, 0, w, h, 'preserveAspectRatio="none"');

  /* ---------- 1a. dari tugu ke warung: 1 m = 0,3 satuan, tugunya di (180, 135) ---------- */
  buat('petunjuk', isi => {
    let mode = 0; const T = [['Warung bakso', 300, 140, 0, -23], ['Masjid', 400, 30, 0, -24], ['Lapangan', 350, 250, 0, 28], ['Sekolah', 500, 325, 0, 27]], pilih = segmen(isi, 'Isi pesan', ['Hanya jarak', 'Jarak dan arah'], i => { mode = i; segar(); }), s = bidang(isi, 270, 'Peta kampung dari atas dengan tugu di tengahnya'), k = kendali(isi), r = geser(k, 'Jarak', [50, 550, 50, 200], v => v + ' m', segar), a = geser(k, 'Arah', [0, 355, 5, 60], v => v + '°', segar), kata = kabar(isi); s.style.marginTop = '12px';
    function segar(){
      const R = r.v * .3, x = 180 + R * cos(a.v), y = 135 - R * sin(a.v), kena = mode && T.find(t => t[1] === r.v && t[2] === a.v); let o = latar('kampung-atas', 360, 270);
      if(mode) o += putus('M180 135H262', TINTA) + busur(180, 135, 34, 0, a.v) + panahTepi(180, 135, x, y, J, 5) + teks(180 + 54 * cos(a.v / 2), 140 - 54 * sin(a.v / 2), a.v + '°') + teks(286, 140, 'timur 0°', warna(TINTA, 'font-size:13px'));
      else o += `<circle cx="180" cy="135" r="${r1(R)}" fill="none" stroke="var(--surface)" stroke-width="7" opacity=".8"/><circle cx="180" cy="135" r="${r1(R)}" fill="none" stroke="${J}" stroke-width="4"/>` + putus(`M180 135V${r1(135 - R)}`, TINTA) + teks(180, Math.max(16, 135 - R / 2), r.v + ' m');
      s.innerHTML = o + bulat(180, 135, TINTA, 5) + T.map(([n, jr, ar, dx, dy]) => teks(180 + jr * .3 * cos(ar) + dx, 139 - jr * .3 * sin(ar) + dy, n, warna(kena && kena[0] === n ? J : TINTA, 'font-size:13px'))).join('');
      tampil(a.g, mode === 1);
      kata(!mode ? `Semua titik di lingkaran ini berjarak ${r.v} m dari tugu.` : kena ? `${r.v} m dengan arah ${a.v}°: <b>tepat di ${kena[0].toLowerCase()}</b>.` : `${r.v} m dengan arah ${a.v}°. Belum sampai di tempat yang bernama.`, kena ? 'ok' : ''); lapor(isi, {mode, r: r.v, a: a.v});
    }
    pilih(0); segar();
  });
  misi('petunjuk', {lingkaran: k => !k.mode && k.r === 300, warung: k => k.mode && k.r === 300 && k.a === 140, masjid: k => k.mode && k.r === 400 && k.a === 30});

  /* ---------- 1b. memilah dua belas besaran ---------- */
  buat('pilah', isi => {
    const B = [['Massa', 'sekarung beras 10 kg', 0, 'Tidak ada massa 10 kg ke kiri.'], ['Gaya', 'dorongan 40 N pada pintu', 1, 'Didorong atau ditarik, hasilnya berbeda.'], ['Suhu', 'ruang kelas 30 °C', 0, 'Tanda minus pada suhu berarti di bawah nol, bukan arah.'], ['Perpindahan', 'bergeser 5 m ke utara', 1, 'Jauhnya dan arahnya sama-sama penting.'], ['Kuat arus', '2 A di kabel pengisi daya', 0, 'Arus punya arah aliran, tetapi di percabangan dijumlahkan seperti bilangan biasa.'], ['Percepatan', 'gravitasi 9,8 m/s²', 1, 'Arahnya selalu ke bawah.'], ['Energi kinetik', 'bola yang melaju 60 J', 0, 'Bola yang sama cepat punya energi yang sama, ke mana pun terbangnya.'], ['Momentum', 'truk yang sedang melaju', 1, 'Arahnya sama dengan arah kecepatannya.'], ['Tekanan', 'udara di dalam ban 220 kPa', 0, 'Udara di dalam ban menekan ke segala arah.'], ['Momen gaya', 'memutar baut dengan kunci pas', 1, 'Arahnya menunjukkan ke mana bautnya diputar.'], ['Daya', 'lampu 10 W', 0, 'Watt hanya menyebut seberapa cepat energinya dipakai.'], ['Induksi magnetik', 'medan di sekitar jarum kompas', 1, 'Jarum kompas menunjukkan arahnya.']];
    let i = 0, salah = 0, jawab = null; const kartu = el('<div style="background:var(--surface-2);border-radius:14px;padding:20px 16px;text-align:center" aria-live="polite"></div>'); isi.appendChild(kartu);
    const [b0, b1, lanjut] = deret(isi, ['Skalar', () => pilih(0)], ['Vektor', () => pilih(1)], ['Kartu berikutnya', () => { if(i === B.length){ i = salah = 0; } jawab = null; segar(); }]), kata = kabar(isi); b0.parentNode.style.justifyContent = 'center';
    function pilih(v){ jawab = v; if(v !== B[i][2]) salah++; i++; segar(); }
    function segar(){
      const usai = i === B.length, [n, c, v, sebab] = B[jawab === null ? i : i - 1], benar = jawab === v;
      kartu.innerHTML = `<div style="font-size:13px;color:var(--muted);font-weight:600">Kartu ${jawab === null ? i + 1 : i} dari ${B.length}</div><div style="font-family:var(--display);font-size:24px;font-weight:800;margin-top:4px">${n}</div><div style="color:var(--muted);margin-top:2px">${c}</div>`;
      [b0, b1].forEach(b => tampil(b, jawab === null)); tampil(lanjut, jawab !== null); lanjut.textContent = usai ? 'Ulangi dari awal' : 'Kartu berikutnya';
      kata(jawab === null ? (i ? `Salah sejauh ini: ${salah}.` : 'Apakah arahnya ikut menentukan?') : `<b>${benar ? 'Benar' : 'Bukan'}, ini ${v ? 'vektor' : 'skalar'}.</b> ${sebab}` + (usai ? ` Selesai dengan ${salah ? salah + ' kesalahan' : 'semuanya benar'}.` : ''), jawab === null ? '' : benar ? 'ok' : 'no'); lapor(isi, {usai: usai && jawab !== null, salah});
    }
    segar();
  });
  misi('pilah', {habis: k => k.usai, bersih: k => k.usai && k.salah <= 1});

  /* ---------- 2a. mencari anak panah yang sama: 1 petak = 24 satuan, A = (2, 1) ---------- */
  buat('kembar', isi => {
    const P = [[1, 1, 2, 1], [9, 2, -2, -1], [10, 1, 4, 2], [1, 7, 2, -1], [6, 5, 2, 1], [12.5, 4, 1, 2], [4, 4, -2, -1], [5, 9, -4, -2], [6.5, 7, 4, 2]], Q = [['A', 2, 1], ['−A', -2, -1], ['2A', 4, 2]];
    let q = 0; const temu = Q.map(() => new Set()), pilih = segmen(isi, 'Yang dicari', ['Sama dengan A', 'Sama dengan −A', 'Sama dengan 2A'], i => { q = i; segar(); }), s = bidang(isi, 268, 'Sembilan anak panah di kertas berpetak dan satu anak panah A sebagai contoh'), kata = kabar(isi); s.style.marginTop = '12px';
    const X = v => 12 + v * 24, Y = v => 256 - v * 24, sama = p => p[2] === Q[q][1] && p[3] === Q[q][2];
    function pilihPanah(i){
      const p = P[i], [n, x, y] = Q[q], L = Math.hypot(p[2], p[3]), M = Math.hypot(x, y), silang = p[2] * y - p[3] * x, titik = p[2] * x + p[3] * y;
      if(sama(p)){ temu[q].add(i); segar(); return; }
      kata(Math.abs(silang) < 1e-9 ? (titik < 0 ? `Garisnya sejajar, tetapi arahnya berlawanan dengan ${n}.` : `Arahnya sama dengan ${n}, tetapi panjangnya berbeda.`) : Math.abs(L - M) < 1e-9 ? `Panjangnya sama dengan ${n}, tetapi arahnya berbeda.` : `Panjang dan arahnya berbeda dari ${n}.`, 'no'); goyang(s.querySelector(`[data-i="${i}"]`));
    }
    function segar(){
      let o = ''; for(let i = 0; i <= 14; i++) o += garis(`M${X(i)} ${Y(0)}V${Y(10)}`, 'var(--line)', 1); for(let j = 0; j <= 10; j++) o += garis(`M${X(0)} ${Y(j)}H${X(14)}`, 'var(--line)', 1);
      const banyak = P.filter(sama).length, dapat = temu[q].size; o += `<rect x="${X(0)}" y="${Y(10)}" width="96" height="60" rx="8" fill="var(--surface)" stroke="var(--line-2)"/>` + panah(X(.7), Y(8.4), X(2.7), Y(9.4), D, 5) + teks(X(3.4), Y(8.6), 'A', warna(D, 'font-size:16px'));
      P.forEach((p, i) => { const [x, y, a, b] = p, kena = temu[q].has(i); o += `<g data-i="${i}" role="button" tabindex="0" aria-label="Anak panah ${i + 1}" style="cursor:pointer">` + garis(`M${X(x)} ${Y(y)}L${X(x + a)} ${Y(y + b)}`, 'transparent', 30) + panah(X(x), Y(y), X(x + a), Y(y + b), kena ? H : TINTA, 4.5) + '</g>'; });
      s.innerHTML = o; s.querySelectorAll('[data-i]').forEach(g => { g.onclick = () => pilihPanah(+g.dataset.i); g.onkeydown = e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); pilihPanah(+g.dataset.i); } }; });
      kata(dapat === banyak ? `Semuanya ketemu. Tempatnya berbeda, tetapi panjang dan arahnya sama dengan ${Q[q][0]}.` : `Ketuk semua yang sama dengan <b>${Q[q][0]}</b>. Ketemu ${dapat} dari ${banyak}.`, dapat === banyak ? 'ok' : ''); lapor(isi, {n: temu.map((t, i) => t.size === P.filter(p => p[2] === Q[i][1] && p[3] === Q[i][2]).length)});
    }
    pilih(0); segar();
  });
  misi('kembar', {sama: k => k.n[0], lawan: k => k.n[1], dua: k => k.n[2]});

  /* ---------- 2b. lima drone, satu perintah: A = 10 m dengan arah 37 derajat, 1 m = 5 satuan ---------- */
  buat('formasi', isi => {
    const F = [[180, 92], [150, 108], [210, 108], [120, 124], [240, 124]], s = bidang(isi, 250, 'Lima drone di langit malam yang bergeser bersama'), k = kendali(isi), g = geser(k, 'Pengali k', [-2, 2, .5, 1], v => desimal(v), segar), angka = hasil(isi, ['Jauhnya', 'Arahnya']); 
    const drone = (x, y, a = '') => gambar('drone', x - 17, y - 9, 34, 17, a);
    function segar(){
      const q = g.v, dx = 40 * q, dy = -30 * q; let o = latar('langit-malam', 360, 250);
      if(q) F.forEach(([x, y]) => { o += drone(x, y, 'opacity=".38"') + panahTepi(x, y, x + dx, y + dy, J, 4); }); F.forEach(([x, y]) => { o += drone(x + dx, y + dy); });
      s.innerHTML = o + panahTepi(20, 196, 60, 166, D, 5) + teks(66, 190, 'A = 10 m', warna(D, 'text-anchor:start')); angka(desimal(Math.abs(q) * 10) + ' m', q > 0 ? '37°' : q < 0 ? '217°' : 'tidak ada'); lapor(isi, {q});
    }
    segar();
  });
  misi('formasi', {balik: k => k.q === -1, jauh: k => k.q === -1.5, nol: k => k.q === 0});

  /* ---------- 3a. menyeberangi sungai selebar 80 m: 1 m = 2 satuan, 1 m/s = 22 satuan panah ---------- */
  buat('sungai', isi => {
    let gaya = 0, jalan = null, henti = () => {}, tiba = null; const lurus = new Map(), pilih = segmen(isi, 'Cara menggambar', ['Segitiga', 'Jajar genjang'], i => { gaya = i; segar(); }), s = bidang(isi, 240, 'Sungai dari atas. Perahu berangkat dari dermaga bawah ke dermaga di seberangnya'), k = kendali(isi), v = geser(k, 'Kecepatan perahu', [3, 5, .5, 4], x => desimal(x) + ' m/s', ulang), a = geser(k, 'Arah haluan', [75, 130, 1, 90], x => x + '°', ulang), w = geser(k, 'Kecepatan arus', [0, 3, .5, 1.5], x => desimal(x) + ' m/s', ulang); s.style.marginTop = '12px';
    const [mulai] = deret(isi, ['Seberangkan', () => { henti(); tiba = null; const t = 80 / (v.v * sin(a.v)); henti = gerakkan(2.4, q => { jalan = q / 2.4; segar(); }, () => { tiba = {geser: (v.v * cos(a.v) + w.v) * t, t}; if(a.v === 90){ const m = lurus.get(v.v) || new Set(); m.add(w.v); lurus.set(v.v, m); } segar(); }); }]), kata = kabar(isi), X0 = 140, Y0 = 200, K = 22;
    function ulang(){ henti(); jalan = tiba = null; segar(); }
    function segar(){
      const px = v.v * cos(a.v) * K, py = v.v * sin(a.v) * K, ax = w.v * K, t = 80 / (v.v * sin(a.v)), dx = (v.v * cos(a.v) + w.v) * t * 2, q = jalan ?? 0, x = X0 + dx * q, y = Y0 - 160 * q; let o = latar('sungai-atas', 360, 240);
      if(jalan !== null) o += garis(`M${X0} ${Y0}L${r1(x)} ${r1(y)}`, 'var(--surface)', 3, 'stroke-dasharray="2 7" stroke-linecap="round"');
      o += putar('perahu-atas', x, y, 44, 20, a.v);
      if(gaya) o += putus(`M${r1(X0 + px)} ${r1(Y0 - py)}h${r1(ax)}M${r1(X0 + ax)} ${Y0}l${r1(px)} ${r1(-py)}`, TINTA, 1.8) + panahTepi(X0, Y0, X0 + ax, Y0, J, 5); else o += panahTepi(X0 + px, Y0 - py, X0 + px + ax, Y0 - py, J, 5);
      o += panahTepi(X0, Y0, X0 + px, Y0 - py, H, 5) + (w.v ? panahTepi(X0, Y0, X0 + px + ax, Y0 - py, U, 5) : ''); s.innerHTML = o + teks(X0 + px / 2 - 34, Y0 - py / 2 + 4, 'perahu', warna(H)) + (w.v ? teks(gaya ? X0 + ax + 24 : X0 + px + ax / 2, gaya ? Y0 + 5 : Y0 - py - 10, 'arus', warna(J)) + teks(X0 + (px + ax) * .62 + 32, Y0 - py * .62 + 8, 'hasil', warna(U)) : '');
      const g = tiba && Math.round(tiba.geser), pas = tiba && Math.abs(tiba.geser) <= 3; mulai.textContent = tiba ? 'Seberangkan lagi' : 'Seberangkan';
      kata(!tiba ? 'Panah ungu menunjukkan ke mana perahu benar-benar bergerak.' : (pas ? 'Mendarat <b>tepat di dermaga</b>' : `Mendarat <b>${tulis(Math.abs(g))} m ke ${g > 0 ? 'hilir' : 'hulu'}</b> dari dermaga`) + ` setelah ${desimal(tiba.t)} s.`, pas ? 'ok' : ''); lapor(isi, {tiba: !!tiba, pas, a: a.v, w: w.v, sama: [...lurus.values()].some(m => m.size > 1)});
    }
    pilih(0); segar();
  });
  misi('sungai', {hilir: k => k.tiba && k.a === 90 && k.w > 0, tepat: k => k.tiba && k.pas && k.w >= 1, waktu: k => k.sama});

  /* ---------- 3b. empat petunjuk harta karun, urutannya bebas: 1 petak = 28 satuan, mulai di (96, 194) ---------- */
  buat('urutan', isi => {
    const V = [['A', 4, 1, D, '4 timur, 1 utara'], ['B', 1, 3, J, '1 timur, 3 utara'], ['C', -2, 1, H, '2 barat, 1 utara'], ['D', 3, -2, TINTA, '3 timur, 2 selatan']], s = bidang(isi, 300, 'Pulau dari atas dengan petak-petak dan titik mulai'); let jalur = [], lama = null; const sudah = new Set();
    const tombol = deret(isi, ...V.map((v, i) => [`${v[0]}: ${v[4]}`, () => { jalur.push(i); segar(); }])), [lagi] = deret(isi, ['Coba urutan lain', () => { if(jalur.length === 4) lama = jalur; jalur = []; segar(); }]), kata = kabar(isi), X = v => 96 + v * 28, Y = v => 194 - v * 28; tombol.forEach((b, i) => { b.style.borderLeft = `5px solid ${V[i][3]}`; });
    function segar(){
      let o = latar('pulau', 360, 300); for(let i = -2; i <= 8; i++) o += garis(`M${X(i)} ${Y(-2)}V${Y(5)}`, 'var(--surface)', 1, 'opacity=".55"'); for(let j = -2; j <= 5; j++) o += garis(`M${X(-2)} ${Y(j)}H${X(8)}`, 'var(--surface)', 1, 'opacity=".55"');
      const gambarJalur = (J_, samar) => { let x = 0, y = 0, t = ''; J_.forEach(i => { const [n, a, b, w] = V[i]; t += samar ? garis(`M${X(x)} ${Y(y)}L${X(x + a)} ${Y(y + b)}`, 'var(--surface)', 5, 'opacity=".7"') + garis(`M${X(x)} ${Y(y)}L${X(x + a)} ${Y(y + b)}`, w, 2.5, 'stroke-dasharray="3 5"') : panahTepi(X(x), Y(y), X(x + a), Y(y + b), w, 5); x += a; y += b; }); return t; }, usai = jalur.length === 4;
      if(lama) o += gambarJalur(lama, 1); if(usai || sudah.size) o += gambar('peti-harta', X(6) - 19, Y(3) - 32, 38, 32); if(usai){ sudah.add(jalur.join('')); o += panahTepi(X(0), Y(0), X(6), Y(3), U, 5); } o += gambarJalur(jalur) + bulat(X(0), Y(0), TINTA, 6) + teks(X(0), Y(0) + 22, 'Mulai');
      s.innerHTML = o; tombol.forEach((b, i) => { b.disabled = jalur.includes(i); b.style.opacity = b.disabled ? .45 : 1; }); tampil(lagi, usai);
      kata(usai ? (sudah.size > 1 ? `Urutannya berbeda, ujungnya sama. ${sudah.size} urutan sudah kamu coba.` : 'Harta karunnya ketemu. Panah ungu adalah jumlah keempatnya: 6 petak ke timur dan 3 petak ke utara.') : jalur.length ? `Sudah ${jalur.length} dari 4 petunjuk. Pangkal panah berikutnya di ujung panah sebelumnya.` : 'Tekan keempat petunjuk dengan urutan yang kamu suka.', usai ? 'ok' : ''); lapor(isi, {n: usai ? sudah.size : 0});
    }
    segar();
  });
  misi('urutan', {temukan: k => k.n >= 1, lain: k => k.n >= 2});
})();
