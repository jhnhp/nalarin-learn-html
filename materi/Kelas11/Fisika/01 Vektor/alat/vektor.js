/* Alat bab Vektor. Bendanya render Blender, adegannya di contoh/blender/adegan_f11_vektor.py.
   Urut pelajaran: petunjuk, pilah, formasi, kembar, sungai, urutan, ban, tiga-gaya, bayangan, kuadran, operan, tunda, tali-kemah, meja-gaya, gerobak, titik-petak, kunci.
   Warna: biru gaya atau vektor pertama, jingga vektor kedua atau perpindahan, hijau kecepatan, ungu resultan.
   Sudut selalu diukur dari sumbu x positif (kanan), berlawanan arah jarum jam. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, panah, panahTepi, tampil, goyang} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', TINTA = 'var(--ink)', SAMAR = 'var(--muted)', BURUK = 'var(--bad)';
  const r1 = v => +v.toFixed(1), rad = a => a * Math.PI / 180, der = a => a * 180 / Math.PI, cos = a => Math.cos(rad(a)), sin = a => Math.sin(rad(a)), arah = (x, y) => (der(Math.atan2(y, x)) + 360) % 360;
  const desimal = (v, maks = 1) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const gambar = (n, x, y, w, h, a = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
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
  // gambar render dipasang sekali: lapisan(s, isi) menambah satu lapis, dan benda() mengembalikan fungsi untuk memindah serta memutarnya
  const lapisan = (s, isi = '') => { const g = Alat.svg('g'); g.innerHTML = isi; s.appendChild(g); return g; }, benda = (s, n, w, h) => { const g = lapisan(s, gambar(n, -w / 2, -h / 2, w, h)); return (x, y, a = 0) => { g.setAttribute('transform', `translate(${r1(x)} ${r1(y)}) rotate(${r1(-a)})`); return g; }; };

  /* ---------- 1a. dari tugu ke warung: 1 m = 0,3 satuan, tugunya di (180, 135) ---------- */
  buat('petunjuk', isi => {
    let mode = 0; const T = [['Warung bakso', 300, 140, 0, -23], ['Masjid', 400, 30, 0, -24], ['Lapangan', 350, 250, 0, 28], ['Sekolah', 500, 325, 0, 27]], pilih = segmen(isi, 'Isi pesan', ['Hanya jarak', 'Jarak dan arah'], i => { mode = i; segar(); }), s = bidang(isi, 270, 'Peta kampung dari atas dengan tugu di tengahnya'), k = kendali(isi), r = geser(k, 'Jarak', [50, 550, 50, 200], v => v + ' m', segar), a = geser(k, 'Arah', [0, 355, 5, 60], v => v + '°', segar), kata = kabar(isi); s.style.marginTop = '12px'; lapisan(s, latar('kampung-atas', 360, 270)); const g = lapisan(s);
    function segar(){
      const R = r.v * .3, x = 180 + R * cos(a.v), y = 135 - R * sin(a.v), kena = mode && T.find(t => t[1] === r.v && t[2] === a.v); let o = '';
      if(mode) o += putus('M180 135H262', TINTA) + busur(180, 135, 34, 0, a.v) + panahTepi(180, 135, x, y, J, 5) + teks(180 + 54 * cos(a.v / 2), 140 - 54 * sin(a.v / 2), a.v + '°') + teks(286, 140, 'timur 0°', warna(TINTA, 'font-size:13px'));
      else o += `<circle cx="180" cy="135" r="${r1(R)}" fill="none" stroke="var(--surface)" stroke-width="7" opacity=".8"/><circle cx="180" cy="135" r="${r1(R)}" fill="none" stroke="${J}" stroke-width="4"/>` + putus(`M180 135V${r1(135 - R)}`, TINTA) + teks(180, Math.max(16, 135 - R / 2), r.v + ' m');
      g.innerHTML = o + bulat(180, 135, TINTA, 5) + T.map(([n, jr, ar, dx, dy]) => teks(180 + jr * .3 * cos(ar) + dx, 139 - jr * .3 * sin(ar) + dy, n, warna(kena && kena[0] === n ? J : TINTA, 'font-size:13px'))).join('');
      tampil(a.g, mode === 1);
      kata(!mode ? `Semua titik di lingkaran ini berjarak ${r.v} m dari tugu.` : kena ? `${r.v} m dengan arah ${a.v}°: <b>tepat di ${kena[0].toLowerCase()}</b>.` : `${r.v} m dengan arah ${a.v}°. Belum sampai di tempat yang bernama.`, kena ? 'ok' : ''); lapor(isi, {mode, r: r.v, a: a.v});
    }
    pilih(0); segar();
  });
  misi('petunjuk', {lingkaran: k => !k.mode && k.r === 300, warung: k => k.mode && k.r === 300 && k.a === 140, masjid: k => k.mode && k.r === 400 && k.a === 30});

  /* ---------- 1b. memilah dua belas besaran ---------- */
  buat('pilah', isi => {
    const B = [['Massa', 'sekarung beras 10 kg', 0, 'Tidak ada massa 10 kg ke kiri.'], ['Gaya', 'dorongan 40 N pada pintu', 1, 'Didorong atau ditarik, hasilnya berbeda.'], ['Perpindahan', 'bergeser 5 m ke utara', 1, 'Jauhnya dan arahnya sama-sama penting.'], ['Suhu', 'ruang kelas 30 °C', 0, 'Tanda minus pada suhu berarti di bawah nol, bukan arah.'], ['Kuat arus', '2 A di kabel pengisi daya', 0, 'Arus punya arah aliran, tetapi di percabangan dijumlahkan seperti bilangan biasa.'], ['Percepatan', 'gravitasi 9,8 m/s²', 1, 'Arahnya selalu ke bawah.'], ['Energi kinetik', 'bola yang melaju 60 J', 0, 'Bola yang sama cepat punya energi yang sama, ke mana pun terbangnya.'], ['Momentum', 'truk yang sedang melaju', 1, 'Arahnya sama dengan arah kecepatannya.'], ['Momen gaya', 'memutar baut dengan kunci pas', 1, 'Arahnya menunjukkan ke mana bautnya diputar.'], ['Tekanan', 'udara di dalam ban 220 kPa', 0, 'Udara di dalam ban menekan ke segala arah.'], ['Induksi magnetik', 'medan di sekitar jarum kompas', 1, 'Jarum kompas menunjukkan arahnya.'], ['Daya', 'lampu 10 W', 0, 'Watt hanya menyebut seberapa cepat energinya dipakai.']];
    let i = 0, salah = 0, jawab = null; const kartu = el('<div style="background:var(--surface-2);border-radius:14px;padding:20px 16px;text-align:center" aria-live="polite"></div>'); isi.appendChild(kartu);
    const [b0, b1, lanjut] = deret(isi, ['Skalar', () => pilih(0)], ['Vektor', () => pilih(1)], ['Kartu berikutnya', () => { if(i === B.length){ i = salah = 0; } jawab = null; segar(); }]), kata = kabar(isi); b0.parentNode.style.justifyContent = 'center';
    function pilih(v){ jawab = v; if(v !== B[i][2]) salah++; i++; segar(); }
    function segar(){
      const usai = i === B.length, [n, c, v, sebab] = B[jawab === null ? i : i - 1], benar = jawab === v;
      kartu.innerHTML = `<div style="font-size:13px;color:var(--muted);font-weight:600">Kartu ${jawab === null ? i + 1 : i} dari ${B.length}</div><div style="font-family:var(--display);font-size:24px;font-weight:800;margin-top:4px">${n}</div><div style="color:var(--muted);margin-top:2px">${c}</div>`;
      [b0, b1].forEach(b => tampil(b, jawab === null)); tampil(lanjut, jawab !== null); lanjut.textContent = usai ? 'Ulangi dari awal' : 'Kartu berikutnya';
      kata(jawab === null ? (i ? `Salah sejauh ini: ${salah}.` : 'Apakah arahnya ikut menentukan?') : `<b>${benar ? 'Benar' : 'Bukan'}, ini ${v ? 'vektor' : 'skalar'}.</b> ${sebab}` + (usai ? (salah ? ` Selesai dengan ${salah} kesalahan.` : ' Selesai, semuanya benar.') : ''), jawab === null ? '' : benar ? 'ok' : 'no'); lapor(isi, {usai: usai && jawab !== null, salah});
    }
    segar();
  });
  misi('pilah', {habis: k => k.usai, bersih: k => k.usai && k.salah <= 1});

  /* ---------- 2a. mencari anak panah yang sama: 1 petak = 24 satuan, A = (2, 1) ---------- */
  buat('kembar', isi => {
    const P = [[1, 1, 2, 1], [9, 2, -2, -1], [10, 1, 4, 2], [1, 7, 2, -1], [6, 5, 2, 1], [12.5, 4, 1, 2], [4, 4, -2, -1], [13.5, 9, -4, -2], [5, 7.5, 4, 2]], Q = [['A', 2, 1], ['−A', -2, -1], ['2A', 4, 2]];
    let q = 0; const temu = Q.map(() => new Set()), pilih = segmen(isi, 'Yang dicari', ['Cari A', 'Cari −A', 'Cari 2A'], i => { q = i; segar(); }), s = bidang(isi, 268, 'Sembilan anak panah di kertas berpetak dan satu anak panah A sebagai contoh'), kata = kabar(isi); s.style.marginTop = '12px';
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
    const F = [[104, 110], [141, 134], [178, 110], [215, 134], [252, 110]], s = bidang(isi, 250, 'Lima drone di langit malam yang bergeser bersama'), k = kendali(isi), g = geser(k, 'Pengali k', [-2, 2, .5, 1], v => desimal(v), segar), angka = hasil(isi, ['Jauhnya', 'Arahnya']);
    lapisan(s, latar('langit-malam', 360, 250)); const asal = lapisan(s, F.map(([x, y]) => gambar('drone', x - 17, y - 9, 34, 17, 'opacity=".38"')).join('')), bawah = lapisan(s), drone = F.map(() => benda(s, 'drone', 34, 17)), atas = lapisan(s);
    function segar(){
      const q = g.v, dx = 40 * q, dy = -30 * q; asal.style.display = q ? '' : 'none';
      bawah.innerHTML = q ? F.map(([x, y]) => panahTepi(x, y, x + dx, y + dy, J, 4)).join('') : ''; F.forEach(([x, y], i) => drone[i](x + dx, y + dy));
      atas.innerHTML = panahTepi(20, 62, 60, 32, D, 5) + teks(66, 58, 'A = 10 m', warna('#fff', 'text-anchor:start;stroke:#0b1230;font-size:15px')); angka(desimal(Math.abs(q) * 10) + ' m', q > 0 ? '37°' : q < 0 ? '217°' : 'tidak ada'); lapor(isi, {q});
    }
    segar();
  });
  misi('formasi', {balik: k => k.q === -1, jauh: k => k.q === -1.5, nol: k => k.q === 0});

  /* ---------- 3a. menyeberangi sungai selebar 80 m: 1 m = 2 satuan, 1 m/s = 22 satuan panah ---------- */
  buat('sungai', isi => {
    let gaya = 0, jalan = null, henti = () => {}, tiba = null; const lurus = new Map(), pilih = segmen(isi, 'Cara menggambar', ['Segitiga', 'Jajar genjang'], i => { gaya = i; segar(); }), s = bidang(isi, 240, 'Sungai dari atas. Perahu berangkat dari dermaga bawah ke dermaga di seberangnya'), k = kendali(isi), v = geser(k, 'Kecepatan perahu', [3, 5, .5, 4], x => desimal(x) + ' m/s', ulang), a = geser(k, 'Arah haluan', [75, 120, 1, 90], x => x + '°', ulang), w = geser(k, 'Kecepatan arus', [0, 3, .5, 1.5], x => desimal(x) + ' m/s', ulang); s.style.marginTop = '12px';
    const [mulai] = deret(isi, ['Seberangkan', () => { henti(); tiba = null; const t = 80 / (v.v * sin(a.v)); henti = gerakkan(2.4, q => { jalan = q / 2.4; segar(); }, () => { tiba = {geser: (v.v * cos(a.v) + w.v) * t, t}; if(a.v === 90){ const m = lurus.get(v.v) || new Set(); m.add(w.v); lurus.set(v.v, m); } segar(); }); }]), kata = kabar(isi), X0 = 110, Y0 = 200, K = 22; lapisan(s, latar('sungai-atas', 360, 240)); const bawah = lapisan(s), perahu = benda(s, 'perahu-atas', 44, 20), atas = lapisan(s);
    function ulang(){ henti(); jalan = tiba = null; segar(); }
    function segar(){
      const px = v.v * cos(a.v) * K, py = v.v * sin(a.v) * K, ax = w.v * K, t = 80 / (v.v * sin(a.v)), dx = (v.v * cos(a.v) + w.v) * t * 2, q = jalan ?? 0, x = X0 + dx * q, y = Y0 - 160 * q; let o = '';
      bawah.innerHTML = jalan === null ? '' : garis(`M${X0} ${Y0}L${r1(x)} ${r1(y)}`, 'var(--surface)', 3, 'stroke-dasharray="2 7" stroke-linecap="round"');
      perahu(x, y, a.v);
      if(gaya) o += putus(`M${r1(X0 + px)} ${r1(Y0 - py)}h${r1(ax)}M${r1(X0 + ax)} ${Y0}l${r1(px)} ${r1(-py)}`, TINTA, 1.8) + panahTepi(X0, Y0, X0 + ax, Y0, J, 5); else o += panahTepi(X0 + px, Y0 - py, X0 + px + ax, Y0 - py, J, 5);
      o += panahTepi(X0, Y0, X0 + px, Y0 - py, H, 5) + (w.v ? panahTepi(X0, Y0, X0 + px + ax, Y0 - py, U, 5) : ''); atas.innerHTML = o + teks(X0 + px / 2 - 34, Y0 - py / 2 + 4, 'perahu', warna(H)) + (w.v ? teks(gaya ? X0 + ax + 24 : X0 + px + ax / 2, gaya ? Y0 + 5 : Y0 - py - 10, 'arus', warna(J)) + teks(X0 + (px + ax) * (gaya ? 1 : .62) + (gaya ? 28 : 32), Y0 - py * (gaya ? 1 : .62) + (gaya ? 2 : 8), 'hasil', warna(U)) : '');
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
    let petak = ''; for(let i = -2; i <= 8; i++) petak += `M${X(i)} ${Y(-2)}V${Y(5)}`; for(let j = -2; j <= 5; j++) petak += `M${X(-2)} ${Y(j)}H${X(8)}`; lapisan(s, latar('pulau', 360, 300) + garis(petak, 'var(--surface)', 1, 'opacity=".55"')); const g = lapisan(s);
    function segar(){
      let o = '';
      const gambarJalur = (J_, samar) => { let x = 0, y = 0, t = ''; J_.forEach(i => { const [n, a, b, w] = V[i]; t += samar ? garis(`M${X(x)} ${Y(y)}L${X(x + a)} ${Y(y + b)}`, 'var(--surface)', 5, 'opacity=".7"') + garis(`M${X(x)} ${Y(y)}L${X(x + a)} ${Y(y + b)}`, w, 2.5, 'stroke-dasharray="3 5"') : panahTepi(X(x), Y(y), X(x + a), Y(y + b), w, 5); x += a; y += b; }); return t; }, usai = jalur.length === 4;
      if(lama) o += gambarJalur(lama, 1); if(usai || sudah.size) o += gambar('peti-harta', X(6) - 19, Y(3) - 32, 38, 32); if(usai){ sudah.add(jalur.join('')); o += panahTepi(X(0), Y(0), X(6), Y(3), U, 5); } o += gambarJalur(jalur) + bulat(X(0), Y(0), TINTA, 6) + teks(X(0), Y(0) + 22, 'Mulai');
      g.innerHTML = o; tombol.forEach((b, i) => { b.disabled = jalur.includes(i); b.style.opacity = b.disabled ? .45 : 1; }); tampil(lagi, usai);
      kata(usai ? (sudah.size > 1 ? `Urutannya berbeda, ujungnya sama. ${sudah.size} urutan sudah kamu coba.` : 'Harta karunnya ketemu. Panah ungu adalah jumlah keempatnya: 6 petak ke timur dan 3 petak ke utara.') : jalur.length ? `Sudah ${jalur.length} dari 4 petunjuk. Pangkal panah berikutnya di ujung panah sebelumnya.` : 'Tekan keempat petunjuk dengan urutan yang kamu suka.', usai ? 'ok' : ''); lapor(isi, {n: usai ? sudah.size : 0});
    }
    segar();
  });
  misi('urutan', {temukan: k => k.n >= 1, lain: k => k.n >= 2});

  /* ---------- 4a. dua anak menarik ban, 90 N dan 60 N: 1 N = 0,85 satuan, bannya di (180, 172) ---------- */
  buat('ban', isi => {
    const X0 = 180, Y0 = 172, K = .85, s = bidang(isi, 344, 'Ban dilihat dari atas, ditarik dua anak, dan grafik tarikan gabungannya terhadap sudut di antara kedua tali'), k = kendali(isi), a = geser(k, 'Sudut di antara dua tali', [0, 180, 5, 60], v => v + '°', segar), angka = hasil(isi, ['Tarikan gabungan']), R = q => Math.sqrt(11700 + 10800 * cos(q)), gx = q => 54 + q * 1.55, gy = v => 322 - v * .5;
    lapisan(s, latar('rumput-atas', 360, 230) + gambar('ban-atas', X0 - 25, Y0 - 25, 50, 50)); const bawah = lapisan(s), biru = benda(s, 'penarik-biru', 44, 30), jingga = benda(s, 'penarik-jingga', 44, 30), atas = lapisan(s);
    function segar(){
      const q = a.v, lipat = Math.max(0, (30 - q) / 30) * 15, balik = Math.max(0, (q - 150) / 30) * 15, tarik = (sudut, geser_) => { const nx = sin(sudut) * geser_, ny = cos(sudut) * geser_; return d => [X0 + d * cos(sudut) + nx, Y0 - d * sin(sudut) + ny]; }, p1 = tarik(0, lipat + balik), p2 = tarik(q, -lipat - balik); let o = '';
      const tali = f => garis(`M${f(18).map(r1).join(' ')}L${f(100).map(r1).join(' ')}`, '#8a6a35', 4.5) + garis(`M${f(18).map(r1).join(' ')}L${f(100).map(r1).join(' ')}`, '#e8cf9a', 2.6);
      bawah.innerHTML = tali(p1) + tali(p2); biru(...p1(120), 0); jingga(...p2(120), q); const r = R(q), ar = der(Math.atan2(60 * sin(q), 90 + 60 * cos(q))), A = p1(0), Au = p1(90 * K), B = p2(0), Bu = p2(60 * K);
      if(q > 25 && q < 155) o += putus(`M${r1(Au[0])} ${r1(Au[1])}l${r1(60 * K * cos(q))} ${r1(-60 * K * sin(q))}l${r1(-90 * K)} 0`, TINTA, 1.8);
      o += panahTepi(...A, ...Au, D, 5) + panahTepi(...B, ...Bu, J, 5) + panahTepi(X0, Y0, X0 + r * K * cos(ar), Y0 - r * K * sin(ar), U, 6) + bulat(X0, Y0, TINTA, 4) + teks(Au[0] - 14, Au[1] + 21, '90 N', warna(D)) + teks(Bu[0] + (q < 100 ? -6 : 0) - 24 * sin(q), Bu[1] - (q < 25 || q > 155 ? 12 : 2), '60 N', warna(J));
      // grafik tarikan gabungan
      let d = ''; for(let i = 0; i <= 90; i++) d += (i ? 'L' : 'M') + r1(gx(i * 2)) + ' ' + r1(gy(R(i * 2)));
      o += garis(`M54 ${gy(150)}H333M54 ${gy(90)}H333M54 ${gy(30)}H333`, 'var(--line)', 1.2) + garis('M54 240V322H342', TINTA, 1.8) + [30, 90, 150].map(v => teks(44, gy(v) + 4.5, v + ' N', warna(SAMAR, 'text-anchor:end;font-size:13px;font-weight:600'))).join('') + [0, 90, 180].map(v => teks(gx(v), 339, v + '°', warna(SAMAR, 'font-size:13px;font-weight:600'))).join('') + garis(d, U, 3) + putus(`M${r1(gx(q))} 322V${r1(gy(r))}`, TINTA, 1.6) + bulat(gx(q), gy(r), U, 7);
      atas.innerHTML = o; angka(desimal(r, 0) + ' N'); lapor(isi, {q, r});
    }
    segar();
  });
  misi('ban', {besar: k => k.q === 0, kecil: k => k.q === 180, lemah: k => k.r < 90 && k.q < 180});

  /* ---------- 4b. tiga gaya yang saling meniadakan: 1 N = 14 satuan ---------- */
  buat('tiga-gaya', isi => {
    const s = bidang(isi, 200, 'Tiga anak panah gaya yang dicoba disambung menjadi segitiga tertutup'), k = kendali(isi), N = [['Gaya A', D, 10], ['Gaya B', J, 6], ['Gaya C', TINTA, 3]], g = N.map(([n, , v]) => geser(k, n, [1, 16, 1, v], x => x + ' N', segar)), kata = kabar(isi), K = 14;
    function segar(){
      const V = g.map((x, i) => ({v: x.v, w: N[i][1], n: 'ABC'[i]})).sort((p, q) => q.v - p.v), [P, Q, S] = V, sisa = P.v - Q.v - S.v, x0 = 180 - P.v * K / 2, x1 = 180 + P.v * K / 2, y = 172; let o = panah(x0, y, x1, y, P.w, 6) + teks(180, y + 21, `${P.n} = ${P.v} N`, warna(P.w));
      if(sisa < 0){
        const c = (P.v * P.v + Q.v * Q.v - S.v * S.v) / (2 * P.v), t = Math.sqrt(Math.max(0, Q.v * Q.v - c * c)), px = x1 - c * K, py = y - t * K, kecil = Math.min(1, 150 / Math.max(1, t * K)); // gambarnya dikecilkan kalau terlalu tinggi
        const X = v => 180 + (v - 180) * kecil, Y = v => y + (v - y) * kecil; o = panah(X(x0), y, X(x1), y, P.w, 6) + teks(180, y + 21, `${P.n} = ${P.v} N`, warna(P.w)) + panah(X(x1), y, X(px), Y(py), Q.w, 6) + panah(X(px), Y(py), X(x0), y, S.w, 6);
        o += teks((X(x1) + X(px)) / 2 + 30, (y + Y(py)) / 2 - 4, `${Q.n} = ${Q.v} N`, warna(Q.w, 'text-anchor:start')) + teks((X(x0) + X(px)) / 2 - 30, (y + Y(py)) / 2 - 4, `${S.n} = ${S.v} N`, warna(S.w, 'text-anchor:end'));
      } else {
        o += panah(x1, y - 22, x1 - Q.v * K, y - 22, Q.w, 6) + panah(x0 + S.v * K, y - 22, x0, y - 22, S.w, 6) + teks(x1 - Q.v * K / 2, y - 36, `${Q.n} = ${Q.v} N`, warna(Q.w)) + teks(x0 + S.v * K / 2, y - 36, `${S.n} = ${S.v} N`, warna(S.w));
        if(sisa) o += garis(`M${r1(x0 + S.v * K + 3)} ${y - 62}v-8h${r1(sisa * K - 6)}v8`, BURUK, 2.4) + teks((x0 + S.v * K + x1 - Q.v * K) / 2, y - 78, `sisa ${sisa} N`, warna(BURUK));
      }
      s.innerHTML = o; kata(sisa > 0 ? `<b>Tidak bisa nol.</b> Dua gaya yang kecil hanya sampai ${Q.v + S.v} N, padahal lawannya ${P.v} N.` : sisa === 0 ? '<b>Bisa nol</b>, asalkan ketiganya segaris.' : '<b>Bisa nol.</b> Ujung panah terakhir kembali ke pangkal panah pertama.', sisa > 0 ? 'no' : 'ok'); lapor(isi, {sisa, c: g[2].v, ab: g[0].v === 10 && g[1].v === 6});
    }
    segar();
  });
  misi('tiga-gaya', {tutup: k => k.sisa < 0 && k.ab, garis: k => k.sisa === 0, besar: k => k.sisa > 0 && k.c > 10});

  /* ---------- 5. pesawat menanjak dan bayangannya: kecepatannya 60 m/s, 1 m = 2,6 satuan, mulai di (96, 198) ---------- */
  buat('bayangan', isi => {
    const V = 60, K = 2.6, X0 = 96, Y0 = 198, TANAH = 218, s = bidang(isi, 272, 'Pesawat menanjak di atas landasan dengan bayangan di bawahnya'), k = kendali(isi), a = geser(k, 'Sudut tanjakan', [0, 90, 5, 30], v => v + '°', () => { henti(); t = 0; segar(); }), [mulai] = deret(isi, ['Terbangkan 1 detik', () => { henti(); henti = gerakkan(1.9, q => { t = q / 1.9; segar(); }); }]), angka = hasil(isi, ['Laju bayangan', 'Laju naik']), kata = kabar(isi); let t = 0, henti = () => {};
    lapisan(s, latar('landasan', 360, 250)); const bawah = lapisan(s), pesawat = benda(s, 'pesawat', 78, 39), atas = lapisan(s);
    function segar(){
      const q = a.v, vx = V * cos(q), vy = V * sin(q), x1 = X0 + vx * K, y1 = Y0 - vy * K, x = X0 + vx * K * t, y = Y0 - vy * K * t, bawahnya = q > 5 && q < 25; let o = '';
      if(q > 5) o += putus(`M${r1(x1)} ${r1(y1)}V${TANAH}`, TINTA, 1.6); if(q > 5 && q < 85) o += putus(`M${r1(x1)} ${r1(y1)}H24`, TINTA, 1.6);
      o += `<ellipse cx="${r1(x)}" cy="${TANAH + 2}" rx="${r1(6 + 30 * cos(q))}" ry="3.4" fill="#10131c" opacity=".55"/>`; if(vx > 1) o += panahTepi(X0, 237, x1, 237, J, 5); if(vy > 1) o += panahTepi(24, Y0, 24, y1, H, 5); bawah.innerHTML = o + panahTepi(X0, Y0, x1, y1, U, 5); pesawat(x, y, q);
      atas.innerHTML = (bawahnya ? teks((X0 + x1) / 2 + 18, (Y0 + y1) / 2 + 22, '60 m/s', warna(U)) : teks(X0 + (x1 - X0) * .5 - sin(q) * (12 + 26 * sin(q)) - 8 * cos(q), Y0 + (y1 - Y0) * .5 - cos(q) * 14, '60 m/s', warna(U))) + teks(Math.max(62, (X0 + x1) / 2), 266, vx > 1 ? 'bayangan' : 'bayangan diam', warna(J)) + (vy > 1 ? teks(34, Y0 - 6, 'naik', warna(H, 'text-anchor:start')) : '');
      mulai.textContent = t === 1 ? 'Terbangkan lagi' : 'Terbangkan 1 detik'; angka(desimal(vx) + ' m/s', desimal(vy) + ' m/s');
      kata(q === 0 ? 'Pesawat terbang mendatar. Bayangannya melaju <b>secepat pesawatnya</b>.' : q === 90 ? 'Pesawat naik tegak lurus. Bayangannya <b>diam di tempat</b>.' : `Dalam 1 detik pesawat menempuh 60 m. Bayangannya maju <b>${desimal(vx)} m</b>, dan pesawatnya naik <b>${desimal(vy)} m</b>.`); lapor(isi, {q});
    }
    segar();
  });
  misi('bayangan', {diam: k => k.q === 90, sama: k => k.q === 45, setengah: k => k.q === 60});

  /* ---------- 6. mencari kapal mogok dari dua komponennya: 1 km = 5,2 satuan, pelabuhannya di (180, 150) ---------- */
  buat('kuadran', isi => {
    let tambah = 0, t = 0, henti = () => {}; const K = 5.2, sisi = (v, a, b) => v ? `${Math.abs(v)} km ${v > 0 ? a : b}` : '0 km', s = bidang(isi, 300, 'Peta laut dengan pelabuhan di tengah, kapal yang mogok, dan rute kapal penolong'), k = kendali(isi), gx = geser(k, 'Timur atau barat', [-24, 24, 1, 12], v => sisi(v, 'timur', 'barat'), ulang), gy = geser(k, 'Utara atau selatan', [-24, 24, 1, 9], v => sisi(v, 'utara', 'selatan'), ulang);
    const pilih = segmen(isi, 'Arah kapal penolong', ['Ikut kalkulator', '+180°', '+360°'], i => { tambah = i * 180; ulang(); }), [kirim] = deret(isi, ['Kirim penolong', () => { henti(); henti = gerakkan(2, q => { t = q / 2; segar(); }); }]), angka = hasil(isi, ['Kalkulator', 'Arah penolong']), kata = kabar(isi);
    lapisan(s, latar('laut-peta', 360, 300)); const bawah = lapisan(s), kapal = benda(s, 'kapal-atas', 44, 20), penolong = benda(s, 'penolong', 44, 20), atas = lapisan(s); isi.querySelector('.segmen').parentNode.style.marginTop = '14px';
    function ulang(){ henti(); t = 0; segar(); }
    function segar(){
      const x = gx.v, y = gy.v, d = Math.hypot(x, y), X = 180 + x * K, Y = 150 - y * K, kal = x ? der(Math.atan(y / x)) : null, rute = kal === null ? null : kal + tambah, benar = arah(x, y), pas = rute !== null && Math.abs((rute - benar + 540) % 360 - 180) < .01, px = 180 + d * K * cos(rute), py = 150 - d * K * sin(rute), tiba = t === 1;
      let o = garis('M8 150H352M180 8V292', 'var(--surface)', 1.6, 'opacity=".7" stroke-dasharray="3 5"'); if(rute !== null && !pas) o += putus(`M180 150L${r1(px)} ${r1(py)}`, BURUK, 2.4);
      o += (x ? panahTepi(180, 150, X, 150, J, 5) : '') + (y ? panahTepi(X, 150, X, Y, H, 5) : '') + (x && y ? panahTepi(180, 150, X, Y, U, 5) : ''); bawah.innerHTML = o; kapal(X, Y - (d ? 0 : 34)); penolong(180 + (px - 180) * t, 150 + (py - 150) * t, rute ?? 0).style.display = t ? '' : 'none';
      const kecil = 'font-size:13px;font-weight:600'; atas.innerHTML = teks(336, 144, 'timur', warna(TINTA, kecil)) + teks(206, 15, 'utara', warna(TINTA, kecil)) + (rute !== null && !pas && d * K > 60 ? teks(180 + (px - 180) * .6 + (px < 180 ? -54 : 54), 155 + (py - 150) * .6, 'rute penolong', warna(BURUK, 'font-size:13px')) : '');
      kirim.disabled = rute === null; kirim.textContent = tiba ? 'Kirim lagi' : 'Kirim penolong'; angka(kal === null ? 'galat' : desimal(kal) + '°', rute === null ? 'tidak ada' : desimal(rute) + '°');
      kata(!d ? 'Kapalnya masih di pelabuhan. Geser dulu posisinya.' : kal === null ? `Kalkulator menjawab galat, karena ${Math.abs(y)} tidak bisa dibagi 0. Kapalnya tepat di ${y > 0 ? 'utara, jadi arahnya 90°' : 'selatan, jadi arahnya 270°'}.` : tiba ? (pas ? `Penolong <b>tiba di kapal itu</b> setelah ${desimal(d)} km.` : `Penolong <b>salah arah</b>. Sekarang jaraknya ${desimal(2 * d)} km dari kapal itu.`) : `Kapalnya ${desimal(d)} km dari pelabuhan. Kalkulator menghitung tan⁻¹(${tulis(y)} : ${tulis(x)}) = ${desimal(kal)}°.`, tiba ? (pas ? 'ok' : 'no') : ''); lapor(isi, {x, y, pas, tiba, lapor: x === -7 && y === 24});
    }
    pilih(0); segar();
  });
  misi('kuadran', {tersesat: k => k.lapor && k.tiba && !k.pas, selamat: k => k.lapor && k.tiba && k.pas, kembar: k => k.x < 0 && k.x === k.y});

  /* ---------- 8. tiga operan bola: 1 m = 5 satuan, penendang pertama di (80, 185), teman yang menunggu 45 m ke kanan dan 15 m ke atas ---------- */
  buat('operan', isi => {
    const A = [0, 37, 53, 90, 127, 143, 180, 217, 233, 270, 307, 323], C = [5, 4, 3, 0, -3, -4, -5, -4, -3, 0, 3, 4], S = [0, 3, 4, 5, 4, 3, 0, -3, -4, -5, -4, -3], P = [[20, 0], [15, 3], [25, 5]], X = v => 80 + v * 5, Y = v => 185 - v * 5;
    let i = 0, henti = () => {}; const s = bidang(isi, 250, 'Lapangan bola dari atas dengan tiga operan yang bersambungan'), tabel = el('<table style="display:table;table-layout:fixed;width:100%;margin:12px 0 14px;border-collapse:collapse;text-align:center;font-size:15px;font-variant-numeric:tabular-nums" aria-live="polite"></table>'); isi.appendChild(tabel);
    const pilih = segmen(isi, 'Operan yang diatur', ['Operan 1', 'Operan 2', 'Operan 3'], n => { i = n; [jarak.v, sudut.v] = P[n]; segar(); }), k = kendali(isi), jarak = geser(k, 'Jarak', [5, 25, 5, 20], v => v + ' m', ubah), sudut = geser(k, 'Arah', [0, 11, 1, 0], v => A[v] + '°', ubah), [oper] = deret(isi, ['Oper bola', jalan]), angka = hasil(isi, ['Resultan', 'Arahnya']), kata = kabar(isi);
    lapisan(s, latar('lapangan', 360, 250)); const pemain = P.map(() => benda(s, 'pemain-atas', 28, 28)), teman = benda(s, 'pemain-atas', 28, 28), bawah = lapisan(s), bola = benda(s, 'bola-atas', 12, 12), atas = lapisan(s); teman(X(45) + 8, Y(15), 180);
    const komponen = () => P.map(([r, a]) => [r * C[a] / 5, r * S[a] / 5]), titik = () => komponen().reduce((T, [x, y]) => [...T, [T[T.length - 1][0] + x, T[T.length - 1][1] + y]], [[0, 0]]);
    function ubah(){ P[i] = [jarak.v, sudut.v]; segar(); }
    function jalan(){ const T = titik(); henti(); henti = gerakkan(2.4, t => { const n = Math.min(2, Math.floor(t / .8)), q = Math.min(1, (t / .8 - n) * 1.25), [a, b] = [T[n], T[n + 1]]; bola(X(a[0] + (b[0] - a[0]) * q), Y(a[1] + (b[1] - a[1]) * q), t * 500); }); }
    function segar(){
      henti(); const K = komponen(), T = titik(), [x, y] = T[3], luar = T.findIndex(([u, v]) => X(u) < 15 || X(u) > 345 || Y(v) < 15 || Y(v) > 235), tiba = x === 45 && y === 15, r = Math.hypot(x, y), [a, b] = [T[i], T[i + 1]], jumlah = n => K.map(q => q[n]).map((v, j) => j && v < 0 ? `(${tulis(v)})` : tulis(v)).join(' + ');
      let o = K[i][0] && K[i][1] ? panahTepi(X(a[0]), Y(a[1]), X(b[0]), Y(a[1]), J, 3.4) + panahTepi(X(b[0]), Y(a[1]), X(b[0]), Y(b[1]), H, 3.4) : ''; if(r) o += panahTepi(X(0), Y(0), X(x), Y(y), U, 6);
      P.forEach((p, n) => { o += panahTepi(X(T[n][0]), Y(T[n][1]), X(T[n + 1][0]), Y(T[n + 1][1]), D, n === i ? 5.5 : 4); pemain[n](X(T[n][0]), Y(T[n][1]), A[p[1]]); }); bawah.innerHTML = o; bola(X(x), Y(y));
      atas.innerHTML = P.map(([d, q], n) => teks(X((T[n][0] + T[n + 1][0]) / 2) + 13 * S[q] / 5 * (n === i ? -1 : 1), Y((T[n][1] + T[n + 1][1]) / 2) + 5 + 13 * C[q] / 5 * (n === i ? -1 : 1), n + 1, warna(D))).join('') + teks(X(45) + 8, Y(15) + 27, 'teman', 'style="font-size:13px"');
      const sel = 'padding:5px 2px;border-bottom:1px solid var(--line-2)', baris = (n, w, q) => `<tr><th scope="row" style="${sel}"><span style="display:inline-block;width:10px;height:10px;margin-right:6px;border-radius:50%;background:${w}"></span>${n}</th>${K.map((v, j) => `<td style="${sel};${j === i ? 'background:var(--surface-2)' : ''}">${tulis(v[q])}</td>`).join('')}<td style="${sel};font-weight:800;color:${U}">${tulis(q ? y : x)}</td></tr>`;
      tabel.innerHTML = `<tr><th style="${sel}">meter</th>${P.map((_, j) => `<th scope="col" style="${sel};${j === i ? 'background:var(--surface-2)' : ''}">${j + 1}</th>`).join('')}<th scope="col" style="${sel};color:${U}">jumlah</th></tr>` + baris('x', J, 0) + baris('y', H, 1);
      angka(desimal(r) + ' m', r ? desimal(arah(x, y), 0) + '°' : 'tidak ada'); oper.textContent = 'Oper bola';
      kata(luar > 0 ? `Operan ke-${luar} keluar lapangan.` : tiba ? 'Bola <b>tiba di teman yang menunggu</b>.' : !r ? 'Bola <b>kembali ke penendang pertama</b>. Jumlah x dan jumlah y sama-sama nol.' : `x: ${jumlah(0)} = ${tulis(x)} m<br>y: ${jumlah(1)} = ${tulis(y)} m`, luar > 0 ? 'no' : tiba || !r ? 'ok' : ''); lapor(isi, {x, y, dalam: luar < 0, miring: P.every(p => S[p[1]])});
    }
    pilih(0); segar();
  });
  misi('operan', {teman: k => k.dalam && k.x === 45 && k.y === 15, kembali: k => k.dalam && !k.x && !k.y, datar: k => k.dalam && k.miring && !k.y});

  /* ---------- 9. dua kapal tunda: 1 kN = 0,15 satuan, haluan kapal besar di (160, 122), tali 1 selalu ke kanan dengan 300 kN ---------- */
  buat('tunda', isi => {
    const X0 = 160, Y0 = 122, K = .15, F = 300, L = 5.3e-4, s = bidang(isi, 296, 'Kapal besar ditarik dua kapal tunda, dilihat dari atas, dan batang yang membandingkan kuadrat gaya-gayanya'), k = kendali(isi), G = geser(k, 'Tarikan kapal 2', [100, 500, 50, 500], v => v + ' kN', segar), sudut = geser(k, 'Sudut di antara dua tali', [30, 150, 5, 60], v => v + '°', segar), angka = hasil(isi, ['Tarikan gabungan', 'Sudutnya ke tali 2']), kata = kabar(isi);
    lapisan(s, latar('pelabuhan-atas', 360, 222)); const kapal = benda(s, 'kapal-besar-atas', 92, 24.8), tali = lapisan(s), satu = benda(s, 'tunda-atas', 40, 20), dua = benda(s, 'tunda-atas', 40, 20), atas = lapisan(s);
    function segar(){
      const g = G.v, q = sudut.v, tambah = 2 * F * g * cos(q), R = Math.sqrt(F * F + g * g + tambah), b = arah(F + g * cos(q), g * sin(q)), ujung = (d, a) => [X0 + d * cos(a), Y0 - d * sin(a)], nol = q === 90;
      kapal(...ujung(-48, b), b); tali.innerHTML = [0, q].map(a => { const [x, y] = ujung(88, a); return garis(`M${X0} ${Y0}L${r1(x)} ${r1(y)}`, '#6d5426', 3.6) + garis(`M${X0} ${Y0}L${r1(x)} ${r1(y)}`, '#ecd3a0', 2); }).join(''); satu(...ujung(98, 0), 0); dua(...ujung(98, q), q);
      const [ax, ay] = ujung(F * K, 0), [bx, by] = ujung(g * K, q), [rx, ry] = ujung(R * K, b);
      let o = putus(`M${r1(ax)} ${r1(ay)}L${r1(rx)} ${r1(ry)}L${r1(bx)} ${r1(by)}`, TINTA, 1.8) + panahTepi(X0, Y0, ax, ay, D, 5) + panahTepi(X0, Y0, bx, by, J, 5) + panahTepi(X0, Y0, rx, ry, U, 6) + bulat(X0, Y0, TINTA, 4) + teks(X0 + 30, Y0 + 20, '1', warna(D, 'font-size:15px')) + teks(X0 + (bx - X0) / 2 - 14 * sin(q), 5 + (Y0 + by) / 2 - 14 * cos(q), '2', warna(J, 'font-size:15px'));
      // batang kuadrat gaya: F1² + F2² lalu tambahannya, dibandingkan dengan R²
      const x0 = 14, w1 = F * F * L, w2 = g * g * L, w3 = tambah * L, kotak = (x, y, w, c, lain = '') => w > .5 ? `<rect x="${r1(x)}" y="${y}" width="${r1(w)}" height="22" fill="${c}" ${lain}/>` : '', isi_ = (x, w, y, t) => w > 24 && (y > 260 || w3 >= 0 || x + w / 2 + 8 < x0 + w1 + w2 + w3) ? `<text x="${r1(x + w / 2)}" y="${y}" font-size="13" font-weight="700" text-anchor="middle" fill="var(--surface)">${t}</text>` : '', ujungnya = x0 + w1 + w2;
      o += kotak(x0, 234, w1, D) + kotak(x0 + w1, 234, w2, J) + isi_(x0, w1, 250, 'F₁²') + isi_(x0 + w1, w2, 250, 'F₂²') + (w3 > 0 ? kotak(ujungnya, 234, w3, H) + isi_(ujungnya, w3, 250, w3 > 76 ? '2F₁F₂ cos θ' : '+') : kotak(ujungnya + w3, 234, -w3, 'var(--surface)', 'opacity=".62"') + (w3 < -.5 ? garis(`M${r1(ujungnya + w3)} 234h${r1(-w3)}v22h${r1(w3)}z`, BURUK, 1.8, 'stroke-dasharray="5 4"') : '') + (w3 < -66 ? `<text x="${r1(ujungnya + w3 / 2)}" y="250" font-size="13" font-weight="700" text-anchor="middle" fill="${BURUK}">dikurangi</text>` : '')) + kotak(x0, 264, R * R * L, U) + isi_(x0, R * R * L, 280, 'R²') + putus(`M${r1(x0 + R * R * L)} 228V290`, TINTA, 1.4);
      atas.innerHTML = o; const hitung = g * g + F * F, sR = Math.abs(R - Math.round(R)) < 1e-6 ? '=' : '≈';
      angka(desimal(R, 0) + ' kN', desimal(q - b, 0) + '°'); kata(`2F₁F₂\u00a0cos\u00a0${q}° = <b>${desimal(tambah, 0)}</b>${nol ? ', tinggal Pythagoras' : ''}<br>R = √(${tulis(hitung)} ${tambah < -.5 ? '−' : '+'} ${desimal(Math.abs(tambah), 0)}) ${sR} ${desimal(R, 0)} kN`, ''); lapor(isi, {g, q, R: Math.round(R)});
    }
    segar();
  });
  misi('tunda', {siku: k => k.q === 90, kecil: k => k.R < k.g, sama: k => k.g === 300 && k.R === 300});

  /* ---------- 10a. tas di tengah tali: talinya dari (38, 34) ke (322, 34), 1 N = 0,28 satuan, putus kalau tegangannya lebih dari 450 N ---------- */
  buat('tali-kemah', isi => {
    const W = 100, KUAT = 450, K = .28, Y0 = 34, T = q => W / 2 / sin(q), gx = q => 52 + q * 9.7, gy = v => 322 - Math.min(v, 520) * .19, s = bidang(isi, 342, 'Tas digantung di tengah tali di antara dua pohon, dan grafik tegangan tali terhadap sudutnya'), k = kendali(isi), a = geser(k, 'Sudut tali dari mendatar', [1, 30, 1, 20], v => v + '°', segar), angka = hasil(isi, ['Berat tas', 'Tegangan tiap sisi']), kata = kabar(isi);
    lapisan(s, latar('dua-pohon', 360, 200)); const bawah = lapisan(s), tas = benda(s, 'tas', 48, 56), atas = lapisan(s);
    let kurva = ''; for(let q = 5.52; q < 30.2; q += .5) kurva += (kurva ? 'L' : 'M') + r1(gx(Math.min(q, 30))) + ' ' + r1(gy(T(Math.min(q, 30))));
    const tambang = d => garis(d, '#6d5426', 4.2, 'stroke-linecap="round"') + garis(d, '#ecd3a0', 2.4, 'stroke-linecap="round"');
    function segar(){
      const q = a.v, t = T(q), putusnya = t > KUAT, y = Y0 + 142 * Math.tan(rad(q)), [px, py] = [142 * cos(q), 142 * sin(q)], d = t * K;
      bawah.innerHTML = putusnya ? tambang('M38 34C46 62 44 88 50 112') + tambang('M322 34C314 58 318 92 309 118') : tambang(`M38 34L180 ${r1(y)}L322 34`); if(putusnya) tas(180, 160, 8); else tas(180, y + 23);
      let o = putusnya ? '' : garis(`M116 ${r1(y)}H244`, 'var(--surface)', 1.6, 'stroke-dasharray="4 4" opacity=".8"') + panahTepi(180, y, 180 - d * cos(q), y - d * sin(q), D, 5) + panahTepi(180, y, 180 + d * cos(q), y - d * sin(q), J, 5) + panahTepi(180, y, 180, y + W * K, BURUK, 5) + panahTepi(180, y, 180, y - W * K, U, 5) + bulat(180, y, TINTA, 4) + teks(206, y + W * K + 4, '100 N', warna(BURUK)) + (px && q > 4 ? teks(180 - Math.max(56, d * .62) * cos(q) - 4, y - Math.max(56, d * .62) * sin(q) - 11, desimal(t, 0) + ' N', warna(D)) + teks(180 + Math.max(56, d * .62) * cos(q) + 4, y - Math.max(56, d * .62) * sin(q) - 11, desimal(t, 0) + ' N', warna(J)) : '');
      const kecil = 'font-size:13px;font-weight:600'; o += garis(`M52 ${r1(gy(200))}H343M52 ${r1(gy(400))}H343`, 'var(--line)', 1.2) + putus(`M52 ${r1(gy(KUAT))}H343`, BURUK, 1.8) + teks(296, gy(KUAT) - 6, 'batas tali', warna(BURUK, kecil)) + garis('M52 222V322H348', TINTA, 1.8) + [100, 200, 400].map(v => teks(46, gy(v) + 4.5, v, warna(SAMAR, kecil + ';text-anchor:end'))).join('') + [10, 20, 30].map(v => teks(gx(v), 338, v + '°', warna(SAMAR, kecil))).join('') + teks(20, 225, 'N', warna(SAMAR, kecil)) + garis(kurva, U, 3) + (t < 520 ? putus(`M${r1(gx(q))} 322V${r1(gy(t))}`, TINTA, 1.6) : '') + bulat(gx(q), gy(t), putusnya ? BURUK : U, 7);
      atas.innerHTML = o; angka(W + ' N', desimal(t, 0) + ' N'); kata(putusnya ? `<b>Talinya putus.</b> Pada ${q}°, tegangannya harus ${desimal(t, 0)} N, padahal tali ini hanya kuat ${KUAT} N.` : `Komponen tegak tiap sisi tetap 50 N. Pada ${q}°, untuk itu tegangannya harus 50 : sin ${q}° ${Math.abs(t - Math.round(t)) < 1e-6 ? '=' : '≈'} ${desimal(t, 0)} N.`, putusnya ? 'no' : ''); lapor(isi, {q, t: Math.round(t), putus: putusnya});
    }
    segar();
  });
  misi('tali-kemah', {sama: k => k.t === 100, putus: k => k.putus, batas: k => k.q === 7});

  /* ---------- 10b. meja gaya: pusatnya (180, 135), jari-jarinya 112, 1 N = 5 satuan ---------- */
  buat('meja-gaya', isi => {
    const SOAL = [[[8, 0], [6, 90]], [[12, 0], [12, 120]], [[15, 0], [9, 180]]], X0 = 180, Y0 = 135, K = 5; let n = 0;
    const s = bidang(isi, 270, 'Meja gaya dari atas: cincin ditarik tiga tali lewat katrol di tepi meja'), pilih = segmen(isi, 'Pilih soal', ['Soal 1', 'Soal 2', 'Soal 3'], i => { n = i; segar(); }), k = kendali(isi), G = geser(k, 'Gaya ketiga', [1, 16, 1, 4], v => v + ' N', segar), A = geser(k, 'Arahnya', [0, 359, 1, 270], v => v + '°', segar), angka = hasil(isi, ['Jumlah x', 'Jumlah y']), kata = kabar(isi); isi.querySelector('.segmen').parentNode.style.marginTop = '12px';
    let skala = ''; for(let a = 0; a < 360; a += 10) skala += garis(`M${r1(X0 + 110 * cos(a))} ${r1(Y0 - 110 * sin(a))}L${r1(X0 + (a % 30 ? 104 : 99) * cos(a))} ${r1(Y0 - (a % 30 ? 104 : 99) * sin(a))}`, '#5a6072', a % 30 ? 1 : 1.8);
    lapisan(s, latar('meja-gaya', 360, 270) + skala); const tali = lapisan(s); lapisan(s, [0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330].map(a => `<text x="${r1(X0 + 86 * cos(a))}" y="${r1(Y0 - 86 * sin(a) + 4.5)}" font-size="13" font-weight="600" text-anchor="middle" fill="#4a5165" stroke="#dcdbd9" stroke-width="5" paint-order="stroke">${a}°</text>`).join('')); const roda = [0, 1, 2].map(() => benda(s, 'katrol', 40, 24)), atas = lapisan(s);
    function segar(){
      const F = [...SOAL[n], [G.v, A.v]], x = F.reduce((j, [g, a]) => j + g * cos(a), 0), y = F.reduce((j, [g, a]) => j + g * sin(a), 0), r = Math.hypot(x, y), pas = r < .2, l = pas ? 0 : Math.min(40, 8 + r * 4), cx = X0 + l * x / (r || 1), cy = Y0 - l * y / (r || 1);
      tali.innerHTML = F.map(([, a]) => { const d = `M${r1(cx)} ${r1(cy)}L${r1(X0 + 122 * cos(a))} ${r1(Y0 - 122 * sin(a))}`; return garis(d, '#8a93a6', 3) + garis(d, '#f4f4ef', 1.6); }).join(''); F.forEach(([, a], i) => roda[i](X0 + 116 * cos(a), Y0 - 116 * sin(a), a));
      const W = [D, J, H]; let o = `<circle cx="${r1(cx)}" cy="${r1(cy)}" r="9" fill="none" stroke="#3f4a63" stroke-width="4"/>`;
      F.forEach(([g, a], i) => { const x1 = cx + 9 * cos(a), y1 = cy - 9 * sin(a), x2 = x1 + g * K * cos(a), y2 = y1 - g * K * sin(a); o += panahTepi(x1, y1, x2, y2, W[i], 5) + teks((x1 + x2) / 2 - (i === 2 ? -17 : 17) * sin(a), (y1 + y2) / 2 - (i === 2 ? -14 : 14) * cos(a) + 5, g + ' N', warna(W[i])); });
      atas.innerHTML = (l > 16 ? panahTepi(X0, Y0, cx - 10 * x / r, cy + 10 * y / r, U, 5) : '') + o + bulat(X0, Y0, BURUK, 4);
      const nol = v => Math.abs(v) < .1 ? '0' : desimal(v), [p, q] = SOAL[n], rx = p[0] * cos(p[1]) + q[0] * cos(q[1]), ry = p[0] * sin(p[1]) + q[0] * sin(q[1]); angka(nol(x) + ' N', nol(y) + ' N');
      kata(pas ? `<b>Setimbang.</b> Resultan biru dan jingga ${desimal(Math.hypot(rx, ry), 0)} N dengan arah ${desimal(arah(rx, ry), 0)}°. Gaya ketiga sama besar dan arahnya berlawanan.` : `Cincinnya masih tertarik ke ${desimal(arah(x, y), 0)}° oleh resultan ${desimal(r)} N. Atur gaya hijau.`, pas ? 'ok' : ''); lapor(isi, {n, pas});
    }
    pilih(0); segar();
  });
  misi('meja-gaya', {satu: k => k.n === 0 && k.pas, dua: k => k.n === 1 && k.pas, tiga: k => k.n === 2 && k.pas});

  /* ---------- 11a. usaha menarik gerobak: 1 m = 26 satuan, 1 N = 1,15 satuan, gerobaknya sudah meluncur dan selalu maju 5 m ---------- */
  buat('gerobak', isi => {
    const S = 5, M = 26, K = 1.15, X0 = 62, YK = 122, s = bidang(isi, 252, 'Gerobak bergerak 5 meter sambil ditarik, dan batang usahanya'), k = kendali(isi), a = geser(k, 'Arah gaya dari arah gerak', [0, 180, 5, 20], v => v + '°', ubah), F = geser(k, 'Besar gaya', [20, 60, 10, 60], v => v + ' N', ubah), [jalan] = deret(isi, ['Jalankan gerobak', () => { henti(); henti = gerakkan(2, q => { t = q / 2; segar(); }); }]), angka = hasil(isi, ['Gaya searah gerak', 'Usaha']), kata = kabar(isi); let t = 1, henti = () => {};
    lapisan(s, latar('jalan-taman', 360, 170)); const awal = benda(s, 'kereta', 88, 50), bawah = lapisan(s), kereta = benda(s, 'kereta', 88, 50), atas = lapisan(s); awal(X0, 115).setAttribute('opacity', '.35');
    function ubah(){ henti(); t = 1; segar(); }
    function segar(){
      const q = a.v, f = F.v, fx = f * cos(q), W = fx * S, xk = X0 + 38 + S * M * t, d = f * K, tx = xk + d * cos(q), ty = YK - d * sin(q), nol = q === 90, putusnya = Math.abs(fx) > .5 && Math.abs(sin(q)) > .05;
      kereta(X0 + S * M * t, 115); bawah.innerHTML = '';
      let o = (Math.abs(fx) > .5 ? garis(`M${r1(xk)} ${YK}H${r1(tx)}`, 'var(--surface)', 19) + garis(`M${r1(xk)} ${YK}H${r1(tx)}`, W > 0 ? H : BURUK, 14) : '') + (putusnya ? putus(`M${r1(tx)} ${r1(ty)}V${YK}`, TINTA, 1.6) : '') + panahTepi(xk, YK, tx, ty, D, 5.5) + bulat(xk, YK, TINTA, 4) + (q > 12 && q < 168 ? busur(xk, YK, 24, 0, q) : '') + teks(tx + 25 * cos(q), ty - 12 * sin(q) + 5, f + ' N', warna(D));
      o += panahTepi(X0 + 38, 155, X0 + 38 + S * M, 155, J, 4.5) + teks(X0 + 38 + S * M + 20, 160, '5 m', warna(J));
      // batang usaha: 0,54 satuan per joule, nol di tengah
      const w = W * t * .54, tegak = v => garis(`M${180 + v * .54} 192V224`, 'var(--line-2)', 1.4) + teks(180 + v * .54, 243, tulis(v), warna(SAMAR, 'font-size:13px;font-weight:600')); o += [-300, -150, 150, 300].map(tegak).join('') + (Math.abs(w) > .4 ? `<rect x="${r1(180 + Math.min(0, w))}" y="197" width="${r1(Math.abs(w))}" height="22" rx="3" fill="${w > 0 ? H : BURUK}"/>` : '') + garis('M180 188V228', TINTA, 2) + teks(180, 243, '0', warna(SAMAR, 'font-size:13px;font-weight:600')) + teks(w > 0 ? 58.5 : 301.5, 213, 'usaha (J)', warna(SAMAR, 'font-size:13px;font-weight:600')); atas.innerHTML = o;
      const pas = v => Math.abs(v - Math.round(v)) < 1e-6 ? '=' : '≈'; jalan.textContent = 'Jalankan gerobak'; angka(desimal(fx) + ' N', desimal(W * t, 0) + ' J'); kata(`W = ${f} × 5 × cos ${q}° ${pas(W)} ${desimal(W, 0)} J. ${nol ? 'Gayanya <b>tegak lurus</b> perpindahan, jadi tidak ikut memajukan gerobak.' : W < 0 ? 'Gayanya <b>menahan</b> gerobak, jadi usahanya negatif.' : ''}`.trim(), nol ? '' : W < 0 ? 'no' : ''); lapor(isi, {q, f, W: Math.round(W), t});
    }
    segar();
  });
  misi('gerobak', {nol: k => k.t === 1 && k.f === 60 && k.q === 90, setengah: k => k.t === 1 && k.W === 150 && k.f === 60, minus: k => k.t === 1 && k.W === -100});

  /* ---------- 11b. perkalian titik di kertas berpetak: 1 petak = 24 satuan, A = (4, 2), pangkalnya di (180, 130) ---------- */
  buat('titik-petak', isi => {
    const A = [4, 2], X = v => 180 + v * 24, Y = v => 130 - v * 24, s = bidang(isi, 260, 'Vektor A tetap dan vektor B yang bisa diubah di kertas berpetak'), k = kendali(isi), bx = geser(k, 'Komponen x dari B', [-6, 6, 1, 1], v => tulis(v), segar), by = geser(k, 'Komponen y dari B', [-4, 4, 1, 4], v => tulis(v), segar), angka = hasil(isi, ['A · B', 'Sudut apit']), kata = kabar(isi);
    let kisi = ''; for(let i = -7; i <= 7; i++) kisi += `M${X(i)} 10V250`; for(let j = -5; j <= 5; j++) kisi += `M12 ${Y(j)}H348`; lapisan(s, garis(kisi, 'var(--line)', 1.2) + garis('M12 130H348M180 10V250', SAMAR, 1.6)); const g = lapisan(s);
    function segar(){
      const x = bx.v, y = by.v, titik = A[0] * x + A[1] * y, n = Math.hypot(x, y), p = titik / 20, q = n ? der(Math.acos(Math.max(-1, Math.min(1, titik / Math.sqrt(20) / n)))) : null, sejajar = A[0] * y === A[1] * x, kur = v => v < 0 ? `(${tulis(v)})` : tulis(v);
      let o = garis(`M${X(-6.6)} ${Y(-3.3)}L${X(6.6)} ${Y(3.3)}`, SAMAR, 1.4, 'stroke-dasharray="3 5"'); if(titik) o += garis(`M180 130L${r1(X(p * 4))} ${r1(Y(p * 2))}`, titik > 0 ? H : BURUK, 24, 'opacity=".4"');
      if(n && !sejajar) o += putus(`M${X(x)} ${Y(y)}L${r1(X(p * 4))} ${r1(Y(p * 2))}`, TINTA, 1.6);
      const sama = x === 4 && y === 2, atasA = A[0] * y > A[1] * x, ux = n ? x / n : 0, uy = n ? y / n : 0;
      o += panahTepi(180, 130, X(4), Y(2), D, 5.5) + (n ? panahTepi(180, 130, X(x), Y(y), J, sama ? 2.5 : 5.5) : '') + bulat(180, 130, TINTA, 5);
      o += sama ? teks(X(4) - 12, Y(2) - 16, 'A = B', warna(TINTA, 'font-size:16px')) : teks(X(4) + (atasA ? 8 : -6), Y(2) + (atasA ? 21 : -12), 'A', warna(D, 'font-size:16px')) + (n ? teks(...(sejajar && x > 0 ? [X(x) + 8, Y(y) + 23] : [X(x) + 15 * ux, Y(y) - 14 * uy + 5]), 'B', warna(J, 'font-size:16px')) : ''); g.innerHTML = o;
      angka(tulis(titik), q === null ? 'tidak ada' : desimal(q, 0) + '°'); kata(`4 × ${kur(x)} + 2 × ${kur(y)} = <b>${tulis(titik)}</b><br>` + (!n ? 'B masih nol. Ubah komponennya.' : !titik ? 'Keduanya <b>tegak lurus</b>. Bayangan B di garis A hanya sebuah titik.' : titik > 0 ? 'Bayangan B searah dengan A.' : 'Bayangan B berlawanan arah dengan A.'), !titik && n ? 'ok' : ''); lapor(isi, {titik, n, sama});
    }
    segar();
  });
  misi('titik-petak', {tegak: k => k.n > 0 && !k.titik, lawan: k => k.titik === -20, kembar: k => k.titik === 20 && !k.sama});

  /* ---------- 12. momen gaya pada mur roda: 1 cm = 3 satuan, 1 N = 0,36 satuan, murnya di (103, 115) dan lepas pada 100 N.m ---------- */
  buat('kunci', isi => {
    const X = 103, Y = 115, s = bidang(isi, 288, 'Kunci roda terpasang pada mur, dengan gaya di gagangnya'), k = kendali(isi), jarak = geser(k, 'Jarak pegangan dari mur', [10, 50, 5, 20], v => v + ' cm', segar), F = geser(k, 'Besar gaya', [50, 250, 50, 200], v => v + ' N', segar), a = geser(k, 'Arah gaya dari gagang', [-180, 180, 30, 90], v => tulis(v) + '°', segar), angka = hasil(isi, ['Momen gaya', 'Arahnya']), kata = kabar(isi);
    lapisan(s, latar('roda-dekat', 360, 230)); benda(s, 'kunci-roda', 172, 26)(X + 74, Y); const g = lapisan(s);
    // panah melingkar di sekeliling mur; panjangnya mengikuti besar momen gayanya
    const lingkar = t => { const arahnya = Math.sign(t), a0 = 38 * arahnya, a1 = a0 + arahnya * (24 + Math.abs(t) * 2.05), r = 37, x = X + r * cos(a1), y = Y - r * sin(a1), u = a1 + 90 * arahnya, p = (d, w) => `${r1(x + d * cos(u) + w * cos(a1))} ${r1(y - d * sin(u) - w * sin(a1))}`, besar = Math.abs(a1 - a0) > 180 ? 1 : 0, d = `M${r1(X + r * cos(a0))} ${r1(Y - r * sin(a0))}A${r} ${r} 0 ${besar} ${arahnya > 0 ? 0 : 1} ${r1(x)} ${r1(y)}`, mata = `M${p(14, 0)}L${p(-1, 8.5)}L${p(-1, -8.5)}Z`; return garis(d, 'var(--surface)', 10) + `<path d="${mata}" fill="var(--surface)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round"/>` + garis(d, U, 5.5) + `<path d="${mata}" fill="${U}"/>`; };
    function segar(){
      const r = jarak.v / 100, f = F.v, q = a.v, tau = Math.round(r * f * sin(q) * 1e6) / 1e6, px = X + jarak.v * 3, d = f * .36, tx = px + d * cos(q), ty = Y - d * sin(q), tegak = q % 180 !== 0, miring = tegak && Math.abs(q) !== 90, lepas = tau >= 100, W = v => 180 + v * 1.25, kecil = 'font-size:13px;font-weight:600';
      let o = tau ? lingkar(tau) : ''; if(miring) o += putus(`M${r1(tx)} ${r1(ty)}H${px}`, TINTA, 1.6) + panahTepi(px, Y, px, ty, H, 5);
      o += panah(X, Y, px, Y, J, 4) + panahTepi(px, Y, tx, ty, D, 5.5) + bulat(px, Y, TINTA, 4.5); o += bulat(X, Y, U, 9.5) + (tau > 0 ? bulat(X, Y, 'var(--surface)', 3) : tau < 0 ? garis(`M${X - 4.5} ${Y - 4.5}L${X + 4.5} ${Y + 4.5}M${X - 4.5} ${Y + 4.5}L${X + 4.5} ${Y - 4.5}`, 'var(--surface)', 2.4) : '');
      // tulisan r di sisi gagang yang kosong, tulisan F di ujung panahnya
      o += teks(X + Math.max(76, jarak.v * 1.5 + 22), Y + (sin(q) < -.1 ? -15 : 27), 'r', warna(J, 'font-size:17px;font-style:italic')) + teks(Math.min(336, tegak ? tx + 28 * cos(q) + (Math.abs(q) === 90 ? 30 : 0) : tx - 20 * cos(q)), tegak ? ty - 8 * sin(q) + 5 - (tx + 28 * cos(q) > 336 ? 15 * Math.sign(sin(q)) : 0) : Y - 15, f + ' N', warna(D));
      o += [-100, -50, 50, 100].map(v => garis(`M${W(v)} 238V262`, 'var(--line-2)', 1.4) + teks(W(v), 280, tulis(v), warna(SAMAR, kecil))).join('') + (tau ? `<rect x="${r1(Math.min(180, W(tau)))}" y="241" width="${r1(Math.abs(tau) * 1.25)}" height="18" rx="3" fill="${U}"/>` : '') + garis('M180 235V265', TINTA, 2) + teks(180, 280, '0', warna(SAMAR, kecil)) + (lepas ? '' : garis(`M${W(100)} 236V264`, H, 3)) + teks(tau > 60 ? W(-75) : 333, tau > 60 ? 255 : 255, tau > 60 ? 'N·m' : 'lepas', warna(tau > 60 ? SAMAR : H, kecil)); g.innerHTML = o;
      const pas = Math.abs(tau - +tau.toFixed(1)) < 1e-6 ? '=' : '≈'; angka(desimal(tau) + ' N·m', tau > 0 ? 'keluar' : tau < 0 ? 'masuk' : 'tidak ada');
      kata(rapat(`τ = ${tulis(r, Number.isInteger(r * 10) ? 1 : 2)} × ${f} × sin ${q < 0 ? `(${tulis(q)}°)` : q + '°'} ${pas} ${desimal(tau)} N·m`) + '. ' + (lepas ? 'Murnya <b>lepas</b>.' : tau > 0 ? 'Mur ini baru lepas pada 100 N·m.' : tau < 0 ? 'Putarannya searah jarum jam, jadi murnya makin <b>kencang</b>.' : 'Gayanya <b>sejajar</b> gagang, jadi tidak memutar apa pun.'), lepas ? 'ok' : ''); lapor(isi, {tau, f, r: jarak.v, q});
    }
    segar();
  });
  misi('kunci', {lepas: k => k.f === 200 && k.tau >= 100, nol: k => k.f === 250 && k.tau === 0, kencang: k => k.tau === -50});
})();
