/* Alat bab Peluang, pelajaran 1 sampai 6: kejadian, pohon, toples, balap, tabel, kupon, laci.
   Bendanya render Blender, adegannya di contoh/blender/adegan_peluang9.py. Garis, sorotan, dan angkanya digambar kode.
   Di seluruh bab: biru = anggota kejadian yang ditanyakan, jingga = yang bukan atau hasil yang baru keluar. */
(() => {
  const {buat, misi, el, lapor, bidang, geser, segmen, gerakkan, tulis, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  // satu kotak (kolom i, baris j) dari lembar W x H satuan yang kotaknya w x h, dipasang di (x, y) selebar l
  const kotak = (nama, W, H, w, h, i, j, x, y, l, a = '') => `<svg ${a} x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${l.toFixed(2)}" height="${(l * h / w).toFixed(2)}" viewBox="${i * w} ${j * h} ${w} ${h}"><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H}" preserveAspectRatio="none"/></svg>`;
  const dadu = (mata, putih, x, y, l, a) => kotak('dadu', 300, 150, 50, 50, mata - 1, putih ? 1 : 0, x, y, l, a), guling = (k, putih, x, y, l) => kotak('dadu', 300, 150, 50, 50, k % 3 + (putih ? 3 : 0), 2, x, y, l);
  const utuh = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="none" ${a}/>`;
  const teks = (x, y, t, a = '') => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)" ${a}>${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return T.map(([t, fn, jenis]) => { const b = el(`<button type="button" class="btn sm${jenis ? '' : ' ghost'}">${t}</button>`); b.onclick = fn; d.appendChild(b); return b; }); };
  const BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', SAMAR = 'var(--muted)', acak = n => Math.floor(Math.random() * n), fpb = (a, b) => b ? fpb(b, a % b) : a;
  const pecahan = (a, b) => `<span style="white-space:nowrap">${a}/${b}</span>`, sederhana = (a, b) => { const f = fpb(a, b) || 1; return pecahan(a / f, b / f); };
  // elemen SVG yang bisa ditekan dengan jari, tetikus, Enter, atau spasi
  const ketuk = (s, pilih, fn) => s.querySelectorAll(pilih).forEach(e => { const f = () => fn(e); e.onclick = f; e.onkeydown = v => { if(v.key === 'Enter' || v.key === ' '){ v.preventDefault(); f(); } }; });

  /* ---------- 1. merakit kejadian dari enam hasil sebuah dadu ---------- */
  buat('kejadian', isi => {
    const KATA = ['lebih dari', 'kurang dari', 'faktor dari'], UJI = [(m, k) => m > k, (m, k) => m < k, (m, k) => k % m === 0], M = [1, 2, 3, 4, 5, 6], dua = new Set();
    let j = 0, sorot = 0, keluar = 0, lempar = 0, terjadi = 0, henti = () => {};
    const tandai = segmen(isi, 'Jenis kejadian', ['Lebih dari', 'Kurang dari', 'Faktor dari'], i => { j = i; K.v = K.r.value; ubah(); }), s = bidang(isi, 186, 'Enam mata dadu, anggota kejadian yang dipilih, dan garis kemungkinan dari mustahil sampai pasti'); s.style.marginTop = '10px';
    const angka = v => j === 2 ? Math.max(1, v) : v, K = geser(kendali(isi), 'Angkanya', [0, 7, 1, 3], v => angka(v), () => ubah()), [b] = deret(isi, ['Lempar dadu', () => putar(), 1]), kata = kabar(isi);
    const anggota = () => M.filter(m => UJI[j](m, angka(K.v)));
    const segar = () => {
      const A = anggota(), n = A.length, k = angka(K.v), X = v => 24 + 312 * v / 6; let o = '';
      M.forEach((m, i) => { const x = 5 + 59 * i, ya = A.includes(m); o += `<rect x="${x}" y="6" width="55" height="62" rx="10" fill="${ya ? BIRU : 'var(--surface-2)'}" fill-opacity="${ya ? .2 : 1}" stroke="${sorot === m ? JINGGA : ya ? BIRU : 'transparent'}" stroke-width="${sorot === m ? 5 : 3}"/>` + dadu(m, 0, x + 3.5, 13, 48, ya ? '' : 'opacity=".38"'); });
      o += `<rect x="24" y="116" width="312" height="14" rx="7" fill="var(--surface-2)" stroke="var(--line-2)" stroke-width="1.5"/>` + (n ? `<rect x="24" y="116" width="${52 * n}" height="14" rx="7" fill="${BIRU}"/>` : '') + [0, 1, 2, 3, 4, 5, 6].map(v => `<path d="M${X(v)} 133v6" stroke="${SAMAR}" stroke-width="2"/>`).join('');
      o += `<circle cx="${X(n)}" cy="123" r="11" fill="var(--surface)" stroke="${BIRU}" stroke-width="5"/>` + teks(Math.max(56, Math.min(304, X(n))), 102, `${n} dari 6`, 'style="font-size:17px"') + teks(24, 156, '0', 'text-anchor="middle"') + teks(180, 156, '½') + teks(336, 156, '1') + teks(14, 176, 'mustahil', `style="text-anchor:start;fill:${SAMAR}"`) + teks(346, 176, 'pasti', `style="text-anchor:end;fill:${SAMAR}"`);
      s.innerHTML = o; if(n === 2) dua.add(j + '-' + k); const nama = `<b>${KATA[j]} ${k}</b>`;
      kata((keluar ? `Keluar <b>${keluar}</b>, jadi kejadiannya <b>${A.includes(keluar) ? 'terjadi' : 'tidak terjadi'}</b>. Sampai sekarang terjadi ${terjadi} kali dari ${lempar} lemparan.` : n === 0 ? `Tidak ada mata dadu yang ${nama}. Kejadian ini <b>mustahil</b>.` : n === 6 ? `Semua mata dadu ${nama}. Kejadian ini <b>pasti</b> terjadi.` : `Mata dadu yang ${nama}: {${A.join(', ')}}, jadi ada ${n} dari 6 hasil.`), keluar && A.includes(keluar) ? 'ok' : ''); lapor(isi, {n, dua: dua.size}); };
    const ubah = () => { henti(); b.disabled = false; sorot = keluar = lempar = terjadi = 0; segar(); };
    const putar = () => { const h = 1 + acak(6), langkah = 12 + h; b.disabled = true; keluar = 0; henti = gerakkan(1.1, t => { const p = Math.min(langkah - 1, Math.floor((1 - (1 - t / 1.1) ** 2) * langkah)), baru = p % 6 + 1; if(baru !== sorot){ sorot = baru; segar(); } }, () => { sorot = keluar = h; lempar++; if(anggota().includes(h)) terjadi++; b.disabled = false; segar(); }); };
    tandai(0); segar();
  });
  misi('kejadian', {mustahil: k => k.n === 0, pasti: k => k.n === 6, dua: k => k.dua >= 3});

  /* ---------- 2. diagram pohon yang tumbuh satu tahap setiap kali ---------- */
  buat('pohon', isi => {
    const W3 = [['M', '#d9402f'], ['K', '#e0a81c'], ['B', '#2b7fd0']], cabang = t => t ? 3 : 2, kali = T => T.reduce((a, t) => a * cabang(t), 1);
    let T = [0], tumbuh = 1, lama = 1, henti = () => {}; const s = bidang(isi, 160, 'Diagram pohon hasil percobaan beberapa tahap'), kata = kabar(isi);
    const [koin, roda, hapus] = deret(isi, ['+ Koin', () => tambah(0), 1], ['+ Roda 3 warna', () => tambah(1), 1], ['Hapus tahap terakhir', () => { henti(); lama = 0; T.pop(); tumbuh = 1; segar(); }]);
    const tambah = t => { henti(); lama = kali(T); T.push(t); tumbuh = 0; segar(); henti = gerakkan(.6, d => { tumbuh = d / .6; gambar(); }, () => { tumbuh = 1; gambar(); }); };
    const gambar = () => {
      const n = kali(T), jarak = n > 12 ? 17.5 : n > 8 ? 22 : n > 4 ? 26 : 34, X = q => 16 + 80 * (q + 1), Y0 = 92, tinggi = Y0 + jarak * (n - 1) + 18; s.setAttribute('viewBox', `0 0 360 ${tinggi}`); let garis = '', simpul = '', kepala = '', P = [Y0 + jarak * (n - 1) / 2];
      T.forEach((t, q) => { const c = cabang(t), ujung = P.length * c, blok = n / ujung, akhir = q === T.length - 1, r = akhir && n > 12 ? 7.5 : akhir && n > 8 ? 9 : 11, p = akhir ? tumbuh : 1, baru = [];
        for(let i = 0; i < ujung; i++){ const y = Y0 + jarak * (i * blok + (blok - 1) / 2), a = P[Math.floor(i / c)], xa = q ? X(q - 1) + 10 : 16, xb = X(q) - r - 2; baru.push(y); garis += `<path d="M${xa} ${a.toFixed(1)}L${(xa + (xb - xa) * p).toFixed(1)} ${(a + (y - a) * p).toFixed(1)}" stroke="${akhir ? BIRU : SAMAR}" stroke-width="${akhir ? 2.2 : 1.8}"/>`;
          const j = i % c; if(p > .9) simpul += t ? `<circle cx="${X(q)}" cy="${y.toFixed(1)}" r="${r}" fill="${W3[j][1]}" stroke="var(--surface)" stroke-width="1.5"/>` : kotak('koin', 300, 50, 50, 50, j, 0, X(q) - r - 1, y - r - 1, 2 * r + 2); }
        kepala += (t ? kotak('roda', 650, 130, 130, 130, 4, 0, X(q) - 20, 4, 40) : kotak('koin', 300, 50, 50, 50, 0, 0, X(q) - 20, 4, 40)) + teks(X(q), 64, `${c} hasil`, `style="fill:${SAMAR}"`); P = baru; });
      const kode = i => { let o = [], b = n; T.forEach(t => { b /= cabang(t); const j = Math.floor(i / b) % cabang(t); o.push(t ? W3[j][0] : 'AG'[j]); }); return o.join(' '); };
      let label = ''; if(tumbuh > .9) for(let i = 0; i < n; i++) label += teks(X(T.length - 1) + 20, Y0 + jarak * i + 5, kode(i), 'style="text-anchor:start"');
      s.innerHTML = garis + `<circle cx="16" cy="${(Y0 + jarak * (n - 1) / 2).toFixed(1)}" r="6" fill="${SAMAR}"/>` + simpul + kepala + label; };
    const segar = () => { gambar(); const n = kali(T), penuh = T.length === 3; koin.disabled = penuh || n * 2 > 18; roda.disabled = penuh || n * 3 > 18; hapus.disabled = T.length === 1; const c = cabang(T[T.length - 1]);
      kata(T.length === 1 ? (T[0] ? 'Satu putaran roda: M (merah), K (kuning), atau B (biru).' : 'Satu lemparan koin: A (angka) atau G (gambar). Tambahkan tahap berikutnya.') : `Setiap ujung bercabang ${c}, jadi ujungnya dari ${n / c} menjadi <b>${n} hasil</b>.`); lapor(isi, {n, t: T.length}); };
    segar();
  });
  misi('pohon', {enam: k => k.n === 6, delapan: k => k.n === 8, duabelas: k => k.n === 12});

  /* ---------- 3. mengisi toples: yang menentukan bagiannya, bukan banyaknya ---------- */
  buat('toples', isi => {
    const seri = new Set(), D = 26, KUNCI = [11, 4, 17, 8, 1, 14, 6, 19, 3, 12, 9, 16, 0, 7, 18, 5, 13, 2, 15, 10]; let ambil = 0, dapat = 0, naik = null, henti = () => {};
    const s = bidang(isi, 206, 'Toples berisi permen merah dan kuning, dan peluang terambilnya permen merah'), g = kendali(isi), M = geser(g, 'Permen merah', [0, 8, 1, 2], v => v, () => ubah()), K = geser(g, 'Permen kuning', [0, 12, 1, 3], v => v, () => ubah()), [b] = deret(isi, ['Ambil satu tanpa melihat', () => cabut(), 1]), kata = kabar(isi);
    const letak = i => { const br = Math.floor(i / 4), k = i % 4; return [23.6 + k * D + (br % 2 ? D / 2 : 0), 166 - D - br * D * .866]; };
    const warnaKe = () => { const n = M.v + K.v, U = [...Array(n).keys()].sort((a, c) => KUNCI[a] - KUNCI[c]), W = Array(n).fill(1); U.slice(0, M.v).forEach(i => { W[i] = 0; }); return W; };
    const gambar = () => { const W = warnaKe(), n = W.length, m = M.v; let o = utuh('toples', 2, 4, 160, 178.8) + '<g style="filter:saturate(1.45)">'; W.forEach((w, i) => { if(naik && naik.i === i) return; const [x, y] = letak(i); o += kotak('permen', 80, 40, 40, 40, w, 0, x - 1, y - 1, D + 2); }); o += '</g>' + utuh('toples', 2, 4, 160, 178.8, 'opacity=".4"'); if(naik){ const [x, y] = letak(naik.i), p = naik.p; o += kotak('permen', 80, 40, 40, 40, W[naik.i], 0, x + (82 - x - D / 2) * p, y - (y + 6) * p, D + 2 + 8 * p); }
      if(n){ const p = m / n; o += teks(262, 24, 'Peluang merah', `style="fill:${SAMAR}"`) + teks(232, 72, m, `style="font-size:34px;fill:${BIRU}"`) + `<path d="M206 84h52" stroke="var(--ink)" stroke-width="3"/>` + teks(232, 118, n, 'style="font-size:34px"') + teks(308, 96, `= ${tulis(p, Number.isInteger(p * 100) ? (Number.isInteger(p * 10) ? 1 : 2) : 3)}`, 'style="font-size:21px"');
        o += `<rect x="182" y="140" width="164" height="14" rx="7" fill="var(--surface-2)" stroke="var(--line-2)" stroke-width="1.5"/>` + (p ? `<rect x="182" y="140" width="${(164 * p).toFixed(1)}" height="14" rx="7" fill="${BIRU}"/>` : '') + `<path d="M182 158v6M264 158v6M346 158v6" stroke="${SAMAR}" stroke-width="2"/>` + teks(182, 180, '0') + teks(264, 180, '½') + teks(346, 180, '1'); }
      s.innerHTML = o; };
    const segar = () => { gambar(); const m = M.v, n = m + K.v; b.disabled = !n; if(n && 4 * m === n) seri.add(m);
      kata(!n ? 'Toplesnya kosong. Isi dulu.' : ambil ? `Yang terambil <b>${dapat < 0 ? '' : naikAkhir}</b>, lalu dikembalikan. Merah terambil ${dapat} kali dari ${ambil} pengambilan.` : `Merahnya ${m} dari ${n} butir${fpb(m, n) > 1 && m ? `, sama dengan ${sederhana(m, n)}` : ''}.`); lapor(isi, {m, n, seri: seri.size}); };
    let naikAkhir = ''; const ubah = () => { henti(); naik = null; ambil = dapat = 0; b.disabled = false; segar(); };
    const cabut = () => { const W = warnaKe(), i = acak(W.length); b.disabled = true; henti = gerakkan(1.2, t => { const p = t < .5 ? t / .5 : t < .85 ? 1 : (1.2 - t) / .35; naik = {i, p: Math.max(0, p * (2 - p))}; gambar(); }, () => { naik = null; ambil++; if(!W[i]) dapat++; naikAkhir = W[i] ? 'kuning' : 'merah'; segar(); }); };
    segar();
  });
  misi('toples', {seperempat: k => k.m > 0 && 4 * k.m === k.n, lain: k => k.seri >= 2 && 4 * k.m === k.n, dua: k => k.m === 2 && 2 * k.m > k.n});

  /* ---------- 4a. balapan sebelas perahu: yang nomornya keluar maju satu langkah ---------- */
  buat('balap', isi => {
    const GARIS = 10; let P = Array(11).fill(0), D = [3, 4], banyak = 0, menang = [], juara = 0, jalan = false, henti = () => {}, kemenangan = 0;
    const s = bidang(isi, 344, 'Sebelas perahu bernomor 2 sampai 12 di lintasannya, dan dua dadu'), g = kendali(isi), N = geser(g, 'Perahumu', [2, 12, 1, 2], v => 'nomor ' + v, () => segar()), [satu, sampai] = deret(isi, ['Lempar sekali', () => maju(1), 1], ['Lempar sampai ada yang menang', () => maju(999), 1]), kata = kabar(isi);
    const gambar = guling_ => { let o = utuh('lintasan', 0, 0, 360, 290); P.forEach((p, i) => { const y = 7.5 + 25 * i, x = 8 + 28.8 * p; if(i + 2 === N.v) o += `<rect x="6" y="${y + .5}" width="348" height="24" rx="6" fill="#fff" fill-opacity=".34" stroke="${JINGGA}" stroke-width="2.5"/>`; o += kotak('perahu', 792, 56, 72, 56, i, 0, x, y - 3, 36) + `<text x="${(x + 15.7).toFixed(1)}" y="${y + 13.2}" font-size="15" font-weight="800" text-anchor="middle" fill="#22304e" style="letter-spacing:-.5px">${i + 2}</text>`; });
      o += (guling_ == null ? dadu(D[0], 0, 76, 294, 48) + dadu(D[1], 1, 138, 294, 48) : guling(guling_, 0, 76, 294, 48) + guling(guling_ + 1, 1, 138, 294, 48)); if(banyak && guling_ == null) o += teks(200, 326, `jumlahnya ${D[0] + D[1]}`, 'style="font-size:19px;text-anchor:start"'); s.innerHTML = o; };
    const segar = () => { gambar(); N.r.disabled = jalan || (banyak > 0 && !juara); satu.disabled = sampai.disabled = jalan; satu.textContent = juara ? 'Balapan baru' : 'Lempar sekali'; sampai.textContent = juara ? 'Langsung balapan lagi' : 'Lempar sampai ada yang menang';
      kata(jalan ? 'Dadu dilempar terus …' : juara ? `Perahu <b>${juara}</b> menang setelah ${banyak} lemparan${juara === N.v ? ', dan itu perahumu' : `. Perahumu, nomor ${N.v}, baru maju ${P[N.v - 2]} langkah`}. Pemenang sejauh ini: ${menang.slice(-8).join(', ')}.` : banyak ? `Jumlahnya ${D[0] + D[1]}, jadi perahu ${D[0] + D[1]} maju satu langkah.` : 'Pilih perahumu, lalu lempar kedua dadunya. Perahu yang nomornya sama dengan jumlah mata dadu maju satu langkah.', juara && juara === N.v ? 'ok' : ''); lapor(isi, {balapan: menang.length, menang: kemenangan}); };
    const lempar = () => { D = [1 + acak(6), 1 + acak(6)]; banyak++; const i = D[0] + D[1] - 2; if(++P[i] === GARIS){ juara = i + 2; menang.push(juara); if(juara === N.v) kemenangan++; } };
    const maju = n => { if(juara){ P.fill(0); banyak = 0; juara = 0; if(n === 1){ segar(); return; } } jalan = true; segar(); if(n === 1){ henti = gerakkan(.55, t => gambar(Math.floor(t * 14)), () => { lempar(); jalan = false; segar(); }); return; }
      let k = 0; henti = gerakkan(9, t => { while(!juara && k < t * 26){ lempar(); k++; } gambar(juara ? null : k); if(juara && jalan){ jalan = false; henti(); segar(); } }, () => { while(!juara) lempar(); if(jalan){ jalan = false; segar(); } }); };
    segar();
  });
  misi('balap', {satu: k => k.balapan >= 1, menang: k => k.menang >= 1, lima: k => k.balapan >= 5});

  /* ---------- 4b. tabel 36 hasil dua dadu: siswa mewarnai anggota kejadiannya ---------- */
  buat('tabel', isi => {
    const T = [['jumlahnya 8', (a, b) => a + b === 8], ['jumlahnya kurang dari 5', (a, b) => a + b < 5], ['kembar atau jumlahnya 8', (a, b) => a === b || a + b === 8]], C = 53, R = 38, X0 = 41, Y0 = 41; let t = 0, W = [new Set(), new Set(), new Set()], salah = null, pos = 0; const beres = new Set();
    const tandai = segmen(isi, 'Kejadian', ['Jumlah 8', 'Kurang dari 5', 'Kembar atau jumlah 8'], i => { t = i; salah = null; segar(); }), s = bidang(isi, Y0 + 6 * R + 2, 'Tabel 36 hasil lemparan dua dadu. Baris dadu merah, kolom dadu putih'); s.style.marginTop = '10px'; const kata = kabar(isi);
    const segar = fokus => { const w = W[t], uji = T[t][1]; let o = ''; for(let i = 0; i < 6; i++) o += dadu(i + 1, 1, X0 + C * i + (C - 36) / 2, 1, 36) + dadu(i + 1, 0, 1, Y0 + R * i + 1, 36);
      for(let q = 0; q < 36; q++){ const a = Math.floor(q / 6) + 1, b = q % 6 + 1, x = X0 + C * (b - 1), y = Y0 + R * (a - 1), ya = w.has(q), x_ = salah === q; o += `<g data-t="${a}${b}" role="button" tabindex="${q === pos ? 0 : -1}" aria-pressed="${ya}" aria-label="Merah ${a}, putih ${b}" style="cursor:pointer"><rect x="${x + 1.5}" y="${y + 1.5}" width="${C - 3}" height="${R - 3}" rx="7" fill="${ya ? BIRU : x_ ? 'var(--bad)' : 'var(--surface-2)'}" fill-opacity="${x_ ? .25 : 1}" stroke="${x_ ? 'var(--bad)' : 'var(--line-2)'}" stroke-width="${x_ ? 2.5 : 1}"/>` + teks(x + C / 2, y + R / 2 + 5.5, `${a}, ${b}`, `style="pointer-events:none;fill:${ya ? 'var(--surface)' : 'var(--ink)'}"`) + '</g>'; }
      s.innerHTML = o; ketuk(s, '[data-t]', e => { const a = +e.dataset.t[0], b = +e.dataset.t[1], q = 6 * (a - 1) + b - 1; pos = q; if(uji(a, b)){ salah = null; w.has(q) ? w.delete(q) : w.add(q); } else salah = q; segar(true); }); if(fokus === true) s.querySelector('[tabindex="0"]').focus({preventScroll: true});
      const semua = [...Array(36).keys()].filter(q => uji(Math.floor(q / 6) + 1, q % 6 + 1)).length, n = w.size, a = salah == null ? 0 : Math.floor(salah / 6) + 1, b = salah == null ? 0 : salah % 6 + 1; if(n === semua) beres.add(t);
      kata(salah != null ? `(${a}, ${b}) jumlahnya ${a + b}${t === 2 ? ' dan matanya tidak kembar' : ''}, jadi bukan anggota kejadian ini.` : n === semua ? `Lengkap. Kejadian <b>${T[t][0]}</b> punya ${n} anggota dari 36 hasil, jadi peluangnya ${pecahan(n, 36)}${fpb(n, 36) > 1 ? ` = ${sederhana(n, 36)}` : ''}.` : n ? `Baru ${n} sel. Masih ada yang lain.` : `Ketuk semua sel yang <b>${T[t][0]}</b>. Angka kiri dadu merah, angka kanan dadu putih.`, salah != null ? 'no' : n === semua ? 'ok' : ''); lapor(isi, {beres: [...beres]}); };
    s.addEventListener('keydown', e => { const d = {ArrowRight: 1, ArrowLeft: -1, ArrowDown: 6, ArrowUp: -6}[e.key]; if(!d) return; e.preventDefault(); const q = pos + d; if(q < 0 || q > 35 || (Math.abs(d) === 1 && Math.floor(q / 6) !== Math.floor(pos / 6))) return; s.querySelectorAll('[data-t]').forEach((g, i) => g.setAttribute('tabindex', i === q ? 0 : -1)); pos = q; s.querySelectorAll('[data-t]')[q].focus(); });
    tandai(0); segar();
  });
  misi('tabel', {delapan: k => k.beres.includes(0), lima: k => k.beres.includes(1), gabung: k => k.beres.includes(2)});

  /* ---------- 5. papan 100 kupon: menandai kejadian, lalu membaliknya ---------- */
  buat('kupon', isi => {
    let A = new Set(), ketukan = 0, pos = 0; const s = bidang(isi, 312, 'Papan berisi kupon bernomor 1 sampai 100, dengan tombol untuk menandai satu baris atau satu kolom'), isiAngka = hasil(isi, ['Ditandai', 'Tidak ditandai']), kata = kabar(isi);
    deret(isi, ['Balik semua tanda', () => { ketukan++; A = new Set([...Array(100).keys()].map(i => i + 1).filter(n => !A.has(n))); segar(); }, 1], ['Hapus semua tanda', () => { ketukan = 0; A = new Set(); segar(); }]);
    const X = i => 28 + 32.8 * i, Y = j => 28 + 28 * j, tujuh = n => String(n).includes('7'), sama = f => { for(let n = 1; n <= 100; n++) if(A.has(n) !== f(n)) return false; return true; };
    const garis = N => { ketukan++; const ada = N.every(n => A.has(n)); N.forEach(n => ada ? A.delete(n) : A.add(n)); segar(); };
    const segar = fokus => { let o = utuh('papan', 24, 24, 336, 288);
      for(let i = 0; i < 10; i++) o += `<g data-k="${i}" role="button" tabindex="0" aria-label="Tandai kolom ${i + 1}" style="cursor:pointer"><rect x="${X(i)}" y="0" width="32.8" height="24" fill="transparent"/><path d="M${X(i) + 9.4} 8h14l-7 10z" fill="${BIRU}"/></g><g data-b="${i}" role="button" tabindex="0" aria-label="Tandai baris ${i + 1}" style="cursor:pointer"><rect x="0" y="${Y(i)}" width="24" height="28" fill="transparent"/><path d="M8 ${Y(i) + 7}v14l10-7z" fill="${BIRU}"/></g>`;
      for(let n = 1; n <= 100; n++){ const i = (n - 1) % 10, j = Math.floor((n - 1) / 10), ya = A.has(n); o += `<g data-t="${n}" role="button" tabindex="${n - 1 === pos ? 0 : -1}" aria-pressed="${ya}" aria-label="Kupon ${n}" style="cursor:pointer"><rect x="${(X(i) + 1.6).toFixed(1)}" y="${Y(j) + 1.6}" width="29.6" height="24.8" rx="4" fill="${ya ? '#1f6fd0' : 'transparent'}"/><text x="${(X(i) + 16.4).toFixed(1)}" y="${Y(j) + 19.4}" font-size="15" font-weight="700" text-anchor="middle" fill="${ya ? '#fff' : '#22304e'}">${n}</text></g>`; }
      s.innerHTML = o; ketuk(s, '[data-t]', e => { const n = +e.dataset.t; ketukan++; pos = n - 1; A.has(n) ? A.delete(n) : A.add(n); segar('t'); }); ketuk(s, '[data-k]', e => { const i = +e.dataset.k; garis([...Array(10).keys()].map(j => 10 * j + i + 1)); s.querySelector(`[data-k="${i}"]`).focus({preventScroll: true}); }); ketuk(s, '[data-b]', e => { const j = +e.dataset.b; garis([...Array(10).keys()].map(i => 10 * j + i + 1)); s.querySelector(`[data-b="${j}"]`).focus({preventScroll: true}); }); if(fokus === 't') s.querySelector(`[data-t="${pos + 1}"]`).focus({preventScroll: true});
      const n = A.size, ya7 = sama(tujuh), tak7 = sama(x => !tujuh(x)), tak5 = sama(x => x % 5 !== 0), kurang = [...A].filter(x => !tujuh(x)); isiAngka(`${n}/100`, `${100 - n}/100`);
      kata(ya7 ? `Tepat. Ada <b>19 kupon</b> yang memuat angka 7. Sisanya tidak memuatnya.` : tak7 ? `Tepat. Ada <b>81 kupon</b> yang tidak memuat angka 7, dengan ${ketukan} ketukan.` : tak5 ? `Tepat. Ada <b>80 kupon</b> yang bukan kelipatan 5, dengan ${ketukan} ketukan.${ketukan > 5 ? ' Coba lagi dari awal dengan paling banyak 5 ketukan.' : ''}` : n ? `Sudah ${ketukan} ketukan. ${n > 9 && n < 26 && kurang.length ? `Periksa kupon ${kurang[0]}.` : n > 9 && n < 19 ? 'Yang ditandai sudah benar semua, tetapi masih ada yang terlewat.' : 'Tanda yang keliru bisa diketuk lagi.'}` : 'Ketuk sebuah kupon, atau ketuk segitiga biru untuk menandai satu baris atau satu kolom sekaligus.', ya7 || tak7 || (tak5 && ketukan < 6) ? 'ok' : ''); lapor(isi, {ya7, tak7, tak5: tak5 && ketukan <= 5}); };
    s.addEventListener('keydown', e => { const d = {ArrowRight: 1, ArrowLeft: -1, ArrowDown: 10, ArrowUp: -10}[e.key], g = e.target.closest('[data-t]'); if(!d || !g) return; e.preventDefault(); const q = +g.dataset.t - 1 + d; if(q < 0 || q > 99) return; g.setAttribute('tabindex', -1); pos = q; const h = s.querySelector(`[data-t="${q + 1}"]`); h.setAttribute('tabindex', 0); h.focus(); });
    segar();
  });
  misi('kupon', {tujuh: k => k.ya7, tanpa: k => k.tak7, lima: k => k.tak5});

  /* ---------- 6. dua kali mengambil dari laci: tabel pasangan dengan atau tanpa pengembalian ---------- */
  buat('laci', isi => {
    let kembali = 0, pilih = null, ambil = 0, beda = 0; const tandai = segmen(isi, 'Kaus kaki pertama', ['Tidak dikembalikan', 'Dikembalikan dulu'], i => { kembali = i; ubah(); }), s = bidang(isi, 330, 'Tabel pasangan kaus kaki pertama dan kedua'); s.style.marginTop = '10px';
    const g = kendali(isi), H = geser(g, 'Kaus kaki hitam', [1, 6, 1, 3], v => v, () => ubah()), P = geser(g, 'Kaus kaki putih', [1, 6, 1, 2], v => v, () => ubah()), [b] = deret(isi, ['Ambil dua tanpa melihat', () => cabut(), 1]), kata = kabar(isi), kaus = (w, x, y, l) => `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${l.toFixed(1)}" height="${l.toFixed(1)}" rx="4" fill="#a9b8d2"/>` + kotak('kaus', 120, 60, 60, 60, w, 0, x + l * .06, y + l * .06, l * .88);
    const segar = () => { const h = H.v, n = h + P.v, C = Math.min(40, 264 / (n + 1)), w = i => i < h ? 0 : 1, X0 = 180 - C * (n + 1) / 2, Y0 = 24; let o = teks(180, 16, 'Kaus kaki kedua', `style="fill:${SAMAR}"`) + `<text transform="translate(${(X0 - 8).toFixed(1)} ${(Y0 + C * (n + 1) / 2).toFixed(1)}) rotate(-90)" font-size="15" font-weight="700" text-anchor="middle" fill="${SAMAR}">Kaus kaki pertama</text>`;
      for(let i = 0; i < n; i++) o += kaus(w(i), X0 + C * (i + 1) + C * .04, Y0 + C * .04, C * .92) + kaus(w(i), X0 + C * .04, Y0 + C * (i + 1) + C * .04, C * .92);
      let nb = 0, ns = 0; for(let i = 0; i < n; i++) for(let j = 0; j < n; j++){ const mati = i === j && !kembali, bd = w(i) !== w(j), x = X0 + C * (j + 1), y = Y0 + C * (i + 1); if(!mati) bd ? nb++ : ns++; o += mati ? `<path d="M${(x + C * .22).toFixed(1)} ${(y + C * .22).toFixed(1)}l${(C * .56).toFixed(1)} ${(C * .56).toFixed(1)}m0 ${(-C * .56).toFixed(1)}l${(-C * .56).toFixed(1)} ${(C * .56).toFixed(1)}" stroke="${SAMAR}" stroke-width="2"/>` : `<rect x="${(x + 1).toFixed(1)}" y="${(y + 1).toFixed(1)}" width="${(C - 2).toFixed(1)}" height="${(C - 2).toFixed(1)}" rx="3" fill="${bd ? BIRU : JINGGA}" fill-opacity="${bd ? 1 : .5}"/>`; if(pilih && pilih[0] === i && pilih[1] === j) o += `<rect x="${(x - 1).toFixed(1)}" y="${(y - 1).toFixed(1)}" width="${(C + 2).toFixed(1)}" height="${(C + 2).toFixed(1)}" rx="4" fill="none" stroke="var(--ink)" stroke-width="3.5"/>`; }
      const y = Y0 + C * (n + 1) + 26, tot = nb + ns; o += `<rect x="58" y="${y - 13}" width="16" height="16" rx="3" fill="${BIRU}"/>` + teks(82, y, `beda warna ${nb}`, 'style="text-anchor:start"') + `<rect x="204" y="${y - 13}" width="16" height="16" rx="3" fill="${JINGGA}" fill-opacity=".5"/>` + teks(228, y, `sama ${ns}`, 'style="text-anchor:start"'); s.setAttribute('viewBox', `0 0 360 ${Math.ceil(y + 10)}`); s.innerHTML = o;
      kata((pilih ? `Terambil ${['hitam', 'putih'][w(pilih[0])]} lalu ${['hitam', 'putih'][w(pilih[1])]}. Beda warna ${beda} kali dari ${ambil} pengambilan. ` : '') + `Ada ${kembali ? `${n} × ${n}` : `${n} × ${n - 1}`} = ${tot} pasangan. Peluang beda warna ${pecahan(nb, tot)}${fpb(nb, tot) > 1 ? ` = <b>${sederhana(nb, tot)}</b>` : ''}.`); lapor(isi, {kembali, nb, tot}); };
    const ubah = () => { pilih = null; ambil = beda = 0; segar(); }, cabut = () => { const n = H.v + P.v, i = acak(n); let j = acak(kembali ? n : n - 1); if(!kembali && j >= i) j++; pilih = [i, j]; ambil++; if((i < H.v) !== (j < H.v)) beda++; segar(); };
    tandai(0); segar();
  });
  misi('laci', {setengah: k => !k.kembali && 2 * k.nb === k.tot, dikembalikan: k => k.kembali && 2 * k.nb === k.tot, duapertiga: k => !k.kembali && 3 * k.nb === 2 * k.tot});
})();
