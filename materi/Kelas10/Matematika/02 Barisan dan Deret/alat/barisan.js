/* Alat bab Barisan dan Deret.
   Pelajaran 1-4: pola, tangga, tengah, tiga, pasang.
   Pelajaran 5-9: lipat, rasio, catur, sisa, pantul, bunga. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan} = Alat;
  const D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)', BIRU = '#2f62d9', JINGGA = '#c96a10', r1 = v => +v.toFixed(1);
  const desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const naik = n => String(n).replace(/[-\d]/g, c => c === '-' ? '⁻' : '⁰¹²³⁴⁵⁶⁷⁸⁹'[c]), turun = n => String(n).replace(/\d/g, c => '₀₁₂₃₄₅₆₇₈₉'[c]);
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`;
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const kotak = (x, y, w, h, isi, a = '') => `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(Math.max(0, w))}" height="${r1(Math.max(0, h))}" rx="3" fill="${isi}" ${a}/>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, t, fn) => { const d = el(`<div class="deret"><button type="button" class="btn sm">${t}</button></div>`); isi.appendChild(d); d.firstChild.onclick = fn; return d.firstChild; };

  /* ---------- 1. menebak susunan berikutnya ---------- */
  buat('pola', isi => {
    const S = [['Tanda tambah', k => { const P = [[0, 0]]; for(let i = 1; i < k; i++) P.push([i, 0], [-i, 0], [0, i], [0, -i]); return P; }, 'Setiap langkah bertambah 4, jadi rumusnya 4n − 3.'], ['Segitiga', k => { const P = []; for(let i = 0; i < k; i++) for(let j = 0; j <= i; j++) P.push([j - i / 2, (i - (k - 1) / 2) * .9]); return P; }, 'Tambahannya 2, 3, 4, lalu 5. Selisihnya sendiri ikut bertambah.'], ['Persegi', k => { const P = []; for(let i = 0; i < k; i++) for(let j = 0; j < k; j++) P.push([i - (k - 1) / 2, j - (k - 1) / 2]); return P; }, 'Banyaknya n × n, jadi rumusnya n².']];
    let n = 0, buka = false; const pilih = segmen(isi, 'Pilih pola', S.map(x => x[0]), i => { n = i; buka = false; g.v = 9; segar(); }), s = bidang(isi, 168, 'Empat susunan batu dan satu susunan yang belum dibuka'); s.style.marginTop = '12px'; const k = kendali(isi), g = geser(k, 'Tebakanmu untuk susunan ke-5', [5, 30, 1, 9], v => v + ' batu', () => { buka = false; segar(); }); const kata = kabar(isi); tombol(isi, 'Buka susunan ke-5', () => { buka = true; segar(); });
    function segar(){
      const f = S[n][1], X = [24, 72, 132, 206, 304], U = [11, 11, 11, 11, 11]; let o = '';
      for(let i = 1; i <= 5; i++){ const P = f(i), x = X[i - 1]; if(i === 5 && !buka) o += `<rect x="${x - 48}" y="26" width="98" height="98" rx="12" fill="none" stroke="${J}" stroke-width="2.4" stroke-dasharray="6 5"/>` + teks(x, 86, '?', warna(J, 'font-size:34px')); else o += P.map(([a, b]) => `<circle cx="${r1(x + a * U[i - 1])}" cy="${r1(75 + b * U[i - 1])}" r="4.9" fill="${i === 5 ? J : D}"/>`).join(''); o += teks(x, 150, i === 5 && !buka ? 'ke-5' : P.length, warna(i === 5 ? J : 'var(--ink)', 'font-size:16px')); }
      s.innerHTML = o; const benar = f(5).length, pas = g.v === benar; kata(!buka ? 'Berapa batu di susunan ke-5? Tebak dulu, lalu buka.' : pas ? `Tepat, ${benar} batu. ${S[n][2]}` : `Isinya ${benar} batu, tebakanmu ${g.v}. Perhatikan tambahannya dari susunan ke susunan.`, !buka ? '' : pas ? 'ok' : 'no'); lapor(isi, {n, pas: buka && pas});
    }
    pilih(0); segar();
  });
  misi('pola', {tambah: k => k.n === 0 && k.pas, segitiga: k => k.n === 1 && k.pas, persegi: k => k.n === 2 && k.pas});

  /* ---------- 2. anak tangga yang naiknya tetap ---------- */
  buat('tangga', isi => {
    const s = bidang(isi, 232, 'Delapan anak tangga. Tinggi setiap anak tangga adalah satu suku barisan.'), k = kendali(isi), a = geser(k, 'Suku pertama a', [2, 20, 1, 6], v => v, segar), b = geser(k, 'Beda b', [-3, 8, 1, 4], v => tulis(v), segar), n = geser(k, 'Lihat suku ke-', [1, 8, 1, 4], v => v, segar), kata = kabar(isi);
    function segar(){
      const A = a.v, B = b.v, N = n.v, U = i => A + i * B, maks = Math.max(24, U(7), A), S = 158 / maks, y = 188; let o = '';
      for(let i = 0; i < 8; i++){ const u = U(i), h = u * S, x = 10 + i * 43; o += u >= 0 ? kotak(x, y - h, 42, h, i === N - 1 ? BIRU : 'var(--line-2)') : kotak(x, y, 42, -h, 'var(--bad)', 'opacity=".5"'); if(i && i < N && B) { const p = U(i - 1) * S, l = Math.abs(B) * S; o += kotak(x, y - Math.max(h, p), 5, l, JINGGA); } o += teks(x + 21, Math.min(y - 5, y - h - 6), tulis(u), warna(i === N - 1 ? D : SAMAR, i === N - 1 ? 'font-size:17px' : '')) + teks(x + 21, Math.max(y, y - h) + 18, i + 1, warna(SAMAR, 'font-weight:600')); }
      s.innerHTML = o + `<path d="M8 ${y}H352" stroke="var(--ink)" stroke-width="1.8"/>`; kata(`U${turun(N)} = ${A} + ${N - 1} × ${B < 0 ? '(' + tulis(B) + ')' : B} = <b>${tulis(U(N - 1))}</b>. ${N === 1 ? 'Suku pertama belum ditambah beda.' : `Dari suku pertama, bedanya dipakai ${N - 1} kali.`}`); lapor(isi, {A, B, u6: U(5), N});
    }
    segar();
  });
  misi('tangga', {empatpuluh: k => k.A === 5 && k.u6 === 40 && k.N === 6, turun: k => k.B < 0});

  /* ---------- 3. meratakan dua tumpukan ---------- */
  buat('tengah', isi => {
    let p = 0; const s = bidang(isi, 212, 'Tumpukan kiri dan kanan. Balok dipindahkan dari yang tinggi ke yang rendah sampai sama.'), k = kendali(isi), x = geser(k, 'Suku kiri', [1, 14, 1, 4], v => v, ulang), y = geser(k, 'Suku kanan', [1, 14, 1, 10], v => v, ulang); const kata = kabar(isi); tombol(isi, 'Pindahkan satu balok', () => { const d = Math.abs(x.v - y.v); if(d - 2 * p >= 2) p++; else p = 0; segar(); }); function ulang(){ p = 0; segar(); }
    function segar(){
      const A = x.v, B = y.v, t = Math.sign(B - A), a = A + t * p, b = B - t * p, d = Math.abs(A - B), rata = Math.abs(a - b) <= 1, U = 11.6, dasar = 184; let o = '';
      const tumpuk = (cx, n, asal, w) => { let q = ''; for(let i = 0; i < n; i++) q += kotak(cx - 34, dasar - (i + 1) * U + 1, 68, U - 2, i < asal ? w : JINGGA); return q + teks(cx, dasar + 20, n, 'style="font-size:17px"'); };
      o = tumpuk(80, a, Math.min(A, a), BIRU) + tumpuk(280, b, Math.min(B, b), BIRU); const m = (A + B) / 2; o += `<path d="M36 ${r1(dasar - m * U)}H324" stroke="${H}" stroke-width="2.4" stroke-dasharray="6 4"/>` + teks(180, dasar - m * U - 8, desimal(m, 1), warna(H, 'font-size:18px')) + `<path d="M20 ${dasar}H340" stroke="var(--ink)" stroke-width="1.8"/>`; s.innerHTML = o;
      kata(d === 0 ? 'Keduanya sudah sama.' : rata && p ? (d % 2 ? `Sisa selisih 1, jadi suku tengahnya tidak bulat: <b>${desimal(m, 1)}</b>.` : `Rata. Suku tengahnya <b>${m}</b>, dan bedanya ${tulis(m - A)}.`) : `Jumlahnya selalu ${A} + ${B} = ${A + B}.`, rata && p ? 'ok' : ''); lapor(isi, {m, rata: d === 0 || (rata && p > 0), A, B});
    }
    segar();
  });
  misi('tengah', {rata: k => k.A === 4 && k.B === 10 && k.rata, duabelas: k => k.m === 12 && k.A !== k.B, koma: k => k.m % 1 !== 0 && k.rata});

  /* ---------- 3b. tiga bilangan berjumlah 36 ---------- */
  buat('tiga', isi => {
    const s = bidang(isi, 168, 'Tiga batang: suku kiri, tengah, dan kanan'), k = kendali(isi), b = geser(k, 'Beda b', [0, 11, 1, 2], v => v, segar), angka = hasil(isi, ['Jumlahnya', 'Hasil kalinya']), kata = kabar(isi);
    function segar(){
      const B = b.v, T = [12 - B, 12, 12 + B], S = 5.2, y = 134; s.innerHTML = T.map((v, i) => kotak(60 + i * 90, y - v * S, 60, v * S, i === 1 ? BIRU : 'var(--line-2)') + (i === 2 && B ? kotak(60 + i * 90, y - v * S, 60, B * S, JINGGA) : '') + (i === 0 && B ? `<rect x="61" y="${r1(y - 12 * S)}" width="58" height="${r1(B * S)}" fill="none" stroke="${JINGGA}" stroke-width="1.8" stroke-dasharray="4 3"/>` : '') + teks(90 + i * 90, y + 20, v, 'style="font-size:17px"')).join('') + `<path d="M40 ${y}H320" stroke="var(--ink)" stroke-width="1.8"/>`;
      const P = T[0] * T[1] * T[2]; angka(36, tulis(P)); kata(`(12 − ${B}) + 12 + (12 + ${B}) = 36. Bedanya selalu saling menghapus.`); lapor(isi, {P});
    }
    segar();
  });
  misi('tiga', {cari: k => k.P === 1428});

  /* ---------- 4. dua tumpukan yang saling melengkapi ---------- */
  buat('pasang', isi => {
    let gabung = false; const s = bidang(isi, 236, 'Batang yang naik teratur, dan salinannya yang dibalik di atasnya'), k = kendali(isi), a = geser(k, 'Suku pertama', [1, 8, 1, 3], v => v, segar), b = geser(k, 'Beda', [0, 3, 1, 1], v => v, segar), n = geser(k, 'Banyak suku', [2, 10, 1, 6], v => v, segar), kata = kabar(isi), t = tombol(isi, 'Pasang salinan yang dibalik', () => { gabung = !gabung; segar(); });
    function segar(){
      const A = a.v, B = b.v, N = n.v, U = i => A + i * B, L = U(N - 1), T = A + L, S = Math.min(13, 196 / T), w = Math.min(38, 300 / N), x0 = 180 - w * N / 2, y = 210; let o = '';
      for(let i = 0; i < N; i++){ const u = U(i); for(let j = 0; j < u; j++) o += kotak(x0 + i * w + 1, y - (j + 1) * S + .6, w - 2, S - 1.2, BIRU); if(gabung) for(let j = u; j < T; j++) o += kotak(x0 + i * w + 1, y - (j + 1) * S + .6, w - 2, S - 1.2, JINGGA); o += teks(x0 + (i + .5) * w, y + 18, u, warna(SAMAR)); }
      if(gabung) o += teks(x0 - 8, y - T * S / 2 + 5, T, warna(H, 'text-anchor:end;font-size:18px')); s.innerHTML = o; const tot = N * T / 2; t.textContent = gabung ? 'Lepas salinannya' : 'Pasang salinan yang dibalik';
      kata(gabung ? `Persegi panjangnya ${N} × ${T} = ${N * T}. Yang biru setengahnya: <b>${tulis(tot, tot % 1 ? 1 : 0)}</b>.` : `Berapa jumlah ${Array.from({length: Math.min(N, 3)}, (_, i) => U(i)).join(' + ')}${N > 3 ? ' + … + ' + L : ''}?`, gabung ? 'ok' : ''); lapor(isi, {gabung, tot, N});
    }
    segar();
  });
  misi('pasang', {satu: k => k.gabung, enampuluh: k => k.gabung && k.tot === 60});

  /* ---------- 5. melipat kertas setebal 0,1 mm ---------- */
  buat('lipat', isi => {
    const s = bidang(isi, 178, 'Tumpukan lapisan kertas dilihat dari samping'), k = kendali(isi), g = geser(k, 'Banyak lipatan', [0, 24, 1, 1], v => v + ' kali', segar), angka = hasil(isi, ['Banyak lapis', 'Tebalnya']), kata = kabar(isi);
    const BANDING = [[0, 'Masih setipis selembar kertas.'], [3, 'Kira-kira setebal kartu.'], [6, 'Setebal buku tulis. Kertas sungguhan sudah sulit dilipat lagi.'], [10, 'Setebal beberapa kamus yang ditumpuk.'], [14, 'Setinggi orang dewasa.'], [16, 'Lebih tinggi daripada pintu rumah.'], [20, 'Setinggi gedung 30 lantai.'], [23, 'Lebih tinggi daripada Burj Khalifa (828 m).']];
    function segar(){
      const n = g.v, m = 2 ** n, t = m * .1, h = Math.min(132, n <= 5 ? m * 4 : 128), garis = Math.min(m, 32); let o = ''; for(let i = 0; i < garis; i++) o += `<rect x="90" y="${r1(156 - (i + 1) * h / garis)}" width="180" height="${r1(Math.max(1.4, h / garis - .9))}" fill="${i % 2 ? '#8fb4f2' : '#5f8fe6'}"/>`; if(m > 32) o += `<path d="M84 92l24 -8l24 14l24 -14l24 14l24 -14l24 14l24 -14l24 8" fill="none" stroke="var(--surface)" stroke-width="7"/>` + teks(180, 172, 'lapisannya terlalu banyak untuk digambar', warna(SAMAR, 'font-size:13px;font-weight:600')); s.innerHTML = o + teks(180, 146 - h, `${tulis(m)} lapis`, warna(D, 'font-size:16px'));
      angka(`2${naik(n)} = ${tulis(m)}`, t < 10 ? desimal(t, 1) + ' mm' : t < 1000 ? desimal(t / 10, 1) + ' cm' : desimal(t / 1000, 1) + ' m'); kata(BANDING.filter(x => x[0] <= n).pop()[1]); lapor(isi, {n, t});
    }
    segar();
  });
  misi('lipat', {seratus: k => k.n === 7, meter: k => k.n === 14});

  /* ---------- 5b. suku pertama dan rasio ---------- */
  buat('rasio', isi => {
    const s = bidang(isi, 206, 'Enam suku pertama barisan geometri'), k = kendali(isi), a = geser(k, 'Suku pertama a', [1, 96, 1, 4], v => v, segar), r = geser(k, 'Rasio r', [.5, 3, .5, 2], v => desimal(v), segar), kata = kabar(isi);
    function segar(){
      const A = a.v, R = r.v, U = i => A * R ** i, maks = Math.max(U(0), U(5)), y = 172; s.innerHTML = Array.from({length: 6}, (_, i) => { const h = U(i) / maks * 138, x = 14 + i * 56; return kotak(x, y - h, 46, h, i ? 'var(--line-2)' : BIRU) + teks(x + 23, y - h - 6, desimal(U(i), 1), warna(i ? 'var(--ink)' : D)) + teks(x + 23, y + 18, i + 1, warna(SAMAR, 'font-weight:600')); }).join('') + `<path d="M8 ${y}H352" stroke="var(--ink)" stroke-width="1.8"/>`;
      kata(`U₆ = ${A} × ${desimal(R)}⁵ = <b>${desimal(U(5), 2)}</b>. Dari suku pertama, rasionya dipakai 5 kali.`); lapor(isi, {A, R, u6: U(5)});
    }
    segar();
  });
  misi('rasio', {tujuhlapan: k => k.R === 2 && k.u6 === 160, turun: k => k.u6 === 3 && k.R < 1, tetap: k => k.R === 1});

  /* ---------- 6. beras di papan catur ---------- */
  buat('catur', isi => {
    const s = bidang(isi, 220, 'Papan catur. Petak yang sudah terisi berwarna.'), k = kendali(isi), g = geser(k, 'Isi sampai petak ke-', [1, 64, 1, 4], v => v, segar), angka = hasil(isi, ['Di petak ini', 'Seluruhnya']), kata = kabar(isi), besar = v => v.toString().replace(/\B(?=(\d{3})+$)/g, '.');
    const sebut = v => { const n = Number(v); if(n < 1e9) return besar(v); const i = n >= 1e18 ? [1e18, 'triliun juta'] : n >= 1e15 ? [1e15, 'kuadriliun'] : n >= 1e12 ? [1e12, 'triliun'] : [1e9, 'miliar']; return '± ' + desimal(n / i[0], 1) + ' ' + i[1]; };
    function segar(){
      const n = g.v, U = 24; let o = ''; for(let i = 0; i < 64; i++){ const x = 84 + (i % 8) * U, y = 12 + Math.floor(i / 8) * U, isi_ = i < n, ini = i === n - 1; o += `<rect x="${x}" y="${y}" width="${U}" height="${U}" fill="${ini ? JINGGA : isi_ ? ((i + (i >> 3)) % 2 ? '#4f7de6' : '#2f62d9') : (i + (i >> 3)) % 2 ? 'var(--line-2)' : 'var(--surface)'}" stroke="var(--line-2)"/>`; if(i < 7 && isi_) o += `<text x="${x + 12}" y="${y + 17}" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">${2 ** i}</text>`; }
      s.innerHTML = o; const u = 1n << BigInt(n - 1), t = (1n << BigInt(n)) - 1n; angka(sebut(u), sebut(t)); kata(`Seluruhnya selalu <b>satu kurang dari petak berikutnya</b>: 2${naik(n)} − 1${n <= 20 ? ' = ' + besar(t) : ''}.`); lapor(isi, {n, t: Number(t)});
    }
    segar();
  });
  misi('catur', {seribu: k => k.n === 10, penuh: k => k.n === 64});

  /* ---------- 7. yang tersisa makin sedikit ---------- */
  buat('sisa', isi => {
    const s = bidang(isi, 176, 'Batang panjang yang terisi sedikit demi sedikit sampai mendekati batasnya'), k = kendali(isi), r = geser(k, 'Rasio r', [.1, 1.2, .1, .5], v => desimal(v, 1), segar), n = geser(k, 'Banyak suku', [1, 20, 1, 3], v => v, segar), kata = kabar(isi);
    function segar(){
      const R = r.v, N = n.v, tumbuh = R < .999, batas = tumbuh ? 1 / (1 - R) : 0, X = v => 16 + v * 300 / (tumbuh ? batas : 20); let o = '', x = 0; o += `<rect x="16" y="50" width="328" height="44" rx="5" fill="var(--line-2)" opacity=".6"/>`;
      for(let i = 0; i < N; i++){ const u = R ** i, p = Math.min(X(x), 344), q = Math.min(X(x + u), 344); if(q - p > .3) o += `<rect x="${r1(p)}" y="50" width="${r1(Math.max(.4, q - p - (q - p > 3 ? 1 : 0)))}" height="44" fill="${i % 2 ? '#6d95ee' : BIRU}"/>` + (q - p > 34 ? `<text x="${r1((p + q) / 2)}" y="77" font-size="13" font-weight="700" text-anchor="middle" fill="#fff">${desimal(u, 2)}</text>` : ''); x += u; }
      if(tumbuh) o += `<path d="M${r1(X(batas))} 34V108" stroke="${H}" stroke-width="3"/>` + teks(X(batas), 26, 'batas ' + desimal(batas, 2), warna(H, 'text-anchor:end;font-size:16px')); o += teks(16, 130, `Jumlah ${N} suku`, warna(SAMAR, 'text-anchor:start;font-weight:600')) + teks(16, 156, desimal(x, 4), warna(D, 'text-anchor:start;font-size:24px')); s.innerHTML = o;
      kata(tumbuh ? `Sisa menuju batas tinggal <b>${desimal(batas - x, 4) === '0' ? 'kurang dari 0,0001' : desimal(batas - x, 4)}</b>.` : `Sukunya ${R > 1.001 ? 'makin besar' : 'tetap 1'}, jadi jumlahnya melewati batas mana pun.`, tumbuh ? '' : 'no'); lapor(isi, {R: r1(R), N, dekat: tumbuh && batas - x < .01});
    }
    segar();
  });
  misi('sisa', {dekat: k => k.R === .5 && k.dekat, lima: k => k.R === .8, lepas: k => k.R >= 1 && k.N === 20});

  /* ---------- 8. bola yang memantul ---------- */
  buat('pantul', isi => {
    let henti = null; const s = bidang(isi, 216, 'Lintasan bola dari samping, dengan ruas turun dan naik'), k = kendali(isi), h = geser(k, 'Tinggi awal', [2, 10, 1, 4], v => v + ' m', segar), r = geser(k, 'Pantulan dibanding sebelumnya', [.2, .8, .1, .7], v => desimal(v, 1), segar), angka = hasil(isi, ['Turun', 'Naik', 'Seluruhnya']), kata = kabar(isi); tombol(isi, 'Jatuhkan', jatuh);
    const T = () => { const H0 = h.v, R = r.v, P = [[0, H0, 0]]; let t = Math.sqrt(H0), x = t; P.push([x, 0, H0]); let L = H0; for(let i = 1; i < 14; i++){ const u = H0 * R ** i, d = Math.sqrt(u); P.push([x + d, u, L + u], [x + 2 * d, 0, L + 2 * u]); L += 2 * u; x += 2 * d; } return P; };
    const letak = (P, t) => { let i = 1; while(i < P.length - 1 && P[i][0] < t) i++; const [a, p] = P[i - 1], [b, q] = P[i], naikkah = q > p, u = Math.min(1, (t - a) / Math.max(1e-6, b - a)); return naikkah ? q - (q - p) * (1 - u) ** 2 : p - (p - q) * u * u; };
    function gambar(P, t){ const H0 = h.v, akhir = P[P.length - 1][0], X = v => 24 + v * 318 / akhir, Y = v => 186 - v * 158 / H0; let d = ''; for(let i = 0; i <= 240; i++){ const v = t * i / 240; d += (i ? 'L' : 'M') + r1(X(v)) + ' ' + r1(Y(letak(P, v))); } let o = `<path d="M8 194H352" stroke="var(--ink)" stroke-width="2"/><path d="${d}" fill="none" stroke="${D}" stroke-width="2.6"/>`; for(let i = 0; i < 4; i++){ const [a, u] = P[i ? 2 * i : 0]; if(a <= t + 1e-6) o += teks(X(a) + (i ? 0 : 8), Y(u) - 14 + (i ? 0 : 6), desimal(u) + ' m', warna(i ? J : D, i ? '' : 'text-anchor:start')); } s.innerHTML = o + `<circle cx="${r1(X(t))}" cy="${r1(Y(letak(P, t)))}" r="8" fill="#c7d63a" stroke="#8d9a1e" stroke-width="1.6"/>`; }
    function segar(){ if(henti) henti(); henti = null; const H0 = h.v, R = r.v, P = T(), tu = H0 / (1 - R), na = H0 * R / (1 - R); gambar(P, P[P.length - 1][0]); angka(desimal(tu) + ' m', desimal(na) + ' m', desimal(tu + na) + ' m'); kata(`Turun: ${H0} : (1 − ${desimal(R)}) = <b>${desimal(tu)} m</b>. Naik: jaraknya sama, tetapi tanpa ${H0} m yang pertama.`); lapor(isi, {H0, R: r1(R), L: tu + na}); }
    function jatuh(){ if(henti) henti(); const P = T(), a = P[P.length - 1][0]; henti = gerakkan(3.4, t => gambar(P, a * t / 3.4), () => { henti = null; }); }
    segar();
  });
  misi('pantul', {duapuluh: k => k.H0 === 5 && k.L > 19.99 && k.L < 20.01, setengah: k => k.R === .5, jauh: k => k.L > 50});

  /* ---------- 9. bunga tunggal dan majemuk ---------- */
  buat('bunga', isi => {
    const s = bidang(isi, 226, 'Batang ganda setiap lima tahun: bunga tunggal dan bunga majemuk'), k = kendali(isi), p = geser(k, 'Bunga per tahun', [1, 12, 1, 6], v => v + '%', segar), t = geser(k, 'Lama menabung', [1, 30, 1, 10], v => v + ' tahun', segar), angka = hasil(isi, ['Tunggal', 'Majemuk']), kata = kabar(isi);
    function segar(){
      const i = p.v / 100, n = t.v, a = x => 1 + i * x, b = x => (1 + i) ** x, U = 156 / Math.max(3, b(30)), y = 190, X = x => 34 + x * 10; let o = '', langkah = b(30) > 12 ? 10 : b(30) > 4 ? 2 : 1; for(let v = 0; v * U <= 160; v += langkah) o += `<path d="M34 ${r1(y - v * U)}H342" stroke="var(--line-2)"/>` + (v ? teks(28, y - v * U + 5, v, warna(SAMAR, 'text-anchor:end;font-size:13px;font-weight:600')) : ''); let d = ''; for(let x = 0; x <= 30; x += .5) d += (x ? 'L' : 'M') + r1(X(x)) + ' ' + r1(y - b(x) * U);
      o += `<path d="M34 ${r1(y - U)}L${X(30)} ${r1(y - a(30) * U)}" stroke="${D}" stroke-width="3"/><path d="${d}" fill="none" stroke="${J}" stroke-width="3"/><path d="M${X(n)} ${y}V${r1(y - b(n) * U)}" stroke="${SAMAR}" stroke-width="1.6" stroke-dasharray="4 3"/><circle cx="${X(n)}" cy="${r1(y - a(n) * U)}" r="6" fill="${D}" stroke="var(--surface)" stroke-width="2"/><circle cx="${X(n)}" cy="${r1(y - b(n) * U)}" r="6" fill="${J}" stroke="var(--surface)" stroke-width="2"/><path d="M34 ${y}H346" stroke="var(--ink)" stroke-width="1.8"/>`; for(let x = 0; x <= 30; x += 10) o += teks(X(x), y + 18, x, warna(SAMAR, 'font-weight:600')); s.innerHTML = o + teks(34, 14, 'juta rupiah', warna(SAMAR, 'text-anchor:start;font-size:13px;font-weight:600')) + teks(200, y + 34, 'tahun', warna(SAMAR, 'font-size:13px;font-weight:600'));
      const rp = v => 'Rp' + tulis(Math.round(v * 1e6)); const muat = v => 'Rp' + desimal(v) + ' juta'; angka(muat(a(n)), muat(b(n))); kata(`Dari Rp1.000.000. Tunggal ditambah Rp${tulis(i * 1e6)} setiap tahun, majemuk dikali ${desimal(1 + i)} setiap tahun. Selisihnya <b>${rp(b(n) - a(n))}</b>.`); lapor(isi, {i: p.v, n, a: a(n), b: b(n)});
    }
    segar();
  });
  misi('bunga', {sama: k => k.n === 1, dua: k => k.i === 6 && k.n === 12, jauh: k => k.b - k.a > 2});
})();
