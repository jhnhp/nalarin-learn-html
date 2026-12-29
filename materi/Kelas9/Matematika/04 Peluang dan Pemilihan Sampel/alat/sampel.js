/* Alat bab Peluang, pelajaran 7 sampai 10: lempar, bazar, sampel, kolam.
   Bendanya render Blender, adegannya di contoh/blender/adegan_peluang9.py. Grafik, garis, dan angkanya digambar kode.
   Kemungkinan gelas kertas, tinggi badan siswa, dan banyak ikan di sini angka contoh, bukan hasil pengukuran. */
(() => {
  const {buat, misi, el, lapor, bidang, geser, segmen, gerakkan, tulis} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  // satu kotak (kolom i, baris j) dari lembar W x H satuan yang kotaknya w x h, dipasang di (x, y) selebar l
  const kotak = (nama, W, H, w, h, i, j, x, y, l, a = '') => `<svg ${a} x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${l.toFixed(2)}" height="${(l * h / w).toFixed(2)}" viewBox="${i * w} ${j * h} ${w} ${h}"><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H}" preserveAspectRatio="none"/></svg>`;
  const utuh = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="none" ${a}/>`;
  const teks = (x, y, t, a = '') => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)" ${a}>${t}</text>`;
  const garis = (d, w, a = '') => `<path d="${d}" fill="none" stroke="${w}" stroke-width="2.5" ${a}/>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return T.map(([t, fn, jenis]) => { const b = el(`<button type="button" class="btn sm${jenis ? '' : ' ghost'}">${t}</button>`); b.onclick = fn; d.appendChild(b); return b; }); };
  const BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', UNGU = 'var(--w-r)', SAMAR = 'var(--muted)', acak = n => Math.floor(Math.random() * n), ribu = n => String(n).replace(/\B(?=(\d{3})+$)/g, '.');
  const rata = A => A.reduce((a, b) => a + b, 0) / A.length;

  /* ---------- 7. frekuensi relatif dari sedikit sampai ribuan lemparan ---------- */
  buat('lempar', isi => {
    const B = [
      {H: ['Rebah', 'Terbalik', 'Tegak'], p: [.64, .22, .14], maks: 1, benda: (i, x, y, l) => kotak('gelas', 360, 60, 60, 60, [2, 1, 0][i], 0, x, y, l), putar: k => [3 + k % 3, 0]},
      {H: ['Angka', 'Gambar'], p: [.5, .5], teori: ['1/2', '1/2'], maks: 1, benda: (i, x, y, l) => kotak('koin', 300, 50, 50, 50, i, 0, x, y, l), putar: k => [2 + k % 4, 0]},
      {H: [1, 2, 3, 4, 5, 6].map(m => 'Mata ' + m), p: Array(6).fill(1 / 6), teori: Array(6).fill('1/6'), maks: .4, benda: (i, x, y, l) => kotak('dadu', 300, 150, 50, 50, i, 0, x, y, l), putar: k => [k % 3, 2]},
      {H: [...Array(11).keys()].map(i => 'Jumlah ' + (i + 2)), p: [...Array(11).keys()].map(i => (6 - Math.abs(i - 5)) / 36), teori: [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1].map(q => q + '/36'), maks: .4}];
    let j = 0, n = 0, C = [], R = [], pilih = 0, akhir = null, jalan = false, henti = () => {};
    const tandai = segmen(isi, 'Benda yang dilempar', ['Gelas', 'Koin', 'Dadu', 'Dua dadu'], i => { j = i; pilih = j === 3 ? 5 : 0; ulang(); }), s = bidang(isi, 326, 'Diagram batang frekuensi relatif, dan grafik frekuensi relatif terhadap banyak lemparan'); s.style.marginTop = '10px';
    const T = deret(isi, ['+1', () => tambah(1), 1], ['+10', () => tambah(10), 1], ['+100', () => tambah(100), 1], ['+1.000', () => tambah(1000), 1], ['Ulangi', () => ulang()]), kata = kabar(isi);
    const undi = () => { if(j === 3){ const a = acak(6), b = acak(6); akhir = [a, b]; return a + b; } let u = Math.random(), i = 0; while(u >= B[j].p[i] && i < B[j].p.length - 1) u -= B[j].p[i++]; akhir = [i]; return i; };
    const satu = () => { C[undi()]++; n++; if(n <= 60 || n % Math.max(1, Math.floor(n / 90)) === 0) R.push([n, ...C]); if(R.length > 500) R = R.filter((_, i) => i % 2 || i > 480); };
    const gambar = gulir => { const b = B[j], m = b.H.length, lebar = 332 / m, X = i => 20 + lebar * (i + .5), tb = Math.min(52, lebar * .72), dasar = 166, t = 92 / b.maks, Y = v => dasar - Math.min(b.maks, v) * t; let o = '';
      if(gulir != null || !n) o += j === 3 ? kotak('dadu', 300, 150, 50, 50, (gulir || 0) % 3, 2, 138, 2, 40) + kotak('dadu', 300, 150, 50, 50, 3 + ((gulir || 0) + 1) % 3, 2, 184, 2, 40) : kotak(...(j === 0 ? ['gelas', 360, 60, 60, 60] : j === 1 ? ['koin', 300, 50, 50, 50] : ['dadu', 300, 150, 50, 50]), ...b.putar(gulir || 0), 158, 0, 44);
      else if(akhir) o += j === 3 ? kotak('dadu', 300, 150, 50, 50, akhir[0], 0, 138, 2, 40) + kotak('dadu', 300, 150, 50, 50, akhir[1], 1, 184, 2, 40) : b.benda(akhir[0], 158, 0, 44);
      o += teks(352, 28, `${ribu(n)} kali`, 'style="text-anchor:end;font-size:17px"') + garis(`M14 ${dasar}H352`, SAMAR);
      b.H.forEach((h, i) => { const f = n ? C[i] / n : 0, y = Y(f), ini = i === pilih; o += (ini ? `<rect x="${(X(i) - lebar / 2 + 1).toFixed(1)}" y="56" width="${(lebar - 2).toFixed(1)}" height="150" rx="6" fill="${BIRU}" fill-opacity=".1"/>` : '') + (f ? `<rect x="${(X(i) - tb / 2).toFixed(1)}" y="${y.toFixed(1)}" width="${tb.toFixed(1)}" height="${(dasar - y).toFixed(1)}" rx="3" fill="${BIRU}" fill-opacity="${ini ? 1 : .45}"/>` : '') + (b.teori ? `<path d="M${(X(i) - lebar * .46).toFixed(1)} ${Y(b.p[i]).toFixed(1)}h${(lebar * .92).toFixed(1)}" stroke="${JINGGA}" stroke-width="3" stroke-dasharray="6 4"/>` : '');
        if(n && (m < 7 || ini)) o += teks(X(i), Math.min(...(m < 7 ? [i] : [i - 1, i, i + 1].filter(k => k >= 0 && k < m)).flatMap(k => [Y(C[k] / n), b.teori ? Y(b.p[k]) : dasar])) - 6, tulis(f, 2)); o += (b.benda ? b.benda(i, X(i) - 15, dasar + 5, 30) : teks(X(i), dasar + 26, i + 2)) + `<rect data-t="${i}" role="button" tabindex="0" aria-pressed="${ini}" aria-label="${h}: ${C[i]} kali" x="${(X(i) - lebar / 2 + 1).toFixed(1)}" y="56" width="${(lebar - 2).toFixed(1)}" height="150" rx="6" fill="transparent" style="cursor:pointer"/>`; });
      const y0 = 304, ty = 78 / b.maks, Yg = v => y0 - Math.min(b.maks, v) * ty, Xg = q => 40 + 306 * q / Math.max(n, 10); o += garis(`M40 ${y0 - 80}V${y0}H350`, SAMAR) + teks(34, y0 + 4, '0', 'style="text-anchor:end"') + teks(34, y0 - 71, tulis(b.maks, 1), 'style="text-anchor:end"') + teks(40, y0 + 18, '0') + teks(350, y0 + 18, `${ribu(Math.max(n, 10))} lemparan`, 'style="text-anchor:end"');
      if(b.teori) o += garis(`M40 ${Yg(b.p[pilih]).toFixed(1)}H346`, JINGGA, 'stroke-dasharray="6 4"');
      if(R.length) o += `<path d="${R.map(([q, ...c], i) => (i ? 'L' : 'M') + Xg(q).toFixed(1) + ' ' + Yg(c[pilih] / q).toFixed(1)).join('')}" fill="none" stroke="${BIRU}" stroke-width="2.6" stroke-linejoin="round"/>`; if(n) o += `<circle cx="${Xg(n).toFixed(1)}" cy="${Yg(C[pilih] / n).toFixed(1)}" r="5" fill="${BIRU}" stroke="var(--surface)" stroke-width="1.5"/>`;
      s.innerHTML = o; s.querySelectorAll('[data-t]').forEach(e => { const f = () => { pilih = +e.dataset.t; segar(); s.querySelector(`[data-t="${pilih}"]`).focus({preventScroll: true}); }; e.onclick = f; e.onkeydown = v => { if(v.key === 'Enter' || v.key === ' '){ v.preventDefault(); f(); } }; }); };
    const segar = () => { gambar(); T.forEach((b, i) => { b.disabled = jalan && i < 4; }); const b = B[j], h = b.H[pilih].toLowerCase();
      kata(!n ? 'Lempar bendanya. Batangnya menunjukkan frekuensi relatif setiap hasil.' : `Hasil <b>${h}</b> muncul ${ribu(C[pilih])} dari ${ribu(n)} lemparan, frekuensi relatifnya <b>${tulis(C[pilih] / n, 3)}</b>. ` + (b.teori ? `Peluang teoretisnya ${b.teori[pilih]}${b.p[pilih] === .5 ? ' = 0,5' : ` ≈ ${tulis(b.p[pilih], 3)}`}.` : 'Belum ada peluang teoretisnya, karena ketiga posisi ini tidak sama mungkin.')); if(!jalan) lapor(isi, {j, n, c: C[0]}); };
    const ulang = () => { henti(); jalan = false; n = 0; C = Array(B[j].H.length).fill(0); R = []; akhir = null; segar(); };
    const tambah = banyak => { let sudah = 0; const lama = banyak === 1 ? .6 : 1; jalan = true; T.forEach((b, i) => { b.disabled = i < 4; }); henti = gerakkan(lama, t => { if(banyak === 1){ gambar(Math.floor(t * 13)); return; } while(sudah < banyak * t / lama){ satu(); sudah++; } gambar(Math.floor(t * 13)); }, () => { while(sudah < banyak){ satu(); sudah++; } jalan = false; segar(); }); };
    tandai(0); ulang();
  });
  misi('lempar', {gelas: k => k.j === 0 && k.n >= 200, meleset: k => k.j === 1 && k.n === 10 && k.c !== 5, dekat: k => k.j === 1 && k.n > 2000});

  /* ---------- 8. stan bazar: frekuensi harapan, pemenang sesungguhnya, dan stok boneka ---------- */
  buat('bazar', isi => {
    let H = [], kini = null, putaran = 0, jalan = false, henti = () => {};
    const s = bidang(isi, 282, 'Roda berhadiah, boneka yang tersisa, dan sebaran banyak pemenang per hari'), g = kendali(isi), J = geser(g, 'Bagian berbintang', [1, 3, 1, 1], v => `${v} dari 8`, () => ganti()), N = geser(g, 'Pengunjung sehari', [40, 160, 40, 160], v => v + ' orang', () => ganti()), S = geser(g, 'Stok boneka', [5, 60, 1, 20], v => v + ' boneka', () => segar()), [satu, banyak] = deret(isi, ['Jalankan 1 hari', () => mulai(1), 1], ['Jalankan 100 hari', () => mulai(100), 1]), kata = kabar(isi);
    const harapan = () => N.v * J.v / 8, sehari = () => { let x = 0; for(let i = 0; i < N.v; i++) if(acak(8) < J.v) x++; return x; };
    const gambar = () => { const E = harapan(), st = S.v, x = kini == null ? 0 : kini, X = v => 16 + 328 * v / 80, y0 = 236; let o = `<g transform="rotate(${putaran.toFixed(1)} 56 62)">` + kotak('roda', 650, 130, 130, 130, J.v - 1, 0, 4, 10, 104) + `</g><path d="M46 1h20l-10 17z" fill="var(--ink)"/>`;
      for(let i = 0; i < st; i++) o += utuh('beruang', 122 + 15.4 * (i % 15), 4 + 17 * Math.floor(i / 15), 15.4, 15.4, i >= st - Math.min(x, st) ? 'opacity=".2"' : ''); const kurang = x - st;
      o += teks(122, 92, kini == null ? `Stok: ${st} boneka` : `${x} pemenang`, 'style="text-anchor:start;font-size:17px"') + (kini == null ? '' : teks(122, 113, kurang > 0 ? `${kurang} orang tidak kebagian` : `sisa ${-kurang} boneka`, `style="text-anchor:start;fill:${kurang > 0 ? 'var(--bad)' : SAMAR}"`));
      const F = Array(81).fill(0); H.forEach(v => F[Math.min(80, v)]++); const maks = Math.max(4, ...F), t = 72 / maks;
      F.forEach((f, v) => { if(f) o += `<rect x="${(X(v) - 1.8).toFixed(1)}" y="${(y0 - f * t).toFixed(1)}" width="3.6" height="${(f * t).toFixed(1)}" rx="1" fill="${v > st ? 'var(--bad)' : 'var(--w-s)'}"/>`; });
      o += garis(`M12 ${y0}H348`, SAMAR) + [0, 20, 40, 60, 80].map(v => garis(`M${X(v)} ${y0}v5`, SAMAR) + teks(v === 80 ? 340 : X(v), y0 + 20, v)).join('') + garis(`M${X(E)} ${y0}V146`, BIRU, 'stroke-dasharray="6 4"') + garis(`M${X(st)} ${y0}V146`, JINGGA);
      // letak kedua label: tidak keluar tepi, tidak bertabrakan, dan tidak dilewati garis yang lain
      const kata2 = [`harapan ${E}`, `stok ${st}`], petak = (v, a, q) => { const p = X(v) + (a ? 5 : -5), w = q.length * 8.2; return a ? [p, p + w] : [p - w, p]; }; let pas = [1, 1, 160];
      cari: for(const y of [142, 160]) for(const a of [E >= st, E < st]) for(const b of [!a, a]){ const p = petak(E, a, kata2[0]), q = petak(st, b, kata2[1]), dalam = r => r[0] > 2 && r[1] < 358; if(dalam(p) && dalam(q) && (y > 142 ? X(E) < q[0] - 3 || X(E) > q[1] + 3 : p[1] + 4 < q[0] || q[1] + 4 < p[0])){ pas = [a, b, y]; break cari; } }
      o += [[E, pas[0], 142, BIRU], [st, pas[1], pas[2], JINGGA]].map(([v, a, y, w], i) => teks(X(v) + (a ? 5 : -5), y, kata2[i], `style="text-anchor:${a ? 'start' : 'end'};fill:${w}" paint-order="stroke" stroke="var(--surface)" stroke-width="4"`)).join('');
      s.innerHTML = o + teks(180, 276, 'banyak pemenang dalam sehari', `style="fill:${SAMAR}"`); };
    const segar = () => { gambar(); satu.disabled = banyak.disabled = jalan; const E = harapan(), habis = H.filter(v => v > S.v).length, h = H.length;
      kata(!h ? `Frekuensi harapan pemenangnya ${J.v}/8&nbsp;×&nbsp;${N.v}&nbsp;=&nbsp;<b>${E}</b> orang per hari. Jalankan stannya.` : h === 1 ? `Hari pertama ada ${H[0]} pemenang, padahal harapannya ${E}.` : `Selama ${h} hari, rata-rata pemenangnya ${tulis(rata(H), 1)} orang per hari. Stok ${S.v} boneka <b>kurang pada ${habis} hari</b>.`, h > 1 && habis > h * .05 ? 'no' : h > 1 ? 'ok' : ''); if(!jalan) lapor(isi, {h, habis, E, st: S.v}); };
    const ganti = () => { henti(); jalan = false; H = []; kini = null; segar(); };
    const mulai = q => { jalan = true; satu.disabled = banyak.disabled = true; const awal = putaran % 360; if(q === 1){ const x = sehari(); henti = gerakkan(1.5, t => { const p = 1 - (1 - t / 1.5) ** 3; putaran = awal + 1080 * p; kini = Math.round(x * p); gambar(); }, () => { kini = x; H.push(x); jalan = false; segar(); }); return; }
      let k = 0; henti = gerakkan(1.6, t => { putaran = awal + 720 * t; while(k < q * t / 1.6){ kini = sehari(); H.push(kini); k++; } gambar(); }, () => { while(k < q){ kini = sehari(); H.push(kini); k++; } if(H.length > 1000) H = H.slice(-1000); jalan = false; segar(); }); };
    segar();
  });
  misi('bazar', {tigapuluh: k => k.E === 30, seratus: k => k.h >= 100 && k.st === k.E, aman: k => k.h >= 100 && k.habis <= .05 * k.h && k.st <= k.E + 10});

  /* ---------- 9. sampel acak dan sampel yang berpihak: rata-rata tinggi badan ---------- */
  buat('sampel', isi => {
    // sekolah rekaan berisi 400 siswa, 40 di antaranya anggota klub basket. Bilangan acaknya tetap supaya sekolahnya selalu sama.
    let benih = 20; const u = () => { benih = benih + 0x6D2B79F5 | 0; let t = Math.imul(benih ^ benih >>> 15, 1 | benih); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }, normal = () => { let x = -6; for(let i = 0; i < 12; i++) x += u(); return x; };
    const SEMUA = [...Array(400).keys()].map(i => i < 40 ? {t: Math.round(166 + 5 * normal()), g: 6 + i % 3} : {t: Math.round(154 + 7 * normal()), g: i % 6}), ASLI = rata(SEMUA.map(q => q.t)), KOLAM = [SEMUA, SEMUA.slice(0, 40), [...SEMUA].sort((a, b) => a.t - b.t).slice(0, 40)], W = [BIRU, JINGGA, UNGU], CARA = ['acak', 'klub basket', 'barisan depan'];
    let c = 0, A = [], P = [], buka = false; const tandai = segmen(isi, 'Cara memilih siswa', ['Acak', 'Klub basket', 'Barisan depan'], i => { c = i; A = []; segar(); }), s = bidang(isi, 298, 'Siswa yang terpilih sebagai sampel, dan garis bilangan rata-rata tinggi setiap sampel'); s.style.marginTop = '10px';
    const U = geser(kendali(isi), 'Ukuran sampel', [5, 40, 5, 10], v => v + ' siswa', () => { A = []; segar(); }), [b, asli, bersih] = deret(isi, ['Ambil sampel', () => ambil(), 1], ['Ukur semua 400 siswa', () => { buka = !buka; segar(); }, 1], ['Bersihkan titik', () => { P = []; A = []; segar(); }]), kata = kabar(isi);
    const segar = () => { const X = t => 20 + 8 * (t - 135), y0 = 250; let o = ''; const n = A.length, kol = n > 20 ? 14 : 10, l = 340 / kol, tr = l * 66 / 36, brs = Math.ceil(n / kol);
      A.forEach((q, i) => { const k = l * q.t / 160 * .98, br = Math.floor(i / kol), isiBr = Math.min(kol, n - br * kol), x = 180 - isiBr * l / 2 + l * (i % kol) + (l - k) / 2, y = 66 - brs * tr / 2 + tr * (br + 1); o += kotak('siswa', 324, 66, 36, 66, q.g, 0, x, y - k * 64 / 36, k); });
      if(!n) o += teks(180, 60, U.v + ' siswa akan dipilih') + teks(180, 82, `dengan cara ${CARA[c]}`, `style="fill:${W[c]}"`);
      const T = {}; let maks = 1; P.forEach(p => { const k = Math.round(p.r); (T[k] ??= []).push(p); maks = Math.max(maks, T[k].length); }); const jarak = Math.min(8.4, 84 / maks);
      o += garis(`M12 ${y0}H348`, SAMAR) + [140, 150, 160, 170].map(t => garis(`M${X(t)} ${y0}v5`, SAMAR) + teks(X(t), y0 + 20, t)).join('') + teks(180, 290, 'rata-rata tinggi sampel (cm)', `style="fill:${SAMAR}"`);
      if(buka) o += garis(`M${X(ASLI)} ${y0 + 2}V160`, 'var(--ink)', 'stroke-dasharray="6 4"') + teks(X(ASLI), 153, `sebenarnya ${tulis(ASLI, 1)} cm`);
      for(const k in T) T[k].forEach((p, i) => { o += `<circle cx="${X(p.r).toFixed(1)}" cy="${(y0 - 6 - jarak * i).toFixed(1)}" r="4.2" fill="${W[p.c]}" stroke="${p === P[P.length - 1] && n ? 'var(--ink)' : 'var(--surface)'}" stroke-width="${p === P[P.length - 1] && n ? 2 : 1}"/>`; });
      s.innerHTML = o; asli.textContent = buka ? 'Tutup rata-rata sebenarnya' : 'Ukur semua 400 siswa'; const p = P[P.length - 1], m = p && Math.abs(p.r - ASLI);
      kata(!n ? 'Sekolah ini punya 400 siswa. Pilih cara dan ukuran sampelnya, lalu ambil sampelnya beberapa kali.' : `Rata-rata tinggi ${n} siswa ini <b>${tulis(p.r, 1)} cm</b>.` + (buka ? ` Selisihnya ${tulis(m, 1)} cm dari rata-rata sebenarnya.` : ''), n && buka ? (m <= 2 ? 'ok' : 'no') : ''); lapor(isi, {acak30: P.filter(q => q.c === 0 && q.n >= 30).length, basket: buka && n === 40 && c === 1, kecil: buka && n > 0 && n <= 10 && c === 0 && m > 3}); };
    const ambil = () => { const K = [...KOLAM[c]]; A = []; for(let i = 0; i < U.v; i++) A.push(K.splice(acak(K.length), 1)[0]); P.push({r: rata(A.map(q => q.t)), c, n: U.v}); if(P.length > 60) P.shift(); segar(); };
    tandai(0); segar();
  });
  misi('sampel', {acak: k => k.acak30 >= 5, basket: k => k.basket, kecil: k => k.kecil});

  /* ---------- 10. menaksir banyak ikan dengan menandai lalu menangkap lagi ---------- */
  buat('kolam', isi => {
    let N = 150 + acak(301), tanda = 0, T = [], H = null, kuras = false, muncul = 1, jalan = false, henti = () => {};
    const s = bidang(isi, 334, 'Kolam ikan, hasil tangkapan, dan garis bilangan taksiran banyak ikan'), g = kendali(isi), M = geser(g, 'Ikan yang ditandai', [20, 80, 10, 30], v => v + ' ekor', () => segar()), K = geser(g, 'Tangkapan kedua', [20, 80, 10, 30], v => v + ' ekor', () => segar()), [t1, t2, t3, t4] = deret(isi, ['Tandai dan lepaskan', () => beriTanda(), 1], ['Tangkap lagi', () => tangkap(), 1], ['Kuras kolamnya', () => { kuras = true; segar(); }, 1], ['Kolam baru', () => baru()]), kata = kabar(isi);
    const ikan = (i, tand, x, y, l) => kotak('ikan', 300, 30, 50, 30, i % 3 + (tand ? 3 : 0), 0, x, y, l), taksir = () => rata(T);
    const gambar = () => { let o = utuh('kolam', 24, 0, 312, 182); const cx = 180, cy = 91; if(kuras || H === 'tanda'){ const n = kuras ? N : tanda, a = 133, b = 70; for(let i = 0; i < Math.round(n * muncul); i++){ const r = Math.sqrt((i + .5) / n), q = i * 2.39996, x = cx + a * r * Math.cos(q), y = cy + b * r * Math.sin(q), td = kuras ? (i * 7919 % N) < tanda : true; o += ikan(i, td, x - 7, y - 4.2, 14) + (td ? `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="2.6" fill="#e8321f" stroke="#fff" stroke-width=".8"/>` : ''); } }
      if(Array.isArray(H)) H.slice(0, Math.round(H.length * muncul)).forEach((td, i) => { const x = 6 + 21.8 * (i % 16), y = 187 + 14.6 * Math.floor(i / 16); if(td) o += `<rect x="${(x + .4).toFixed(1)}" y="${(y + .2).toFixed(1)}" width="21" height="13.8" rx="5" fill="${BIRU}" fill-opacity=".25" stroke="${BIRU}" stroke-width="1.8"/>`; o += ikan(i, td, x + 1, y + 1, 19.8); });
      else if(!kuras) o += teks(180, 226, 'Hasil tangkapan kedua akan berjajar di sini.', `style="fill:${SAMAR};font-weight:500"`);
      const X = v => 24 + 312 * Math.min(800, v) / 800, y0 = 292; o += teks(180, 330, 'taksiran banyak ikan (ekor)', `style="fill:${SAMAR}"`) + garis(`M16 ${y0}H344`, SAMAR) + [0, 200, 400, 600, 800].map(v => garis(`M${X(v)} ${y0}v5`, SAMAR) + teks(X(v), y0 + 21, v)).join('');
      if(kuras) o += garis(`M${X(N)} ${y0}V262`, 'var(--ink)', 'stroke-dasharray="6 4"') + teks(X(N), 275, `isi ${N}`, `style="text-anchor:${N > 400 ? 'end' : 'start'}" dx="${N > 400 ? -6 : 6}"`); T.forEach((v, i) => { o += `<circle cx="${X(v).toFixed(1)}" cy="${y0}" r="${i === T.length - 1 ? 6.5 : 5}" fill="${BIRU}" fill-opacity="${i === T.length - 1 ? 1 : .55}" stroke="var(--surface)" stroke-width="1.5"/>`; }); if(T.length > 1) o += `<path d="M${X(taksir()).toFixed(1)} ${y0 - 9}l-7 -11h14z" fill="${JINGGA}"/>`; s.innerHTML = o; };
    const segar = () => { gambar(); M.r.disabled = tanda > 0; t1.disabled = jalan || tanda > 0; t2.disabled = jalan || !tanda || kuras; t3.disabled = jalan || !T.length || kuras; const k = Array.isArray(H) ? H.filter(Boolean).length : 0, r = T.length ? taksir() : 0, m = Math.abs(r - N) / N;
      kata(kuras ? `Isinya ternyata <b>${N} ekor</b>. ${T.length > 1 ? `Rata-rata ${T.length} taksiranmu` : 'Taksiranmu'} ${Math.round(r)} ekor, meleset ${Math.round(100 * m)}%.` : jalan ? (H === 'tanda' ? `${tanda} ikan diberi manik merah …` : 'Jaringnya diangkat …') : !tanda ? 'Air kolamnya keruh, jadi ikannya tidak bisa dihitung langsung. Tandai dulu sebagian ikannya.' : !Array.isArray(H) ? `${tanda} ikan bermanik merah sudah dilepas dan berbaur lagi. Sekarang tangkap lagi.` : !k ? `Dari ${H.length} ekor, tidak ada yang bermanik. Taksirannya belum bisa dihitung, jadi tangkap lebih banyak.` : `Dari ${H.length} ekor, ${k} bermanik. Taksirannya ${tanda} × ${H.length} : ${k} ≈ <b>${Math.round(tanda * H.length / k)} ekor</b>.${T.length > 1 ? ` Rata-rata ${T.length} taksiran: <b>${Math.round(r)}</b>.` : ''}`, kuras ? (m <= .1 ? 'ok' : 'no') : ''); if(!jalan) lapor(isi, {n: T.length, dekat: kuras && T.length > 0 && m <= .1}); };
    const putar = selesai => { jalan = true; muncul = 0; segar(); henti = gerakkan(.9, t => { muncul = t / .9; gambar(); }, () => { muncul = 1; gambar(); jalan = false; selesai(); }); };
    const beriTanda = () => { tanda = M.v; H = 'tanda'; putar(() => { jalan = true; segar(); henti = gerakkan(.7, () => {}, () => { jalan = false; H = null; segar(); }); }); };
    const tangkap = () => { let a = tanda, b = N; H = []; for(let i = 0; i < K.v; i++){ const ya = Math.random() * b < a; H.push(ya); if(ya) a--; b--; } const k = H.filter(Boolean).length; putar(() => { if(k) T.push(tanda * H.length / k); if(T.length > 40) T.shift(); segar(); }); };
    const baru = () => { henti(); N = 150 + acak(301); tanda = 0; T = []; H = null; kuras = jalan = false; muncul = 1; segar(); };
    segar();
  });
  misi('kolam', {duga: k => k.n >= 1, ulang: k => k.n >= 5, dekat: k => k.dekat});
})();
