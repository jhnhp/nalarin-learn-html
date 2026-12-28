/* Alat bab Sistem Persamaan dan Pertidaksamaan Linear. Bendanya render Blender, adegannya di contoh/blender/adegan_sistem_linear.py.
   Persamaan (pelajaran 2-4): eliminasi, menara, struk. Pertidaksamaan (pelajaran 5-8): jajan, garis-batas, feri, irisan, kebun, bengkel. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', INK = 'var(--ink)';
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, w = INK, jangkar = 'middle', ukuran = 14, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="${ukuran}" font-weight="700" text-anchor="${jangkar}" style="fill:${w}" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const bulat = (x, y, w, r = 6) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  // satu benda dari lembar gambar berisi beberapa benda berjajar: petak ke-k selebar w0 dan setinggi h0 satuan
  const benda = (nama, W, h0, x0, w0, x, y, w, h = w * h0 / w0) => `<svg x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" viewBox="${x0} 0 ${w0} ${h0}"><image href="${GAMBAR}${nama}.webp" width="${W}" height="${h0}"/></svg>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, daftar) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return daftar.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  // 2x − y + 3z, tanpa suku yang nol
  const ruas = (k, h = ['x', 'y', 'z']) => { let o = ''; k.forEach((v, i) => { if(v) o += (o ? (v < 0 ? ' − ' : ' + ') : v < 0 ? '−' : '') + (Math.abs(v) === 1 ? '' : desimal(Math.abs(v))) + h[i]; }); return o || '0'; };

  // bidang koordinat: (cx, cy) letak titik asal, ux dan uy panjang satu satuan (sama seperti di alat/kuadrat.js bab 05)
  const kisi = ({cx, cy, ux, uy = ux, x: [x0, x1], y: [y0, y1], lx = 1, ly = 1, sx = lx, sy = ly, nx = 'x', ny = 'y', garis = 'var(--line-2)'}) => {
    const X = a => r1(cx + a * ux), Y = b => r1(cy - b * uy), T = (x, y, t, a = 'middle') => teks(x, y, t, SAMAR, a, 13); let o = '', label = '';
    for(let i = Math.ceil(x0 / lx) * lx; i <= x1 + 1e-9; i += lx) o += `<path d="M${X(i)} ${Y(y0)}V${Y(y1)}" stroke="${garis}"/>`;
    for(let j = Math.ceil(y0 / ly) * ly; j <= y1 + 1e-9; j += ly) o += `<path d="M${X(x0)} ${Y(j)}H${X(x1)}" stroke="${garis}"/>`;
    const sumbu = `<path d="M${X(x0)} ${Y(0)}H${X(x1) + 8}M${X(0)} ${Y(y0)}V${Y(y1) - 8}" stroke="${INK}" stroke-width="1.8"/>`;
    for(let i = Math.ceil(x0 / sx) * sx; i <= x1 + 1e-9; i += sx) if(i || x0 >= 0) label += T(X(i), Y(0) + 16, tulis(i));
    for(let j = Math.ceil(y0 / sy) * sy; j <= y1 + 1e-9; j += sy) if(j) label += T(X(0) - 6, Y(j) + 4.5, tulis(j), 'end');
    label += T(X(x1) + 9, Y(0) - 7, nx, 'end') + T(X(0) + 8, Y(y1) - 1, ny, 'start');
    const jendela = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], luas = (P, w = D, a = .2) => P.length > 2 ? `<path d="M${P.map(p => X(p[0]) + ' ' + Y(p[1])).join('L')}Z" fill="${w}" fill-opacity="${a}"/>` : '';
    // garis ax + by = c di dalam jendela
    const lurus = ([a, b, c], w, t = 3.2, g = '') => { const P = []; if(b) for(const x of [x0, x1]){ const y = (c - a * x) / b; if(y >= y0 - 1e-9 && y <= y1 + 1e-9) P.push([x, y]); } if(a) for(const y of [y0, y1]){ const x = (c - b * y) / a; if(x >= x0 - 1e-9 && x <= x1 + 1e-9) P.push([x, y]); } if(P.length < 2) return ''; P.sort((p, q) => p[0] - q[0] || p[1] - q[1]); const [p, q] = [P[0], P[P.length - 1]]; return `<path d="M${X(p[0])} ${Y(p[1])}L${X(q[0])} ${Y(q[1])}" stroke="${w}" stroke-width="${t}" stroke-linecap="round" ${g}/>`; };
    return {o, sumbu, label, X, Y, jendela, luas, lurus, titik: (a, b, w, r) => bulat(X(a), Y(b), w, r)};
  };
  // memotong segi banyak P dengan ax + by <= c (tanda 1) atau >= c (tanda -1)
  const potong = (P, [a, b, c, t = 1]) => { const f = p => t * (a * p[0] + b * p[1] - c), o = []; P.forEach((p, i) => { const q = P[(i + 1) % P.length], u = f(p), v = f(q); if(u <= 1e-9) o.push(p); if((u < -1e-9 && v > 1e-9) || (u > 1e-9 && v < -1e-9)){ const s = u / (u - v); o.push([p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])]); } }); return o.filter((p, i) => { const q = o[(i + 1) % o.length]; return o.length === 1 || Math.hypot(p[0] - q[0], p[1] - q[1]) > 1e-6; }); };

  /* ---------- 2. eliminasi bertingkat ---------- */
  buat('eliminasi', isi => {
    const E = [[1, 2, 1, 7], [2, -1, 1, 5], [3, 1, -2, 16]], S = {}, NAMA = ['(1) dan (2)', '(1) dan (3)', '(4) dan (5)']; let n = 0;
    const fpb = (a, b) => b ? fpb(b, a % b) : Math.abs(a), rapi = r => { const f = r.reduce((a, b) => fpb(a, b), 0) || 1, t = Math.sign(r.find(v => v) || 1); return r.map(v => v / f * t); }, tulisan = r => `${ruas(r.slice(0, 3))} = ${tulis(r[3])}`;
    const atas = el(`<div style="font:700 17px/1.75 var(--display);margin-bottom:12px">${E.map((e, i) => `<div>(${i + 1}) &nbsp;${tulisan(e)}</div>`).join('')}<div data-b="0"></div><div data-b="1"></div></div>`); isi.appendChild(atas);
    const pilih = segmen(isi, 'Pilih dua persamaan', NAMA, i => { n = i; p.v = q.v = 1; segar(); }), k = kendali(isi), p = geser(k, 'Pengali yang pertama', [-5, 5, 1, 1], v => tulis(v), segar), q = geser(k, 'Pengali yang kedua', [-5, 5, 1, 1], v => tulis(v), segar), kerja = el('<div style="margin-top:14px;padding:12px 14px;border-radius:12px;background:var(--surface-2);font-size:16px;line-height:1.8;font-variant-numeric:tabular-nums"></div>'); isi.appendChild(kerja); const kata = kabar(isi);
    function segar(){
      const siap = n < 2 || (S[0] && S[1]), [A, B, a, b] = n === 0 ? [E[0], E[1], 1, 2] : n === 1 ? [E[0], E[2], 1, 3] : [S[0], S[1], 4, 5]; Alat.tampil(k, siap); Alat.tampil(kerja, siap);
      if(!siap){ kata('Buat dulu persamaan (4) dan (5) dari dua pasangan sebelumnya.'); return lapor(isi, {empat: !!S[0], lima: !!S[1]}); }
      const u = A.map(v => v * p.v), v = B.map(x => x * q.v), R = u.map((x, i) => x + v[i]), nol = !p.v || !q.v, sisa = R.slice(0, 3).filter(x => x).length, jadi = !nol && (n < 2 ? !R[2] && sisa === 2 : sisa === 1);
      if(jadi && n < 2) S[n] = rapi(R);
      kerja.innerHTML = `<div>${tulis(p.v)} × (${a}): &nbsp;${tulisan(u)}</div><div>${tulis(q.v)} × (${b}): &nbsp;${tulisan(v)}</div><div style="border-top:1.5px solid var(--line-2);margin-top:4px;padding-top:4px"><b>Jumlah: &nbsp;${tulisan(R)}</b></div>`;
      if(n < 2) kata(nol ? 'Pengalinya jangan nol, karena persamaannya jadi hilang.' : jadi ? `z hilang. Dibagi sampai sederhana, persamaan (${n + 4}) adalah <b>${tulisan(S[n])}</b>.` : `Masih ada ${desimal(R[2])}z. Pilih pengali supaya z saling menghapus.`, jadi ? 'ok' : '');
      else{ let t = 'Pilih pengali supaya x atau y saling menghapus.'; if(jadi) t = `${R[0] ? `x = ${tulis(R[3] / R[0])}` : `y = ${tulis(R[3] / R[1])}`}. Masukkan ke (4), lalu ke (1), dan didapat <b>x = 4, y = 2, z = −1</b>.`; kata(t, jadi ? 'ok' : ''); }
      [0, 1].forEach(i => { atas.querySelector(`[data-b="${i}"]`).innerHTML = S[i] ? `<span style="color:color-mix(in srgb,${H} 80%,${INK})">(${i + 4}) &nbsp;${tulisan(S[i])}</span>` : ''; }); lapor(isi, {empat: !!S[0], lima: !!S[1], akhir: n === 2 && jadi});
    }
    pilih(0); segar();
  });
  misi('eliminasi', {empat: k => k.empat, lima: k => k.lima, akhir: k => k.akhir});

  /* ---------- 3. menara balok: biru = merah + 2, kuning = 2 x merah ---------- */
  buat('menara', isi => {
    const s = bidang(isi, 262, 'Tiga menara balok. Biru dua balok lebih tinggi dari merah, dan kuning dua kali merah.'), k = kendali(isi), g = geser(k, 'Balok merah (a)', [1, 8, 1, 2], v => v + ' balok', segar), angka = hasil(isi, ['Merah a', 'Biru a + 2', 'Kuning 2a']), kata = kabar(isi);
    function segar(){
      const a = g.v, T = [a, a + 2, 2 * a], u = 13, y = 240; let o = `<path d="M30 ${y}H330" stroke="${INK}" stroke-width="2"/>`; T.forEach((n, j) => { const x = 80 + 100 * j; for(let i = 0; i < n; i++) o += benda('balok', 60, 20, 20 * j, 20, x - u / 2 - 1, y - u * (i + 1) - .5, u + 1); o += teks(x, y - u * n - 8, n, [ 'var(--bad)', D, J][j], 'middle', 16) + teks(x, y + 17, ['a', 'a + 2', '2a'][j], SAMAR, 'middle', 14); });
      s.innerHTML = o; angka(...T); const t = 4 * a + 2; kata(`a + (a + 2) + 2a = 4a + 2 = <b>${t}</b> balok`); lapor(isi, {t});
    }
    segar();
  });
  misi('menara', {duadua: k => k.t === 22, tigapuluh: k => k.t === 30});

  /* ---------- 4. tiga struk: bakso 15, teh 4, kerupuk 2 (ribu rupiah) ---------- */
  buat('struk', isi => {
    const S = [[2, 2, 1, 40], [1, 2, 3, 29], [3, 1, 2, 53]], s = bidang(isi, 196, 'Tiga lembar struk belanja. Jumlahnya diketahui, harga satuannya tidak.'), k = kendali(isi), G = [geser(k, 'Semangkuk bakso', [8, 20, 1, 10], v => `Rp${tulis(v * 1000)}`, segar), geser(k, 'Segelas es teh', [2, 8, 1, 3], v => `Rp${tulis(v * 1000)}`, segar), geser(k, 'Sebuah kerupuk', [1, 5, 1, 1], v => `Rp${tulis(v * 1000)}`, segar)], kata = kabar(isi);
    function segar(){
      const h = G.map(g => g.v); let pas = 0, o = '';
      S.forEach((q, j) => { const x = 4 + j * 119, t = q[0] * h[0] + q[1] * h[1] + q[2] * h[2], ya = t === q[3]; pas += ya; o += `<path d="M${x} 6h114v176l-9.5 8-9.5-8-9.5 8-9.5-8-9.5 8-9.5-8-9.5 8-9.5-8-9.5 8-9.5-8-9.5 8-9.5-8Z" fill="var(--surface-2)" stroke="${ya ? 'var(--ok)' : 'var(--line-2)'}" stroke-width="${ya ? 2.6 : 1.4}"/>`; q.slice(0, 3).forEach((n, i) => { o += benda('jajan', 120, 40, 40 * i, 40, x + 12, 12 + 33 * i, 32) + `<text x="${x + 58}" y="${34 + 33 * i}" font-size="17" font-weight="700" fill="${INK}">× ${n}</text>`; });
        o += `<path d="M${x + 10} 114h94" stroke="${SAMAR}" stroke-dasharray="4 4"/><text x="${x + 57}" y="134" font-size="16" font-weight="700" text-anchor="middle" fill="${INK}">Rp${tulis(q[3] * 1000)}</text><text x="${x + 57}" y="153" font-size="13" text-anchor="middle" fill="${SAMAR}">hitunganmu</text><text x="${x + 57}" y="171" font-size="15" font-weight="700" text-anchor="middle" fill="${ya ? 'var(--ok)' : 'var(--bad)'}">Rp${tulis(t * 1000)}</text>`; });
      s.innerHTML = o; kata(pas === 3 ? 'Ketiga struknya cocok. Harga ini satu-satunya yang memenuhi semuanya.' : `${pas} dari 3 struk cocok. Satu struk yang cocok belum tentu harga yang benar.`, pas === 3 ? 'ok' : ''); lapor(isi, {pas});
    }
    segar();
  });
  misi('struk', {satu: k => k.pas >= 1, semua: k => k.pas === 3});

  /* ---------- 5. donat Rp4.000 dan susu Rp3.000, uangnya Rp24.000 ---------- */
  buat('jajan', isi => {
    const K = kisi({cx: 34, cy: 214, ux: 38, uy: 20.5, x: [0, 8], y: [0, 9], sy: 2, nx: 'donat (x)', ny: 'susu (y)'}), s2 = bidang(isi, 40, 'Donat dan susu yang dipilih'), s = bidang(isi, 236, 'Bidang koordinat: banyak donat mendatar, banyak susu tegak'), k = kendali(isi), a = geser(k, 'Donat (x)', [0, 8, 1, 2], v => v, segar), b = geser(k, 'Susu (y)', [0, 9, 1, 1], v => v, segar), tanda = [], kata = kabar(isi); let habis = false, kurang = false;
    s2.style.cssText += ';margin-bottom:8px'; deret(isi, [['Tandai titiknya', () => { const p = [a.v, b.v], v = 4 * p[0] + 3 * p[1]; if(!tanda.some(q => q[0] === p[0] && q[1] === p[1])) tanda.push(p); habis ||= v === 24; kurang ||= v > 24; segar(); }]]);
    function segar(){
      const x = a.v, y = b.v, v = 4 * x + 3 * y, n = x + y, w = Math.min(30, 352 / Math.max(1, n)); let o = '', r = ''; for(let i = 0; i < n; i++) r += benda('dua-jajan', 80, 40, i < x ? 0 : 40, 40, 180 - n * w / 2 + i * w, 20 - w / 2, w); s2.innerHTML = r || teks(180, 25, 'belum memilih', SAMAR);
      const banyak = tanda.filter(p => 4 * p[0] + 3 * p[1] <= 24).length; if(banyak >= 5) o += K.luas(potong(potong(potong(K.jendela, [4, 3, 24]), [1, 0, 0, -1]), [0, 1, 0, -1]), H, .16) + K.lurus([4, 3, 24], H);
      s.innerHTML = K.o + o + K.sumbu + K.label + tanda.map(p => K.titik(...p, 4 * p[0] + 3 * p[1] <= 24 ? H : 'var(--bad)', 6)).join('') + `<circle cx="${K.X(x)}" cy="${K.Y(y)}" r="10" fill="none" stroke="${D}" stroke-width="3"/>`;
      kata(`4 × ${x} + 3 × ${y} = <b>${v}</b> ribu, ${v < 24 ? 'kurang dari 24. Uangnya masih sisa.' : v === 24 ? 'tepat 24. Uangnya habis.' : 'lebih dari 24. Uangnya kurang.'}`, v > 24 ? 'no' : 'ok'); lapor(isi, {habis, kurang, banyak});
    }
    segar();
  });
  misi('jajan', {habis: k => k.habis, kurang: k => k.kurang, lima: k => k.banyak >= 5});

  /* ---------- 5b. arsir di atas atau di bawah garis ---------- */
  buat('garis-batas', isi => {
    const T = ['≤', '≥', '<', '>'], K = kisi({cx: 180, cy: 122, ux: 24, uy: 19, x: [-7, 7], y: [-5, 5], sx: 2, sy: 2}), judul = el('<div style="font:800 21px var(--display);margin-bottom:8px"></div>'); isi.appendChild(judul); const s = bidang(isi, 232, 'Garis lurus dengan salah satu sisinya diarsir'); let n = 0; const tempat = el('<div style="margin-top:14px"></div>'); isi.appendChild(tempat); const pilih = segmen(tempat, 'Pilih tanda', T, i => { n = i; segar(); }), k = kendali(isi), m = geser(k, 'Kemiringan garis', [-3, 3, 1, 1], v => tulis(v), segar), c = geser(k, 'Memotong sumbu y di', [-4, 4, 1, 1], v => tulis(v), segar), kata = kabar(isi);
    function segar(){
      const a = m.v, b = c.v, bawah = n % 2 === 0, tegas = n > 1, rumus = `y ${T[n]} ${a ? (Math.abs(a) === 1 ? (a < 0 ? '−' : '') : tulis(a)) + 'x' : ''}${b ? (a ? (b < 0 ? ' − ' : ' + ') + Math.abs(b) : tulis(b)) : a ? '' : '0'}`, nol = bawah ? (tegas ? 0 < b : 0 <= b) : tegas ? 0 > b : 0 >= b;
      judul.textContent = rumus; s.innerHTML = K.o + K.luas(potong(K.jendela, [-a, 1, b, bawah ? 1 : -1])) + K.sumbu + K.lurus([-a, 1, b], D, 3.4, tegas ? 'stroke-dasharray="8 8"' : '') + K.label + K.titik(0, 0, nol ? H : 'var(--bad)', 6.5);
      kata(`Daerahnya di <b>${bawah ? 'bawah' : 'atas'}</b> garis, dan garisnya ${tegas ? '<b>tidak</b> ikut' : 'ikut'}.<br>Uji (0, 0): 0 ${T[n]} ${tulis(b)} ${nol ? 'benar' : 'salah'}, jadi titik asal ${nol ? 'termasuk' : 'tidak termasuk'}.`); lapor(isi, {a, b, n});
    }
    pilih(0); segar();
  });
  misi('garis-batas', {bawah: k => k.a === -1 && k.b === 3 && k.n === 0, atas: k => k.a === 1 && k.b === -2 && k.n === 3});

  /* ---------- 6. feri: 15 petak, 9 kendaraan; mobil 3 petak, motor 1 petak ---------- */
  buat('feri', isi => {
    const K = kisi({cx: 194, cy: 214, ux: 24, uy: 13, x: [0, 6], y: [0, 15], ly: 3, nx: 'mobil', ny: 'motor'}), s = bidang(isi, 236, 'Dek feri dari atas di kiri, dan bidang koordinat banyak mobil dan motor di kanan'), Z = .86, [, atas] = lapis(s, `<image href="${GAMBAR}dek.webp" x="8" y="14" width="${160 * Z}" height="${240 * Z}"/>`), k = kendali(isi), a = geser(k, 'Mobil (x)', [0, 6, 1, 1], v => v, segar), b = geser(k, 'Motor (y)', [0, 15, 1, 2], v => v, segar), angka = hasil(isi, ['Petak: 3x + y', 'Kendaraan: x + y']), kata = kabar(isi), P = [[3, 1, 15], [1, 1, 9], [1, 0, 0, -1], [0, 1, 0, -1]].reduce(potong, K.jendela);
    function segar(){
      const x = a.v, y = b.v, petak = 3 * x + y, n = x + y, okP = petak <= 15, okN = n <= 9, L = i => [8 + (20 + 40 * (i % 3)) * Z, 14 + (180 - 40 * Math.floor(i / 3)) * Z]; let o = '', i = 0;
      for(let j = 0; j < x && i + 3 <= 15; j++, i += 3){ const [u, v] = L(i); o += benda('kendaraan', 160, 40, 0, 120, u, v, 120 * Z); } for(let j = 0; j < y && i < 15; j++, i++){ const [u, v] = L(i); o += benda('kendaraan', 160, 40, 120, 40, u, v, 40 * Z); }
      atas.innerHTML = o + K.o + K.luas(P, H, .22) + K.sumbu + K.lurus([3, 1, 15], J) + K.lurus([1, 1, 9], D) + K.label + K.titik(x, y, okP && okN ? H : 'var(--bad)', 8) + teks(K.X(1.9), K.Y(11), 'petak', J, 'start', 13) + teks(355, K.Y(6.2), 'kendaraan', D, 'end', 13);
      angka(`${petak} dari 15`, `${n} dari 9`); kata(okP && okN ? (petak === 15 && n === 9 ? 'Kedua batas terpakai habis. Titiknya tepat di pojok.' : 'Boleh berangkat. Titiknya di dalam daerah hijau.') : !okP && !okN ? 'Petaknya kurang, dan kendaraannya terlalu banyak.' : okN ? 'Petaknya kurang.' : 'Petaknya cukup, tetapi kendaraannya lebih dari 9.', okP && okN ? 'ok' : 'no'); lapor(isi, {x, y, okP, okN});
    }
    segar();
  });
  misi('feri', {penuh: k => k.x === 3 && k.y === 6, mobil: k => k.x === 5 && k.y === 0, satu: k => k.okP && !k.okN});

  /* ---------- 6b. irisan beberapa pertidaksamaan ---------- */
  buat('irisan', isi => {
    const S = [['x ≥ 0', [1, 0, 0, -1]], ['y ≥ 0', [0, 1, 0, -1]], ['x + 2y ≤ 8', [1, 2, 8]], ['y ≤ x + 1', [-1, 1, 1]], ['x ≤ 5', [1, 0, 5]], ['y ≥ 5', [0, 1, 5, -1]]], pakai = S.map(() => false), K = kisi({cx: 70, cy: 192, ux: 30, uy: 22, x: [-2, 9], y: [-1, 7]}), s = bidang(isi, 226, 'Irisan daerah dari pertidaksamaan yang dipilih'), besar = [[-999, -999], [999, -999], [999, 999], [-999, 999]], tb = deret(isi, S.map(([t], i) => [t, () => { pakai[i] = !pakai[i]; segar(); }])), kata = kabar(isi);
    function segar(){
      const Q = S.filter((_, i) => pakai[i]).map(q => q[1]), P = Q.reduce(potong, K.jendela), G = Q.reduce(potong, besar), tutup = G.length > 2 && G.every(p => Math.abs(p[0]) < 900 && Math.abs(p[1]) < 900), n = !Q.length ? null : G.length < 3 ? 0 : tutup ? G.length : -1; tb.forEach((b, i) => { b.setAttribute('aria-pressed', pakai[i]); b.style.cssText = pakai[i] ? `background:color-mix(in srgb,${D} 16%,var(--surface));border-color:${D}` : ''; });
      s.innerHTML = K.o + (Q.length ? K.luas(P, H, .26) : '') + K.sumbu + Q.map(q => K.lurus(q, D, 2.6)).join('') + K.label + (tutup ? G.map(p => K.titik(...p, J, 6)).join('') : '');
      kata(n === null ? 'Pilih satu pertidaksamaan atau lebih.' : n === 0 ? 'Tidak ada titik yang memenuhi semuanya. Daerahnya <b>kosong</b>.' : n < 0 ? 'Daerahnya masih terbuka ke satu sisi.' : `Daerahnya <b>${['segitiga', 'segi empat', 'segi lima', 'segi enam'][n - 3]}</b>. Titik pojoknya ${G.map(p => `(${desimal(p[0])}${p.every(v => Math.abs(v - Math.round(v)) < 1e-6) ? ',' : ';'} ${desimal(p[1])})`).join(', ')}.`, n > 0 ? 'ok' : ''); lapor(isi, {n});
    }
    segar();
  });
  misi('irisan', {tiga: k => k.n === 3, lima: k => k.n === 5, kosong: k => k.n === 0});

  /* ---------- 7. mencocokkan pertidaksamaan dengan tepi kebun; titik asalnya di (44, 256), satu satuan = 34 ---------- */
  buat('kebun', isi => {
    const S = [['Mawar', 'kebun-satu', [3, 4, 24, 0], '(8, 0) dan (0, 6)'], ['Melati', 'kebun-dua', [5, 4, 20, 0], '(4, 0) dan (0, 5)'], ['Lavender', 'kebun-tiga', [2, -3, -6, 1], '(0, 2) dan (3, 4)']], K = kisi({cx: 44, cy: 256, ux: 34, x: [0, 9], y: [0, 7], garis: 'rgba(20,40,20,.22)'}); let n = 0, t = 1; const pilih = segmen(isi, 'Pilih kebun', S.map(q => q[0]), i => { n = i; dasar.innerHTML = `<image href="${GAMBAR}${S[n][1]}.webp" width="360" height="290"/>`; segar(); }), s = bidang(isi, 290, 'Kebun bunga dari atas dengan petak koordinat dan garis yang bisa diatur'); s.style.marginTop = '12px'; const [dasar, atas] = lapis(s, ''), judul = el('<div style="font:800 21px var(--display);margin:12px 0 10px"></div>'); isi.appendChild(judul); const tanda = segmen(isi, 'Pilih tanda', ['≤', '≥'], i => { t = i; segar(); });
    const k = kendali(isi), a = geser(k, 'Koefisien x', [1, 6, 1, 1], v => tulis(v), segar), b = geser(k, 'Koefisien y', [-4, 6, 1, 1], v => tulis(v), segar), c = geser(k, 'Ruas kanan', [-12, 30, 1, 4], v => tulis(v), segar), kata = kabar(isi);
    function segar(){
      const [A, B, C, T] = S[n][2], [p, q, r] = [a.v, b.v, c.v], garis = q !== 0 && p * B === A * q && p * C === A * r, pas = garis && t === T; judul.textContent = `${ruas([p, q], ['x', 'y'])} ${['≤', '≥'][t]} ${tulis(r)}`;
      atas.innerHTML = K.o + K.luas(potong(K.jendela, [p, q, r, t ? -1 : 1]), pas ? '#ffffff' : D, pas ? .3 : .3) + K.sumbu + K.lurus([p, q, r], 'var(--surface)', 7) + K.lurus([p, q, r], pas ? H : D, 4) + K.label;
      kata(pas ? 'Pas. Garisnya berimpit dengan tepi kebun, dan arsirannya menutup sisi yang benar.' : garis ? 'Garisnya sudah berimpit. Arsirannya masih di sisi yang salah.' : `Tepi miring kebun ini melalui ${S[n][3]}. Cari garis yang melalui kedua titik itu.`, pas ? 'ok' : ''); lapor(isi, {n, pas});
    }
    pilih(0); tanda(1); dasar.innerHTML = `<image href="${GAMBAR}${S[0][1]}.webp" width="360" height="290"/>`; segar();
  });
  misi('kebun', {mawar: k => k.n === 0 && k.pas, melati: k => k.n === 1 && k.pas, lavender: k => k.n === 2 && k.pas});

  /* ---------- 8. bengkel mainan: papan x + 2y <= 16, jam 3x + 2y <= 24, untung 20x + 30y ribu ---------- */
  buat('bengkel', isi => {
    const K = kisi({cx: 34, cy: 208, ux: 34, uy: 21, x: [0, 9], y: [0, 9], sy: 2, nx: 'mobil (x)', ny: 'robot (y)'}), s2 = bidang(isi, 74, 'Mainan yang dibuat hari ini'), s = bidang(isi, 230, 'Daerah penyelesaian dan garis keuntungan'), k = kendali(isi), a = geser(k, 'Mobil kayu (x)', [0, 9, 1, 2], v => v, segar), b = geser(k, 'Robot (y)', [0, 9, 1, 2], v => v, segar), angka = hasil(isi, ['Papan: x + 2y', 'Jam kerja: 3x + 2y', 'Keuntungan']), kata = kabar(isi), P = [[1, 2, 16], [3, 2, 24], [1, 0, 0, -1], [0, 1, 0, -1]].reduce(potong, K.jendela); s2.style.marginBottom = '8px';
    function segar(){
      const x = a.v, y = b.v, p = x + 2 * y, j = 3 * x + 2 * y, ya = p <= 16 && j <= 24, F = 20 * x + 30 * y; let o = ''; for(let i = 0; i < x; i++) o += benda('mainan', 80, 40, 0, 40, 4 + 38 * i, 0, 36); for(let i = 0; i < y; i++) o += benda('mainan', 80, 40, 40, 40, 4 + 38 * i, 38, 36); s2.innerHTML = o || teks(180, 42, 'belum ada yang dibuat', SAMAR);
      s.innerHTML = K.o + K.luas(P, H, .2) + K.sumbu + K.lurus([1, 2, 16], J) + K.lurus([3, 2, 24], D) + (F ? K.lurus([20, 30, F], U, 2.6, 'stroke-dasharray="7 6"') : '') + K.label + [[0, 0], [8, 0], [4, 6], [0, 8]].map(q => K.titik(...q, 'var(--surface)', 5).replace('stroke="var(--surface)"', `stroke="${INK}"`)).join('') + K.titik(x, y, ya ? H : 'var(--bad)', 8) + teks(K.X(7.2), K.Y(5.1), 'papan', J, 'start', 13) + teks(K.X(6.4), K.Y(3.2), 'jam', D, 'start', 13);
      angka(`${p} dari 16`, `${j} dari 24`, `Rp${tulis(F * 1000)}`); kata(ya ? (F === 260 ? 'Inilah keuntungan terbesarnya. Garis ungu hanya menyentuh daerahnya di titik pojok ini.' : 'Bisa dibuat. Garis ungu memuat semua rencana dengan keuntungan yang sama.') : p > 16 && j > 24 ? 'Papan dan jam kerjanya tidak cukup.' : p > 16 ? 'Papannya tidak cukup.' : 'Jam kerjanya tidak cukup.', ya ? 'ok' : 'no'); lapor(isi, {x, y, ya, F, p, j});
    }
    segar();
  });
  { const S = new Set(); misi('bengkel', {dua: k => { if(k.ya && k.F === 200) S.add(k.x); return S.size >= 2; }, kurang: k => k.p <= 16 && k.j > 24, maks: k => k.ya && k.F === 260}); }
})();
