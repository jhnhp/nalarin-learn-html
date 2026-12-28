/* Alat bab Persamaan Garis Lurus: cari-titik, jalur, paku, struk, sejajar, siku, dua-tarif, tandon.
   Bendanya render Blender, adegannya di contoh/blender/adegan_kelas8.py. Garis, sumbu, dan titiknya digambar kode. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${x}" y="${y}" width="${w}" height="${h}" ${a}/>`;
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="14" font-weight="600" text-anchor="middle" fill="var(--ink)" ${a}>${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const desimal = v => tulis(v, Number.isInteger(v) ? 0 : Number.isInteger(v * 10) ? 1 : 2);
  // bagian "+ c" di belakang mx, dan persamaan lengkap y = mx + c
  const tambah = c => c ? (c > 0 ? ' + ' : ' − ') + desimal(Math.abs(c)) : '';
  const garis = (m, c) => 'y = ' + (m === 0 ? desimal(c) : (m === 1 ? '' : m === -1 ? '−' : desimal(m)) + 'x' + tambah(c));
  // bidang koordinat: (cx, cy) letak titik asal, ux dan uy panjang satu satuan
  const kisi = ({cx, cy, ux, uy = ux, x: [x0, x1], y: [y0, y1], lx = 1, ly = 1, nx = 'x', ny = 'y'}) => {
    const X = a => cx + a * ux, Y = b => cy - b * uy, T = (x, y, t, a = 'middle') => teks(x, y, t, `style="font-size:13px;fill:var(--muted);text-anchor:${a}"`); let o = '';
    for(let i = Math.ceil(x0 / lx) * lx; i <= x1; i += lx) o += `<path d="M${X(i)} ${Y(y0)}V${Y(y1)}" stroke="var(--line-2)"/>` + (i ? T(X(i), cy + 16, tulis(i)) : '');
    for(let j = Math.ceil(y0 / ly) * ly; j <= y1; j += ly) o += `<path d="M${X(x0)} ${Y(j)}H${X(x1)}" stroke="var(--line-2)"/>` + (j ? T(cx - 7, Y(j) + 5, tulis(j), 'end') : '');
    o += `<path d="M${X(x0)} ${cy}H${X(x1) + 10}M${cx} ${Y(y0)}V${Y(y1) - 10}" stroke="var(--ink)" stroke-width="2"/>` + T(X(x1) + 14, cy + 5, nx, 'start') + T(cx + 9, Y(y1) - 5, ny, 'start');
    // ruas garis y = mx + c yang masih di dalam bidang
    const ruas = (m, c, w, a = '') => { let p = x0, q = x1; if(m){ const u = (y0 - c) / m, v = (y1 - c) / m; p = Math.max(p, Math.min(u, v)); q = Math.min(q, Math.max(u, v)); } else if(c < y0 || c > y1) return ''; return p < q ? `<path d="M${X(p)} ${Y(m * p + c)}L${X(q)} ${Y(m * q + c)}" stroke="${w}" stroke-width="3.4" stroke-linecap="round" ${a}/>` : ''; };
    return {o, X, Y, ruas, titik: (a, b, w, r = 6) => `<circle cx="${X(a)}" cy="${Y(b)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`};
  };
  const tombol = (isi, t, fn) => { const d = el(`<div class="deret"><button type="button" class="btn sm">${t}</button></div>`); isi.appendChild(d); d.firstChild.onclick = fn; };

  /* ---------- 1. titik mana yang memenuhi persamaan ---------- */
  buat('cari-titik', isi => {
    const P = [{t: 'x + y = 5', f: (x, y) => x + y === 5, m: -1, c: 5, h: (x, y) => [`${tulis(x)} + ${y < 0 ? `(${tulis(y)})` : y} = ${tulis(x + y)}`, 'seharusnya 5']}, {t: 'y = 2x − 3', f: (x, y) => y === 2 * x - 3, m: 2, c: -3, h: (x, y) => [`2 × ${x < 0 ? `(${tulis(x)})` : x} − 3 = ${tulis(2 * x - 3)}`, `sedangkan y = ${tulis(y)}`]}];
    let p = 0, coba = new Map(), akhir = null; const K = kisi({cx: 76, cy: 186, ux: 32, uy: 25, x: [-1, 7], y: [-2, 6]});
    const tandai = segmen(isi, 'Pilih persamaan', P.map(q => q.t), i => { p = i; coba = new Map(); akhir = null; segar(); }), s = bidang(isi, 250, 'Bidang koordinat. Tekan sebuah titik untuk mengujinya.'); s.style.marginTop = '12px'; s.style.cursor = 'pointer';
    const k = kendali(isi), gx = geser(k, 'x', [-1, 7, 1, 1], v => tulis(v), () => segar()), gy = geser(k, 'y', [-2, 6, 1, 1], v => tulis(v), () => segar()); tombol(isi, 'Uji titik ini', () => uji(gx.v, gy.v)); const kata = kabar(isi);
    const uji = (x, y) => { akhir = [x, y]; coba.set(x + ',' + y, P[p].f(x, y)); segar(); };
    s.onclick = e => { const r = s.getBoundingClientRect(), x = Math.round(((e.clientX - r.left) * 360 / r.width - 76) / 32), y = Math.round((186 - (e.clientY - r.top) * 250 / r.height) / 25); if(x >= -1 && x <= 7 && y >= -2 && y <= 6) uji(x, y); };
    const segar = () => { const q = P[p], n = [...coba.values()].filter(Boolean).length, lengkap = n >= 4;
      s.innerHTML = K.o + (lengkap ? K.ruas(q.m, q.c, 'var(--c)') : '') + [...coba].map(([a, b]) => { const [x, y] = a.split(',').map(Number); return b ? K.titik(x, y, 'var(--w-j)', 7) : `<path d="M${K.X(x) - 5} ${K.Y(y) - 5}l10 10m0 -10l-10 10" stroke="var(--muted)" stroke-width="2.4" stroke-linecap="round"/>`; }).join('') + `<circle cx="${K.X(gx.v)}" cy="${K.Y(gy.v)}" r="11" fill="none" stroke="var(--ink)" stroke-width="1.6" stroke-dasharray="4 3"/>`;
      const h = akhir && q.h(...akhir), ya = akhir && q.f(...akhir); kata(!akhir ? `Tekan titik di gambar, atau pakai penggeser lalu "Uji titik ini". Cari yang memenuhi ${q.t}.` : `(${tulis(akhir[0])}, ${tulis(akhir[1])}): ${h[0]}, ${ya ? '<b>memenuhi</b>' : h[1] + ', jadi tidak memenuhi'}. ${lengkap ? 'Semua titik yang memenuhi berbaris di satu garis.' : `Titik yang memenuhi: ${n}.`}`, ya ? 'ok' : ''); lapor(isi, {p, n}); };
    tandai(0); segar();
  });
  misi('cari-titik', {satu: k => k.p === 0 && k.n >= 4, dua: k => k.p === 1 && k.n >= 4});

  /* ---------- 2. jalur kursi roda menuju teras setinggi 0,9 m; 1 m = 26 satuan ---------- */
  buat('jalur', isi => {
    const U = 26, s = bidang(isi, 132, 'Jalur miring menuju teras setinggi 90 cm, dilihat dari samping'), k = kendali(isi), g = geser(k, 'Panjang mendatar jalur', [3, 12, .1, 4.5], v => tulis(v, 1) + ' m', () => segar()), kata = kabar(isi);
    const segar = () => { const d = g.v, m = .9 / d, x1 = 330, x0 = x1 - d * U, y0 = 96, y1 = y0 - .9 * U, sudut = Math.atan(m) * 180 / Math.PI, cx = x0 + d * U * .45, cy = y0 - d * U * .45 * m;
      s.innerHTML = `<path d="M0 ${y0}H360V132H0Z" fill="var(--surface-2)"/><path d="M0 ${y0}H${x0}" stroke="var(--ink)" stroke-width="2"/><rect x="${x1}" y="${y1}" width="30" height="${y0 - y1}" fill="var(--muted)"/><path d="M${x0} ${y0}L${x1} ${y1}V${y0}Z" fill="var(--c)" fill-opacity=".25" stroke="var(--c)" stroke-width="2.4" stroke-linejoin="round"/>` + gambar('kursi-roda', cx - 21, cy - 41, 42, 42, `transform="rotate(${-sudut} ${cx} ${cy})"`) + `<path d="M${x0} 110H${x1}M${x0} 105v10M${x1} 105v10" stroke="var(--w-j)" stroke-width="2"/>` + teks((x0 + x1) / 2, 127, `${tulis(d, 1)} m`, 'style="fill:var(--w-j)"') + teks(324, y1 - 8, '0,9 m', 'style="fill:var(--w-s);text-anchor:end"');
      const aman = m <= 1 / 12 + 1e-9; kata(`Kemiringan = 0,9 : ${tulis(d, 1)} = <b>${tulis(m, 3)}</b>, atau ${tulis(m * 100, 1)}%. ${aman ? 'Sudah memenuhi batas 1 : 12 untuk luar bangunan.' : 'Masih lebih curam dari batas 1 : 12 (sekitar 0,083).'}`, aman ? 'ok' : ''); lapor(isi, {d, aman}); };
    segar();
  });
  misi('jalur', {aman: k => k.aman, pendek: k => Math.abs(k.d - 10.8) < .01});

  /* ---------- 5. garis berputar pada paku di (2, 1) ---------- */
  buat('paku', isi => {
    const K = kisi({cx: 78, cy: 184, ux: 34, uy: 21, x: [-1, 7], y: [-3, 8]}), T = [[5, 7], [6, -1]], s = bidang(isi, 262, 'Garis yang berputar pada paku di titik (2, 1)'), k = kendali(isi), g = geser(k, 'Kemiringan m', [-3, 3, .5, 0], v => desimal(v), () => segar()), kata = kabar(isi);
    const segar = () => { const m = g.v, c = 1 - 2 * m, kena = T.map(([x, y]) => m * x + c === y);
      s.innerHTML = K.o + K.ruas(m, c, 'var(--c)') + T.map(([x, y], i) => K.titik(x, y, kena[i] ? 'var(--w-s)' : 'var(--w-j)', 8) + teks(K.X(x) + 13, K.Y(y) + 5, 'AB'[i], 'style="text-anchor:start;font-weight:800"')).join('') + gambar('paku', K.X(2) - 15, K.Y(1) - 15, 30, 30);
      kata(`y − 1 = ${desimal(m)}(x − 2), atau <b>${garis(m, c)}</b>.${kena[0] ? ' Garisnya melewati A.' : kena[1] ? ' Garisnya melewati B.' : ''}`, kena.some(Boolean) ? 'ok' : ''); lapor(isi, {a: kena[0], b: kena[1]}); };
    segar();
  });
  misi('paku', {a: k => k.a, b: k => k.b});

  /* ---------- 6. dua struk, satu tarif; dalam ribuan rupiah ---------- */
  buat('struk', isi => {
    const K = kisi({cx: 56, cy: 196, ux: 42, uy: 4.6, x: [0, 6], y: [0, 38], ly: 10, nx: 'kg', ny: 'ribu rupiah'}), D = [[3, 20], [5, 30]], s = bidang(isi, 222, 'Dua struk cucian sebagai titik, dan garis tarif yang bisa diatur'), k = kendali(isi), gm = geser(k, 'Harga per kg', [2, 8, .5, 3], v => desimal(v) + ' ribu', () => segar()), gc = geser(k, 'Biaya antar', [0, 12, 1, 0], v => v + ' ribu', () => segar()), kata = kabar(isi);
    const segar = () => { const m = gm.v, c = gc.v, h = D.map(([x]) => m * x + c), kena = h.map((v, i) => v === D[i][1]);
      s.innerHTML = K.o + K.ruas(m, c, 'var(--c)') + D.map(([x, y], i) => K.titik(x, y, kena[i] ? 'var(--w-s)' : 'var(--w-j)', 8) + teks(K.X(x) + 13, K.Y(y) + 16, `(${x}, ${y})`, 'style="text-anchor:start"')).join('');
      kata(`Tarif ini: <b>${garis(m, c)}</b>. Untuk 3 kg ${desimal(h[0])} ribu${kena[0] ? ' ✓' : ' (struk 20)'}, untuk 5 kg ${desimal(h[1])} ribu${kena[1] ? ' ✓' : ' (struk 30)'}.`, kena[0] && kena[1] ? 'ok' : ''); lapor(isi, {satu: kena[0] !== kena[1], dua: kena[0] && kena[1]}); };
    segar();
  });
  misi('struk', {satu: k => k.satu, dua: k => k.dua});

  /* ---------- 7. sejajar, berimpit, atau berpotongan ---------- */
  buat('sejajar', isi => {
    const K = kisi({cx: 176, cy: 112, ux: 26, uy: 20, x: [-6, 6], y: [-5, 5], lx: 2, ly: 2}), s = bidang(isi, 226, 'Garis biru tetap dan garis jingga yang bisa diatur'), k = kendali(isi), gm = geser(k, 'Kemiringan garis jingga', [-2, 2, .5, -1], v => desimal(v), () => segar()), gc = geser(k, 'Titik potong sumbu y', [-4, 4, 1, -2], v => tulis(v), () => segar()), kata = kabar(isi);
    const segar = () => { const m = gm.v, c = gc.v, sama = m === .5, impit = sama && c === 1, px = sama ? null : (1 - c) / (m - .5), py = sama ? null : .5 * px + 1, tampak = !sama && Math.abs(px) <= 6 && Math.abs(py) <= 5;
      s.innerHTML = K.o + K.ruas(.5, 1, 'var(--w-d)') + K.ruas(m, c, 'var(--w-j)', impit ? 'stroke-dasharray="10 9"' : '') + (tampak ? K.titik(px, py, 'var(--w-r)', 7) : '');
      kata(`Biru: y = 0,5x + 1. Jingga: <b>${garis(m, c)}</b>. ${impit ? 'Keduanya <b>berimpit</b>, satu garis yang sama.' : sama ? 'Keduanya <b>sejajar</b>. Jaraknya tidak pernah berubah.' : tampak ? 'Keduanya <b>berpotongan</b> di titik ungu.' : 'Keduanya <b>berpotongan</b>, tetapi titiknya di luar gambar.'}`, sama ? 'ok' : ''); lapor(isi, {sejajar: sama && !impit, impit, sumbu: !sama && c === 1}); };
    segar();
  });
  misi('sejajar', {sejajar: k => k.sejajar, impit: k => k.impit, sumbu: k => k.sumbu});

  /* ---------- 8. segitiga kemiringan diputar 90 derajat ---------- */
  buat('siku', isi => {
    const K = kisi({cx: 180, cy: 132, ux: 30, x: [-5, 5], y: [-4, 4]}), fpb = (a, b) => b ? fpb(b, a % b) : Math.abs(a), pecah = (a, b) => { if(!b) return 'tidak ada'; const f = fpb(a, b), n = Math.sign(b) * a / f, d = Math.abs(b) / f; return (n < 0 ? '−' : '') + Math.abs(n) + (d > 1 ? '/' + d : ''); };
    const s = bidang(isi, 262, 'Segitiga kemiringan biru dan salinannya yang diputar, berwarna jingga'), k = kendali(isi), ga = geser(k, 'Mendatar', [1, 4, 1, 3], v => v, () => segar()), gb = geser(k, 'Tegak', [-3, 3, 1, 1], v => tulis(v), () => segar()), gp = geser(k, 'Putar', [0, 90, 5, 0], v => v + '°', () => segar()), kata = kabar(isi);
    const segar = () => { const a = ga.v, b = gb.v, pas = gp.v === 90, L = Math.hypot(a, b), u = [a / L * 4.6, b / L * 4.6], garisnya = (w) => `<path d="M${K.X(-u[0])} ${K.Y(-u[1])}L${K.X(u[0])} ${K.Y(u[1])}" stroke="${w}" stroke-width="3.4" stroke-linecap="round"/>`, tiga = w => `<path d="M${K.X(0)} ${K.Y(0)}H${K.X(a)}V${K.Y(b)}Z" fill="${w}" fill-opacity=".2"/><path d="M${K.X(0)} ${K.Y(0)}H${K.X(a)}V${K.Y(b)}" stroke="${w}" fill="none" stroke-width="2.4" stroke-dasharray="6 4"/>`;
      s.innerHTML = K.o + tiga('var(--w-d)') + garisnya('var(--w-d)') + `<g transform="rotate(${-gp.v} ${K.X(0)} ${K.Y(0)})">${tiga('var(--w-j)')}${garisnya('var(--w-j)')}</g>`;
      kata(`Biru: mendatar ${a}, tegak ${tulis(b)}, kemiringan <b>${pecah(b, a)}</b>. ${pas ? `Jingga: mendatar ${tulis(-b)}, tegak ${a}, kemiringan <b>${pecah(a, -b)}</b>.` + (b ? ` Hasil kalinya <b>−1</b>.` : ' Garisnya tegak, jadi tidak punya kemiringan.') : 'Putar sampai 90° supaya kedua garisnya tegak lurus.'}`, pas ? 'ok' : ''); lapor(isi, {pas, m: b / a}); };
    segar();
  });
  misi('siku', {tiga: k => k.pas && k.m === 3, negatif: k => k.pas && k.m === -1.5, datar: k => k.pas && k.m === 0});

  /* ---------- 9. dua tarif sewa sepeda; dalam ribuan rupiah ---------- */
  buat('dua-tarif', isi => {
    const K = kisi({cx: 46, cy: 246, ux: 34, uy: 3, x: [0, 8], y: [0, 50], ly: 10, nx: 'jam', ny: 'ribu rupiah'}), s = bidang(isi, 272, 'Biaya sewa sepeda biru dan sepeda jingga menurut lama sewa'), k = kendali(isi), g = geser(k, 'Lama sewa', [0, 8, .5, 1], v => desimal(v) + ' jam', () => segar()), kata = kabar(isi);
    const segar = () => { const x = g.v, a = 6 * x + 2, b = 4 * x + 10;
      s.innerHTML = gambar('dua-sepeda', 40, 0, 200, 60) + teks(258, 24, `biru ${desimal(a)} ribu`, 'style="fill:var(--w-d);text-anchor:start;font-size:13px"') + teks(258, 44, `jingga ${desimal(b)} ribu`, 'style="fill:var(--w-j);text-anchor:start;font-size:13px"') + K.o + K.ruas(6, 2, 'var(--w-d)') + K.ruas(4, 10, 'var(--w-j)') + `<path d="M${K.X(x)} ${K.Y(0)}V${K.Y(50)}" stroke="var(--ink)" stroke-width="1.6" stroke-dasharray="5 4"/>` + K.titik(x, a, 'var(--w-d)', 7) + K.titik(x, b, 'var(--w-j)', 7);
      kata(a === b ? `<b>Sama mahal.</b> Untuk ${desimal(x)} jam, keduanya ${desimal(a)} ribu rupiah. Di titik ini kedua garis berpotongan.` : `Untuk ${desimal(x)} jam, sepeda <b>${a < b ? 'biru' : 'jingga'}</b> lebih murah ${desimal(Math.abs(a - b))} ribu rupiah.`, a === b ? 'ok' : ''); lapor(isi, {x}); };
    segar();
  });
  misi('dua-tarif', {sama: k => k.x === 4, jingga: k => k.x > 4});

  /* ---------- 10. isi tangki: titik awal dan laju; 1 liter = 1 satuan ---------- */
  buat('tandon', isi => {
    const K = kisi({cx: 196, cy: 160, ux: 14, uy: 1, x: [0, 10], y: [0, 120], lx: 2, ly: 40, nx: '', ny: 'liter'}), s = bidang(isi, 196, 'Tangki air di kiri dan grafik isinya di kanan'), k = kendali(isi), gc = geser(k, 'Isi awal', [0, 100, 10, 50], v => v + ' liter', () => segar()), gm = geser(k, 'Perubahan tiap menit', [-15, 15, 5, 5], v => (v > 0 ? '+' : '') + tulis(v) + ' liter', () => segar()), gx = geser(k, 'Waktu', [0, 10, .5, 0], v => desimal(v) + ' menit', () => segar()), kata = kabar(isi);
    const batas = v => Math.max(0, Math.min(120, v));
    const segar = () => { const c = gc.v, m = gm.v, x = gx.v, y = batas(m * x + c), t = m < 0 ? -c / m : m > 0 ? (120 - c) / m : 99, ujung = Math.min(10, t);   // t: saat tangki habis atau penuh
      s.innerHTML = gambar('tandon', 0, 0, 160, 180) + `<rect x="28" y="${160 - y}" width="104" height="${y}" fill="#4f9df0" fill-opacity=".8"/>` + (y > 0 && y < 120 ? `<path d="M28 ${160 - y}H132" stroke="#d6ebff" stroke-width="2.4"/>` : '') + teks(80, Math.min(154, Math.max(60, 180 - y)), `${desimal(y)} liter`, 'style="fill:#fff;font-size:16px;font-weight:800"')
        + K.o + `<path d="M${K.X(0)} ${K.Y(c)}L${K.X(ujung)} ${K.Y(batas(m * ujung + c))}H${K.X(10)}" fill="none" stroke="var(--c)" stroke-width="3.4" stroke-linejoin="round"/>` + K.titik(0, c, 'var(--w-j)', 6) + K.titik(x, y, 'var(--w-s)', 7) + teks(270, 192, 'menit', 'style="font-size:13px;fill:var(--muted)"');
      const pas = x === t; kata(`<b>${garis(m, c)}</b>. ${m < 0 && x >= t ? pas ? 'Tangki habis tepat sekarang.' : 'Tangki sudah habis, jadi rumusnya tidak berlaku lagi.' : m > 0 && x >= t ? pas ? 'Tangki penuh tepat sekarang.' : 'Tangki sudah penuh, jadi rumusnya tidak berlaku lagi.' : `Pada menit ke-${desimal(x)} isinya ${desimal(y)} liter.`}`, pas ? 'ok' : ''); lapor(isi, {c, m, x, y}); };
    segar();
  });
  misi('tandon', {habis: k => k.m < 0 && k.x === 8 && k.m * k.x + k.c === 0, naik: k => k.c === 20 && k.x === 6 && k.y === 80, tetap: k => k.m === 0 && k.c > 0 && k.x === 10});
})();
