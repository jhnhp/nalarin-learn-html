/* Alat bab Peluang. Bendanya render Blender, adegannya di contoh/blender/adegan_peluang.py.
   pasangan-dadu, lempar-koin, roda, venn, kartu, luas, kantong, enam, dua-arah, tes. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)';
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle') => teks(x, y, t, warna(SAMAR, `font-size:13px;font-weight:600;text-anchor:${a}`)), polos = (x, y, t, w = '#fff', u = 14) => `<text x="${r1(x)}" y="${r1(y)}" font-size="${u}" font-weight="700" text-anchor="middle" fill="${w}">${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  const fpb = (a, b) => b ? fpb(b, a % b) : a, sederhana = (a, b) => { const f = fpb(a, b) || 1; return b / f === 1 ? tulis(a / f) : `${a / f}/${b / f}`; }, pecahan = (a, b) => { const s = sederhana(a, b), t = `${a}/${b}`; return s === t ? t : `${t} = ${s}`; };
  // satu gambar dari lembar yang berisi beberapa gambar berjajar
  const potong = (nama, W, H_, x, y, w, h, k, j = 0, u = w, v = h) => `<svg x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" viewBox="${k * u} ${j * v} ${u} ${v}"><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H_}"/></svg>`;
  const mata = (n, putih, x, y, s) => potong('mata-dadu', 192, 64, x, y, s, s, n - 1, putih ? 1 : 0, 32, 32);

  /* ---------- 1. ruang sampel dua dadu ---------- */
  buat('pasangan-dadu', isi => {
    let cara = 0; const lihat = new Set(), pilih = segmen(isi, 'Pilih kejadian', ['Jumlahnya', 'Dobel', 'Ada angka 6'], i => { cara = i; Alat.tampil(k, i === 0); segar(); }), s = bidang(isi, 262, 'Tabel 36 pasangan mata dadu merah dan putih. Pasangan yang cocok diwarnai.'); s.style.marginTop = '12px'; const k = kendali(isi), g = geser(k, 'Jumlah kedua mata dadu', [2, 12, 1, 2], v => v, segar), angka = hasil(isi, ['Banyak cara', 'Peluangnya']);
    function segar(){
      const f = [(a, b) => a + b === g.v, (a, b) => a === b, (a, b) => a === 6 || b === 6][cara], U = 36, X = b => 68 + (b - 1) * 40, Y = a => 44 + (a - 1) * U; let o = '', n = 0;
      for(let i = 1; i <= 6; i++) o += mata(i, true, X(i) + 4, 8, 30) + mata(i, false, 28, Y(i) + 2, 30);
      for(let a = 1; a <= 6; a++) for(let b = 1; b <= 6; b++){ const ya = f(a, b); n += ya; o += `<rect x="${X(b)}" y="${Y(a)}" width="38" height="${U - 2}" rx="7" fill="${ya ? D : 'var(--surface-2)'}"/>` + polos(X(b) + 19, Y(a) + 22, `${a}, ${b}`, ya ? '#fff' : SAMAR, 14); }
      s.innerHTML = o; if(!cara) lihat.add(g.v); angka(`${n} dari 36`, pecahan(n, 36).split(' = ').pop()); lapor(isi, {cara, n, s: g.v, tiga: lihat.has(4) && lihat.has(10)});
    }
    pilih(0); segar();
  });
  misi('pasangan-dadu', {banyak: k => k.cara === 0 && k.s === 7, tiga: k => k.tiga, enam: k => k.cara === 2});

  /* ---------- 2. frekuensi relatif dari banyak lemparan ---------- */
  buat('lempar-koin', isi => {
    let n = 0, a = 0, jalur = [], akhir = 0; const X = v => 44 + 71 * Math.log10(Math.max(1, v)), Y = f => 168 - f * 150, s = bidang(isi, 206, 'Grafik frekuensi relatif sisi angka terhadap banyak lemparan'), lempar = k => { k = Math.min(k, 10000 - n); for(let i = 0; i < k; i++){ akhir = Math.random() < .5 ? 1 : 0; a += akhir; n++; if(n <= 30 || n % Math.ceil(n / 60) === 0 || i === k - 1) jalur.push([n, a / n]); } segar(); };
    tombol(isi, ['Lempar 10', () => lempar(10)], ['Lempar 100', () => lempar(100)], ['Lempar 1.000', () => lempar(1000)], ['Ulang', () => { n = a = 0; jalur = []; segar(); }]); const angka = hasil(isi, ['Banyak lemparan', 'Muncul angka', 'Frekuensi relatif']);
    function segar(){
      let o = ''; for(const f of [0, .25, .5, .75, 1]) o += `<path d="M44 ${Y(f)}H344" stroke="${f === .5 ? H : 'var(--line-2)'}" stroke-width="${f === .5 ? 2 : 1}" ${f === .5 ? 'stroke-dasharray="6 4"' : ''}/>` + kecil(38, Y(f) + 4.5, desimal(f), 'end'); for(const v of [1, 10, 100, 1000, 10000]) o += `<path d="M${X(v)} 168v5" stroke="var(--ink)"/>` + kecil(X(v), 188, tulis(v));
      s.innerHTML = o + `<path d="M44 168H346" stroke="var(--ink)" stroke-width="1.8"/>` + (jalur.length ? `<path d="M${jalur.map(([v, f]) => `${r1(X(v))} ${r1(Y(f))}`).join('L')}" fill="none" stroke="${D}" stroke-width="2.6" stroke-linejoin="round"/>` + `<circle cx="${r1(X(n))}" cy="${r1(Y(a / n))}" r="6" fill="${J}" stroke="var(--surface)" stroke-width="2"/>` + potong('dua-koin', 80, 40, 296, 0, 48, 48, akhir ? 0 : 1, 0, 40, 40) : kecil(194, 70, 'Lempar koinnya untuk mulai')) + kecil(344, 203, 'banyak lemparan', 'end');
      angka(tulis(n), tulis(a), n ? desimal(a / n, 3) : '–'); lapor(isi, {n, f: n ? a / n : null});
    }
    segar();
  });
  misi('lempar-koin', {jauh: k => k.n >= 10 && k.n <= 20 && Math.abs(k.f - .5) >= .1999, dekat: k => k.n >= 2000 && Math.abs(k.f - .5) <= .01});

  /* ---------- 3. roda dan kejadian sebaliknya ---------- */
  buat('roda', isi => {
    const s = bidang(isi, 200, 'Roda dengan delapan bagian. Bagian zonk berwarna merah.'), k = kendali(isi), g = geser(k, 'Bagian yang zonk', [0, 8, 1, 1], v => v + ' dari 8', segar), angka = hasil(isi, ['Peluang zonk', 'Peluang bukan zonk', 'Jumlahnya']);
    function segar(){
      const n = g.v, cx = 104, cy = 100, r = 88, P = a => [r1(cx + r * Math.sin(a)), r1(cy - r * Math.cos(a))]; let o = '';
      for(let i = 0; i < 8; i++){ const [x0, y0] = P(Math.PI / 4 * i), [x1, y1] = P(Math.PI / 4 * (i + 1)), m = Math.PI / 4 * (i + .5), z = i < n; o += `<path d="M${cx} ${cy}L${x0} ${y0}A${r} ${r} 0 0 1 ${x1} ${y1}Z" fill="${z ? 'var(--bad)' : H}" fill-opacity="${z ? .92 : .85}" stroke="var(--surface)" stroke-width="2.5"/>` + polos(cx + 62 * Math.sin(m), cy - 62 * Math.cos(m) + 5, z ? 'zonk' : 'hadiah', '#fff', 13); }
      const y = v => 180 - v * 20; s.innerHTML = o + `<circle cx="${cx}" cy="${cy}" r="11" fill="#c79a4b" stroke="var(--surface)" stroke-width="3"/><rect x="238" y="20" width="62" height="${n * 20}" fill="var(--bad)" fill-opacity=".92"/><rect x="238" y="${20 + n * 20}" width="62" height="${(8 - n) * 20}" fill="${H}" fill-opacity=".85"/>` + kecil(308, 25, '1', 'start') + kecil(308, 185, '0', 'start') + (n ? polos(269, 20 + n * 10 + 5, `${n}/8`) : '') + (n < 8 ? polos(269, 20 + n * 20 + (8 - n) * 10 + 5, `${8 - n}/8`) : '');
      angka(pecahan(n, 8).split(' = ').pop(), pecahan(8 - n, 8).split(' = ').pop(), '1'); lapor(isi, {n});
    }
    segar();
  });
  misi('roda', {seperempat: k => k.n === 2, sama: k => k.n === 4, pasti: k => k.n === 0});

  /* ---------- 4. diagram Venn 30 siswa ---------- */
  buat('venn', isi => {
    const s = bidang(isi, 196, 'Diagram Venn: lingkaran musik dan lingkaran film di dalam kotak 30 siswa'), k = kendali(isi), a = geser(k, 'Suka musik', [0, 30, 1, 14], v => v + ' siswa', segar), b = geser(k, 'Suka film', [0, 30, 1, 11], v => v + ' siswa', segar), c = geser(k, 'Suka keduanya', [0, 30, 1, 4], v => v + ' siswa', segar), angka = hasil(isi, ['Musik atau film', 'Peluangnya']), kata = kabar(isi);
    function segar(){
      const m = Math.min(a.v, b.v); if(c.v > m) c.v = m; const A = a.v, B = b.v, I = c.v, U = A + B - I, L = 30 - U, d = I === 0 ? 74 : I === m && m ? (A === B ? 0 : 13) : 46, ra = 62, rb = I === m && m && A !== B ? (B < A ? 34 : 62) : 62, rA = I === m && m && A !== B && A < B ? 34 : ra, x1 = 180 - d, x2 = 180 + d;
      s.innerHTML = `<rect x="14" y="10" width="332" height="176" rx="12" fill="var(--surface-2)" stroke="var(--line-2)"/><circle cx="${x1}" cy="98" r="${rA}" fill="${D}" fill-opacity=".28" stroke="${D}" stroke-width="2.4"/><circle cx="${x2}" cy="98" r="${rb}" fill="${J}" fill-opacity=".28" stroke="${J}" stroke-width="2.4"/>` + (d === 0 ? teks(180, 104, I, 'style="font-size:20px"') : I === m && m ? (B < A ? teks(x1 - 35, 104, A - I, 'style="font-size:20px"') + teks(x2, 104, I, 'style="font-size:20px"') : teks(x1, 104, I, 'style="font-size:20px"') + teks(x2 + 35, 104, B - I, 'style="font-size:20px"')) : teks(x1 - 24, 104, A - I, 'style="font-size:20px"') + (I ? teks(180, 104, I, 'style="font-size:20px"') : '') + teks(x2 + 24, 104, B - I, 'style="font-size:20px"')) + teks(x1 - rA * .7, 30, 'musik', warna(D)) + teks(x2 + rb * .7, 30, 'film', warna(J)) + teks(326, 176, L < 0 ? '?' : L, 'style="font-size:18px"');
      angka(L < 0 ? U + ' siswa?' : U + ' siswa', L < 0 ? '–' : pecahan(U, 30).split(' = ').pop()); kata(L < 0 ? `Jumlahnya ${U}, padahal siswanya hanya 30. Tambah yang suka keduanya.` : `${A} + ${B} − ${I} = <b>${U}</b>. Yang tidak suka musik maupun film ${L} siswa.`, L < 0 ? 'no' : ''); lapor(isi, {A, B, I, L});
    }
    segar();
  });
  misi('venn', {lepas: k => k.I === 0 && k.A > 0 && k.B > 0 && k.L >= 0, semua: k => k.L === 0 && k.I > 0, dalam: k => k.I === k.B && k.B > 0 && k.A > k.B && k.L >= 0});

  /* ---------- 5. dua kejadian di 52 kartu ---------- */
  buat('kartu', isi => {
    const N = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K'], S = ['♠', '♥', '♦', '♣'], E = [['K', (n, j) => n === 12], ['Q', (n, j) => n === 11], ['Merah', (n, j) => j === 1 || j === 2], ['Sekop', (n, j) => j === 0], ['Bergambar', (n, j) => n >= 10]]; let a = 2, b = 4;
    const judul = t => isi.appendChild(el(`<p style="font-size:14px;font-weight:600;color:var(--muted);margin:10px 0 6px">${t}</p>`)); judul('Kejadian A'); const pa = segmen(isi, 'Kejadian A', E.map(e => e[0]), i => { a = i; segar(); }); judul('Kejadian B'); const pb = segmen(isi, 'Kejadian B', E.map(e => e[0]), i => { b = i; segar(); }), s = bidang(isi, 168, '52 kartu remi. Kartu yang termasuk A, B, atau keduanya diberi warna berbeda.'); s.style.marginTop = '12px'; const angka = hasil(isi, ['A', 'B', 'A dan B', 'A atau B']), kata = kabar(isi);
    function segar(){
      let o = '', nA = 0, nB = 0, nI = 0; S.forEach((t, j) => N.forEach((n, i) => { const p = E[a][1](i, j), q = E[b][1](i, j); nA += p; nB += q; nI += p && q; const w = p && q ? H : p ? D : q ? J : null; o += `<rect x="${8 + i * 26.6}" y="${6 + j * 40}" width="24.6" height="36" rx="5" fill="${w || 'var(--surface-2)'}" ${w ? '' : 'stroke="var(--line-2)"'}/>` + polos(20.3 + i * 26.6, 21 + j * 40, n, w ? '#fff' : SAMAR, 13) + polos(20.3 + i * 26.6, 36 + j * 40, t, w ? '#fff' : j === 1 || j === 2 ? 'var(--bad)' : SAMAR, 14); }));
      s.innerHTML = o; const U = nA + nB - nI; angka(`${nA}/52`, `${nB}/52`, `${nI}/52`, `${U}/52`); kata(nI ? `${nA} + ${nB} − ${nI} = <b>${U}</b>. Kartu hijau terhitung dua kali, jadi dikurangi sekali.` : `Tidak ada kartu yang sama, jadi A dan B <b>saling lepas</b>: ${nA} + ${nB} = <b>${U}</b>.`, nI ? '' : 'ok'); lapor(isi, {I: nI, U});
    }
    pa(2); pb(4); segar();
  });
  misi('kartu', {lepas: k => k.I === 0, duadelapan: k => k.U === 28, duadua: k => k.U === 22});

  /* ---------- 6. model luas dua kejadian yang saling bebas ---------- */
  buat('luas', isi => {
    const s = bidang(isi, 206, 'Persegi yang dibagi menurut peluang lampu pertama dan lampu kedua hijau'), k = kendali(isi), p = geser(k, 'Lampu pertama hijau', [0, 1, .1, .7], v => desimal(v), segar), q = geser(k, 'Lampu kedua hijau', [0, 1, .1, .4], v => desimal(v), segar), angka = hasil(isi, ['Keduanya hijau', 'Tepat satu hijau', 'Tidak ada yang hijau']);
    function segar(){
      const a = +p.v.toFixed(1), b = +q.v.toFixed(1), x = 108, y = 30, U = 164, w = a * U, h = b * U, kotak = (X, Y, W, T, c, o, t) => W > 0 && T > 0 ? `<rect x="${r1(X)}" y="${r1(Y)}" width="${r1(W)}" height="${r1(T)}" fill="${c}" fill-opacity="${o}"/>` + (W > 32 && T > 18 ? polos(X + W / 2, Y + T / 2 + 5, desimal(t), o > .5 ? '#fff' : 'var(--ink)') : '') : '';
      s.innerHTML = kotak(x, y, w, h, H, .9, a * b) + kotak(x + w, y, U - w, h, J, .34, (1 - a) * b) + kotak(x, y + h, w, U - h, D, .26, a * (1 - b)) + kotak(x + w, y + h, U - w, U - h, 'var(--muted)', .16, (1 - a) * (1 - b)) + `<rect x="${x}" y="${y}" width="${U}" height="${U}" fill="none" stroke="var(--ink)" stroke-width="1.8"/>` + (w > 30 ? teks(x + w / 2, 20, desimal(a), warna(D)) : '') + (h > 14 ? teks(x - 8, y + h / 2 + 5, desimal(b), warna(J, 'text-anchor:end')) : '') + kecil(x + U + 8, y + 12, 'pertama →', 'start') + kecil(x - 8, y + U + 2, 'kedua ↓', 'end');
      const K = +(a * b).toFixed(2), T = +(a * (1 - b) + (1 - a) * b).toFixed(2); angka(desimal(K), desimal(T), desimal(1 - K - T)); lapor(isi, {K, T});
    }
    segar();
  });
  misi('luas', {seperempat: k => k.K === .25, duabelas: k => k.K === .12, tepat: k => k.T > .8});

  /* ---------- 7. mengambil bola, dikembalikan atau tidak ---------- */
  buat('kantong', isi => {
    let kembali = false, M = 6, K = 4, R = []; const pilih = segmen(isi, 'Cara mengambil', ['Tidak dikembalikan', 'Dikembalikan'], i => { kembali = !!i; ulang(); }), s = bidang(isi, 188, 'Stoples berisi bola merah dan kuning, dan bola yang sudah diambil'); s.style.marginTop = '12px'; const [bM, bK] = tombol(isi, ['Ambil merah', () => ambil('M')], ['Ambil kuning', () => ambil('K')], ['Ulang', () => ulang()]), angka = hasil(isi, ['Isi stoples', 'Peluang merah berikutnya']), kata = kabar(isi);
    const ulang = () => { M = 6; K = 4; R = []; segar(); }, ambil = w => { if(R.length >= 5) return; const n = M + K; R.push([w, w === 'M' ? M : K, n]); if(!kembali){ if(w === 'M') M--; else K--; } segar(); };
    function segar(){
      const n = M + K, bola = (w, x, y) => potong('dua-bola', 48, 24, x - 12, y - 12, 24, 24, w === 'M' ? 0 : 1), U = 'MKMMKMKMMK'; let o = '', m = 0, k = 0, i = 0; for(const w of U){ if(w === 'M' ? m < M : k < K){ w === 'M' ? m++ : k++; const b = Math.floor(i / 4), d = i % 4; o += bola(w, 44 + d * 23.5 + (b % 2 ? 9 : 0) - (b === 2 ? 4 : 0), 160 - b * 21); i++; } }
      const kali = R.map(([, a, b]) => `${a}/${b}`).join(' × '), pa = R.reduce((x, r) => x * r[1], 1), pb = R.reduce((x, r) => x * r[2], 1);
      s.innerHTML = o + `<image href="${GAMBAR}stoples.webp" x="17" y="26" width="130" height="150"/>` + kecil(258, 24, 'sudah diambil') + R.map(([w], j) => bola(w, 194 + j * 32, 52) + `<path d="M${194 + j * 32} 68v6" stroke="var(--line-2)" stroke-width="2"/>`).join('') + R.map(([, a, b], j) => teks(194 + j * 32, 92, a, 'style="font-size:15px"') + `<path d="M${184 + j * 32} 98h20" stroke="var(--ink)" stroke-width="1.6"/>` + teks(194 + j * 32, 115, b, 'style="font-size:15px"') + (j ? kecil(178 + j * 32, 103, '×') : '')).join('') + (R.length ? teks(258, 150, `= ${sederhana(pa, pb)}`, 'style="font-size:19px"') + kecil(258, 170, `kira-kira ${desimal(pa / pb, 3)}`) : kecil(258, 100, 'Ambil satu bola'));
      bM.disabled = !M || R.length >= 5; bK.disabled = !K || R.length >= 5; angka(`${M} merah, ${K} kuning`, n ? pecahan(M, n).split(' = ').pop() : '–'); kata(!R.length ? 'Mula-mula ada 6 bola merah dan 4 bola kuning.' : kembali ? 'Bolanya dikembalikan, jadi peluangnya tidak berubah.' : 'Isi stoplesnya berkurang, jadi peluang berikutnya ikut berubah.'); lapor(isi, {kembali, R: R.map(r => r[0]).join(''), setengah: M === K});
    }
    pilih(0); segar();
  });
  misi('kantong', {duamerah: k => !k.kembali && k.R.startsWith('MM'), setengah: k => !k.kembali && k.setengah && k.R.length > 0, tetap: k => k.kembali && k.R.length >= 2});

  /* ---------- 8. paling sedikit satu angka 6 ---------- */
  buat('enam', isi => {
    const s = bidang(isi, 204, 'Peluang muncul angka 6 paling sedikit satu kali untuk 1 sampai 20 lemparan'), k = kendali(isi), g = geser(k, 'Banyak lemparan (n)', [1, 20, 1, 1], v => v + ' kali', segar), angka = hasil(isi, ['Tidak pernah muncul 6', 'Paling sedikit satu 6']);
    function segar(){
      const n = g.v, P = m => 1 - Math.pow(5 / 6, m), X = i => 42 + (i - 1) * 15.4, Y = f => 172 - f * 150; let o = ''; for(const f of [0, .5, 1]) o += `<path d="M38 ${Y(f)}H350" stroke="${f === .5 ? H : 'var(--line-2)'}" stroke-width="${f === .5 ? 2 : 1}" ${f === .5 ? 'stroke-dasharray="6 4"' : ''}/>` + kecil(33, Y(f) + 4.5, desimal(f), 'end');
      for(let i = 1; i <= 20; i++) o += `<rect x="${r1(X(i))}" y="${r1(Y(P(i)))}" width="12.4" height="${r1(P(i) * 150)}" rx="2" fill="${i === n ? J : D}" fill-opacity="${i === n ? 1 : .45}"/>` + (i % 5 === 0 || i === 1 ? kecil(X(i) + 6, 190, i) : '');
      s.innerHTML = o + `<path d="M38 172H350" stroke="var(--ink)" stroke-width="1.8"/>`; angka(desimal(1 - P(n), 3), desimal(P(n), 3)); lapor(isi, {n});
    }
    segar();
  });
  misi('enam', {setengah: k => k.n === 4, sembilan: k => k.n === 13});

  /* ---------- 9. tabel dua arah 200 siswa ---------- */
  buat('dua-arah', isi => {
    const T = [[18, 102], [36, 44]], siapa = ['Semua siswa', 'Yang sarapan', 'Yang tidak sarapan', 'Yang mengantuk'], cari = ['Mengantuk', 'Tidak sarapan']; let a = 0, b = 0; const judul = t => isi.appendChild(el(`<p style="font-size:14px;font-weight:600;color:var(--muted);margin:10px 0 6px">${t}</p>`)); judul('Dari siapa?'); const pa = segmen(isi, 'Dari siapa', siapa, i => { a = i; segar(); }); judul('Yang dicari'); const pb = segmen(isi, 'Yang dicari', cari, i => { b = i; segar(); }), s = bidang(isi, 168, 'Tabel dua arah: sarapan atau tidak, dan mengantuk atau tidak'); s.style.marginTop = '12px'; const angka = hasil(isi, ['Hitungannya', 'Peluangnya']);
    function segar(){
      const di = [() => true, r => r === 0, r => r === 1, (r, c) => c === 0][a], ya = [(r, c) => c === 0, r => r === 1][b], X = c => 116 + c * 84, Y = r => 42 + r * 42; let o = teks(158, 30, 'mengantuk', 'style="font-size:13px"') + teks(242, 30, 'tidak', 'style="font-size:13px"') + kecil(322, 30, 'jumlah') + teks(106, 68, 'sarapan', 'style="font-size:13px;text-anchor:end"') + teks(106, 110, 'tidak sarapan', 'style="font-size:13px;text-anchor:end"') + kecil(106, 152, 'jumlah', 'end'), n = 0, m = 0;
      for(let r = 0; r < 2; r++) for(let c = 0; c < 2; c++){ const p = di(r, c), q = p && ya(r, c); n += p ? T[r][c] : 0; m += q ? T[r][c] : 0; o += `<rect x="${X(c)}" y="${Y(r)}" width="82" height="40" rx="8" fill="${q ? H : p ? D : 'var(--surface-2)'}" fill-opacity="${q ? .92 : p ? .26 : 1}"/>` + polos(X(c) + 41, Y(r) + 26, T[r][c], q ? '#fff' : p ? 'var(--ink)' : SAMAR, 17); }
      o += kecil(322, 68, 120) + kecil(322, 110, 80) + kecil(157, 152, 54) + kecil(241, 152, 146) + kecil(322, 152, 200); s.innerHTML = o; angka(`${m}/${n}`, desimal(m / n)); lapor(isi, {a, b, f: +(m / n).toFixed(3)});
    }
    pa(0); pb(0); segar();
  });
  misi('dua-arah', {sarapan: k => k.a === 1 && k.b === 0, tanpa: k => k.a === 2 && k.b === 0, balik: k => k.a === 3 && k.b === 1});

  /* ---------- 10. seribu orang yang dites ---------- */
  buat('tes', isi => {
    const s = bidang(isi, 226, 'Seribu titik, satu titik untuk satu orang. Warnanya menunjukkan sakit atau tidak dan hasil tesnya.'), k = kendali(isi), a = geser(k, 'Yang benar-benar sakit', [1, 50, 1, 2], v => v + '%', segar), b = geser(k, 'Orang sehat yang dinyatakan positif', [1, 20, 1, 10], v => v + '%', segar), angka = hasil(isi, ['Sakit dan positif', 'Sehat tetapi positif', 'Peluang sakit kalau positif']);
    function segar(){
      const S = a.v * 10, P = Math.round(S * .95), F = Math.round((1000 - S) * b.v / 100); let o = ''; for(let i = 0; i < 1000; i++){ const x = 13 + (i % 40) * 8.57, y = 9 + Math.floor(i / 40) * 7.7; o += `<circle cx="${r1(x)}" cy="${r1(y)}" r="2.9" fill="${i < P ? 'var(--bad)' : i < S ? 'var(--surface)' : i < S + F ? J : 'var(--line-2)'}" ${i >= P && i < S ? 'stroke="var(--bad)" stroke-width="1.4"' : ''}/>`; }
      s.innerHTML = o + `<circle cx="20" cy="212" r="5" fill="var(--bad)"/>` + kecil(30, 217, 'sakit, positif', 'start') + `<circle cx="142" cy="212" r="5" fill="${J}"/>` + kecil(152, 217, 'sehat, positif', 'start') + `<circle cx="268" cy="212" r="5" fill="var(--line-2)"/>` + kecil(278, 217, 'negatif', 'start'); angka(P + ' orang', F + ' orang', desimal(P / (P + F), 2)); lapor(isi, {s: a.v, f: b.v, p: P / (P + F)});
    }
    segar();
  });
  misi('tes', {tesnya: k => k.s === 2 && k.p > .5, penyakitnya: k => k.f === 10 && k.p > .5});
})();
