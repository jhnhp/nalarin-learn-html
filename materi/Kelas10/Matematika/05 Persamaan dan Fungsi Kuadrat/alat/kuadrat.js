/* Alat bab Persamaan dan Fungsi Kuadrat. Bendanya render Blender, adegannya di contoh/blender/adegan_kuadrat.py.
   Pelajaran 1-7: kolam, pilah, ubin, pasangan, lengkapi, abc, mancur, dua-akar, bingkai.
   Pelajaran 8-11: parabola, lipat, cocok, kandang, jus, lempar. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil, seret} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)';
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, bulat = (x, y, w, r = 6) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, t, fn) => { const d = el(`<div class="deret"><button type="button" class="btn sm">${t}</button></div>`); isi.appendChild(d); d.firstChild.onclick = fn; return d.firstChild; };
  // " + 3x", " − x", atau kosong; lalu ax² + bx + c dan (x − r)
  const suku = (k, huruf = '') => k ? (k < 0 ? ' − ' : ' + ') + (Math.abs(k) === 1 && huruf ? '' : desimal(Math.abs(k))) + huruf : '';
  const bentuk = (a, b, c) => { const t = (a ? (a === 1 ? '' : a === -1 ? '−' : desimal(a)) + 'x²' : '') + suku(b, 'x') + suku(c); return a ? t : t.replace(/^ \+ /, '').replace(/^ − /, '−') || '0'; };
  const faktor = r => r ? `(x${suku(-r)})` : 'x', kurung = v => v < 0 ? `(${tulis(v)})` : tulis(v);

  // bidang koordinat: (cx, cy) letak titik asal, ux dan uy panjang satu satuan
  const kisi = ({cx, cy, ux, uy = ux, x: [x0, x1], y: [y0, y1], lx = 1, ly = 1, nx = 'x', ny = 'y', tx = v => tulis(v), ty = v => tulis(v), garis = 'var(--line-2)'}) => {
    const X = a => r1(cx + a * ux), Y = b => r1(cy - b * uy), T = (x, y, t, a = 'middle') => teks(x, y, t, warna(SAMAR, `font-size:13px;font-weight:600;text-anchor:${a}`)); let o = '';
    for(let i = Math.ceil(x0 / lx) * lx; i <= x1 + 1e-9; i += lx) o += `<path d="M${X(i)} ${Y(y0)}V${Y(y1)}" stroke="${garis}"/>`;
    for(let j = Math.ceil(y0 / ly) * ly; j <= y1 + 1e-9; j += ly) o += `<path d="M${X(x0)} ${Y(j)}H${X(x1)}" stroke="${garis}"/>`;
    const a0 = Math.max(x0, 0), b0 = Math.max(y0, 0); o += `<path d="M${X(x0)} ${Y(b0)}H${X(x1) + 8}M${X(a0)} ${Y(y0)}V${Y(y1) - 8}" stroke="var(--ink)" stroke-width="1.8"/>`; let label = '';
    for(let i = Math.ceil(x0 / lx) * lx; i <= x1 + 1e-9; i += lx) if(i || x0 >= 0) label += T(X(i), Y(b0) + 16, tx(i));
    for(let j = Math.ceil(y0 / ly) * ly; j <= y1 + 1e-9; j += ly) if(j) label += T(X(a0) - 6, Y(j) + 4.5, ty(j), 'end');
    label += T(X(x1) + 6, Y(b0) - 8, nx, 'end') + T(X(a0) + 8, Y(y1) + 3, ny, 'start');
    // kurva y = f(x), dipotong tepat di tepi bidang
    const kurva = (f, w, a = '', p = x0, q = x1) => { let d = ''; for(let i = 0; i <= 160; i++){ const x = p + (q - p) * i / 160; d += (i ? 'L' : 'M') + X(x) + ' ' + r1(Math.max(-400, Math.min(900, cy - f(x) * uy))); } const u = X(x0), v = Y(y1), l = r1(X(x1) - u), t = r1(Y(y0) - v); return `<svg x="${u}" y="${v}" width="${l}" height="${t}" viewBox="${u} ${v} ${l} ${t}"><path d="${d}" fill="none" stroke="${w}" stroke-width="3.4" stroke-linejoin="round" ${a}/></svg>`; };
    return {o, label, X, Y, kurva, titik: (a, b, w, r) => bulat(X(a), Y(b), w, r)};
  };

  /* ---------- 1. kolam yang panjangnya 3 m lebih dari lebarnya; 1 m = 22 satuan ---------- */
  buat('kolam', isi => {
    const U = 22, s = bidang(isi, 212, 'Kolam persegi panjang dilihat dari atas. Panjangnya selalu 3 meter lebih dari lebarnya.'), k = kendali(isi), g = geser(k, 'Lebar kolam (x)', [1, 7, .5, 2.5], v => desimal(v) + ' m', segar), angka = hasil(isi, ['Lebar x', 'Panjang x + 3', 'Luas x(x + 3)']);
    function segar(){
      const x = g.v, w = (x + 3) * U, h = x * U, a = 192 - w / 2, b = 118 - h / 2, L = x * (x + 3);
      s.innerHTML = `<svg x="${a}" y="${b}" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${gambar('air', 0, 0, 220, 154)}</svg><rect x="${a - 4}" y="${b - 4}" width="${w + 8}" height="${h + 8}" rx="3" fill="none" stroke="#a89c88" stroke-width="11"/><rect x="${a - 4}" y="${b - 4}" width="${w + 8}" height="${h + 8}" rx="3" fill="none" stroke="#d8cebd" stroke-width="8" stroke-dasharray="15 1.8"/>` + teks(192, b - 16, `x + 3 = ${desimal(x + 3)} m`, warna(J)) + teks(a - 16, b + h / 2 + 5, `x = ${desimal(x)} m`, warna(D, 'text-anchor:end'));
      angka(desimal(x) + ' m', desimal(x + 3) + ' m', desimal(L) + ' m²'); lapor(isi, {luas: L});
    }
    segar();
  });
  misi('kolam', {sepuluh: k => k.luas === 10, duadelapan: k => k.luas === 28});

  /* ---------- 1b. memilah persamaan ---------- */
  buat('pilah', isi => {
    const S = [['x² = 7x', 1, 'Pindahkan semua ke satu ruas: x² − 7x = 0. Pangkat tertingginya 2.'], ['4x − 9 = 0', 0, 'Pangkat tertingginya 1, jadi ini persamaan linear.'], ['(x + 1)(x − 4) = 0', 1, 'Kalau dikalikan menjadi x² − 3x − 4 = 0.'], ['x(x + 2) = x² + 6', 0, 'x² ada di kedua ruas dan saling menghapus. Sisanya 2x − 6 = 0.'], ['x² + 1/x = 3', 0, 'Suku 1/x berarti x berpangkat −1, jadi bukan persamaan kuadrat.'], ['9 − x² = 0', 1, 'a = −1, b = 0, dan c = 9. Hanya a yang tidak boleh nol.']];
    let n = 0, salah = 0, jadi = false; const soal = el('<p style="font:800 25px var(--display);text-align:center;margin:6px 0 2px"></p>'), nomor = el('<p style="text-align:center;font-size:14px;color:var(--muted);margin:0"></p>'), d = el('<div class="deret" style="justify-content:center"><button type="button" class="btn">Kuadrat</button><button type="button" class="btn">Bukan kuadrat</button></div>'); isi.append(nomor, soal, d); const kata = kabar(isi), lagi = tombol(isi, 'Berikutnya', () => { if(n === S.length - 1){ n = 0; salah = 0; }else n++; jadi = false; segar(); }), [ya, bukan] = d.children;
    const jawab = b => { if(jadi) return; const [, kunci, sebab] = S[n]; if(b === kunci){ jadi = true; kata('Benar. ' + sebab, 'ok'); Alat.tampil(lagi.parentNode, true); lagi.textContent = n === S.length - 1 ? 'Ulangi dari awal' : 'Berikutnya'; }else{ salah++; kata('Belum tepat. Kumpulkan semua suku di satu ruas dulu, lalu lihat pangkat tertinggi x.', 'no'); } lapor(isi, {habis: jadi && n === S.length - 1, salah}); };
    ya.onclick = () => jawab(1); bukan.onclick = () => jawab(0);
    function segar(){ nomor.textContent = `Persamaan ${n + 1} dari ${S.length}`; soal.textContent = S[n][0]; kata('Persamaan kuadrat atau bukan?'); Alat.tampil(lagi.parentNode, false); }
    segar();
  });
  misi('pilah', {habis: k => k.habis, bersih: k => k.habis && !k.salah});

  /* ---------- 2. ubin aljabar: x² + bx + c menjadi persegi panjang ---------- */
  const LEMBAR = {kuadrat: [4, 4, 64, 64], tegak: [76, 4, 16, 64], satu: [100, 4, 16, 16], datar: [4, 76, 64, 16]};   // letak tiap ubin di gambar ubin.webp
  const ubin = (j, x, y, w = LEMBAR[j][2], h = LEMBAR[j][3]) => `<svg x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" viewBox="${LEMBAR[j].join(' ')}" preserveAspectRatio="none"><image href="${GAMBAR}ubin.webp" width="128" height="100"/></svg>`;
  buat('ubin', isi => {
    const S = [[7, 10], [8, 12], [6, 9]]; let n = 0; const pilih = segmen(isi, 'Pilih persamaan', S.map(([b, c]) => bentuk(1, b, c)), i => { n = i; p.v = 1; q.v = 1; segar(); }), s = bidang(isi, 212, 'Ubin aljabar yang disusun menjadi persegi panjang'); s.style.marginTop = '12px'; const k = kendali(isi), p = geser(k, 'Ubin x di kanan', [0, 7, 1, 1], v => v + ' ubin', segar), q = geser(k, 'Ubin x di bawah', [0, 7, 1, 1], v => v + ' ubin', segar), kata = kabar(isi);
    function segar(){
      const [b, c] = S[n], a = p.v, d = q.v, x0 = 46, y0 = 30, X = 64, U = 16, pasX = a + d === b, pasC = a * d === c; let o = ubin('kuadrat', x0, y0);
      for(let i = 0; i < a; i++) o += ubin('tegak', x0 + X + i * U, y0); for(let j = 0; j < d; j++) o += ubin('datar', x0, y0 + X + j * U); for(let i = 0; i < a; i++) for(let j = 0; j < d; j++) o += ubin('satu', x0 + X + i * U, y0 + X + j * U);
      const baris = (y, jenis, ada, perlu) => (jenis === 'tegak' ? ubin('tegak', 262, y - 20, 9, 36) : ubin('satu', 259, y - 9, 16, 16)) + teks(284, y + 5, `${ada} dari ${perlu}`, warna(ada === perlu ? H : ada > perlu ? 'var(--bad)' : 'var(--ink)', 'text-anchor:start;font-size:16px'));
      s.innerHTML = o + teks(x0 + (X + a * U) / 2, 21, a ? `x + ${a}` : 'x', warna(J)) + teks(x0 - 8, y0 + (X + d * U) / 2 + 5, d ? `x + ${d}` : 'x', warna(J, 'text-anchor:end')) + teks(300, 48, 'Terpakai', warna(SAMAR, 'font-weight:600')) + baris(82, 'tegak', a + d, b) + baris(130, 'satu', a * d, c);
      kata(pasX && pasC ? `Pas! ${bentuk(1, b, c)} = <b>(x + ${a})(x + ${d})</b>` : pasX ? 'Ubin x-nya pas, tetapi ubin satuannya belum. Pindahkan ubin x dari bawah ke kanan, atau sebaliknya.' : `Pakai semua ${b} ubin x dan ${c} ubin satuan.`, pasX && pasC ? 'ok' : ''); lapor(isi, {n, pas: pasX && pasC});
    }
    pilih(0); segar();
  });
  misi('ubin', {satu: k => k.n === 0 && k.pas, dua: k => k.n === 1 && k.pas, tiga: k => k.n === 2 && k.pas});

  /* ---------- 2b. dua bilangan dengan jumlah dan hasil kali tertentu ---------- */
  buat('pasangan', isi => {
    const S = [[2, -15], [-9, 20], [-3, -28]]; let n = 0; const pilih = segmen(isi, 'Pilih persamaan', S.map(([b, c]) => bentuk(1, b, c)), i => { n = i; p.v = 1; q.v = 1; segar(); }), k = kendali(isi), p = geser(k, 'Bilangan pertama', [-10, 10, 1, 1], v => tulis(v), segar), q = geser(k, 'Bilangan kedua', [-10, 10, 1, 1], v => tulis(v), segar), wadah = el('<div></div>'), kata = kabar(isi); isi.insertBefore(wadah, isi.lastChild);
    function segar(){
      const [b, c] = S[n], a = p.v, d = q.v, x = a + d === b, y = a * d === c, kotak = (t, v, perlu, ok) => `<div>${t}<b style="color:${ok ? 'var(--ok)' : 'var(--ink)'}">${tulis(v)}</b>dicari ${tulis(perlu)}</div>`; wadah.innerHTML = `<div class="angka">${kotak('Jumlahnya', a + d, b, x)}${kotak('Hasil kalinya', a * d, c, y)}</div>`;
      kata(x && y ? `Ketemu. ${bentuk(1, b, c)} = <b>${faktor(-a)}${faktor(-d)}</b>, jadi akarnya ${tulis(-a)} dan ${tulis(-d)}.` : c > 0 ? 'Hasil kalinya positif, jadi kedua bilangan bertanda sama.' : 'Hasil kalinya negatif, jadi tandanya berbeda.', x && y ? 'ok' : ''); lapor(isi, {n, pas: x && y});
    }
    pilih(0); segar();
  });
  misi('pasangan', {satu: k => k.n === 0 && k.pas, dua: k => k.n === 1 && k.pas, tiga: k => k.n === 2 && k.pas});

  /* ---------- 3. melengkapkan kuadrat ---------- */
  buat('lengkapi', isi => {
    let penuh = false; const s = bidang(isi, 196, 'Persegi x kuadrat dengan dua persegi panjang di kanan dan di bawahnya. Satu pojoknya kosong.'), k = kendali(isi), g = geser(k, 'Nilai b', [2, 14, 1, 6], v => tulis(v), () => { penuh = false; segar(); }), kata = kabar(isi), isiPojok = tombol(isi, 'Isi pojoknya', () => { penuh = !penuh; segar(); });
    function segar(){
      const b = g.v, X = 104, w = b / 2 * 9, x0 = 92, y0 = 28, m = b / 2, c = m * m, t = desimal(m);
      s.innerHTML = ubin('kuadrat', x0, y0, X, X) + ubin('tegak', x0 + X, y0, w, X) + ubin('datar', x0, y0 + X, X, w) + (penuh ? ubin('satu', x0 + X, y0 + X, w, w) : `<rect x="${x0 + X + 1.5}" y="${y0 + X + 1.5}" width="${w - 3}" height="${w - 3}" rx="3" fill="none" stroke="${H}" stroke-width="2" stroke-dasharray="5 4"/>`) + teks(x0 + X / 2, 20, 'x', warna(D)) + teks(x0 + X + w / 2, 20, t, warna(J)) + teks(x0 - 8, y0 + X / 2 + 5, 'x', warna(D, 'text-anchor:end')) + teks(x0 - 8, y0 + X + w / 2 + 5, t, warna(J, 'text-anchor:end')) + teks(x0 + X / 2, y0 + X / 2 + 5, 'x²', 'style="fill:#fff;stroke:none;font-size:18px"') + teks(x0 + X + w + 8, y0 + X + w / 2 + 5, penuh ? desimal(c) : '?', warna(H, 'text-anchor:start;font-size:16px'));
      isiPojok.textContent = penuh ? 'Kosongkan lagi' : 'Isi pojoknya'; kata(penuh ? `x²${suku(b, 'x')} <b>+ ${desimal(c)}</b> = (x + ${t})²` : `x²${suku(b, 'x')} belum menjadi persegi. Pojok yang kosong berukuran ${t} × ${t}.`, penuh ? 'ok' : ''); lapor(isi, {b, penuh, c});
    }
    segar();
  });
  misi('lengkapi', {sepuluh: k => k.b === 10 && k.penuh, ganjil: k => k.b % 2 === 1 && k.penuh, enam: k => k.c === 36 && k.penuh});

  /* ---------- 4. rumus abc ---------- */
  buat('abc', isi => {
    const k = kendali(isi), a = geser(k, 'a', [1, 4, 1, 1], v => tulis(v), segar), b = geser(k, 'b', [-10, 10, 1, 4], v => tulis(v), segar), c = geser(k, 'c', [-12, 12, 1, -5], v => tulis(v), segar), wadah = el('<div style="margin-top:14px;display:grid;gap:4px;font-size:16px;font-variant-numeric:tabular-nums"></div>'); isi.insertBefore(wadah, k); k.style.marginTop = '14px'; const s = bidang(isi, 74, 'Letak kedua akar di garis bilangan dari −12 sampai 12'); s.style.marginTop = '14px'; const kata = kabar(isi);
    function segar(){
      const p = a.v, q = b.v, r = c.v, d = q * q - 4 * p * r, X = v => 12 + (v + 12) * 14, akar = d < 0 ? [] : [(-q - Math.sqrt(d)) / (2 * p), (-q + Math.sqrt(d)) / (2 * p)], rapi = Number.isInteger(Math.sqrt(d));
      wadah.innerHTML = `<div style="font:800 21px var(--display)">${bentuk(p, q, r)} = 0</div><div>b² − 4ac = ${kurung(q)}² − 4 · ${p} · ${kurung(r)} = <b>${tulis(d)}</b></div><div>x = (${tulis(-q)} ± √${kurung(d)}) : ${2 * p}</div>`;
      let o = `<path d="M8 40H352" stroke="var(--ink)" stroke-width="1.8"/>`; for(let v = -12; v <= 12; v += 2) o += `<path d="M${X(v)} ${v % 4 ? 37 : 34}v${v % 4 ? 6 : 12}" stroke="var(--ink)"/>` + (v % 4 ? '' : teks(X(v), 63, tulis(v), warna(SAMAR, 'font-size:14px;font-weight:600'))); const dekat = akar.length && (akar[1] - akar[0]) * 14 < 44;
      s.innerHTML = o + akar.map((x, i) => bulat(X(x), 40, i ? J : D, 7) + (dekat && i === 0 && d ? '' : teks(X(x), 24, d && dekat ? `${desimal(akar[0])} dan ${desimal(akar[1])}` : desimal(x), warna(i ? J : D)))).join('');
      kata(d < 0 ? 'Bilangan di bawah akar negatif, jadi tidak ada akar real.' : d === 0 ? `Kedua akarnya sama: x = <b>${desimal(akar[0])}</b>.` : `Akarnya x ${rapi ? '=' : '≈'} <b>${desimal(akar[0])}</b> dan x ${rapi ? '=' : '≈'} <b>${desimal(akar[1])}</b>.`); lapor(isi, {p, q, d, akar});
    }
    segar();
  });
  misi('abc', {limadua: k => k.p === 1 && k.akar[0] === -2 && k.akar[1] === 5, sama: k => k.d === 0 && k.q !== 0, takbulat: k => k.p >= 2 && k.d > 0 && k.akar.some(x => !Number.isInteger(x))});

  /* ---------- 5. air mancur dan kabel lampu; lubangnya di (44, 176), 1 m = 34 satuan, y = −0,2x² + 1,6x ---------- */
  buat('mancur', isi => {
    const judul = el('<div style="font:800 21px var(--display);margin-bottom:8px"></div>'); isi.appendChild(judul); const s = bidang(isi, 206, 'Semburan air dari samping dan seutas kabel lampu mendatar yang ketinggiannya bisa diubah'), [, atas] = lapis(s, gambar('semburan', 0, 0, 360, 206)), k = kendali(isi), g = geser(k, 'Tinggi kabel (h)', [.4, 4.4, .1, 1.2], v => tulis(v, 1) + ' m', segar), angka = hasil(isi, ['b² − 4ac', 'Kena air di']), kata = kabar(isi);
    function segar(){
      const h = g.v, d = Math.round((64 - 20 * h) * 10) / 10, y = 176 - 34 * h, x = d < 0 ? [] : d === 0 ? [4] : [4 - Math.sqrt(d) / 2, 4 + Math.sqrt(d) / 2], X = v => 44 + 34 * v; let o = `<path d="M6 ${r1(y)}H354" stroke="#4a4f66" stroke-width="2"/>`;
      for(let i = 0; i < 18; i++) o += `<circle cx="${14 + i * 19.6}" cy="${r1(y + 5)}" r="3.6" fill="${['#ffcf5a', '#ff8a5c', '#7ad0ff'][i % 3]}" stroke="#4a4f66" stroke-width=".8"/>`;
      for(let i = 0; i <= 8; i += 2) o += teks(X(i), 203, i + (i === 8 ? ' m' : ''), 'style="font-size:13px"');
      atas.innerHTML = o + x.map(v => bulat(X(v), y, J, 7) + `<path d="M${r1(X(v))} ${r1(y + 9)}V176" stroke="${J}" stroke-width="1.8" stroke-dasharray="3 4"/>`).join('');
      judul.textContent = `${bentuk(1, -8, 5 * h)} = 0`; angka(desimal(d), x.length ? x.map(v => desimal(v, 1)).join(' dan ') + ' m' : 'tidak kena'); kata(d > 0 ? 'Positif: ada <b>dua</b> titik temu.' : d === 0 ? 'Nol: tepat <b>satu</b> titik temu, di puncak semburan.' : 'Negatif: <b>tidak ada</b> titik temu.', d === 0 ? 'ok' : ''); lapor(isi, {d, h});
    }
    segar();
  });
  misi('mancur', {duaenam: k => k.h === 2.4, satu: k => k.d === 0, nol: k => k.d < 0});

  /* ---------- 6. dua akar yang digeser ---------- */
  buat('dua-akar', isi => {
    const X = v => 180 + v * 24, s = bidang(isi, 84, 'Garis bilangan dari −7 sampai 7 dengan dua titik akar yang bisa digeser'); let dasar = `<path d="M6 46H354" stroke="var(--ink)" stroke-width="1.8"/>`; for(let v = -7; v <= 7; v++) dasar += `<path d="M${X(v)} 41v10" stroke="var(--ink)"/>` + teks(X(v), 70, tulis(v), warna(SAMAR, 'font-size:13px;font-weight:600')); const [, atas] = lapis(s, dasar), T = [D, J].map(w => { const e = Alat.svg('g', {}, s); e.innerHTML = `<circle r="20" fill="transparent"/><circle r="9" fill="${w}" stroke="var(--surface)" stroke-width="2.5"/>`; return e; });
    const k = kendali(isi), P = [geser(k, 'Akar pertama', [-7, 7, 1, 2], v => tulis(v), segar), geser(k, 'Akar kedua', [-7, 7, 1, 4], v => tulis(v), segar)], wadah = el('<div style="margin-top:14px;display:grid;gap:2px;font-size:16px"></div>'); isi.appendChild(wadah); const angka = hasil(isi, ['Jumlah akar', 'Hasil kali akar']); T.forEach((e, i) => seret(s, e, x => { P[i].v = Math.max(-7, Math.min(7, Math.round((x - 180) / 24))); segar(); }));
    function segar(){
      const [p, q] = P.map(g => g.v), S = p + q, K = p * q; T.forEach((e, i) => e.setAttribute('transform', `translate(${X(P[i].v)} 46)`)); atas.innerHTML = p === q ? teks(X(p), 26, 'kembar') : teks(X(p), 26, 'x₁', warna(D)) + teks(X(q), 26, 'x₂', warna(J));
      wadah.innerHTML = `<div>${p === q ? faktor(p) + '²' : faktor(p) + faktor(q)} = 0</div><div style="font:800 22px var(--display)">x²${suku(-S, 'x')}${suku(K)} = 0</div>`; angka(tulis(S), tulis(K)); lapor(isi, {p, q, S, K});
    }
    segar();
  });
  misi('dua-akar', {lawan: k => k.S === 0 && k.K !== 0, nol: k => k.K === 0 && k.S !== 0, target: k => k.S === -1 && k.K === -12});

  /* ---------- 7. foto 18 × 12 cm yang dibingkai; 1 cm = 10 satuan ---------- */
  buat('bingkai', isi => {
    const s = bidang(isi, 224, 'Foto 18 kali 12 sentimeter dengan bingkai kayu yang lebarnya bisa diubah'), [, atas] = lapis(s, ''), k = kendali(isi), g = geser(k, 'Lebar bingkai (x)', [.5, 5, .5, 1.5], v => desimal(v) + ' cm', segar), angka = hasil(isi, ['Luas foto', 'Luas seluruhnya', 'Luas bingkai']), kata = kabar(isi);
    function segar(){
      const x = g.v, w = 180 + 20 * x, h = 120 + 20 * x, a = 180 - w / 2, b = 112 - h / 2, t = 10 * x, L = (18 + 2 * x) * (12 + 2 * x), F = L - 216;
      atas.innerHTML = `<svg x="${a}" y="${b}" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${gambar('kayu', 0, 0, 330, 220)}<path d="M0 0L${t} ${t}M${w} 0L${w - t} ${t}M0 ${h}L${t} ${h - t}M${w} ${h}L${w - t} ${h - t}" stroke="#5a3418" stroke-opacity=".55" stroke-width="1.4"/></svg>` + gambar('foto', 90, 52, 180, 120) + `<rect x="90" y="52" width="180" height="120" fill="none" stroke="#5a3418" stroke-opacity=".6" stroke-width="1.6"/><path d="M${a} ${112}H90" stroke="#fff" stroke-width="2.4"/>` + teks(a - 6, 117, 'x', warna(J, 'text-anchor:end;font-size:16px'));
      angka('216 cm²', desimal(L) + ' cm²', desimal(F) + ' cm²'); kata(F === 216 ? 'Luas bingkainya sama dengan luas fotonya.' : `(18 + 2x)(12 + 2x) = ${desimal(18 + 2 * x)} × ${desimal(12 + 2 * x)}`, F === 216 ? 'ok' : ''); lapor(isi, {L, F});
    }
    segar();
  });
  misi('bingkai', {seluruh: k => k.L === 280, sama: k => k.F === 216});

  /* ---------- 8. peran a, b, dan c ---------- */
  buat('parabola', isi => {
    const K = kisi({cx: 180, cy: 142, ux: 27, uy: 14, x: [-6, 6], y: [-7, 9], ly: 2}), judul = el('<div style="font:800 21px var(--display);margin-bottom:8px"></div>'); isi.appendChild(judul); const s = bidang(isi, 250, 'Grafik fungsi kuadrat di bidang koordinat'), k = kendali(isi), a = geser(k, 'a', [-2, 2, .5, 1], v => desimal(v), segar), b = geser(k, 'b', [-6, 6, 1, 0], v => tulis(v), segar), c = geser(k, 'c', [-6, 6, 1, -2], v => tulis(v), segar), kata = kabar(isi);
    function segar(){
      const p = a.v, q = b.v, r = c.v, f = x => p * x * x + q * x + r, d = q * q - 4 * p * r, n = !p ? null : d > 0 ? 2 : d === 0 ? 1 : 0, akar = !p || d < 0 ? [] : [(-q - Math.sqrt(d)) / (2 * p), (-q + Math.sqrt(d)) / (2 * p)];
      judul.textContent = `f(x) = ${bentuk(p, q, r)}`; s.innerHTML = K.o + K.kurva(f, D) + K.label + akar.filter(x => Math.abs(x) <= 6).map(x => K.titik(x, 0, H)).join('') + K.titik(0, r, J, 7) + teks(K.X(0) + 12, K.Y(r) + (r > 7 || r < 0 ? 19 : -9), `(0, ${tulis(r)})`, warna(J, 'text-anchor:start'));
      kata(!p ? 'a = 0, jadi x² hilang dan grafiknya garis lurus. Ini bukan fungsi kuadrat.' : `Terbuka ke <b>${p > 0 ? 'atas' : 'bawah'}</b>, memotong sumbu y di <b>${tulis(r)}</b>, dan ${n ? (n === 2 ? 'memotong' : 'menyentuh') + ` sumbu x di <b>${n} titik</b>` : '<b>tidak menyentuh</b> sumbu x'}.`); lapor(isi, {p, q, r, d});
    }
    segar();
  });
  misi('parabola', {bawah: k => k.p < 0 && k.r === 4, singgung: k => k.p !== 0 && k.d === 0 && k.q !== 0, lurus: k => k.p === 0});

  /* ---------- 9. titik-titik setinggi ---------- */
  buat('lipat', isi => {
    const S = [{a: 1, b: -4, c: -1, xp: 2, yp: -5, m: 5}, {a: -1, b: -2, c: 5, xp: -1, yp: 6, m: -2}, {a: .5, b: -3, c: 2, xp: 3, yp: -2.5, m: 5.5}], K = kisi({cx: 170, cy: 142, ux: 27, uy: 14, x: [-6, 6], y: [-7, 9], ly: 2}); let n = 0, jejak = []; const pilih = segmen(isi, 'Pilih fungsi', S.map(q => bentuk(q.a, q.b, q.c)), i => { n = i; jejak = []; g.v = S[n].m; segar(); }), s = bidang(isi, 250, 'Parabola yang dipotong garis mendatar di dua titik. Titik tengahnya ditandai.'); s.style.marginTop = '12px'; const k = kendali(isi), g = geser(k, 'Tinggi garis', [-6, 8, .5, 5], v => desimal(v), segar), kata = kabar(isi);
    function segar(){
      const q = S[n], t = g.v, z = (t - q.yp) / q.a, r = z < 0 ? null : Math.sqrt(z), f = x => q.a * x * x + q.b * x + q.c; if(r !== null && !jejak.includes(t)) jejak.push(t);
      s.innerHTML = K.o + K.kurva(f, D) + (jejak.length > 3 ? `<path d="M${K.X(q.xp)} ${K.Y(-7)}V${K.Y(9)}" stroke="${H}" stroke-width="2.2" stroke-dasharray="6 5"/>` : '') + `<path d="M${K.X(-6)} ${K.Y(t)}H${K.X(6)}" stroke="${J}" stroke-width="2.4"/>` + K.label + jejak.map(v => K.titik(q.xp, v, H, 3.5)).join('') + (r === null ? '' : [q.xp - r, q.xp + r].filter(x => Math.abs(x) <= 6.01).map(x => K.titik(x, t, J, 6.5)).join('') + K.titik(q.xp, t, H, 6.5));
      kata(r === null ? 'Garisnya tidak mengenai parabola.' : r === 0 ? `Kedua titik bertemu di (${desimal(q.xp)}, ${desimal(q.yp)}). Inilah <b>titik puncaknya</b>.` : `Kedua titik di x ${Number.isInteger(r * 2) ? '=' : '≈'} ${desimal(q.xp - r)} dan ${desimal(q.xp + r)}. Tengahnya <b>x = ${desimal(q.xp)}</b>.`, r === 0 ? 'ok' : ''); lapor(isi, {n, puncak: r === 0, jejak: jejak.length});
    }
    pilih(0); segar();
  });
  misi('lipat', {lima: k => k.jejak >= 5, satu: k => k.n === 0 && k.puncak, dua: k => k.n === 1 && k.puncak});

  /* ---------- 10. parabola dicocokkan dengan benda; petaknya 28 satuan, titik asalnya di (180, 176) ---------- */
  buat('cocok', isi => {
    const S = [['Jembatan lengkung', 'lengkung', -.25, 0, 4], ['Jembatan gantung', 'gantung', .2, 1, 1], ['Piring antena', 'antena', .5, -1, 0]], K = kisi({cx: 180, cy: 176, ux: 28, x: [-6, 6], y: [-1, 6], garis: 'color-mix(in srgb,var(--ink) 16%,transparent)'}); let n = 0; const pilih = segmen(isi, 'Pilih benda', S.map(q => q[0]), i => { n = i; dasar.innerHTML = gambar(S[n][1], 0, 0, 360, 210); segar(); }), s = bidang(isi, 210, 'Benda dari samping dengan petak koordinat dan parabola yang bisa diatur'); s.style.marginTop = '12px'; const [dasar, atas] = lapis(s, ''), judul = el('<div style="font:800 20px var(--display);margin-top:12px"></div>'); isi.appendChild(judul);
    const k = kendali(isi), a = geser(k, 'a (lebar dan arah)', [-.6, .6, .05, .1], v => desimal(v), segar), h = geser(k, 'h (geser ke samping)', [-4, 4, 1, -2], v => tulis(v), segar), t = geser(k, 'k (naik turun)', [-1, 6, 1, 2], v => tulis(v), segar), kata = kabar(isi);
    function segar(){
      const [p, q, r] = [a.v, h.v, t.v], [, , A, B, C] = S[n], pas = Math.abs(p - A) < 1e-9 && q === B && r === C;
      atas.innerHTML = K.o + K.kurva(x => p * (x - q) ** 2 + r, pas ? H : D, 'stroke-width="4.4"') + K.label + K.titik(q, r, J, 7) + teks(K.X(q), K.Y(r) + (r > 4 ? 22 : -12), `(${tulis(q)}, ${tulis(r)})`, warna(J)); judul.textContent = `y = ${p === 0 ? '0' : desimal(p)}${q ? `(x${suku(-q)})²` : 'x²'}${suku(r)}`;
      kata(pas ? 'Pas menempel dengan bendanya.' : q === B && r === C ? 'Puncaknya sudah tepat. Sekarang atur a.' : 'Letakkan titik jingga di puncak lengkungnya dulu, lalu atur a.', pas ? 'ok' : ''); lapor(isi, {n, pas});
    }
    pilih(0); dasar.innerHTML = gambar(S[0][1], 0, 0, 360, 210); segar();
  });
  misi('cocok', {lengkung: k => k.n === 0 && k.pas, gantung: k => k.n === 1 && k.pas, antena: k => k.n === 2 && k.pas});

  /* ---------- 11. kandang di tepi sungai, pagar 60 m; 1 m = 5,6 satuan, tepi airnya di y = 44 ---------- */
  buat('kandang', isi => {
    const U = 5.6, s = bidang(isi, 214, 'Kandang di tepi sungai dilihat dari atas. Hanya tiga sisinya yang dipagari.'), [, atas] = lapis(s, gambar('tepi', 0, 0, 360, 214)), G = kisi({cx: 46, cy: 124, ux: 9.6, uy: .2, x: [0, 30], y: [0, 500], lx: 5, ly: 100, nx: 'x (m)', ny: 'luas (m²)'}), k = kendali(isi), g = geser(k, 'Lebar kandang (x)', [2, 28, 1, 5], v => v + ' m', segar), angka = hasil(isi, ['Lebar x', 'Panjang 60 − 2x', 'Luas']), s2 = bidang(isi, 152, 'Grafik luas kandang terhadap lebarnya'); s2.style.marginTop = '14px'; const lihat = new Set();
    const pagar = (x, y, p, putar = 0) => `<g transform="translate(${r1(x)} ${r1(y)}) rotate(${putar})"><svg y="-3.6" width="${r1(p)}" height="7.2" viewBox="0 0 ${r1(p / .6)} 12" preserveAspectRatio="xMinYMid slice"><image href="${GAMBAR}pagar.webp" width="200" height="12"/><image href="${GAMBAR}pagar.webp" x="192" width="200" height="12"/><image href="${GAMBAR}pagar.webp" x="384" width="200" height="12"/></svg></g>`;
    function segar(){
      const x = g.v, p = 60 - 2 * x, L = x * p, w = p * U, h = x * U, a = 180 - w / 2, b = 44; lihat.add(x); let o = `<rect x="${r1(a)}" y="${b}" width="${r1(w)}" height="${r1(h)}" fill="#fff" fill-opacity=".22"/>`;
      const D_ = [[.5, .5, 0], [.2, .36, 40], [.8, .62, 200], [.34, .74, 150], [.66, .24, 320]]; D_.forEach(([u, v, q]) => { if(w > 34 && h > 26) o += `<g transform="translate(${r1(a + 14 + (w - 28) * u)} ${r1(b + 12 + (h - 24) * v)}) rotate(${q})">${gambar('domba', -13, -9.75, 26, 19.5)}</g>`; });
      atas.innerHTML = o + pagar(a, b, h, 90) + pagar(a + w, b, h, 90) + pagar(a, b + h, w) + teks(180, Math.min(b + h + 21, 210), `${p} m`, warna(D)) + (a > 44 ? teks(a - 9, b + h / 2 + 5, `${x} m`, warna(D, 'text-anchor:end')) : teks(a + 9, b + h / 2 + 5, `${x} m`, warna(D, 'text-anchor:start')));
      s2.innerHTML = G.o + G.kurva(v => v * (60 - 2 * v), D) + G.label + G.titik(x, L, J, 7); angka(x + ' m', p + ' m', L + ' m²'); lapor(isi, {L, dua: lihat.has(10) && lihat.has(20)});
    }
    segar();
  });
  misi('kandang', {dua: k => k.dua, besar: k => k.L === 450});

  /* ---------- 11b. harga jus: naik Rp1.000, pembeli berkurang 10 gelas ---------- */
  buat('jus', isi => {
    const G = kisi({cx: 54, cy: 168, ux: 23, uy: .135, x: [0, 12], y: [0, 1100], ly: 200, lx: 2, nx: 'harga (ribu)', ny: 'pendapatan (ribu)', tx: v => tulis(8 + v)}), s = bidang(isi, 194, 'Grafik pendapatan terhadap harga satu gelas jus'), k = kendali(isi), g = geser(k, 'Kenaikan harga (n kali Rp1.000)', [0, 12, 1, 0], v => v + ' kali', segar), angka = hasil(isi, ['Harga segelas', 'Terjual', 'Pendapatan']);
    function segar(){ const n = g.v, f = v => (8 + v) * (120 - 10 * v), R = f(n); s.innerHTML = G.o + G.kurva(f, D, 'stroke-dasharray="2 5" stroke-linecap="round"') + G.label + [...Array(13).keys()].map(v => G.titik(v, f(v), D, 4)).join('') + G.titik(n, R, J, 8); angka('Rp' + tulis((8 + n) * 1000), 120 - 10 * n + ' gelas', 'Rp' + tulis(R * 1000)); lapor(isi, {n}); }
    segar();
  });
  misi('jus', {maks: k => k.n === 2, nol: k => k.n === 12});

  /* ---------- 11c. bola yang dilempar ke atas: h(t) = −5t² + vt + awal ---------- */
  buat('lempar', isi => {
    const G = kisi({cx: 40, cy: 204, ux: 48, uy: 3.7, x: [0, 6], y: [0, 50], ly: 10, nx: 't (s)', ny: 'h (m)'}), judul = el('<div style="font:800 20px var(--display);margin-bottom:8px"></div>'); isi.appendChild(judul); const s = bidang(isi, 228, 'Grafik ketinggian bola terhadap waktu, dengan garis batas ketinggian'), [dasar, atas] = lapis(s, ''), k = kendali(isi), v = geser(k, 'Kecepatan awal', [10, 30, 5, 25], x => x + ' m/s', segar), a = geser(k, 'Tinggi awal', [0, 15, 5, 5], x => x + ' m', segar), b = geser(k, 'Batas ketinggian', [5, 45, 5, 30], x => x + ' m', segar), angka = hasil(isi, ['Paling tinggi', 'Di atas batas selama', 'Kembali ke tanah']); let henti = () => {};
    const f = t => -5 * t * t + v.v * t + a.v, T = () => (v.v + Math.sqrt(v.v ** 2 + 20 * a.v)) / 10, bola = t => { atas.innerHTML = bulat(G.X(t), G.Y(f(t)), '#e8702c', 9); };
    tombol(isi, 'Lempar', () => { henti(); henti = Alat.gerakkan(T(), bola); });
    function segar(){
      henti(); const tp = v.v / 10, M = f(tp), B = b.v, z = (M - B) / 5, d = z > 0 ? 2 * Math.sqrt(z) : 0, h = T(); judul.textContent = `h(t) = −5t² + ${v.v}t${suku(a.v)}`;
      dasar.innerHTML = G.o + (d ? `<rect x="${G.X(tp - d / 2)}" y="${G.Y(50)}" width="${r1(d * 48)}" height="${r1(50 * 3.7)}" fill="${H}" fill-opacity=".16"/>` : '') + G.kurva(f, D, '', 0, h) + `<path d="M${G.X(0)} ${G.Y(B)}H${G.X(6)}" stroke="${H}" stroke-width="2" stroke-dasharray="6 5"/>` + G.label + G.titik(tp, M, J, 6) + (d ? G.titik(tp - d / 2, B, H, 5) + G.titik(tp + d / 2, B, H, 5) : ''); bola(0);
      angka(desimal(M) + ' m', d ? (Number.isInteger(d * 10) ? '' : '± ') + desimal(d, 1) + ' s' : 'tidak sampai', (Number.isInteger(h * 10) ? '' : '± ') + desimal(h, 1) + ' s'); lapor(isi, {M, B, d});
    }
    segar();
  });
  misi('lempar', {empatlima: k => k.M === 45, dua: k => k.B === 15 && Math.abs(k.d - 2) < 1e-9});
})();
