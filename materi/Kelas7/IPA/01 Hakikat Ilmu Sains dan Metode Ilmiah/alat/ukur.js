/* Alat bab Hakikat Ilmu Sains, pelajaran 5 dan 6: batu, neraca, reaksi, sorong, mikrometer.
   Bendanya render Blender, adegannya di contoh/blender/adegan_ilmiah7_alat.py. Garis skala, huruf, dan angkanya digambar kode. */
(() => {
  const {buat, misi, el, lapor, bidang, geser, segmen, gerakkan, goyang, tulis, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  // sepotong gambar: lembar W x H satuan, diambil dari (sx, sy) seluas sw x sh, dipasang di (x, y) seluas w x h
  const potong = (nama, W, H, sx, sy, sw, sh, x, y, w = sw, h = w * sh / sw, a = '') => `<svg x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(2)}" height="${h.toFixed(2)}" viewBox="${sx} ${sy} ${sw} ${sh}" preserveAspectRatio="none" ${a}><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H}" preserveAspectRatio="none"/></svg>`;
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)" ${a}>${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return T.map(([t, fn, jenis]) => { const b = el(`<button type="button" class="btn sm${jenis ? '' : ' ghost'}">${t}</button>`); b.onclick = fn; d.appendChild(b); return b; }); };
  const satu = t => `<span style="white-space:nowrap">${t}</span>`, lunak = t => t * t * (3 - 2 * t);
  const BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', HIJAU = 'var(--w-s)', SAMAR = 'var(--muted)', TINTA = '#17223c';
  const plat = (x, y, t, b, a = '') => `<rect x="${(x - b / 2).toFixed(1)}" y="${(y - 16).toFixed(1)}" width="${b}" height="22" rx="7" fill="var(--surface)" fill-opacity=".95"/>` + teks(x.toFixed(1), y.toFixed(1), t, a);

  /* ---------- 1. volume batu dengan gelas ukur ---------- */
  buat('batu', isi => {
    const AWAL = 40, BATU = 18; let air = AWAL, turun = 0, c1 = null, c2 = null, tinggi = 0, jalan = false, henti = () => {};
    const X = 140, Y = v => 291.8 - 1.995 * v, s = bidang(isi, 314, 'Gelas ukur berisi air, batu yang tergantung pada benang, dan mata yang membaca skalanya'), k = kendali(isi), M = geser(k, 'Tinggi mata', [10, 110, 1, 84], v => v > air + 1 ? 'di atas permukaan' : v < air - 1 ? 'di bawah permukaan' : 'sejajar', () => segar()), [bC, bB, bU] = deret(isi, ['Catat volumenya', () => catat(), 1], ['Celupkan batu', () => celup()], ['Ulangi', () => awal()]), h = hasil(isi, ['Tanpa batu', 'Dengan batu', 'Volume batu']), kata = kabar(isi);
    const baca = () => air + .25 * (M.v - air), gambar = () => { const L = Y(air), yb = 34 + 224 * turun, E = Y(M.v), yc = L + .25 * (E - L), dasar = Y(0), kulit = `M102 ${L - 5}C104 ${L - 1} 112 ${L} 122 ${L}H158C168 ${L} 176 ${L - 1} 178 ${L - 5}`; let o = '';
      o += `<path d="${kulit}V${dasar}Q140 ${dasar + 5} 102 ${dasar}Z" fill="#6fbdf0" fill-opacity=".5"/><path d="M140 0V${yb - 30}" stroke="#b9a77c" stroke-width="2.6"/>` + potong('batu-tali', 84, 80, 0, 0, 84, 80, X - 42, yb - 40) + `<path d="${kulit}V${dasar}Q140 ${dasar + 5} 102 ${dasar}Z" fill="#4ea6e6" fill-opacity=".34"/><path d="${kulit}" fill="none" stroke="#1f6fb5" stroke-width="2.2"/>` + potong('gelas-ukur', 140, 250, 0, 0, 140, 250, X - 70, 64);
      for(let v = 0; v <= 100; v += 2) o += `<path d="M178 ${Y(v).toFixed(1)}h-${v % 10 ? 8 : 15}" stroke="${TINTA}" stroke-width="${v % 10 ? 1.1 : 2}"/>`; for(let v = 0; v <= 100; v += 20) o += `<text x="158" y="${(Y(v) + 5).toFixed(1)}" font-size="15" font-weight="800" text-anchor="end" fill="${TINTA}" stroke="#fff" stroke-width="3.4" paint-order="stroke" stroke-linejoin="round">${v}</text>`;
      const lurus = Math.abs(M.v - air) <= 1, w = lurus ? 'var(--ok)' : 'var(--bad)'; o += `<path d="M${X} ${L}L282 ${E.toFixed(1)}" stroke="${w}" stroke-width="2.4" stroke-dasharray="6 5"/><circle cx="178" cy="${yc.toFixed(1)}" r="4.6" fill="${w}"/><g transform="translate(${2 * 306} 0) scale(-1 1)">${potong('mata', 52, 52, 0, 0, 52, 52, 280, E - 26)}</g>` + plat(226, yc < 40 ? yc + 26 : yc - 8, `${tulis(Math.round(baca()))} mL`, 58, `style="fill:${w}"`); s.innerHTML = o; };
    const tombol = () => { bC.disabled = jalan || (turun > 0 ? c2 !== null : c1 !== null); bB.disabled = jalan || c1 === null || turun > 0; Alat.tampil(bU, c2 !== null); h(c1 === null ? '?' : `${c1} mL`, c2 === null ? '?' : `${c2} mL`, c2 === null ? '?' : `${c2 - c1} mL`); };
    const segar = () => { M.v = M.v; gambar(); tinggi = Math.max(tinggi, M.v); lapor(isi, {c1, c2, tinggi, baca: baca()}); };
    const catat = () => { const beda = M.v - air; if(Math.abs(beda) > 1){ goyang(s); return kata(`Terbaca ${Math.round(baca())} mL, tetapi matamu ${beda > 0 ? 'terlalu tinggi' : 'terlalu rendah'}. Garis pandangmu jatuh di angka yang salah. Sejajarkan dengan permukaan air.`, 'no'); }
      if(turun){ c2 = air; kata(`Air naik dari ${c1} mL ke ${c2} mL. Volume batu = ${satu(`${c2} − ${c1} = <b>${c2 - c1} mL</b>`)}, sama dengan ${c2 - c1} cm³.`, 'ok'); } else { c1 = air; kata('Tercatat 40 mL. Sekarang celupkan batunya.', 'ok'); } tombol(); segar(); };
    const celup = () => { if(jalan) return; jalan = true; tombol(); henti = gerakkan(1.8, t => { turun = lunak(t / 1.8); for(let i = 0; i < 4; i++){ const f = Math.max(0, Math.min(1, (34 + 224 * turun + 32 - Y(air)) / 64)); air = AWAL + BATU * f * f * (3 - 2 * f); } gambar(); }, () => { jalan = false; turun = 1; air = AWAL + BATU; M.v = M.v; tombol(); gambar(); kata('Permukaan airnya naik. Sejajarkan matamu lagi, lalu catat.'); }); };
    const awal = () => { henti(); jalan = false; air = AWAL; turun = 0; c1 = c2 = null; tinggi = 0; M.v = 84; tombol(); gambar(); kata('Permukaan air melengkung. Bacalah bagian lengkungan yang paling rendah, dengan mata sejajar.'); };
    awal();
  });
  misi('batu', {air: k => k.c1 === 40, batu: k => k.c2 !== null, tinggi: k => k.tinggi >= 108});

  /* ---------- 2. neraca tiga lengan ---------- */
  buat('neraca', isi => {
    const T = [['Apel', 156.3], ['Batu', 47.5], ['Mangga', 312.8]]; let n = 0, sudut = 0, henti = () => {}; const beres = new Set();
    const tandai = segmen(isi, 'Benda yang ditimbang', T.map(t => t[0]), i => { n = i; G.forEach(g => { g.v = 0; }); segar(); }), s = bidang(isi, 214, 'Neraca tiga lengan dengan benda di piringnya dan tiga anting yang bisa digeser'); s.setAttribute('viewBox', '0 18 360 196'); s.style.marginTop = '10px'; const k = kendali(isi), G = [geser(k, 'Lengan ratusan', [0, 500, 100, 0], v => `${v} g`, () => segar()), geser(k, 'Lengan puluhan', [0, 100, 10, 0], v => `${v} g`, () => segar()), geser(k, 'Lengan satuan', [0, 10, .1, 0], v => `${tulis(v, 1)} g`, () => segar())], kata = kabar(isi);
    const px = x => 180 + 10 * (x - .3), py = (z, y = 0) => 137 - 10 * ((z + 1.4) * .9903 + y * .1392), Z = [4.6, 2.2, -.2], P = [px(-6.4), py(2.2, -1)];
    const gambar = () => { const dz = -4.2 * Math.sin(sudut * Math.PI / 180), y0 = py(1.6 + dz, .3); let o = potong('neraca-badan', 350, 150, 0, 0, 350, 150, 5, 62) + potong('neraca-piring', 110, 36, 0, 0, 110, 36, px(-10.6) - 55, y0 - 13) + potong('benda-timbang', 270, 80, 90 * n, 0, 90, 80, px(-10.6) - 45, y0 - 75.4);
      o += `<g transform="rotate(${sudut.toFixed(2)} ${P[0]} ${P[1].toFixed(1)})">${potong('neraca-lengan', 240, 86, 0, 0, 240, 86, px(4.2) - 120, P[1] - 43)}${Z.map((z, i) => potong('anting', 40, 68, 0, 0, 40, 68, px(-4.2 + 16.2 * G[i].v / [500, 100, 10][i]) - 10, py(z, -1) - 17, 20, 34)).join('')}</g>`; s.innerHTML = o + plat(332, 40, 'nol', 40, `style="font-size:14px;fill:${SAMAR}"`) + `<path d="M332 48V82" stroke="${SAMAR}" stroke-width="1.6" stroke-dasharray="3 3"/>`; };
    const segar = () => { const [a, b, c] = G.map(g => g.v), S = +(a + b + c).toFixed(1), d = +(T[n][1] - S).toFixed(1), tuju = -Math.sign(d) * 7 * (1 - Math.exp(-(Math.abs(d) ** .6) / 3)), dari = sudut; henti(); henti = gerakkan(.5, t => { sudut = dari + (tuju - dari) * lunak(t / .5); gambar(); }); if(!d) beres.add(n);
      kata(!d ? `Seimbang. Massa ${T[n][0].toLowerCase()} = ${satu(`${a} + ${b} + ${tulis(c, 1)} = <b>${tulis(S, 1)} g</b>`)}.` : `Terpasang ${tulis(S, 1)} g. Jarum ${d > 0 ? 'naik, jadi antingnya masih kurang' : 'turun, jadi antingnya terlalu berat'}.`, d ? '' : 'ok'); lapor(isi, {beres: [...beres]}); };
    tandai(0); segar();
  });
  misi('neraca', {apel: k => k.beres.includes(0), batu: k => k.beres.includes(1), mangga: k => k.beres.includes(2)});

  /* ---------- 3. waktu reaksi sendiri, lima kali ---------- */
  buat('reaksi', isi => {
    let fase = 'siap', mulai = 0, tunda = 0, D = []; const s = bidang(isi, 186, 'Lampu tanda mulai di kiri dan catatan waktu reaksi di kanan'), b = el('<button type="button" class="btn" style="display:block;width:100%;min-height:64px;margin-top:10px;font-size:18px;touch-action:manipulation">Mulai</button>'); isi.appendChild(b); const kata = kabar(isi), [bU] = deret(isi, ['Ulangi dari awal', () => awal()]);
    const gambar = () => { const L = { tunggu: 1, hijau: 2 }[fase] || 0, X = t => 128 + 168 * Math.min(.6, t) / .6, rata = D.reduce((a, x) => a + x, 0) / (D.length || 1); let o = potong('lampu', 300, 170, 100 * L, 0, 100, 170, 0, 4);
      for(let i = 0; i <= 6; i++) o += `<path d="M${X(i / 10)} 18V146" stroke="var(--line-2)" stroke-width="1"/>${i % 2 ? '' : teks(X(i / 10), 163, tulis(i / 10, 1), `style="font-size:14px;fill:${SAMAR}"`)}`; o += teks(212, 182, 'waktu reaksi (s)', `style="font-size:13px;fill:${SAMAR}"`);
      if(D.length > 1) o += `<path d="M${X(rata).toFixed(1)} 14V146" stroke="${JINGGA}" stroke-width="3"/>`; o += D.map((t, i) => `<circle cx="${X(t).toFixed(1)}" cy="${32 + 25 * i}" r="7" fill="${BIRU}"/><text x="354" y="${37 + 25 * i}" font-size="15" font-weight="700" text-anchor="end" fill="var(--ink)">${tulis(t, 2)} s</text>`).join(''); s.innerHTML = o; Alat.tampil(bU, D.length >= 5); };
    const awal = () => { clearTimeout(tunda); fase = 'siap'; D = []; b.textContent = 'Mulai'; b.disabled = false; gambar(); kata('Tekan Mulai. Setelah lampu hijau menyala, tekan tombol yang sama secepat mungkin.'); };
    const tekan = () => { const kini = performance.now(); if(D.length >= 5 && fase === 'siap') return; if(fase === 'siap'){ fase = 'tunggu'; b.textContent = 'Tunggu hijau …'; gambar(); tunda = setTimeout(() => { fase = 'hijau'; gambar(); b.textContent = 'Tekan!'; requestAnimationFrame(() => { mulai = performance.now(); }); }, 1200 + 2200 * Math.random()); return kata('Jangan ditekan dulu.'); }
      if(fase === 'tunggu'){ clearTimeout(tunda); fase = 'siap'; b.textContent = 'Coba lagi'; gambar(); return kata('Terlalu cepat. Lampunya belum hijau, jadi hasil ini tidak dihitung.', 'no'); }
      const t = Math.max(0, kini - mulai) / 1000; D.push(t); fase = 'siap'; const n = D.length, r = D.reduce((a, x) => a + x, 0) / n; b.textContent = n < 5 ? `Ulangi (${n} dari 5)` : 'Selesai'; b.disabled = n >= 5; gambar(); kata(n < 5 ? `${tulis(t, 2)} s. ${n > 1 ? 'Hasilnya tidak persis sama, padahal orangnya sama.' : 'Satu kali belum cukup. Ulangi.'}` : `Hasilmu antara ${tulis(Math.min(...D), 2)} s dan ${tulis(Math.max(...D), 2)} s. Rata-ratanya <b>${tulis(r, 2)} s</b>, di garis jingga.`, n < 5 ? '' : 'ok'); lapor(isi, {n}); };
    b.addEventListener('pointerdown', e => { e.preventDefault(); tekan(); }); b.addEventListener('keydown', e => { if((e.key === 'Enter' || e.key === ' ') && !e.repeat){ e.preventDefault(); tekan(); } }); awal();
  });
  misi('reaksi', {satu: k => k.n >= 1, lima: k => k.n >= 5});

  // latar logam jendela pembesar; warnanya tetap di tema terang dan gelap
  const jendela = (y, t) => `<rect x="6" y="${y}" width="348" height="${t}" rx="12" fill="#e9edf3" stroke="var(--line-2)" stroke-width="1.6"/>`;
  const angkaSkala = (x, y, t, w = TINTA, a = 'middle') => `<text x="${x.toFixed(1)}" y="${y}" font-size="16" font-weight="800" text-anchor="${a}" fill="${w}">${t}</text>`, garis = (x1, y1, x2, y2, w = TINTA, t = 1.6) => `<path d="M${x1.toFixed(1)} ${y1.toFixed(1)}L${x2.toFixed(1)} ${y2.toFixed(1)}" stroke="${w}" stroke-width="${t}"/>`;

  /* ---------- 4. jangka sorong: skala utama dan garis nonius yang lurus ---------- */
  buat('sorong', isi => {
    // nama, lebar (mm), letak tengah benda di gambar
    const T = [['Biji kopi', 6.8, 73], ['Kancing', 17.4, 76], ['Tutup botol', 28.6, 90]], BB = '#1f55c9', JJ = '#c2560c'; let n = 0; const beres = new Set();
    const tandai = segmen(isi, 'Benda', T.map(t => t[0]), i => { n = i; U.v = 0; N.v = 0; segar(); awal(); }), s = bidang(isi, 268, 'Jangka sorong menjepit benda, dan pembesaran skalanya'); s.style.marginTop = '10px'; const k = kendali(isi), U = geser(k, 'Skala utama', [0, 40, 1, 0], v => `${v} mm`, () => segar()), N = geser(k, 'Garis nonius', [0, 9, 1, 0], v => `garis ke-${v}`, () => segar()), [b] = deret(isi, ['Periksa', () => periksa(), 1]), kata = kabar(isi);
    const segar = () => { const v = T[n][1], x0 = 28, a = Math.floor(v) - 2.2, M = 22, X = mm => 14 + M * (mm - a), y = 206; let o = potong('benda-sorong', 300, 100, 100 * n, 0, 100, 100, x0 + 1.5 * v - 50, T[n][2] - 50) + potong('sorong-tetap', 360, 104, 0, 0, 360, 104, 0, 0) + potong('sorong-geser', 90, 104, 0, 0, 90, 104, x0 + 3 * v - 6, 0);
      for(let i = 0; i <= 96; i++) if(x0 + 3 * i < x0 + 3 * v || x0 + 3 * i > x0 + 3 * v + 76) o += garis(x0 + 3 * i, 44, x0 + 3 * i, i % 10 ? (i % 5 ? 40 : 37) : 33, TINTA, i % 10 ? .7 : 1.2); const kx = x0 + 3 * v; o += `<rect x="${kx - 7}" y="30" width="46" height="28" rx="5" fill="none" stroke="${JINGGA}" stroke-width="2.4"/><path d="M${kx - 7} 58L10 146M${kx + 39} 58L350 146" stroke="${JINGGA}" stroke-width="1.4" stroke-dasharray="4 4"/>`;
      o += jendela(146, 116) + `<path d="M${(X(v) - 9).toFixed(1)} 206H353V250A11 11 0 0 1 342 261H${(X(v) - 9).toFixed(1)}Z" fill="#c6cfdc"/>` + garis(7, y, 353, y, '#5b6780', 1.4);
      for(let i = Math.max(0, Math.ceil(a - .3)); X(i) < 350; i++){ const p = i === U.v, h = i % 10 ? (i % 5 ? 15 : 22) : 28; o += garis(X(i), y, X(i), y - h, p ? BB : TINTA, p ? 4.4 : 1.7); if(i % 10 === 0) o += angkaSkala(X(i), 170, i / 10, p ? BB : TINTA, X(i) < 16 ? 'start' : 'middle'); }
      for(let i = 0; i <= 10; i++){ const x = X(v + .9 * i), p = i === N.v; o += garis(x, y, x, y + (i % 5 ? 16 : 24), p ? JJ : TINTA, p ? 4.4 : 1.7); if(i % 5 === 0) o += angkaSkala(x, y + 42, i, p ? JJ : TINTA); }
      o += `<text x="16" y="166" font-size="14" font-weight="700" fill="#4a5670">cm</text>`; s.innerHTML = o; };
    const awal = () => kata('Pindahkan penanda biru ke garis terakhir di kiri angka 0 nonius. Lalu cari garis nonius yang lurus dengan garis di atasnya.');
    const periksa = () => { const v = T[n][1], a = Math.floor(v), c = Math.round((v - a) * 10); if(U.v !== a){ goyang(s); return kata(U.v > v ? 'Penanda biru sudah melewati angka 0 nonius. Mundurlah.' : 'Masih ada garis skala utama yang lebih dekat ke angka 0 nonius.', 'no'); } if(N.v !== c){ goyang(s); return kata(`Skala utamanya benar, ${a} mm. Garis nonius ke-${N.v} belum lurus dengan garis di atasnya.`, 'no'); }
      beres.add(n); kata(`${satu(`${a} mm + ${c} × 0,1 mm = <b>${tulis(v, 1)} mm</b>`)}. Itu ${n === 0 ? 'lebar biji kopi ini' : `garis tengah ${T[n][0].toLowerCase()} ini`}.`, 'ok'); lapor(isi, {beres: [...beres]}); };
    tandai(0); segar(); awal();
  });
  misi('sorong', {kopi: k => k.beres.includes(0), kancing: k => k.beres.includes(1), tutup: k => k.beres.includes(2)});

  /* ---------- 5. mikrometer sekrup ---------- */
  buat('mikrometer', isi => {
    const T = [['Kawat', 1.62, 'Garis tengah kawat'], ['Karton', .38, 'Tebal karton'], ['Manik', 4.27, 'Garis tengah manik']], BB = '#1f55c9', JJ = '#c2560c'; let n = 0; const beres = new Set();
    const tandai = segmen(isi, 'Benda', T.map(t => t[0]), i => { n = i; U.v = 0; N.v = 0; segar(); awal(); }), s = bidang(isi, 250, 'Mikrometer sekrup menjepit benda, dan pembesaran skalanya'); s.style.marginTop = '10px'; const k = kendali(isi), U = geser(k, 'Skala utama', [0, 6, .5, 0], v => `${tulis(v, 1)} mm`, () => segar()), N = geser(k, 'Skala putar', [0, 49, 1, 0], v => `garis ke-${v}`, () => segar()), [b] = deret(isi, ['Periksa', () => periksa(), 1]), kata = kabar(isi);
    const segar = () => { const v = T[n][1], x0 = 35, y = 176, XT = 236, M = 44, X = mm => XT - M * (v - mm), r = Math.round((v % .5) * 100), J = 11.5; let o = potong('benda-mikro', 180, 60, 60 * n, 0, 60, 60, x0 + 2 * v - 30, 1) + potong('mikro-rangka', 360, 94, 0, 0, 360, 94, 0, 0) + potong('mikro-putar', 240, 36, 0, 0, 240, 36, x0 + 4 * v - 2, 13) + `<rect x="186" y="14" width="66" height="34" rx="6" fill="none" stroke="${JINGGA}" stroke-width="2.4"/><path d="M186 48L10 108M252 48L350 108" stroke="${JINGGA}" stroke-width="1.4" stroke-dasharray="4 4"/>`;
      o += jendela(108, 136) + `<path d="M${XT} 118L${XT + 20} 109H342A11 11 0 0 1 353 120V232A11 11 0 0 1 342 243H${XT + 20}L${XT} 234Z" fill="#c6cfdc"/><path d="M${XT} 118V234" stroke="#5b6780" stroke-width="2"/>` + garis(Math.max(8, X(0) - 6), y, XT, y, TINTA, 1.8);
      for(let i = 0; i <= 2 * v + 1e-9; i++){ const mm = i / 2, x = X(mm); if(x < 9) continue; const p = mm === U.v; o += i % 2 ? garis(x, y, x, y + 18, p ? BB : TINTA, p ? 4.4 : 1.7) : garis(x, y, x, y - 18, p ? BB : TINTA, p ? 4.4 : 1.7) + angkaSkala(x, y - 24, mm, p ? BB : TINTA); }
      for(let i = -5; i <= 5; i++){ const q = (r + i + 50) % 50, p = q === N.v, yy = y - J * i; o += garis(XT + 1, yy, XT + (q % 5 ? 18 : 30), yy, p ? JJ : TINTA, p ? 4.4 : 1.7); if(q % 5 === 0) o += angkaSkala(XT + 36, yy + 5.5, q, p ? JJ : TINTA, 'start'); }
      o += `<text x="16" y="128" font-size="14" font-weight="700" fill="#4a5670">mm</text>`; s.innerHTML = o; };
    const awal = () => kata('Penanda biru: garis terakhir yang masih terlihat sebelum selubung putar. Garis di bawah menandai setengah milimeter.');
    const periksa = () => { const v = T[n][1], a = Math.floor(v * 2 + 1e-9) / 2, c = Math.round((v - a) * 100); if(U.v !== a){ goyang(s); return kata(U.v > v ? 'Garis itu masih tertutup selubung putar. Mundurlah.' : 'Masih ada garis lain yang terlihat lebih dekat ke selubung. Periksa juga garis setengah milimeter di bawah.', 'no'); } if(N.v !== c){ goyang(s); return kata(`Skala utamanya benar, ${tulis(a, 1)} mm. Di selubung, garis ke berapa yang lurus dengan garis mendatar?`, 'no'); }
      beres.add(n); kata(`${satu(`${tulis(a, 1)} mm + ${c} × 0,01 mm = <b>${tulis(v, 2)} mm</b>`)}. Itu ${T[n][2].toLowerCase()} ini.`, 'ok'); lapor(isi, {beres: [...beres]}); };
    tandai(0); segar(); awal();
  });
  misi('mikrometer', {kawat: k => k.beres.includes(0), karton: k => k.beres.includes(1), manik: k => k.beres.includes(2)});
})();
