/* Alat bab Komposisi Fungsi dan Fungsi Invers. Bendanya render Blender, adegannya di contoh/blender/adegan_m11_fungsi.py.
   Pelajaran 1-6: masukan, sablon, gelombang, patungan, redam, dua-mesin, sambung, tiga-mesin, belanja.
   Pelajaran 7-12: tersembunyi, helm, pembalik, cermin, mendatar, lepas, sandi, isi-daya.
   Warna: biru g atau mesin pertama, jingga f atau mesin kedua, hijau hasilnya, ungu mesin ketiga dan mesin pembalik. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', R = 'var(--w-r)', SAMAR = 'var(--muted)', SALAH = 'var(--bad)';
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); }, kira = v => Math.abs(v - +v.toFixed(2)) < 1e-9 ? '=' : '≈';
  const rupiah = v => (v < 0 ? '−' : '') + 'Rp' + tulis(Math.abs(v) * 1000), kurung = v => v < 0 ? `(${desimal(v)})` : desimal(v);
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, bulat = (x, y, w, r = 6) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  const garis = (d, w, tebal = 2, a = '') => `<path d="${d}" fill="none" stroke="${w}" stroke-width="${tebal}" ${a}/>`;
  // hitungan seperti "f(x) = 2x + 7" dan "30 menit" pindah baris bersama-sama, tidak patah di tengahnya
  const rapat = t => t.replace(/ ([=≈+−×:]) /g, '\u00a0$1\u00a0').replace(/(\d) (km|cm|menit)\b/g, '$1\u00a0$2');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el(`<div class="deret">${T.map(([t]) => `<button type="button" class="btn sm">${t}</button>`).join('')}</div>`); isi.appendChild(d); T.forEach(([, fn], i) => { d.children[i].onclick = fn; }); return [...d.children]; };
  // " + 3x", " − x", atau kosong; lalu ax² + bx + c
  const suku = (k, huruf = '') => k ? (k < 0 ? ' − ' : ' + ') + (Math.abs(k) === 1 && huruf ? '' : desimal(Math.abs(k))) + huruf : '';
  const bentuk = (a, b, c) => { const t = (a ? (a === 1 ? '' : a === -1 ? '−' : desimal(a)) + 'x²' : '') + suku(b, 'x') + suku(c); return a ? t : t.replace(/^ \+ /, '').replace(/^ − /, '−') || '0'; };

  // satu mesin dari mesin.webp (0 biru, 1 jingga, 2 ungu) selebar w, dengan tulisan di layarnya; lubangnya setinggi y + 0,64w
  const mesin = (i, x, y, w, t, uk = 16) => { const k = w / 116; return `<svg x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(96 * k)}" viewBox="${i * 116} 0 116 96"><image href="${GAMBAR}mesin.webp" width="348" height="96"/></svg><text x="${r1(x + w / 2)}" y="${r1(y + 40 * k + uk * .36)}" font-size="${uk}" font-weight="700" text-anchor="middle" fill="#fff">${t}</text>`; };
  const lubang = (y, w) => y + 74 * w / 116, ban = (y, x0 = 4, x1 = 356) => `<rect x="${x0}" y="${r1(y + 14)}" width="${x1 - x0}" height="7" rx="3.5" fill="var(--line-2)"/>`;
  // angka yang berjalan di atas ban, warnanya mengikuti mesin yang mengeluarkannya
  const keping = (x, y, t, w = SAMAR, uk = 15) => { const l = Math.max(30, String(t).length * uk * .56 + 14); return `<rect x="${r1(x - l / 2)}" y="${r1(y - 14)}" width="${r1(l)}" height="28" rx="14" fill="${w}"/><text x="${r1(x)}" y="${r1(y + uk * .36)}" font-size="${uk}" font-weight="700" text-anchor="middle" fill="${w === J ? '#0a0f2c' : 'var(--surface)'}">${t}</text>`; };

  // bidang koordinat: (cx, cy) letak titik asal, ux dan uy panjang satu satuan
  const kisi = ({cx, cy, ux, uy = ux, x: [x0, x1], y: [y0, y1], lx = 1, ly = 1, nx = 'x', ny = 'y', tx = v => tulis(v), ty = v => tulis(v), garis: g = 'var(--line)'}) => {
    const X = a => r1(cx + a * ux), Y = b => r1(cy - b * uy), T = (x, y, t, a = 'middle') => teks(x, y, t, warna(SAMAR, `font-size:13px;font-weight:600;text-anchor:${a}`)); let o = '';
    for(let i = Math.ceil(x0 / lx) * lx; i <= x1 + 1e-9; i += lx) o += `<path d="M${X(i)} ${Y(y0)}V${Y(y1)}" stroke="${g}"/>`;
    for(let j = Math.ceil(y0 / ly) * ly; j <= y1 + 1e-9; j += ly) o += `<path d="M${X(x0)} ${Y(j)}H${X(x1)}" stroke="${g}"/>`;
    const a0 = Math.max(x0, 0), b0 = Math.max(y0, 0); o += `<path d="M${X(x0)} ${Y(b0)}H${X(x1) + 8}M${X(a0)} ${Y(y0)}V${Y(y1) - 8}" stroke="var(--ink)" stroke-width="1.8"/>`; let label = '';
    for(let i = Math.ceil(x0 / lx) * lx; i <= x1 + 1e-9; i += lx) if(i || x0 >= 0) label += T(X(i), Y(b0) + 16, tx(i));
    for(let j = Math.ceil(y0 / ly) * ly; j <= y1 + 1e-9; j += ly) if(j) label += T(X(a0) - 6, Y(j) + 4.5, ty(j), 'end');
    label += T(X(x1) + 8, Y(b0) - 8, nx, 'end') + T(X(a0) + 8, Y(y1) + 3, ny, 'start');
    // kurva y = f(x) untuk x dari p sampai q, dipotong di tepi bidang
    const kurva = (f, w, a = '', p = x0, q = x1) => { let d = ''; for(let i = 0; i <= 160; i++){ const x = p + (q - p) * i / 160; d += (i ? 'L' : 'M') + X(x) + ' ' + r1(Math.max(-400, Math.min(900, cy - f(x) * uy))); } const u = X(x0), v = Y(y1), l = r1(X(x1) - u), t = r1(Y(y0) - v); return `<svg x="${u}" y="${v}" width="${l}" height="${t}" viewBox="${u} ${v} ${l} ${t}"><path d="${d}" fill="none" stroke="${w}" stroke-width="3.2" stroke-linejoin="round" ${a}/></svg>`; };
    return {o, label, X, Y, kurva, titik: (a, b, w, r) => bulat(X(a), Y(b), w, r)};
  };

  /* ---------- 1. masukan yang diterima dan yang ditolak ---------- */
  buat('masukan', isi => {
    const F = [['6/(x − 1)', x => x === 1 ? NaN : 6 / (x - 1), x => `6 : ${kurung(x - 1)}`, 'pembaginya nol'], ['√(x + 4)', x => x < -4 ? NaN : Math.sqrt(x + 4), x => `√${kurung(x + 4)}`, 'bilangan di bawah akarnya negatif'], ['√(6 − 2x)', x => x > 3 ? NaN : Math.sqrt(6 - 2 * x), x => `√${kurung(6 - 2 * x)}`, 'bilangan di bawah akarnya negatif']];
    let n = 0, henti = () => {}; const coba = F.map(() => new Map()), pilih = segmen(isi, 'Pilih mesin', F.map(f => f[0]), i => { henti(); n = i; segar(); }), s = bidang(isi, 186, 'Mesin fungsi dengan satu masukan dan satu keluaran, di atas garis bilangan yang menandai masukan yang diterima dan yang ditolak'), k = kendali(isi), g = geser(k, 'Masukan x', [-6, 10, .5, 5], v => desimal(v), () => { henti(); segar(); }), kata = kabar(isi); s.style.marginTop = '12px';
    deret(isi, ['Coba semua masukan', () => { henti(); henti = gerakkan(2.2, t => { g.v = -6 + Math.round(t / 2.2 * 32) / 2; segar(); }); }]);
    function segar(){
      const [nama, f, hitung, sebab] = F[n], x = g.v, y = f(x), tolak = isNaN(y), X = v => 20 + (v + 6) * 20; coba[n].set(x, !tolak);
      let o = ban(74) + mesin(0, 122, 0, 116, nama, 17) + keping(60, 74, desimal(x)) + garis('M84 74H112M105 68l7 6l-7 6', SAMAR, 2.4) + (tolak ? keping(300, 74, 'Error', SALAH) : keping(300, 74, (kira(y) === '≈' ? '≈ ' : '') + desimal(y), D)) + garis('M246 74H266M259 68l7 6l-7 6', SAMAR, 2.4) + `<path d="M12 140H348" stroke="var(--ink)" stroke-width="1.8"/>`;
      for(let v = -6; v <= 10; v++) o += `<path d="M${X(v)} ${v % 2 ? 137 : 135}v${v % 2 ? 6 : 10}" stroke="var(--ink)"/>` + (v % 2 ? '' : teks(X(v), 168, tulis(v), warna(SAMAR, 'font-size:13px;font-weight:600')));
      for(const [v, ya] of coba[n]) o += ya ? `<circle cx="${X(v)}" cy="140" r="4.6" fill="${H}"/>` : garis(`M${X(v) - 4} 136l8 8m0 -8l-8 8`, SALAH, 2.6);
      s.innerHTML = o + `<path d="M${X(x)} 128l-6 -10h12z" fill="var(--ink)"/>`;
      kata(tolak ? `f(${desimal(x)}) = ${hitung(x)}. Ditolak, karena ${sebab}.` : `f(${desimal(x)}) = ${hitung(x)} ${kira(y)} <b>${desimal(y)}</b>. Diterima.`, tolak ? 'no' : 'ok'); lapor(isi, {n, x, tolak});
    }
    pilih(0); segar();
  });
  misi('masukan', {nol: k => k.n === 0 && k.tolak, kecil: k => k.n === 1 && k.x === -4, besar: k => k.n === 2 && k.x === 3});

  /* ---------- 2. laba usaha sablon, dalam ribuan rupiah: P(x) = 60x dan B(x) = 35x + 300 ---------- */
  buat('sablon', isi => {
    const s = bidang(isi, 344, 'Tiga puluh kaus, grafik pendapatan dan biaya, dan grafik labanya di bawahnya'), k = kendali(isi), g = geser(k, 'Kaus terjual (x)', [0, 30, 1, 10], v => v + ' kaus', segar), angka = hasil(isi, ['Pendapatan P(x), rupiah', 'Biaya B(x), rupiah', rapat('Laba P(x) − B(x), rupiah')]), kata = kabar(isi), lewat = new Set();
    const A = kisi({cx: 48, cy: 196, ux: 9.6, uy: .072, x: [0, 30], y: [0, 1800], lx: 5, ly: 600, nx: '', ny: 'ribu rupiah'}), B = kisi({cx: 48, cy: 290, ux: 9.6, uy: .13, x: [0, 30], y: [-300, 450], lx: 5, ly: 150, nx: '', ny: 'laba', tx: () => '', ty: v => v % 300 ? '' : tulis(v)});
    function segar(){
      const x = g.v, P = 60 * x, C = 35 * x + 300, L = P - C, w = L < 0 ? SALAH : H; lewat.add(x); let o = '';
      for(let i = 0; i < 30; i++) o += gambar('kaus', 12 + 22.6 * (i % 15), i < 15 ? 0 : 20, 21, 18, i < x ? '' : 'opacity=".16"');
      o += A.o + A.kurva(v => 60 * v, D) + A.kurva(v => 35 * v + 300, J) + B.o; for(const v of lewat) o += `<circle cx="${B.X(v)}" cy="${B.Y(25 * v - 300)}" r="3" fill="${25 * v < 300 ? SALAH : H}"/>`;
      o += garis(`M${A.X(x)} ${A.Y(Math.min(P, C))}V${B.Y(L)}`, SAMAR, 1.4, 'stroke-dasharray="4 4"') + A.label + B.label + teks(A.X(24.6), A.Y(1720), 'P(x)', warna(D, 'text-anchor:end')) + teks(A.X(29.6), A.Y(1010), 'B(x)', warna(J, 'text-anchor:end')) + garis(`M${A.X(x)} ${A.Y(C)}V${A.Y(P)}`, w, 7) + A.titik(x, P, D) + A.titik(x, C, J) + garis(`M${B.X(x)} ${B.Y(0)}V${B.Y(L)}`, w, 7) + B.titik(x, L, w, 7);
      s.innerHTML = o; angka(tulis(P * 1000), tulis(C * 1000), tulis(L * 1000)); kata(L < 0 ? `Masih rugi ${rupiah(-L)}. Pendapatannya di bawah biaya.` : L ? `Untung ${rupiah(L)}.` : 'Pas balik modal. Kedua garis berpotongan, dan labanya nol.', L < 0 ? 'no' : 'ok'); lapor(isi, {x, L});
    }
    segar();
  });
  misi('sablon', {impas: k => k.L === 0, rugi: k => k.L === -100, untung: k => k.L === 250});

  /* ---------- 2b dan 3b. dua grafik terhadap waktu yang dijumlahkan atau dikalikan ---------- */
  const alur = (f, x0, x1, y, skala, w, a = '') => { let d = ''; for(let i = 0; i <= 200; i++) d += (i ? 'L' : 'M') + r1(x0 + (x1 - x0) * i / 200) + ' ' + r1(y - skala * f(i / 200)); return garis(d, w, 3, 'stroke-linejoin="round" ' + a); };
  buat('gelombang', isi => {
    const s = bidang(isi, 250, 'Gelombang bunyi dari dua pengeras suara, dan jumlahnya di bawahnya'), k = kendali(isi), p = geser(k, 'Geser gelombang jingga', [0, 1, .125, .25], v => desimal(v, 3) + ' gelombang', segar), t = geser(k, 'Waktu yang dibaca', [0, 24, 1, 5], v => 'saat ke-' + v, segar), angka = hasil(isi, ['Gelombang biru', 'Gelombang jingga', 'Jumlahnya']), kata = kabar(isi);
    const X0 = 62, X1 = 352, sin = (v, geseran) => { const h = Math.sin(2 * Math.PI * (3 * v - geseran)); return Math.abs(h) < 1e-9 ? 0 : h; }, baris = y => garis(`M${X0} ${y}H${X1}`, 'var(--line-2)', 1.4);
    function segar(){
      const q = p.v, u = t.v / 24, x = X0 + (X1 - X0) * u, a = sin(u, 0), b = sin(u, q), c = a + b, kuat = Math.abs(2 * Math.cos(Math.PI * q)); let o = `<svg x="4" y="6" width="44" height="52" viewBox="0 0 44 52">${gambar('pengeras', 0, 0, 88, 52)}</svg><svg x="4" y="72" width="44" height="52" viewBox="44 0 44 52">${gambar('pengeras', 0, 0, 88, 52)}</svg>`;
      o += baris(32) + baris(98) + baris(190) + alur(v => sin(v, 0), X0, X1, 32, 22, D) + alur(v => sin(v, q), X0, X1, 98, 22, J) + alur(v => sin(v, 0) + sin(v, q), X0, X1, 190, 22, H) + garis(`M${r1(x)} 4V244`, SAMAR, 1.4, 'stroke-dasharray="4 4"') + teks(26, 195, 'jumlah', warna(H));
      s.innerHTML = o + [[32, a, D], [98, b, J], [190, c, H]].map(([y, h, w]) => garis(`M${r1(x)} ${y}V${r1(y - 22 * h)}`, w, 5) + bulat(x, y - 22 * h, w)).join(''); const satu = v => desimal(v, 1); angka(satu(a), satu(b), satu(c));
      kata(kuat > 1.99 ? 'Puncak bertemu puncak. Jumlahnya dua kali lebih tinggi, jadi bunyinya paling keras.' : kuat < .01 ? 'Puncak bertemu lembah. Jumlahnya selalu nol, jadi bunyinya hilang.' : `Di garis putus-putus: ${satu(a)} + ${b < 0 ? `(${satu(b)})` : satu(b)} ${Math.abs(c - (+a.toFixed(1) + +b.toFixed(1))) < .01 ? '=' : '≈'} ${satu(c)}.`, kuat > 1.99 || kuat < .01 ? 'ok' : ''); lapor(isi, {q});
    }
    segar();
  });
  misi('gelombang', {keras: k => k.q === 0 || k.q === 1, senyap: k => k.q === .5});

  /* ---------- 3. patungan sewa bus: T(n) = 1.200 + 25n, dalam ribuan rupiah; kursinya di denah-bus.webp ---------- */
  buat('patungan', isi => {
    const s = bidang(isi, 262, 'Denah bus berisi empat puluh kursi, dan grafik biaya per orang terhadap jumlah peserta'), k = kendali(isi), g = geser(k, 'Peserta (n)', [0, 40, 1, 10], v => v + ' orang', segar), angka = hasil(isi, ['Seluruhnya T(n), rupiah', rapat('Per orang T(n) : n, rupiah')]), kata = kabar(isi), BAJU = ['#d9493a', '#2f62d9', '#f0b429', '#37a06b', '#8a5fd6'];
    const A = kisi({cx: 44, cy: 240, ux: 7.5, uy: .4, x: [0, 40], y: [0, 300], lx: 5, ly: 100, nx: '', ny: ''});
    function segar(){
      const n = g.v, T = 1200 + 25 * n, u = T / n; let o = gambar('denah-bus', 0, 0, 360, 96);
      for(let i = 0; i < n; i++){ const x = 66 + 28 * (i >> 2), y = [19, 37, 61, 79][i % 4]; o += `<ellipse cx="${x + 1}" cy="${y}" rx="5.5" ry="7.6" fill="${BAJU[(i * 7 + (i >> 2)) % 5]}"/><circle cx="${x}" cy="${y}" r="4.6" fill="#2a1d18"/>`; }
      o += A.o + A.label + teks(A.X(40), A.Y(300) + 3, 'ribu rupiah per orang', warna(SAMAR, 'text-anchor:end;font-size:13px;font-weight:600')) + garis(`M44 ${A.Y(25)}H344`, J, 2, 'stroke-dasharray="6 5"') + A.kurva(v => 1200 / v + 25, D, '', 3, 40);
      const tampak = n && u <= 300; if(tampak) o += garis(`M${A.X(n)} ${A.Y(0)}V${A.Y(u)}H${A.X(0)}`, SAMAR, 1.4, 'stroke-dasharray="4 4"');
      s.innerHTML = o + teks(A.X(2), A.Y(25) - 7, 'tiket masuk 25', warna(J, 'text-anchor:start;font-size:13px')) + (tampak ? A.titik(n, u, H, 7) : '');
      const pas = Number.isInteger(u); angka(tulis(T * 1000), n ? (pas ? '' : '≈ ') + tulis(Math.round(u) * 1000) : 'tidak ada'); kata(!n ? 'Rp1.200.000 : 0 tidak punya hasil. Jadi n = 0 harus dikeluarkan dari domainnya.' : u > 300 ? 'Titiknya di luar gambar. Tambah pesertanya.' : `${rupiah(T)} : ${n} ${pas ? '=' : '≈'} <b>${rupiah(Math.round(u))}</b> per orang.`, n ? '' : 'no'); lapor(isi, {n});
    }
    segar();
  });
  misi('patungan', {seratus: k => k.n === 16, kosong: k => k.n === 0, enamlima: k => k.n === 30});

  buat('redam', isi => {
    const s = bidang(isi, 268, 'Getaran, amplop yang menyusut, dan hasil kalinya'), k = kendali(isi), p = geser(k, 'Kekuatan peredam (k)', [0, 2, .5, .5], v => desimal(v), segar), t = geser(k, 'Waktu yang dibaca', [0, 4, .5, .5], v => desimal(v) + ' detik', segar), angka = hasil(isi, ['Getaran s(t)', 'Amplop a(t)', rapat('Goyangan a(t) × s(t)')]), kata = kabar(isi), X0 = 70, X1 = 346;
    function segar(){
      const q = p.v, u = t.v, x = X0 + (X1 - X0) * u / 4, S = v => Math.cos(2 * Math.PI * v), A = v => 4 * 2 ** (-q * v), a = S(u), b = A(u), c = a * b; let o = '';
      for(const [y, nama, w] of [[30, 's(t)', D], [120, 'a(t)', J], [198, 'a(t) × s(t)', H]]) o += garis(`M${X0} ${y}H${X1}`, 'var(--line-2)', 1.4) + (w === H ? teks(X0 - 6, y - 6, 'a(t)', warna(J, 'text-anchor:end')) + teks(X0 - 6, y + 12, '× s(t)', warna(D, 'text-anchor:end')) : teks(X0 - 6, y + (w === J ? -10 : 5), nama, warna(w, 'text-anchor:end')));
      for(let i = 0; i <= 4; i++) o += teks(X0 + (X1 - X0) * i / 4, 262, i, warna(SAMAR, 'font-size:13px;font-weight:600'));
      o += teks(X0 - 14, 262, 'detik', warna(SAMAR, 'text-anchor:end;font-size:13px;font-weight:600'));
      o += alur(v => S(4 * v), X0, X1, 30, 20, D) + alur(v => A(4 * v), X0, X1, 120, 11, J) + alur(v => A(4 * v), X0, X1, 198, 11, J, 'stroke-dasharray="5 5" stroke-opacity=".8"') + alur(v => -A(4 * v), X0, X1, 198, 11, J, 'stroke-dasharray="5 5" stroke-opacity=".8"') + alur(v => A(4 * v) * S(4 * v), X0, X1, 198, 11, H) + garis(`M${r1(x)} 6V246`, SAMAR, 1.4, 'stroke-dasharray="4 4"');
      s.innerHTML = o + bulat(x, 30 - 20 * a, D) + bulat(x, 120 - 11 * b, J) + bulat(x, 198 - 11 * c, H); angka(desimal(a), desimal(b) + ' cm', desimal(c) + ' cm'); const bb = kira(b) === '≈' ? '≈' : '=';
      kata(`Di detik ke-${desimal(u)}: ${desimal(b)} × ${kurung(Math.round(a))} ${bb} <b>${desimal(c)} cm</b>.` + (q ? '' : ' Tanpa peredam, amplopnya tetap 4 cm dan goyangannya tidak pernah habis.')); lapor(isi, {q, u});
    }
    segar();
  });
  misi('redam', {tanpa: k => k.q === 0, satu: k => k.q === 1 && k.u === 2});

  /* ---------- 4. dua mesin berurutan ---------- */
  buat('dua-mesin', isi => {
    // [f, g]: nama di layar dan rumusnya
    const S = [[['2x', x => 2 * x], ['x + 5', x => x + 5]], [['x²', x => x * x], ['x + 3', x => x + 3]]];
    let n = 0, tukar = false, henti = () => {}; const pilih = segmen(isi, 'Pilih pasangan mesin', ['f(x) = 2x', 'f(x) = x²'], i => { henti(); n = i; segar(); }), s = bidang(isi, 100, 'Dua mesin di satu ban berjalan. Keluaran mesin pertama masuk ke mesin kedua.'), k = kendali(isi), g = geser(k, 'Masukan x', [-5, 8, 1, 1], v => tulis(v), () => { henti(); segar(); }), angka = hasil(isi, ['g dulu: f(g(x))', 'f dulu: g(f(x))']), kata = kabar(isi); s.style.marginTop = '12px'; k.style.marginTop = '6px';
    deret(isi, ['Tukar urutannya', () => { henti(); tukar = !tukar; segar(); }], ['Jalankan pelan-pelan', () => { henti(); henti = gerakkan(3, t => gambarkan(t / 3), () => segar()); }]);
    const W = 108, urut = () => tukar ? [0, 1] : [1, 0];
    function gambarkan(p){
      const [a, b] = urut(), x = g.v, m = S[n][a][1](x), y = S[n][b][1](m), c = w => w ? J : D, T = lubang(0, W), nama = i => (i ? 'g' : 'f'), warnaMesin = i => i ? 0 : 1, tepi = i => i ? D : J;
      const alat = mesin(warnaMesin(a), 40, 0, W, S[n][a][0], 17) + mesin(warnaMesin(b), 206, 0, W, S[n][b][0], 17);
      if(p == null) s.innerHTML = ban(T) + alat + keping(20, T, tulis(x)) + keping(177, T, tulis(m), tepi(a)) + keping(338, T, tulis(y), tepi(b));
      else{ const X = 20 + 318 * p; s.innerHTML = ban(T) + (X < 94 ? keping(X, T, tulis(x)) : X < 260 ? keping(X, T, tulis(m), tepi(a)) : keping(X, T, tulis(y), tepi(b))) + alat; }
      return [nama(a), nama(b), m, y];
    }
    function segar(){
      const [a, b, m, y] = gambarkan(), x = g.v, F = S[n][0][1], G = S[n][1][1], fg = F(G(x)), gf = G(F(x)); angka(tulis(fg), tulis(gf));
      kata(`${a}(${tulis(x)}) = ${tulis(m)}, lalu ${b}(${tulis(m)}) = <b>${tulis(y)}</b>. ` + (fg === gf ? 'Kali ini kedua urutan hasilnya sama.' : ''), fg === gf ? 'ok' : ''); lapor(isi, {n, tukar, y, sama: fg === gf});
    }
    pilih(0); segar();
  });
  misi('dua-mesin', {enambelas: k => k.n === 0 && k.y === 16, tujuh: k => k.n === 1 && k.y === 7, sama: k => k.n === 1 && k.sama});

  /* ---------- 5. keluaran g harus diterima f(x) = √x ---------- */
  buat('sambung', isi => {
    const G = [['x² + 1', x => x * x + 1], ['3x − 6', x => 3 * x - 6], ['−x² − 2', x => -x * x - 2]]; let n = 1; const coba = G.map(() => new Map()), pilih = segmen(isi, 'Pilih g(x)', G.map(g => g[0]), i => { n = i; segar(); }), s = bidang(isi, 232, 'Tiga garis bilangan: masukan x, keluaran g, dan keluaran f. Keluaran g yang negatif ditolak f.'), k = kendali(isi), g = geser(k, 'Masukan x', [-4, 4, .5, -1], v => desimal(v), segar), kata = kabar(isi); s.style.marginTop = '12px';
    function segar(){
      const x = g.v, m = G[n][1](x), ya = m >= 0, X = v => 160 + 34 * v, M = v => 160 + 7.6 * v, Y = v => 24 + 60 * v; coba[n].set(x, ya);
      let angka = ''; const sumbu = (y, dari, sampai, L, langkah, label, turun = 20) => { let o = `<path d="M${L(dari) - 8} ${y}H${L(sampai) + 8}" stroke="var(--ink)" stroke-width="1.8"/>`; for(let v = dari; v <= sampai; v += langkah) o += `<path d="M${r1(L(v))} ${y - 4}v8" stroke="var(--ink)"/>`, angka += label(v) ? teks(L(v), y + turun, tulis(v), warna(SAMAR, 'font-size:13px;font-weight:600')) : ''; return o; };
      let o = `<rect x="${M(-19)}" y="104" width="${19 * 7.6}" height="22" fill="${SALAH}" opacity=".16"/><rect x="${M(0)}" y="104" width="${19 * 7.6}" height="22" fill="${H}" opacity=".22"/>` + sumbu(28, -4, 4, X, 1, () => 1, -12) + sumbu(115, -18, 18, M, 3, v => v % 6 === 0) + sumbu(206, 0, 4.5, Y, .5, v => Number.isInteger(v));
      for(const [v, b] of coba[n]) o += b ? `<circle cx="${r1(X(v))}" cy="28" r="4.6" fill="${H}"/>` : garis(`M${r1(X(v)) - 4} 24l8 8m0 -8l-8 8`, SALAH, 2.6);
      o += teks(314, 33, 'x', warna(SAMAR, 'text-anchor:start')) + teks(314, 120, 'g(x)', warna(D, 'text-anchor:start')) + teks(359, 97, 'diterima f', warna(H, 'text-anchor:end;font-size:13px')) + teks(314, 211, 'f(g(x))', warna(J, 'text-anchor:start'));
      o += Alat.panahTepi(X(x), 36, M(m) + (X(x) - M(m)) * .06, 102, D, 3.4) + (ya ? Alat.panahTepi(M(m), 123, Y(Math.sqrt(m)) + (M(m) - Y(Math.sqrt(m))) * .06, 195, J, 3.4) : '') + angka + bulat(X(x), 28, 'var(--ink)', 6.5);
      if(ya) o += bulat(M(m), 115, D, 6.5) + bulat(Y(Math.sqrt(m)), 206, J, 6.5); else o += bulat(M(m), 115, SALAH, 8) + garis(`M${r1(M(m)) - 3.4} 111.6l6.8 6.8m0 -6.8l-6.8 6.8`, '#fff', 2.2);
      s.innerHTML = o; const h = Math.sqrt(m); kata(ya ? `g(${desimal(x)}) = ${desimal(m)}, lalu f(${desimal(m)}) = √${desimal(m)} ${kira(h)} <b>${desimal(h)}</b>.` : `g(${desimal(x)}) = ${desimal(m)}. Mesin f menolaknya, karena √${kurung(m)} tidak ada.`, ya ? 'ok' : 'no'); lapor(isi, {n, x, banyak: coba[n].size});
    }
    pilih(1); segar();
  });
  misi('sambung', {batas: k => k.n === 1 && k.x === 2, semua: k => k.n === 0 && k.banyak >= 5, buntu: k => k.n === 2 && k.banyak >= 5});

  /* ---------- 6. tiga mesin: urutannya berpengaruh, pengelompokannya tidak ---------- */
  const sisip = (p, q) => { let h = [0], k = [1]; for(const c of p){ k.forEach((v, i) => { h[i] = (h[i] || 0) + c * v; }); const b = Array(k.length + q.length - 1).fill(0); k.forEach((v, i) => q.forEach((w, j) => { b[i + j] += v * w; })); k = b; } return h; };   // p(q(x)); [c, b, a] berarti c + bx + ax²
  const suku2 = p => bentuk(p[2] || 0, p[1] || 0, p[0] || 0);
  buat('tiga-mesin', isi => {
    const M = [['2x', [0, 2]], ['x + 3', [3, 1]], ['x²', [0, 0, 1]]]; let urut = [1, 2, 0], kelompok = 0, dilihat = {}; const pilih = segmen(isi, 'Cara mengelompokkan', ['Tanpa kurung', '(1 2) 3', '1 (2 3)'], i => { kelompok = i; segar(); }), s = bidang(isi, 116, 'Tiga mesin di satu ban berjalan. Masukannya selalu 2.'), kata = kabar(isi), W = 82; s.style.marginTop = '12px';
    const tukar = (i, j) => () => { [urut[i], urut[j]] = [urut[j], urut[i]]; segar(); }; deret(isi, ['Tukar mesin 1 dan 2', tukar(0, 1)], ['Tukar mesin 2 dan 3', tukar(1, 2)]);
    function segar(){
      const P = urut.map(i => M[i][1]), nilai = (p, x) => p.reduce((a, c, i) => a + c * x ** i, 0), a = nilai(P[0], 2), b = nilai(P[1], a), c = nilai(P[2], b), y0 = 36, T = lubang(y0, W), warnaMesin = [D, J, R], XM = [32, 139, 246], kunci = urut.join('');
      const semua = sisip(P[2], sisip(P[1], P[0])), depan = sisip(P[1], P[0]), belakang = sisip(P[2], P[1]); (dilihat[kunci] = dilihat[kunci] || new Set()).add(kelompok);
      const kurungan = (x0, x1, p) => `<path d="M${x0} 32V24H${x1}V32" fill="none" stroke="${H}" stroke-width="2.4"/>` + teks((x0 + x1) / 2, 16, suku2(p), warna(H, 'font-size:15px'));
      s.innerHTML = ban(T) + urut.map((i, j) => mesin(i, XM[j], y0, W, M[i][0], 14)).join('') + keping(15, T, '2', SAMAR, 14) + keping(126, T, tulis(a), warnaMesin[urut[0]], 14) + keping(233, T, tulis(b), warnaMesin[urut[1]], 14) + keping(Math.min(344, 355 - 4.2 * tulis(c).length), T, tulis(c), warnaMesin[urut[2]], 14) + (kelompok === 1 ? kurungan(36, 217, depan) : kelompok === 2 ? kurungan(143, 324, belakang) : '');
      const bagian = p => suku2(p); kata((kelompok ? `Kurungnya di mesin ${kelompok} dan ${kelompok + 1}: gabungan keduanya mengubah x menjadi ${bagian(kelompok === 1 ? depan : belakang)}. ` : '') + `Ketiganya bersama-sama mengubah x menjadi <b>${bagian(semua)}</b>, jadi 2 menjadi <b>${tulis(c)}</b>.`); lapor(isi, {c, kurung: dilihat[kunci].has(1) && dilihat[kunci].has(2)});
    }
    pilih(0); segar();
  });
  misi('tiga-mesin', {empatsembilan: k => k.c === 49, seratus: k => k.c === 100, sebelas: k => k.c === 11, kurung: k => k.kurung});

  /* ---------- 6b. diskon 15% dan potongan Rp40.000, dalam ribuan rupiah ---------- */
  buat('belanja', isi => {
    const s = bidang(isi, 172, 'Dua jalur belanja: diskon dulu lalu potongan, dan potongan dulu lalu diskon'), k = kendali(isi), g = geser(k, 'Harga awal', [100, 500, 20, 300], v => rupiah(v), segar), kata = kabar(isi), coba = new Set(), W = 84, rb = v => tulis(v) + ' rb';
    function segar(){
      const x = g.v, a = Math.round(x * 85) / 100, b = a - 40, c = x - 40, d = Math.round(c * 85) / 100; coba.add(x);
      const jalur = (y, m1, t1, m2, t2, tengah, akhir) => { const T = lubang(y, W); return ban(T) + mesin(m1, 60, y, W, t1, 14) + mesin(m2, 206, y, W, t2, 14) + keping(30, T, rb(x), SAMAR, 14) + keping(175, T, rb(tengah), m1 ? J : D, 14) + keping(326, T, rb(akhir), m2 ? J : D, 14); };
      s.innerHTML = jalur(4, 0, '− 15%', 1, '− 40 rb', a, b) + jalur(94, 1, '− 40 rb', 0, '− 15%', c, d);
      kata(`Diskon dulu: ${rupiah(b)}. Potongan dulu: ${rupiah(d)}. Selisihnya <b>${rupiah(d - b)}</b>.`); lapor(isi, {x, banyak: coba.size});
    }
    segar();
  });
  misi('belanja', {pas: k => k.x === 200, tiga: k => k.banyak >= 3});

  /* ---------- 7. satu mesin tertutup ---------- */
  buat('tersembunyi', isi => {
    // depan: f(x) = 2x − 5 dan f(g(x)) = 8x + 1. belakang: g(x) = x − 3 dan f(g(x)) = 2x + 1
    const S = [[4, 3], [2, 7]]; let n = 0; const pilih = segmen(isi, 'Pilih mesin yang tertutup', ['Mesin g tertutup', 'Mesin f tertutup'], i => { n = i; a.v = 1; b.v = 0; segar(); }), s = bidang(isi, 196, 'Dua mesin, satu di antaranya tertutup. Di bawahnya tiga percobaan.'), k = kendali(isi), a = geser(k, 'Pengali tebakanmu', [-3, 5, 1, 1], v => tulis(v), segar), b = geser(k, 'Penambah tebakanmu', [-9, 9, 1, 0], v => tulis(v), segar), kata = kabar(isi), W = 108; s.style.marginTop = '12px';
    function segar(){
      const p = a.v, q = b.v, T = lubang(0, W), tebak = bentuk(0, p, q), akhir = x => n ? p * (x - 3) + q : 2 * (p * x + q) - 5, benar = x => n ? 2 * x + 1 : 8 * x + 1, pas = p === S[n][0] && q === S[n][1];
      let o = ban(T) + mesin(n ? 0 : 2, 33, 0, W, n ? 'x − 3' : tebak, 17) + mesin(n ? 2 : 1, 192, 0, W, n ? tebak : '2x − 5', 17) + keping(17, T, 'x') + keping(166, T, n ? 'x − 3' : '?', n ? D : R, 14) + keping(329, T, n ? '2x + 1' : '8x + 1', n ? R : J, 13);
      [0, 1, 2].forEach((x, i) => { const X = 62 + 118 * i, ya = akhir(x) === benar(x); o += `<rect x="${X - 54}" y="108" width="108" height="84" rx="12" fill="var(--surface-2)" ${ya ? `stroke="${H}" stroke-width="2.4"` : ''}/>` + `<text x="${X}" y="126" font-size="13" font-weight="600" text-anchor="middle" fill="${SAMAR}">masukan ${x}</text><text x="${X}" y="156" font-size="24" font-weight="800" text-anchor="middle" fill="${ya ? H : 'var(--ink)'}">${tulis(akhir(x))}</text><text x="${X}" y="180" font-size="13" font-weight="600" text-anchor="middle" fill="${SAMAR}">seharusnya ${tulis(benar(x))}</text>`; });
      s.innerHTML = o; kata(pas ? `Ketemu. Mesin yang tertutup adalah <b>${n ? 'f' : 'g'}(x) = ${tebak}</b>.` : n ? 'Mesin depan mengirim −3, −2, dan −1. Mesin tertutup mengubahnya menjadi 1, 3, dan 5.' : 'Mundur dari keluarannya: tambah 5, lalu bagi 2. Itulah angka yang keluar dari mesin tertutup.', pas ? 'ok' : ''); lapor(isi, {n, pas});
    }
    pilih(0); segar();
  });
  misi('tersembunyi', {depan: k => k.n === 0 && k.pas, belakang: k => k.n === 1 && k.pas});

  /* ---------- 8. empat helm dan petaknya ---------- */
  buat('helm', isi => {
    const NAMA = ['merah', 'biru', 'kuning', 'hijau'], W = ['#d9493a', '#2f62d9', '#c98a00', '#2c8a57']; let m = 4, ke = [1, 2, 4, 2]; const pilih = segmen(isi, 'Banyaknya petak', ['3 petak', '4 petak', '5 petak'], i => { m = i + 3; ke = ke.map(v => Math.min(v, m)); segar(); }), s = bidang(isi, 236, 'Empat helm di kiri dan petak bernomor di kanan, dihubungkan anak panah'), angka = hasil(isi, ['Satu-satu', 'Pada', 'Bisa dibalik']), kata = kabar(isi); s.style.cssText = 'margin-top:12px;overflow:visible'; s.setAttribute('role', 'group');
    const Y = i => 30 + 58 * i, P = j => 118 + (j - (m + 1) / 2) * (m === 3 ? 66 : m === 4 ? 56 : 46);
    function segar(fokus = -1){
      const isiPetak = Array.from({length: m}, (_, j) => ke.filter(v => v === j + 1).length), satu = isiPetak.every(v => v < 2), pada = isiPetak.every(v => v > 0); let o = '';
      for(let j = 1; j <= m; j++){ const n = isiPetak[j - 1], w = n > 1 ? SALAH : n ? 'var(--line-2)' : SAMAR; o += `<rect x="284" y="${r1(P(j) - 18)}" width="62" height="36" rx="9" fill="var(--surface-2)" stroke="${w}" stroke-width="${n > 1 ? 2.6 : 1.8}" ${n ? '' : 'stroke-dasharray="5 4"'}/><text x="315" y="${r1(P(j) + 6)}" font-size="17" font-weight="800" text-anchor="middle" fill="var(--ink)">${j}</text>`; }
      ke.forEach((j, i) => { const sama = ke.slice(0, i).filter(v => v === j).length, y = P(j) + (isiPetak[j - 1] > 1 ? (sama - (isiPetak[j - 1] - 1) / 2) * 9 : 0); o += Alat.panah(76, Y(i), 280, y, W[i], 3.4); });
      ke.forEach((j, i) => { o += `<g role="button" tabindex="0" data-i="${i}" aria-label="Helm ${NAMA[i]} di petak ${j}. Tekan untuk memindahkannya." style="cursor:pointer"><rect x="4" y="${Y(i) - 27}" width="72" height="54" rx="12" fill="var(--surface-2)"/><svg x="8" y="${Y(i) - 26}" width="64" height="52" viewBox="${64 * i} 0 64 52">${gambar('helm', 0, 0, 256, 52)}</svg></g>`; });
      s.innerHTML = o; s.querySelectorAll('[data-i]').forEach(e => { const pindah = () => { const i = +e.dataset.i; ke[i] = ke[i] % m + 1; segar(i); }; e.onclick = pindah; e.onkeydown = v => { if(v.key === 'Enter' || v.key === ' '){ v.preventDefault(); pindah(); } }; }); if(fokus >= 0) s.querySelector(`[data-i="${fokus}"]`).focus({preventScroll: true});
      const ganda = isiPetak.findIndex(v => v > 1) + 1, kosong = isiPetak.flatMap((v, j) => v ? [] : j + 1); angka(satu ? 'ya' : 'tidak', pada ? 'ya' : 'tidak', satu && pada ? 'ya' : 'tidak');
      kata(satu && pada ? 'Setiap petak berisi tepat satu helm. Dari nomornya, helmnya langsung ketahuan.' : (ganda ? `Petak ${ganda} berisi ${isiPetak[ganda - 1]} helm. ` : '') + (kosong.length ? `Petak ${kosong.join(', ').replace(/, (\d)$/, ' dan $1')} kosong.` : ''), satu && pada ? 'ok' : ''); lapor(isi, {satu, pada});
    }
    pilih(1); segar();
  });
  misi('helm', {satu: k => k.satu && !k.pada, pada: k => k.pada && !k.satu, dua: k => k.satu && k.pada});

  /* ---------- 9 dan 11. dua baris: mesin ke kanan, lalu mesin pembalik ke kiri ---------- */
  const jauh = v => Math.abs(v) >= 1000;   // tidak muat di kepingnya, misalnya x³ dipangkatkan tiga lagi
  const duaBaris = (s, [a, b], [c, d], x) => {   // a, b mesin atas; c, d mesin bawah dari kanan ke kiri: [warna, tulisan, fungsi, nama]
    const W = 86, y1 = 0, y2 = 92, T1 = lubang(y1, W), T2 = lubang(y2, W), m = a[2](x), y = b[2](m), p = c[2](y), q = d[2](p), t = v => desimal(v), w = i => [D, J, R][i], pas = Math.abs(q - x) < 1e-9;
    const alat = ([i, tulisan,, nama], x0, y0) => mesin(i, x0, y0, W, tulisan, 15) + (nama ? teks(x0 - 1, y0 + 28, nama, warna(w(i), 'font-size:17px;text-anchor:end')) : ''); s.innerHTML = ban(T1) + ban(T2) + alat(a, 46, y1) + alat(b, 206, y1) + alat(d, 46, y2) + alat(c, 206, y2) + keping(22, T1, t(x)) + keping(169, T1, t(m), w(a[0]), 14) + keping(328, T1, t(y), w(b[0]), 14) + keping(328, T2, t(y), w(b[0]), 14) + keping(169, T2, t(p), w(c[0]), 14) + keping(22, T2, jauh(q) ? 'jauh' : t(q), pas ? H : SALAH, 14) + Alat.panah(328, T1 + 24, 328, T2 - 17, SAMAR, 3) + teks(318, T1 + 37, 'balik', warna(SAMAR, 'font-size:13px;font-weight:600;text-anchor:end'));
    return {m, y, p, q, pas};
  };
  buat('pembalik', isi => {
    const O = {t2: ['+ 2', x => x + 2], k2: ['− 2', x => x - 2], l5: ['× 5', x => 5 * x], b5: [': 5', x => x / 5], t4: ['+ 4', x => x + 4], k4: ['− 4', x => x - 4], l3: ['× 3', x => 3 * x], b3: [': 3', x => x / 3], t1: ['+ 1', x => x + 1], k1: ['− 1', x => x - 1], p3: ['pangkat 3', x => x ** 3], a3: ['akar 3', x => Math.cbrt(x)]};
    const S = [['5x + 2', 'l5', 't2', ['t2', 'k2', 'l5', 'b5']], ['(x − 4) : 3', 'k4', 'b3', ['t4', 'k4', 'l3', 'b3']], ['x³ − 1', 'p3', 'k1', ['t1', 'k1', 'p3', 'a3']]], LAWAN = {t2: 'k2', k2: 't2', l5: 'b5', b5: 'l5', t4: 'k4', k4: 't4', l3: 'b3', b3: 'l3', t1: 'k1', k1: 't1', p3: 'a3', a3: 'p3'};
    let n = 0, u = [0, 2]; const pilih = segmen(isi, 'Pilih fungsi', S.map(f => f[0]), i => { n = i; u = [0, 2]; pasang(); segar(); }), s = bidang(isi, 172, 'Baris atas: x melewati dua mesin menjadi y. Baris bawah: y melewati dua mesin pembalik.'), k = kendali(isi), g = geser(k, 'Masukan x', [-2, 4, 1, 1], v => tulis(v), segar), wadah = el('<div style="display:grid;gap:8px;margin-top:12px"></div>'), kata = kabar(isi); s.style.marginTop = '12px'; isi.insertBefore(wadah, isi.lastChild);
    function pasang(){ wadah.innerHTML = ''; ['Pembalik pertama', 'Pembalik kedua'].forEach((t, i) => { const d = el(`<div style="display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;font-weight:600;font-size:15px"><span style="min-width:132px">${t}</span></div>`); wadah.appendChild(d); segmen(d, t, S[n][3].map(o => O[o][0]), j => { u[i] = j; segar(); })(u[i]); }); }
    function segar(){
      const [, a, b, P] = S[n], c = P[u[0]], d = P[u[1]], benar = c === LAWAN[b] && d === LAWAN[a], layar = (i, k) => [i, k === 'p3' ? 'x³' : O[k][0], O[k][1]], h = duaBaris(s, [layar(0, a), layar(1, b)], [layar(2, c), layar(2, d)], g.v);
      kata(benar ? `Berhasil. ${tulis(g.v)} kembali menjadi ${tulis(g.v)}, untuk masukan apa pun.` : h.pas ? 'Kembali untuk masukan ini saja. Coba masukan lain.' : `${tulis(g.v)} berubah menjadi ${desimal(h.y)}, tetapi kembalinya ${jauh(h.q) ? 'jauh sekali dari ' + tulis(g.v) : desimal(h.q)}. Apa yang terakhir dilakukan mesin atas?`, benar ? 'ok' : ''); lapor(isi, {n, benar});
    }
    pilih(0); pasang(); segar();
  });
  misi('pembalik', {satu: k => k.n === 0 && k.benar, dua: k => k.n === 1 && k.benar, tiga: k => k.n === 2 && k.benar});

  /* ---------- 10. cermin y = x ---------- */
  buat('cermin', isi => {
    const C = [['2x − 4', x => 2 * x - 4, x => x / 2 + 2, [0, 6, .5, 1]], ['x², x ≥ 0', x => x * x, Math.sqrt, [0, 2.5, .5, .5]], ['2 pangkat x', x => 2 ** x, Math.log2, [-3, 3, .5, -1]]]; let n = 0; const jejak = C.map(() => []), pilih = segmen(isi, 'Pilih kurva', C.map(c => c[0]), i => { n = i; const [a, b, c, d] = C[i][3]; Object.assign(g.r, {min: a, max: b, step: c}); g.v = d; segar(); }), s = bidang(isi, 338, 'Kurva f, garis y sama dengan x, dan bayangan titiknya'), k = kendali(isi), g = geser(k, 'Geser titiknya', [0, 6, .5, 1], v => 'x = ' + desimal(v), segar), angka = hasil(isi, ['Titik pada f', 'Bayangannya']), kata = kabar(isi); s.style.marginTop = '12px'; isi.querySelectorAll('.angka b').forEach(b => { b.style.cssText = 'font-size:18px;white-space:nowrap'; });
    const A = kisi({cx: 122, cy: 220, ux: 26, x: [-4, 8], y: [-4, 8], lx: 2, ly: 2});
    function segar(){
      const x = g.v, y = C[n][1](x), L = jejak[n]; L.push(x); const p = Math.min(...L), q = Math.max(...L), tetap = Math.abs(x - y) < 1e-9, t = v => (kira(v) === '≈' ? '≈ ' : '') + desimal(v); let d = ''; for(let i = 0; i <= 80; i++){ const v = p + (q - p) * i / 80, w = C[n][1](v); d += (i ? 'L' : 'M') + A.X(w) + ' ' + A.Y(v); }
      s.innerHTML = A.o + garis(`M${A.X(-4)} ${A.Y(-4)}L${A.X(8)} ${A.Y(8)}`, SAMAR, 2, 'stroke-dasharray="7 6"') + A.label + teks(A.X(-3.9), A.Y(-2.4), 'y = x', warna(SAMAR, 'text-anchor:start;font-size:13px')) + A.kurva(C[n][1], D, '', n === 1 ? 0 : -4, 8) + (p < q ? garis(d, J, 3.2, 'stroke-linejoin="round" stroke-linecap="round"') : '') + garis(`M${A.X(x)} ${A.Y(y)}L${A.X(y)} ${A.Y(x)}`, SAMAR, 1.6, 'stroke-dasharray="4 4"') + A.titik(y, x, J, 7) + A.titik(x, y, D, 7);
      angka(`(${desimal(x)}; ${desimal(y)})`, `(${desimal(y)}; ${desimal(x)})`); kata(tetap ? 'Titiknya tepat di garis cermin, jadi tidak berpindah.' : `f(${desimal(x)}) ${kira(y)} ${desimal(y)}, jadi f⁻¹(${desimal(y)}) ${kira(y)} ${desimal(x)}. Angkanya hanya bertukar tempat.`, tetap ? 'ok' : ''); lapor(isi, {n, x, tetap});
    }
    pilih(0); segar();
  });
  misi('cermin', {tetap: k => k.n === 0 && k.tetap, akar: k => k.n === 1 && k.x === 2, log: k => k.n === 2 && k.x === 3});

  /* ---------- 10b. garis mendatar pada f(x) = (x − 1)² − 3 dengan domain x ≥ p ---------- */
  buat('mendatar', isi => {
    const s = bidang(isi, 268, 'Parabola dan garis mendatar. Bagian kiri parabola bisa dipotong.'), k = kendali(isi), h = geser(k, 'Tinggi garis mendatar', [-4, 6, 1, -4], v => 'y = ' + tulis(v), segar), p = geser(k, 'Batas kiri domain', [-3, 3, .5, -3], v => 'x ≥ ' + desimal(v), segar), kata = kabar(isi), A = kisi({cx: 142, cy: 160, ux: 30, uy: 23, x: [-4, 6], y: [-4, 6], lx: 1, ly: 2}), F = x => (x - 1) ** 2 - 3;
    function segar(){
      const y = h.v, b = p.v, d = y + 3, X = (d < 0 ? [] : d ? [1 - Math.sqrt(d), 1 + Math.sqrt(d)] : [1]).filter(x => x >= b - 1e-9);
      s.innerHTML = A.o + (b > -3 ? A.kurva(F, SAMAR, 'stroke-dasharray="3 7" stroke-opacity=".7"', -4, b) : '') + A.kurva(F, D, '', b > -3 ? b : -4, 6) + garis(`M${A.X(-4)} ${A.Y(y)}H${A.X(6)}`, J, 3) + A.label + (b > -3 ? A.titik(b, F(b), D, 5) : '') + X.map(x => A.titik(x, y, J, 7)).join('');
      kata((X.length > 1 ? `Dua titik potong: x ${kira(X[0])} ${desimal(X[0])} dan x ${kira(X[1])} ${desimal(X[1])} sama-sama menghasilkan ${tulis(y)}.` : X.length ? 'Satu titik potong.' : 'Tidak ada titik potong.') + (b >= 1 ? ' Dengan domain ini, tidak ada garis mendatar yang memotong dua kali, jadi fungsinya bisa dibalik.' : ''), X.length > 1 ? 'no' : b >= 1 ? 'ok' : ''); lapor(isi, {b, banyak: X.length, y});
    }
    segar();
  });
  misi('mendatar', {dua: k => k.banyak === 2, puncak: k => k.b < 1 && k.y === -3, potong: k => k.b === 1});

  /* ---------- 11. membalik f∘g: g(x) = 2x lalu f(x) = x + 6 ---------- */
  buat('lepas', isi => {
    let fDulu = false; const s = bidang(isi, 172, 'Baris atas: x melewati g lalu f. Baris bawah: hasilnya melewati kedua mesin pembalik.'), k = kendali(isi), g = geser(k, 'Masukan x', [-3, 9, 1, 4], v => tulis(v), segar), kata = kabar(isi); deret(isi, ['Tukar mesin pembaliknya', () => { fDulu = !fDulu; segar(); }]);
    function segar(){
      const f1 = [1, 'x − 6', x => x - 6, 'f⁻¹'], g1 = [0, 'x : 2', x => x / 2, 'g⁻¹'], x = g.v, h = duaBaris(s, [[0, '2x', v => 2 * v, 'g'], [1, 'x + 6', v => v + 6, 'f']], fDulu ? [f1, g1] : [g1, f1], x);
      kata(h.pas ? `f⁻¹ dulu, lalu g⁻¹: ${tulis(h.y)} kembali menjadi <b>${tulis(x)}</b>.` : `g⁻¹ dulu, lalu f⁻¹: ${tulis(h.y)} menjadi ${desimal(h.q)}, bukan ${tulis(x)}.`, h.pas ? 'ok' : 'no'); lapor(isi, {pas: h.pas});
    }
    segar();
  });
  misi('lepas', {pulang: k => k.pas});

  /* ---------- 11b. mesin sandi kecil: cakram, pemantul, lalu cakram yang sama dari arah sebaliknya ---------- */
  buat('sandi', isi => {
    const A = 'ABCDEFGH', KAWAT = [3, 6, 1, 4, 7, 0, 2, 5], PANTUL = [4, 3, 6, 1, 0, 7, 2, 5]; let awal = null, akhir = null, pita = '', masuk = '', balik = {}; const s = bidang(isi, 232, 'Delapan huruf di kiri tersambung lewat kawat cakram ke pemantul di kanan'), k = kendali(isi), g = geser(k, 'Posisi cakram', [0, 7, 1, 0], v => 'posisi ' + v, () => { awal = akhir = null; pita = masuk = ''; segar(); }), papan = el('<div style="display:grid;grid-template-columns:repeat(8,1fr);gap:5px;margin-top:14px" role="group" aria-label="Papan ketik"></div>'), kata = kabar(isi); isi.insertBefore(papan, isi.lastChild);
    const maju = i => (KAWAT[(i + g.v) % 8] + 8 - g.v) % 8, mundur = i => (KAWAT.indexOf((i + g.v) % 8) + 8 - g.v) % 8, Y = i => 18 + 28 * i;
    [...A].forEach((h, i) => { const b = el(`<button type="button" class="btn" style="padding:0;height:40px;justify-content:center">${h}</button>`); papan.appendChild(b); b.onclick = () => { const lalu = akhir, sebelum = awal; awal = i; akhir = mundur(PANTUL[maju(i)]); masuk += h; pita += A[akhir]; if(lalu === i && akhir === sebelum) balik[g.v] = 1; segar(); }; });
    deret(isi, ['Hapus kertasnya', () => { awal = akhir = null; pita = masuk = ''; segar(); }]);
    function segar(){
      const kawat = (i, w, t) => { const y0 = Y(i), y1 = Y(maju(i)); return garis(`M62 ${y0}C120 ${y0} 160 ${y1} 218 ${y1}`, w, t); }, busur = (i, w, t) => { const a = Y(Math.min(i, PANTUL[i])), b = Y(Math.max(i, PANTUL[i])), r = 26 + (b - a) * .34; return garis(`M218 ${a}C${r1(218 + r * 1.3)} ${a} ${r1(218 + r * 1.3)} ${b} 218 ${b}`, w, t); }; let o = `<rect x="66" y="2" width="148" height="228" rx="16" fill="var(--surface-2)"/>`;
      for(let i = 0; i < 8; i++) o += kawat(i, 'var(--line-2)', 2.4); for(let i = 0; i < 8; i++) if(PANTUL[i] > i) o += busur(i, 'var(--line-2)', 2.4);
      if(awal != null){ const m = maju(awal); o += kawat(akhir, J, 5) + busur(m, R, 5) + kawat(awal, D, 5) + bulat(218, Y(m), D) + bulat(218, Y(PANTUL[m]), J); }
      for(let i = 0; i < 8; i++){ const w = i === awal ? D : i === akhir ? J : 'var(--surface-2)'; o += `<circle cx="46" cy="${Y(i)}" r="13" fill="${w}"/><text x="46" y="${Y(i) + 5}" font-size="14" font-weight="700" text-anchor="middle" fill="${i === awal ? 'var(--surface)' : i === akhir ? '#0a0f2c' : 'var(--ink)'}">${A[i]}</text>`; }
      s.innerHTML = o + teks(140, 226, 'cakram g', warna(SAMAR, 'font-size:13px')) + teks(306, 226, 'pemantul r', warna(SAMAR, 'font-size:13px')); if(awal != null) s.innerHTML += Alat.panah(4, Y(awal), 31, Y(awal), D, 3.6) + Alat.panah(31, Y(akhir), 4, Y(akhir), J, 3.6);
      kata(awal == null ? 'Ketik satu huruf di papan. Anak panah biru menunjukkan huruf yang masuk, jingga yang keluar.' : `Diketik: <b>${masuk.slice(-12)}</b><br>Hasilnya: <b>${pita.slice(-12)}</b>`); lapor(isi, {balik: Object.keys(balik).length, pita});
    }
    segar();
  });
  misi('sandi', {balik: k => k.balik >= 1, putar: k => k.balik >= 2, pesan: k => k.pita.endsWith('CEGAH')});

  /* ---------- 12. mengisi mobil listrik: P(t) = 20 + 1,5t persen, J(P) = 4P km ---------- */
  buat('isi-daya', isi => {
    let mundur = false; const pilih = segmen(isi, 'Arah menghitung', ['Menit ke jarak', 'Jarak ke menit'], i => { mundur = !!i; Alat.tampil(m.g, !mundur); Alat.tampil(j.g, mundur); if(mundur) j.v = 80 + 6 * m.v; else m.v = (j.v - 80) / 6; segar(); }), s = bidang(isi, 206, 'Mobil listrik yang sedang diisi, persentase baterainya, dan jarak yang bisa ditempuh'), k = kendali(isi), m = geser(k, 'Lama mengisi (t)', [0, 40, 2, 10], v => v + ' menit', segar), j = geser(k, 'Jarak yang diinginkan', [80, 320, 12, 140], v => v + ' km', segar), kata = kabar(isi); s.style.marginTop = '12px';
    function segar(){
      const t = mundur ? (j.v - 80) / 6 : m.v, P = 20 + 1.5 * t, L = 4 * P, X = v => 24 + v * .96, w = P < 50 ? J : H, kotak = (x, t1, t2, w) => `<rect x="${x}" y="84" width="86" height="46" rx="12" fill="var(--surface-2)" stroke="${w}" stroke-width="2"/><text x="${x + 43}" y="102" font-size="13" font-weight="600" text-anchor="middle" fill="${SAMAR}">${t1}</text><text x="${x + 43}" y="122" font-size="16" font-weight="800" text-anchor="middle" fill="var(--ink)">${t2}</text>`;
      let o = gambar('mobil', 0, 4, 180, 64) + garis('M121 40C132 60 138 56 142 38', '#23262f', 3.4) + `<rect x="204" y="20" width="128" height="34" rx="8" fill="none" stroke="var(--ink)" stroke-width="2.4"/><rect x="333" y="30" width="6" height="14" rx="2" fill="var(--ink)"/><rect x="208" y="24" width="${r1(120 * P / 100)}" height="26" rx="5" fill="${w}"/>` + teks(268, 43, desimal(P, 1) + '%', 'style="font-size:16px"');
      o += kotak(4, 'menit t', desimal(t), D) + kotak(137, 'baterai P', desimal(P, 1) + '%', J) + kotak(270, 'jarak J', desimal(L) + ' km', H) + (mundur ? Alat.panah(268, 107, 226, 107, R, 4) + Alat.panah(135, 107, 93, 107, R, 4) : Alat.panah(92, 107, 134, 107, SAMAR, 4) + Alat.panah(225, 107, 267, 107, SAMAR, 4));
      o += `<rect x="12" y="172" width="336" height="12" rx="3" fill="#6a707d"/>` + garis('M18 178H344', '#fff', 1.4, 'stroke-dasharray="10 8"') + garis(`M${X(0)} 178H${r1(X(L))}`, H, 5); for(let v = 0; v <= 320; v += 80) o += teks(X(v), 201, v + (v === 320 ? ' km' : ''), warna(SAMAR, 'font-size:13px;font-weight:600'));
      s.innerHTML = o + `<svg x="${r1(X(L) - 26)}" y="153" width="40" height="22" viewBox="0 0 122 64">${gambar('mobil', 0, 0, 180, 64)}</svg>`;
      kata(mundur ? `${desimal(L)} : 4 = ${desimal(P, 1)}%, lalu (${desimal(P, 1)} − 20) : 1,5 = <b>${desimal(t)} menit</b>.` : `20 + 1,5 × ${t} = ${desimal(P, 1)}%, lalu 4 × ${desimal(P, 1)} = <b>${desimal(L)} km</b>.`); lapor(isi, {mundur, L, t});
    }
    pilih(0); Alat.tampil(j.g, false); segar();
  });
  misi('isi-daya', {maju: k => !k.mundur && k.L === 200, penuh: k => !k.mundur && k.t === 40, mundur: k => k.mundur && k.L === 260});
})();
