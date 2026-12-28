/* Alat bab Bentuk Aljabar, pelajaran 5 sampai 9: kebun, kuadrat, selisih, susun, mesin, trik, kamus.
   Bendanya render Blender, adegannya di contoh/blender/adegan_aljabar7.py. Garis, huruf, dan angkanya digambar kode.
   Di seluruh bab: biru = suku x, jingga = angka, hijau = suku x². */
(() => {
  const {buat, misi, el, lapor, bidang, geser, segmen, gerakkan, tulis} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  // sepotong gambar: lembar W x H satuan, diambil dari (sx, sy) seluas sw x sh, dipasang di (x, y) seluas w x h
  const potong = (nama, W, H, sx, sy, sw, sh, x, y, w = sw, h = w * sh / sw, a = '') => `<svg x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(2)}" height="${h.toFixed(2)}" viewBox="${sx} ${sy} ${sw} ${sh}" preserveAspectRatio="none" ${a}><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H}" preserveAspectRatio="none"/></svg>`;
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)" ${a}>${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return T.map(([t, fn, jenis]) => { const b = el(`<button type="button" class="btn sm${jenis ? '' : ' ghost'}">${t}</button>`); b.onclick = fn; d.appendChild(b); return b; }); };
  const satu = t => `<span style="white-space:nowrap">${t}</span>`;
  const BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', HIJAU = 'var(--w-s)', SAMAR = 'var(--muted)';
  const X = '<i>x</i>', N_ = '<i>n</i>', miring = h => `<tspan font-style="italic">${h}</tspan>`, SX = miring('x'), SN = miring('n');
  const bentuk = (...S) => { const T = S.filter(([k]) => k); return T.length ? T.map(([k, h], i) => (k < 0 ? (i ? ' − ' : '−') : i ? ' + ' : '') + (h && Math.abs(k) === 1 ? '' : tulis(Math.abs(k))) + (h || '')).join('') : '0'; };
  // nama petak di atas gambar, di pelat supaya terbaca; k: pelat kecil untuk petak yang sempit
  const plat = (x, y, t, b = 38, w = 'var(--ink)', k = 0) => k ? `<rect x="${(x - 7.5).toFixed(1)}" y="${(y - 13.5).toFixed(1)}" width="15" height="15" rx="4" fill="var(--surface)" fill-opacity=".95"/>` + teks(x.toFixed(1), y - 1, t, `style="fill:${w}"`) : `<rect x="${(x - b / 2).toFixed(1)}" y="${y - 17}" width="${b}" height="24" rx="7" fill="var(--surface)" fill-opacity=".95"/>` + teks(x.toFixed(1), y, t, `style="font-size:17px;fill:${w}"`);
  // papan kayu bercat seukuran w x h: 0 hijau, 1 biru, 2 jingga
  const papan = (c, x, y, w, h, i = 0) => w < 1 || h < 1 ? '' : potong('papan', 360, 120, 120 * c + 3 + 7 * (i % 3), 3 + 9 * (i % 5), Math.min(w, 96), Math.min(h, 78), x, y, w, h) + `<rect x="${(x + .8).toFixed(1)}" y="${(y + .8).toFixed(1)}" width="${(w - 1.6).toFixed(1)}" height="${(h - 1.6).toFixed(1)}" rx="2.5" fill="none" stroke="#fff" stroke-opacity=".42" stroke-width="1.6"/><rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}" rx="2.5" fill="none" stroke="#17223c" stroke-opacity=".45"/>`;
  const lunak = t => t * t * (3 - 2 * t);

  /* ---------- 1. kebun yang dipecah empat ---------- */
  buat('kebun', isi => {
    const s = bidang(isi, 292, 'Kebun dari atas yang terbagi menjadi empat petak tanaman'), k = kendali(isi), A = geser(k, 'Tambahan ke kanan', [0, 5, 1, 2], v => `${v} m`, () => segar()), B = geser(k, 'Tambahan ke depan', [0, 5, 1, 2], v => `${v} m`, () => segar()), [b] = deret(isi, ['Dekatkan petak yang sejenis', () => pindah(), 1]), kata = kabar(isi), P = 112, U = 19; let t0 = 0, henti = () => {}, jalan = false;
    const gambar = () => { const a = A.v, c = B.v, t = lunak(t0), w = U * a, h = U * c, x0 = 188 - (P + w + (h + 4) * t) / 2, y0 = 28 + (U * 5 - h) / 2, ky = (sx, sy, sw, sh, x, y, w_, h_) => w_ && h_ ? potong('petak-kebun', 240, 240, sx, sy, sw, sh, x, y, w_, h_) : ''; let o = '';
      const garis = (x, y, w_, h_, c_) => w_ && h_ ? `<rect x="${x}" y="${y}" width="${w_}" height="${h_}" rx="3" fill="none" stroke="${c_}" stroke-width="3"/>` : '';
      o += ky(0, 0, 130, 130, x0, y0, P, P) + garis(x0, y0, P, P, HIJAU) + ky(130, 0, w * 22 / U, 130, x0 + P, y0, w, P) + garis(x0 + P, y0, w, P, BIRU) + ky(130, 130, w * 22 / U, h * 22 / U, x0 + P, y0 + P, w, h) + garis(x0 + P, y0 + P, w, h, JINGGA);
      // petak depan berputar dan menempel di sebelah petak kanan
      const cx = x0 + P / 2 + (P / 2 + w + h / 2 + 4) * t, cy = y0 + P + h / 2 - (P / 2 + h / 2) * t; if(h) o += `<g transform="translate(${cx.toFixed(1)} ${cy.toFixed(1)}) rotate(${(-90 * t).toFixed(1)})">${ky(0, 130, 130, h * 22 / U, -P / 2, -h / 2, P, h)}${garis(-P / 2, -h / 2, P, h, BIRU)}</g>`;
      o += plat(x0 + P / 2, y0 + P / 2 + 6, `${SX}²`, 34, HIJAU) + (a ? plat(x0 + P + w / 2, y0 + P / 2 + 6, bentuk([a, SX]), 34, BIRU, a === 1) : '') + (c && (t === 0 || t === 1) ? plat(cx, cy + 6, bentuk([c, SX]), 34, BIRU, c === 1) : '') + (a && c ? plat(x0 + P + w / 2, y0 + P + h / 2 + 6, a * c, 30, JINGGA, a === 1 || c === 1) : '');
      o += teks(x0 + P / 2, y0 - 9, SX, 'style="font-size:18px"') + (a ? teks(x0 + P + w / 2, y0 - 9, a, 'style="font-size:17px"') : '') + teks(x0 - 15, y0 + P / 2 + 6, SX, 'style="font-size:18px"') + (c && t === 0 ? teks(x0 - 15, y0 + P + h / 2 + 6, c, 'style="font-size:17px"') : '') + (c && t === 1 ? teks(cx, y0 - 9, c, 'style="font-size:17px"') : '');
      const kali = `(${bentuk([1, SX], [a])})(${bentuk([1, SX], [c])})`, luas = t === 1 || !a || !c ? `<tspan fill="${HIJAU}">${SX}²</tspan>${a + c ? ` + <tspan fill="${BIRU}">${bentuk([a + c, SX])}</tspan>` : ''}${a * c ? ` + <tspan fill="${JINGGA}">${a * c}</tspan>` : ''}` : `<tspan fill="${HIJAU}">${SX}²</tspan> + <tspan fill="${BIRU}">${bentuk([a, SX])}</tspan> + <tspan fill="${BIRU}">${bentuk([c, SX])}</tspan> + <tspan fill="${JINGGA}">${a * c}</tspan>`;
      s.innerHTML = o + `<text x="180" y="262" font-size="18" font-weight="700" text-anchor="middle" fill="${SAMAR}">${a || c ? kali : `${SX} × ${SX}`}</text><text x="180" y="286" font-size="21" font-weight="800" text-anchor="middle" fill="var(--ink)">= ${luas}</text>`; };
    const selesai = () => { const a = A.v, c = B.v; b.textContent = t0 ? 'Kembalikan petaknya' : 'Dekatkan petak yang sejenis'; b.disabled = !(a && c); kata(!(a && c) ? 'Perlebar kebunnya ke dua arah supaya ada empat petak.' : t0 ? `Petak ${bentuk([a, X])} dan ${bentuk([c, X])} sama-sama sepanjang ${X}, jadi bergabung menjadi <b>${bentuk([a + c, X])}</b>. ${a} + ${c} = ${a + c}, dan ${a} × ${c} = ${a * c}.` : `Empat petak: ${satu(`${X}²`)}, ${bentuk([a, X])}, ${bentuk([c, X])}, dan ${a * c}. Ada dua petak yang sejenis.`, t0 ? 'ok' : ''); lapor(isi, {a, c, satu: t0 === 1}); };
    const segar = () => { henti(); jalan = false; t0 = 0; gambar(); selesai(); };
    const pindah = () => { if(jalan || !(A.v && B.v)) return; jalan = true; b.disabled = true; const dari = t0; henti = gerakkan(.8, t => { t0 = dari ? 1 - t / .8 : t / .8; gambar(); }, () => { jalan = false; t0 = dari ? 0 : 1; gambar(); selesai(); }); };
    segar();
  });
  misi('kebun', {empat: k => k.a === 3 && k.c === 2, kumpul: k => k.satu, cari: k => k.a + k.c === 9 && k.a * k.c === 20});

  /* ---------- 2. (x + b)² dan bagian yang hilang ---------- */
  buat('kuadrat', isi => {
    let dua = 0; const tandai = segmen(isi, 'Yang dilihat', [satu(`(${X} + <i>b</i>)²`), satu(`${X}² + <i>b</i>²`)], i => { dua = i; segar(); }), s = bidang(isi, 268, 'Papan persegi yang tersusun dari satu persegi hijau, dua papan biru, dan satu persegi jingga'); s.style.marginTop = '10px'; const k = kendali(isi), B = geser(k, 'Nilai <i>b</i>', [1, 6, 1, 2], v => v, () => segar()), kata = kabar(isi), P = 104, U = 16;
    const segar = () => { const b = B.v, w = U * b, x0 = 180 - (P + w) / 2, y0 = 26 + (96 - w) / 2, hilang = (x, y, w_, h_) => `<rect x="${x + 1.5}" y="${y + 1.5}" width="${w_ - 3}" height="${h_ - 3}" rx="4" fill="none" stroke="var(--bad)" stroke-width="2.4" stroke-dasharray="6 4"/>`; let o = papan(0, x0, y0, P, P) + papan(2, x0 + P, y0 + P, w, w, 1) + (dua ? hilang(x0 + P, y0, w, P) + hilang(x0, y0 + P, P, w) : papan(1, x0 + P, y0, w, P, 1) + papan(1, x0, y0 + P, P, w, 2));
      o += plat(x0 + P / 2, y0 + P / 2 + 6, `${SX}²`, 34, HIJAU) + plat(x0 + P + w / 2, y0 + P + w / 2 + 6, b * b, 30, JINGGA, b === 1) + plat(x0 + P + w / 2, y0 + P / 2 + 6, bentuk([b, SX]), 32, dua ? 'var(--bad)' : BIRU, b === 1) + plat(x0 + P / 2, y0 + P + w / 2 + 6, bentuk([b, SX]), 32, dua ? 'var(--bad)' : BIRU, b === 1) + teks(x0 + P / 2, y0 - 8, SX, 'style="font-size:18px"') + teks(x0 + P + w / 2, y0 - 8, b, 'style="font-size:17px"') + teks(x0 - 14, y0 + P / 2 + 6, SX, 'style="font-size:18px"') + teks(x0 - 14, y0 + P + w / 2 + 6, b, 'style="font-size:17px"');
      s.innerHTML = o + `<text x="180" y="260" font-size="21" font-weight="800" text-anchor="middle" fill="var(--ink)">${dua ? `<tspan fill="${HIJAU}">${SX}²</tspan> + <tspan fill="${JINGGA}">${b * b}</tspan>` : `(${SX} + ${b})² = <tspan fill="${HIJAU}">${SX}²</tspan> + <tspan fill="${BIRU}">${2 * b}${SX}</tspan> + <tspan fill="${JINGGA}">${b * b}</tspan>`}</text>`;
      const h = 10 + b; kata(dua ? `Dua papan ${bentuk([b, X])} hilang. Untuk ${X} = 10, luasnya hanya ${100 + b * b}, padahal ${h}² = ${h * h}. Kurangnya ${satu(`2 × ${b} × 10 = ${20 * b}`)}.` : `Dua papan biru bergabung menjadi ${2 * b}${X}. Untuk ${X} = 10: ${satu(`${h}² = 100 + ${20 * b} + ${b * b} = ${h * h}`)}.`, dua ? 'no' : ''); lapor(isi, {b, dua}); };
    tandai(0); segar();
  });
  misi('kuadrat', {hilang: k => k.dua, lima: k => !k.dua && k.b === 5, delapan: k => k.dua && k.b === 4});

  /* ---------- 3. a² − b²: potong, putar, tempel ---------- */
  buat('selisih', isi => {
    const s = bidang(isi, 232, 'Papan persegi yang satu pojoknya dipotong, lalu disusun menjadi persegi panjang'), k = kendali(isi), A = geser(k, 'Sisi papan (<i>a</i>)', [4, 10, 1, 7], v => v, () => segar()), B = geser(k, 'Sisi potongan (<i>b</i>)', [1, 6, 1, 3], v => v, () => segar()), [b] = deret(isi, ['Potong dan tempel', () => tempel(), 1]), kata = kabar(isi), U = 17; let t0 = 0, henti = () => {}, jalan = false; const a_ = miring('a'), b_ = miring('b');
    const gambar = () => { const a = A.v, c = B.v, d = a - c, t = lunak(Math.max(0, Math.min(1, t0))), W = U * a, x0 = (360 - U * a) / 2 * (1 - t) + (360 - U * (a + c)) / 2 * t, y0 = 26; let o = papan(1, x0, y0, W, U * d, 1);
      const cx0 = x0 + U * d / 2, cy0 = y0 + U * d + U * c / 2, cx = cx0 + (x0 + W + U * c / 2 - cx0) * t, cy = cy0 + (y0 + U * d / 2 - cy0) * t - 26 * Math.sin(Math.PI * t); o += `<g transform="translate(${cx.toFixed(1)} ${cy.toFixed(1)}) rotate(${(-90 * t).toFixed(1)})">${papan(0, -U * d / 2, -U * c / 2, U * d, U * c, 2)}</g>`;
      if(t0 === 0) o += `<rect x="${x0 + U * d + 1.5}" y="${y0 + U * d + 1.5}" width="${U * c - 3}" height="${U * c - 3}" rx="3" fill="none" stroke="${JINGGA}" stroke-width="2.4" stroke-dasharray="6 4"/>` + teks(x0 + U * d + U * c / 2, y0 + U * d + U * c / 2 + 6, c * c, `style="font-size:16px;fill:${JINGGA}"`) + teks(x0 + W / 2, y0 - 8, a, 'style="font-size:18px"') + teks(x0 - 14, y0 + W / 2 + 6, a, 'style="font-size:18px"') + teks(x0 + W + 14, y0 + U * d + U * c / 2 + 6, c, `style="font-size:17px;fill:${JINGGA}"`);
      if(t0 === 1) o += teks(x0 + U * (a + c) / 2, y0 - 8, `${a} + ${c} = ${a + c}`, 'style="font-size:18px"') + teks(x0 - 14, y0 + U * d / 2 + 6, d, 'style="font-size:18px"');
      s.innerHTML = o + `<text x="180" y="224" font-size="20" font-weight="800" text-anchor="middle" fill="var(--ink)">${t0 === 1 ? `${a}² − ${c}² = (${a} + ${c})(${a} − ${c})` : `${a}² − ${c}²`}</text>`; };
    const selesai = () => { const a = A.v, c = B.v; b.textContent = t0 ? 'Kembalikan' : 'Potong dan tempel'; b.disabled = false; kata(t0 ? `Papannya sekarang ${a + c} × ${a - c}, luasnya <b>${(a + c) * (a - c)}</b>. Sama dengan ${satu(`${a * a} − ${c * c}`)}.` : `Papan bersisi ${a} dipotong pojoknya sebesar ${c} × ${c}. Yang tersisa ${satu(`${a * a} − ${c * c} = ${a * a - c * c}`)}.`, t0 ? 'ok' : ''); lapor(isi, {a, c, jadi: t0 === 1}); };
    const segar = () => { henti(); jalan = false; if(B.v >= A.v) B.v = A.v - 1; t0 = 0; gambar(); selesai(); };
    const tempel = () => { if(jalan) return; jalan = true; b.disabled = true; const dari = t0; henti = gerakkan(1, t => { t0 = dari ? 1 - t : t; gambar(); }, () => { jalan = false; t0 = dari ? 0 : 1; gambar(); selesai(); }); };
    segar();
  });
  misi('selisih', {tempel: k => k.jadi, sepuluh: k => k.jadi && k.a === 10 && k.c === 3, balik: k => k.jadi && k.a + k.c === 12 && k.a - k.c === 4});

  /* ---------- 4. menyusun balok menjadi persegi panjang: memfaktorkan ---------- */
  buat('susun', isi => {
    const SOAL = [[6, 3, 3], [4, 10, 2], [8, 12, 4]]; let i0 = 0; const beres = new Set(), tandai = segmen(isi, 'Soal', SOAL.map(([a, b]) => satu(bentuk([a, X], [b]))), i => { i0 = i; R.v = 1; segar(); }), s = bidang(isi, 236, 'Balok biru sepanjang x dan kubus jingga yang disusun dalam beberapa baris'); s.style.marginTop = '10px'; const k = kendali(isi), R = geser(k, 'Banyak baris', [1, 6, 1, 1], v => v, () => segar()), kata = kabar(isi), LX = 58, U = 22;
    const segar = () => { const [a, b, f] = SOAL[i0], r = R.v, p = Math.floor(a / r), q = Math.floor(b / r), sa = a - p * r, sb = b - q * r, W = p * LX + q * U, z = Math.min(1, 334 / W), x0 = 188 - W * z / 2, H = U * z, rapi = !sa && !sb, y0 = rapi ? 24 + (156 - H * r) / 2 : 22; let o = '', n = 0;
      for(let j = 0; j < r; j++){ for(let i = 0; i < p; i++) o += papan(1, x0 + LX * z * i, y0 + H * j, LX * z, H, n++); for(let i = 0; i < q; i++) o += papan(2, x0 + (p * LX + U * i) * z, y0 + H * j, U * z, H, n++); }
      if(!rapi){ const V = sa * LX + sb * U, y = 176; let x = 180 - V * z / 2; for(let i = 0; i < sa; i++){ o += papan(1, x, y, LX * z - 2, H, i); x += LX * z; } for(let i = 0; i < sb; i++){ o += papan(2, x, y, U * z - 2, H, i); x += U * z; } o += `<rect x="${(180 - V * z / 2 - 5).toFixed(1)}" y="${y - 5}" width="${(V * z + 8).toFixed(1)}" height="${(H + 10).toFixed(1)}" rx="7" fill="none" stroke="var(--bad)" stroke-width="2.2" stroke-dasharray="6 4"/>` + teks(180, 170 - 5, 'sisa', 'style="font-size:15px;fill:var(--bad)"'); }
      else o += teks(188, y0 - 8, bentuk([p, SX], [q]), 'style="font-size:17px"') + teks(Math.max(9, x0 - 13).toFixed(1), y0 + H * r / 2 + 6, r, 'style="font-size:18px"');
      s.innerHTML = o + `<text x="180" y="228" font-size="21" font-weight="800" text-anchor="middle" fill="var(--ink)">${bentuk([a, SX], [b])}${rapi && r > 1 ? ` = ${r}(${bentuk([p, SX], [q])})` : ''}</text>`; if(rapi && r === f) beres.add(i0);
      kata(!rapi ? `${r} baris sama panjang belum menghabiskan semuanya. Sisa ${[sa && `${sa} balok`, sb && `${sb} kubus`].filter(Boolean).join(' dan ')}.` : r === 1 ? 'Satu baris selalu bisa. Coba lebih banyak baris.' : r === f ? `Habis, dan ini baris terbanyak yang bisa. ${f} adalah FPB dari ${a} dan ${b}.` : `Habis, tetapi masih ada susunan dengan baris lebih banyak.`, rapi && r === f ? 'ok' : rapi ? '' : 'no'); lapor(isi, {beres: [...beres]}); };
    tandai(0); segar();
  });
  misi('susun', {satu: k => k.beres.includes(0), dua: k => k.beres.includes(1), tiga: k => k.beres.includes(2)});

  /* ---------- 5. mesin angka: mengganti x ---------- */
  buat('mesin', isi => {
    const M = [[`${X}² + 2${X}`, `${SX}² + 2${SX}`, x => x * x + 2 * x, (x, k) => `${k}² + 2 × ${k}`, x => `${x * x} ${x < 0 ? '−' : '+'} ${Math.abs(2 * x)}`], [`3${X} − 4`, `3${SX} − 4`, x => 3 * x - 4, (x, k) => `3 × ${k} − 4`, x => `${tulis(3 * x)} − 4`], [`10 − 2${X}`, `10 − 2${SX}`, x => 10 - 2 * x, (x, k) => `10 − 2 × ${k}`, x => `10 ${x < 0 ? '+' : '−'} ${Math.abs(2 * x)}`]];
    let m = 0, riwayat = [], jalan = false; const tandai = segmen(isi, 'Mesin', M.map(q => satu(q[0])), i => { m = i; riwayat = []; siap(); }), s = bidang(isi, 236, 'Mesin angka: bola masuk lewat corong, hasilnya keluar di kanan'); s.style.marginTop = '10px'; const k = kendali(isi), I = geser(k, `Masukan (${X})`, [-6, 6, 1, 2], v => tulis(v), () => { if(!jalan) siap(); }), [b] = deret(isi, ['Masukkan bola', () => jalankan(), 1]), kata = kabar(isi);
    const bola = (x, y, t, w) => potong('bola', 40, 40, 0, 0, 40, 40, x - 19, y - 19, 38) + teks(x, y + 7, t, `style="font-size:${String(t).length > 2 ? 16 : 20}px;fill:${w}"`), kurung = x => x < 0 ? `(${tulis(x)})` : `${x}`;
    // bola masuk ada di belakang badan mesin, jadi digambar lebih dulu
    const gambar = (t, x) => { const q = M[m], y = 24 + 66 * Math.min(1, t / .5), n = q[2](x), keluar = t < .9 ? -1 : Math.min(1, (t - .9) / .4); let o = t < .5 ? bola(85, y, tulis(x), '#2f62d9') : ''; if(keluar >= 0) o += bola(310, 130 + 60 * keluar * keluar, tulis(n), '#c25a10'); o += potong('mesin', 360, 190, 0, 0, 360, 190, 0, 34); const L = (y_, t_, u, a = '') => `<text x="150" y="${y_}" font-size="${u}" font-weight="700" text-anchor="middle" fill="${a || '#ffe27a'}">${t_}</text>`;
      o += t < .5 ? L(135, q[1], 26) : L(119, q[3](x, kurung(x)), 17, '#fff') + (t < .75 ? '' : L(142, `= ${q[4](x)}${t < .9 ? '' : ` = ${tulis(n)}`}`, 17)); s.innerHTML = o; };
    const daftar = () => riwayat.length ? ` Yang sudah masuk: ${riwayat.map(([x, n]) => satu(`${tulis(x)} → ${tulis(n)}`)).join('; ')}.` : '', siap = () => { gambar(0, I.v); kata(`Tebak dulu keluarannya, lalu masukkan bolanya.${daftar()}`); };
    const jalankan = () => { if(jalan) return; jalan = true; b.disabled = true; const x = I.v; gerakkan(1.35, t => gambar(t, x), () => { jalan = false; b.disabled = false; const n = M[m][2](x); riwayat = [...riwayat.filter(r => r[0] !== x), [x, n]].slice(-5); gambar(1.35, x); kata(`${X} = ${tulis(x)} menjadi <b>${tulis(n)}</b>.${daftar()}`, 'ok'); lapor(isi, {m, x, n, kembar: m === 0 && riwayat.filter(r => r[1] === 8).length > 1}); }); };
    tandai(0); siap();
  });
  misi('mesin', {negatif: k => k.m === 0 && k.x === -5, kembar: k => k.kembar, balik: k => k.m === 1 && k.n === 11});

  /* ---------- 6. trik tebak angka: kantong berisi n ---------- */
  buat('trik', isi => {
    const s = bidang(isi, 176, 'Kantong berisi n kelereng dan kelereng lepas'), k = kendali(isi), N = geser(k, `Bilangan awal (${N_})`, [1, 20, 1, 4], v => v, () => ulang()), T = geser(k, 'Angka yang ditambahkan', [5, 12, 1, 9], v => v, () => ulang()), [lanjut, awal] = deret(isi, ['Langkah berikutnya', () => { if(p < 5){ p++; segar(); } }, 1], ['Ulangi', () => ulang()]), kata = kabar(isi); let p = 0; const dicoba = new Set();
    const ulang = () => { p = 0; segar(); };
    const segar = () => { const n = N.v, t = T.v, L = [[1, 0, `Pikirkan bilangan. Bilangan itu disembunyikan di kantong.`], [1, t, `Tambah ${t}.`], [2, 2 * t, 'Kalikan 2. Kantong dan kelerengnya sama-sama digandakan.'], [2, 2 * t - 4, 'Kurangi 4.'], [1, t - 2, 'Bagi 2. Semuanya dibagi rata.'], [0, t - 2, 'Kurangi bilangan awal. Kantongnya pergi.']], [a, b, t_] = L[p]; let o = '';
      const br = Math.ceil(b / 8) || 1, wK = a * 62, wL = Math.min(8, b) * 23, x0 = 180 - (wK + (a && b ? 14 : 0) + wL) / 2; for(let i = 0; i < a; i++) o += potong('kantong', 60, 70, 0, 0, 60, 70, x0 + 62 * i, 22, 60) + teks(x0 + 62 * i + 30, 72, SN, 'style="font-size:21px;fill:#fff" stroke="#17223c" stroke-width="3" paint-order="stroke"');
      for(let j = 0; j < b; j++) o += potong('kelereng', 60, 30, 30, 0, 30, 30, x0 + wK + (a ? 14 : 0) + 23 * (j % 8), 58 - 11.5 * br + 23 * Math.floor(j / 8), 21.5); s.innerHTML = o + `<text x="180" y="130" font-size="25" font-weight="800" text-anchor="middle" fill="var(--ink)">${a ? `<tspan fill="${BIRU}">${bentuk([a, SN])}</tspan>` : ''}${b ? `${a ? ' + ' : ''}<tspan fill="${JINGGA}">${b}</tspan>` : ''}</text>` + teks(180, 162, `untuk ${SN} = ${n}: ${a * n + b}`, `style="font-size:16px;fill:${SAMAR}"`);
      if(p === 5 && t === 9) dicoba.add(n); lanjut.style.display = p === 5 ? 'none' : ''; awal.style.display = p ? '' : 'none'; kata(p === 5 ? `${t_} Yang tersisa selalu <b>${t - 2}</b>, berapa pun isi kantongnya.` : t_, p === 5 ? 'ok' : ''); lapor(isi, {p, t, coba: dicoba.size}); };
    segar();
  });
  misi('trik', {habis: k => k.p === 5, coba: k => k.p === 5 && k.coba > 2, ubah: k => k.p === 5 && k.t === 12});

  /* ---------- 7. dari kalimat ke bentuk aljabar ---------- */
  buat('kamus', isi => {
    const SOAL = [['Empat kurangnya dari tiga kali sebuah bilangan', ['3', 'n', '4', '+', '−', '×'], n => 3 * n - 4, 'Mulai dari tiga kali bilangan itu, lalu dikurangi 4.'], ['Jumlah sebuah bilangan dan 6, lalu semuanya dikalikan 2', ['2', '6', 'n', '+', '×', '(', ')'], n => 2 * (n + 6), 'Yang dikalikan 2 adalah jumlahnya, jadi jumlahnya diberi kurung.'], ['Umur Kakak sekarang n tahun dan Adik 3 tahun lebih muda. Jumlah umur mereka', ['n', '2', '3', '+', '−', '(', ')'], n => 2 * n - 3, 'Umur Adik n − 3. Jumlahkan dengan umur Kakak.']];
    let i0 = 0, J = [], pesan = ''; const beres = new Set(), tandai = segmen(isi, 'Soal', ['Soal 1', 'Soal 2', 'Soal 3'], i => { i0 = i; J = []; pesan = ''; susun(); }), kartu = el('<p style="margin:14px 0 8px;font-size:1.08em;font-weight:600"></p>'), layar = el('<div role="status" style="min-height:62px;display:flex;align-items:center;justify-content:center;border-radius:14px;border:2px dashed var(--line-2);background:var(--surface-2);font-size:1.7em;font-weight:800;padding:6px 14px;margin-bottom:10px"></div>'); isi.append(kartu, layar); const kunci = el('<div class="deret"></div>'); isi.appendChild(kunci); const [hapus, periksa] = deret(isi, ['Hapus satu', () => { J.pop(); pesan = ''; segar(); }], ['Periksa', () => { nilai(); }, 1]), kata = kabar(isi);
    // membaca susunan kartu: + − × dan perkalian tanpa tanda
    const hitung = (T, n) => { let i = 0; const faktor = () => { const t = T[i++]; if(t === 'n') return n; if(/^\d+$/.test(t)) return +t; if(t === '('){ const v = jumlah(); if(T[i++] !== ')') throw 0; return v; } throw 0; }, suku = () => { let v = faktor(); while(i < T.length && (T[i] === '×' || T[i] === '(' || T[i] === 'n' || /^\d+$/.test(T[i]))){ if(T[i] === '×') i++; else if(/^\d+$/.test(T[i])) throw 0; v *= faktor(); } return v; }, jumlah = () => { let v = suku(); while(T[i] === '+' || T[i] === '−'){ const o = T[i++], w = suku(); v += o === '+' ? w : -w; } return v; }, v = jumlah(); if(i < T.length) throw 0; return v; };
    const rapi = T => T.map(t => t === 'n' ? N_ : t === '+' || t === '−' || t === '×' ? ` ${t} ` : t).join('');
    const nilai = () => { const [, , f, petunjuk] = SOAL[i0]; try{ const C = [2, 7, 11].map(n => [hitung(J, n), f(n), n]), beda = C.find(([a, b]) => a !== b); if(beda) pesan = `Belum cocok. Untuk ${N_} = ${beda[2]}, susunanmu ${tulis(beda[0])}, padahal seharusnya ${tulis(beda[1])}. ${petunjuk}`; else { beres.add(i0); pesan = ''; } }catch(e){ pesan = 'Susunannya belum lengkap.'; } segar(!pesan); };
    const susun = () => { const [t, K] = SOAL[i0]; kartu.textContent = t; kunci.innerHTML = ''; K.forEach(x => { const b = el(`<button type="button" class="btn sm ghost" style="min-width:44px;font-size:1.1em">${x === 'n' ? N_ : x}</button>`); b.onclick = () => { if(J.length < 9){ J.push(x); pesan = ''; segar(); } }; kunci.appendChild(b); }); segar(); };
    const segar = ok => { layar.innerHTML = J.length ? satu(rapi(J)) : '<span style="font-size:.6em;font-weight:600;color:var(--muted)">Ketuk kartu di bawah sesuai urutannya</span>'; hapus.disabled = periksa.disabled = !J.length; kata(ok ? '<b>Cocok.</b> Nilainya sama untuk setiap bilangan yang dicoba.' : pesan || 'Susun bentuk aljabarnya, lalu periksa.', ok ? 'ok' : pesan ? 'no' : ''); lapor(isi, {beres: [...beres]}); };
    tandai(0); susun();
  });
  misi('kamus', {kurang: k => k.beres.includes(0), kurung: k => k.beres.includes(1), umur: k => k.beres.includes(2)});
})();
