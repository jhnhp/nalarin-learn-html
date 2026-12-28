/* Alat bab Bilangan Berpangkat: lipat, tanda, faktor, kelompok, koma, sisi, ubin-akar, batang, pengali. */
(() => {
  const {svg: S, el, tulis, buat, lapor, misi} = Alat;
  const atas = n => String(n).replace(/-/g, '⁻').replace(/\d/g, d => '⁰¹²³⁴⁵⁶⁷⁸⁹'[d]);
  const geser = (nama, min, max, langkah, nilai) => el(`<label><span>${nama}</span><output></output><input type="range" min="${min}" max="${max}" step="${langkah}" value="${nilai}"></label>`);
  const nilai = g => +g.querySelector('input').value, hasil = (g, t) => { g.querySelector('output').textContent = t; };
  const kendali = (isi, ...g) => { const k = el('<div class="geser"></div>'); g.forEach(x => k.appendChild(x)); isi.appendChild(k); return k; };
  const bidang = (isi, w, h, ket, lebar) => { const s = S('svg', {viewBox: `0 0 ${w} ${h}`, class: 'bidang', role: 'img', 'aria-label': ket}); s.style.maxWidth = lebar + 'px'; s.style.margin = '0 auto'; isi.appendChild(s); return s; };
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; if(k.innerHTML !== t) k.innerHTML = t; }; };
  const teks = (s, x, y, t, a = {}) => S('text', {x, y, 'font-size': 13, 'font-weight': 600, fill: 'var(--ink)', ...a}, s, t);
  // sepotong gambar dari lembar render Blender (adegannya di contoh/blender/adegan_kelas8.py): [sx, sy, sw, sh] letaknya di lembar selebar W x H
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  const potong = (induk, nama, [W, H], [sx, sy, sw, sh], x, y, w, h, a = {}) => { const v = S('svg', {x, y, width: w, height: h, viewBox: `${sx} ${sy} ${sw} ${sh}`, preserveAspectRatio: 'none', ...a}, induk); S('image', {href: `${GAMBAR}${nama}.webp`, width: W, height: H, preserveAspectRatio: 'none'}, v); return v; };
  const GELAP = '#1a1204';   // tulisan di atas kayu jingga dan ubin, sama di kedua tema
  const balok = (induk, x, y, u, jingga, a) => potong(induk, 'balok', [80, 40], [jingga ? 40 : 0, 0, 40, 40], x - u / 2, y - u / 2, u, u, a);   // x, y = titik tengahnya
  // sederet tombol pilihan; mengembalikan fungsi untuk membaca pilihan yang aktif
  const pilihan = (isi, label, daftar, awal, ganti) => {
    const d = el(`<div class="deret"><span class="segmen" role="group" aria-label="${label}">${daftar.map(([v, t]) => `<button type="button" data-v="${v}" aria-pressed="${v === awal}">${t}</button>`).join('')}</span></div>`); isi.appendChild(d); let kini = awal;
    d.querySelectorAll('button').forEach((b, i) => b.onclick = () => { kini = daftar[i][0]; d.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b)); ganti(kini); });
    return () => kini;
  };

  /* ---------- kertas 0,1 mm yang dilipat dua terus-menerus; tangganya berskala pangkat 2 ---------- */
  buat('lipat', isi => {
    const B = 372, A = 28, y = n => B - n * (B - A) / 45, tebal = n => 1e-4 * 2 ** n;
    const s = bidang(isi, 360, 392, 'Tangga lipatan kertas dari 0 sampai 45, dengan tinggi Monas, Gunung Everest, dan jarak Bulan sebagai pembanding', 440);
    S('line', {x1: 118, y1: y(45), x2: 118, y2: B, stroke: 'var(--line-2)', 'stroke-width': 10, 'stroke-linecap': 'round'}, s);
    const isiT = S('line', {x1: 118, y1: B, x2: 118, stroke: 'var(--c)', 'stroke-width': 10, 'stroke-linecap': 'round'}, s);
    for(let n = 0; n <= 45; n += 5){ S('line', {x1: 104, y1: y(n), x2: 110, y2: y(n), stroke: 'var(--muted)', 'stroke-width': 1.5}, s); teks(s, 98, y(n) + 4, n, {'text-anchor': 'end', fill: 'var(--muted)', 'font-size': 13.5}); }
    teks(s, 98, 12, 'lipatan', {'text-anchor': 'end', fill: 'var(--muted)', 'font-size': 13.5});
    const batas = [['Monas', 132, '132 m'], ['Gunung Everest', 8849, '8.849 m'], ['Bulan', 3.844e8, '384.400 km']].map(([nama, m, t], i) => { const h = y(Math.log2(m / 1e-4)); const g = S('g', {}, s);
      S('line', {x1: 128, y1: h, x2: 168, y2: h, stroke: 'var(--ink)', 'stroke-width': 1.6, 'stroke-dasharray': '4 4'}, g); teks(g, 176, h - 1, nama, {'font-weight': 700, 'font-size': 14}); teks(g, 176, h + 15, t, {fill: 'var(--muted)'}); potong(g, 'tujuan-lipatan', [180, 60], [i * 60, 0, 60, 60], 294, h - 23, 46, 46); return {m, g}; });
    const titik = S('circle', {cx: 118, r: 10, fill: 'var(--c)', stroke: 'var(--surface)', 'stroke-width': 3}, s);
    const g = geser('Banyak lipatan', 0, 45, 1, 3); kendali(isi, g);
    const angka = el('<div class="angka"><div>Banyak lapisan<b data-l></b></div><div>Tebal tumpukan<b data-t></b></div></div>'); isi.appendChild(angka); const kata = kabar(isi);
    const panjang = m => m < .01 ? tulis(m * 1e3, 1) + ' mm' : m < 1 ? tulis(m * 100, 1) + ' cm' : m < 1000 ? tulis(m, m < 100 ? 1 : 0) + ' m' : tulis(m / 1000, m < 1e5 ? 1 : 0) + ' km';
    const segar = () => { const n = nilai(g), t = tebal(n); hasil(g, n); titik.setAttribute('cy', y(n)); isiT.setAttribute('y2', y(n)); batas.forEach(b => b.g.setAttribute('opacity', t > b.m ? 1 : .6));
      angka.querySelector('[data-l]').textContent = tulis(2 ** n); angka.querySelector('[data-t]').textContent = panjang(t);
      kata(n === 0 ? 'Belum dilipat, jadi baru 1 lapis.' : n <= 6 ? `Lapisannya ${Array(n).fill(2).join(' × ')} = <b>${2 ** n}</b>.` : `Lapisannya 2 dikalikan sebanyak <b>${n} kali</b>. Satu lipatan lagi, tebalnya menjadi ${panjang(2 * t)}.`);
      lapor(isi, {n}); };
    g.oninput = segar; segar();
  });
  misi('lipat', {monas: k => k.n === 21, bulan: k => k.n === 42});

  /* ---------- pangkat dari bilangan negatif: melompat di garis bilangan ---------- */
  buat('tanda', isi => {
    const X = v => 180 + v * 4.9, s = bidang(isi, 360, 150, 'Garis bilangan dari −32 sampai 32 dengan hasil perpangkatan −2', 560);
    S('line', {x1: 14, y1: 92, x2: 346, y2: 92, stroke: 'var(--ink)', 'stroke-width': 2}, s);
    [-32, -16, 0, 16, 32].forEach(v => { S('line', {x1: X(v), y1: 86, x2: X(v), y2: 98, stroke: 'var(--ink)', 'stroke-width': 2}, s); teks(s, X(v), 118, tulis(v), {'text-anchor': 'middle', fill: 'var(--muted)'}); });
    teks(s, 14, 144, 'negatif', {fill: 'var(--muted)', 'font-size': 13.5}); teks(s, 346, 144, 'positif', {fill: 'var(--muted)', 'font-size': 13.5, 'text-anchor': 'end'});
    const jalur = S('path', {fill: 'none', stroke: 'var(--c)', 'stroke-width': 2, 'stroke-dasharray': '5 4'}, s), titik = S('circle', {cy: 92, r: 9, stroke: 'var(--surface)', 'stroke-width': 2.5}, s), tt = teks(s, 0, 72, '', {'text-anchor': 'middle', 'font-size': 16, 'font-weight': 800, stroke: 'var(--surface)', 'stroke-width': 6, 'paint-order': 'stroke'});
    const g = geser('Pangkat n pada (−2)ⁿ', 1, 5, 1, 1); kendali(isi, g); const kata = kabar(isi);
    const segar = () => { const n = nilai(g), v = (-2) ** n, dulu = n > 1 ? (-2) ** (n - 1) : null; hasil(g, n); titik.setAttribute('cx', X(v)); titik.setAttribute('fill', v > 0 ? 'var(--ok)' : 'var(--bad)'); tt.setAttribute('x', X(v)); tt.textContent = tulis(v);
      const p = dulu == null ? '' : `M${X(dulu)} 86 Q${X((v + dulu) / 2)} ${86 - 26 * n ** .55} ${X(v)} 86`; jalur.setAttribute('d', p);
      kata(`${Array(n).fill('(−2)').join(' × ')} = <b>${tulis(v)}</b>. ${n === 1 ? 'Naikkan pangkatnya, lihat ke mana titiknya melompat.' : `Ada ${n} faktor negatif, jadi hasilnya ${v > 0 ? 'positif' : 'negatif'}.`}`); lapor(isi, {n, v}); };
    g.oninput = segar; segar();
  });

  /* ---------- faktor 5 berjajar: digabung saat dikali, dicoret saat dibagi ---------- */
  buat('faktor', isi => {
    const s = bidang(isi, 360, 158, 'Dua baris kotak berisi angka 5', 560), atasG = S('g', {}, s);
    const cara = pilihan(isi, 'Operasi', [['kali', 'Dikali'], ['bagi', 'Dibagi']], 'kali', () => segar());
    const gm = geser('Pangkat pertama', 1, 6, 1, 4), gn = geser('Pangkat kedua', 1, 6, 1, 2); kendali(isi, gm, gn); const kata = kabar(isi);
    const kotak = (x, y, jingga, coret) => { balok(atasG, x + 12.5, y + 17, 33, jingga, {opacity: coret ? .5 : 1}); teks(atasG, x + 12.5, y + 23, '5', {'text-anchor': 'middle', 'font-size': 17, 'font-weight': 700, fill: jingga ? GELAP : '#fff'}); if(coret) for(const [w, t] of [['var(--surface)', 6.5], ['var(--bad)', 3]]) S('line', {x1: x + 2, y1: y + 29, x2: x + 23, y2: y + 5, stroke: w, 'stroke-width': t, 'stroke-linecap': 'round'}, atasG); };
    const segar = () => { const m = nilai(gm), n = nilai(gn), kali = cara() === 'kali'; hasil(gm, '5' + atas(m)); hasil(gn, '5' + atas(n)); atasG.replaceChildren();
      if(kali){ const w = 29, x0 = 180 - ((m + n) * w - 4) / 2; teks(atasG, 180, 36, `${m} faktor digabung dengan ${n} faktor`, {'text-anchor': 'middle', 'font-size': 14}); for(let i = 0; i < m + n; i++) kotak(x0 + i * w, 58, i >= m);
        teks(atasG, 180, 128, `semuanya ${m + n} faktor`, {'text-anchor': 'middle', 'font-size': 14, fill: 'var(--muted)'});
        kata(`5${atas(m)} × 5${atas(n)} = 5${atas(m + n)}, karena ${m} + ${n} = <b>${m + n}</b> faktor.`);
      } else { const c = Math.min(m, n), l = Math.max(m, n) * 29 - 4, x0 = 180 - l / 2; for(let i = 0; i < m; i++) kotak(x0 + i * 29, 28, false, i < c); S('line', {x1: x0 - 8, y1: 77, x2: x0 + l + 8, y2: 77, stroke: 'var(--ink)', 'stroke-width': 2.4}, atasG); for(let i = 0; i < n; i++) kotak(x0 + i * 29, 92, true, i < c);
        kata(m > n ? `5${atas(m)} : 5${atas(n)} = 5${atas(m - n)}. Setelah ${n} pasang dicoret, tersisa <b>${m - n}</b> faktor.` : m === n ? 'Semua faktor tercoret. Nilainya 1. Lalu 5 pangkat berapa ini? Jawabannya di pelajaran 4.' : `Faktor yang tersisa ada di bawah garis: ${n - m} buah. Kasus ini dibahas di pelajaran 4.`); }
      lapor(isi, {m, n, kali}); };
    gm.oninput = gn.oninput = () => segar(); segar();
  });
  misi('faktor', {gabung: k => k.kali && k.m + k.n === 9, coret: k => !k.kali && k.m - k.n === 3});

  /* ---------- kelompok di dalam kelompok ---------- */
  buat('kelompok', isi => {
    const s = bidang(isi, 360, 212, 'Kelompok berisi faktor 5 yang tersusun ke bawah', 520), g0 = S('g', {}, s);
    const gm = geser('Pangkat di dalam kurung', 1, 5, 1, 2), gn = geser('Pangkat di luar kurung', 1, 4, 1, 2); kendali(isi, gm, gn); const kata = kabar(isi);
    const segar = () => { const m = nilai(gm), n = nilai(gn), w = m * 40 + 12, x0 = 180 - w / 2, y0 = 106 - (n * 50 - 6) / 2; hasil(gm, m); hasil(gn, n); g0.replaceChildren();
      for(let r = 0; r < n; r++){ const y = y0 + r * 50 - 1; potong(g0, 'baki', [220, 50], [3, 2, w / 2, 46], x0, y, w / 2 + .3, 46); potong(g0, 'baki', [220, 50], [217 - w / 2, 2, w / 2, 46], x0 + w / 2, y, w / 2, 46); for(let i = 0; i < m; i++){ balok(g0, x0 + 26 + i * 40, y0 + r * 50 + 22, 37); teks(g0, x0 + 26 + i * 40, y0 + r * 50 + 28, '5', {'text-anchor': 'middle', 'font-size': 17, 'font-weight': 700, fill: '#fff'}); } }
      kata(`(5${atas(m)})${atas(n)}: ada ${n} kelompok, tiap kelompok berisi ${m} faktor. Semuanya ${n} × ${m} = <b>${n * m}</b> faktor, jadi 5${atas(n * m)}.`); lapor(isi, {m, n}); };
    gm.oninput = gn.oninput = segar; segar();
  });
  misi('kelompok', {empat: k => k.m === 3 && k.n === 4, tiga: k => k.m === 4 && k.n === 3});

  /* ---------- menggeser koma sampai bentuknya baku ---------- */
  buat('koma', isi => {
    const DATA = [['bulan', 'Jarak Bulan', '384400000', 0, 'm'], ['darah', 'Sel darah merah', '0000007', 6, 'm'], ['cahaya', 'Kecepatan cahaya', '300000000', 0, 'm/s']];
    let geserKoma = 0; const layar = el('<div class="angka" style="grid-template-columns:3fr 2fr"><div>Bilangan depannya<b data-a style="font-size:18px;white-space:nowrap"></b></div><div>Dikali<b data-p style="font-size:18px"></b></div></div>');
    const pilih = pilihan(isi, 'Bilangan', DATA.map(d => [d[0], d[1]]), 'bulan', () => { geserKoma = 0; segar(); }); isi.appendChild(layar);
    const t = el('<div class="deret"><button type="button" class="btn sm" data-g="1">← Koma ke kiri</button><button type="button" class="btn sm" data-g="-1">Koma ke kanan →</button></div>'); isi.appendChild(t); const kata = kabar(isi);
    const segar = () => { const [id, , angka, blk, satuan] = DATA.find(d => d[0] === pilih()), v = +angka / 10 ** blk, eks = Math.floor(Math.log10(v) + 1e-9), d = angka.replace(/^0+|0+$/g, '');   // d = angka penting
      const k = eks - geserKoma;   // bilangan depan = d,ddd × 10^k
      const depan = k >= 0 ? (() => { const p = d.padEnd(k + 1, '0'), bulat = p.slice(0, k + 1), pecah = p.slice(k + 1); return tulis(+bulat) + (pecah ? ',' + pecah : ''); })() : '0,' + '0'.repeat(-k - 1) + d;
      layar.querySelector('[data-a]').textContent = depan; layar.querySelector('[data-p]').textContent = geserKoma ? '10' + atas(geserKoma) : '10⁰ = 1';
      t.querySelector('[data-g="1"]').disabled = k <= -2; t.querySelector('[data-g="-1"]').disabled = k >= 9;
      kata(k === 0 ? `<b>Sudah baku.</b> ${depan} × 10${atas(geserKoma)} ${satuan}. Bilangan depannya antara 1 dan 10.` : k > 0 ? 'Bilangan depannya masih 10 atau lebih. Geser komanya ke kiri.' : 'Bilangan depannya kurang dari 1. Geser komanya ke kanan.', k === 0 ? 'ok' : ''); lapor(isi, {id, baku: k === 0}); };
    t.querySelectorAll('button').forEach(b => b.onclick = () => { geserKoma += +b.dataset.g; segar(); }); segar();
  });
  misi('koma', {besar: k => k.id === 'bulan' && k.baku, kecil: k => k.id === 'darah' && k.baku});

  /* ---------- mencari sisi dari luas ---------- */
  buat('sisi', isi => {
    const s = bidang(isi, 360, 244, 'Persegi yang sisinya bisa diubah di atas kertas berpetak', 460), K = 36, X = 90, Y = 226;
    for(let i = 0; i <= 6; i++){ S('line', {x1: X + i * K, y1: Y, x2: X + i * K, y2: Y - 6 * K, stroke: 'var(--line-2)'}, s); S('line', {x1: X, y1: Y - i * K, x2: X + 6 * K, y2: Y - i * K, stroke: 'var(--line-2)'}, s); }
    // lantai ubin 6 x 6 m dari Blender; yang terlihat hanya seluas persegi yang dipilih
    const lantai = S('svg', {x: X}, s), ubin = S('g', {}, lantai); for(let i = 0; i < 36; i++) potong(ubin, 'ubin', [180, 60], [(i % 6 + (i / 6 | 0)) % 2 * 60, 0, 60, 60], i % 6 * K, (i / 6 | 0) * K, K, K);
    const p = S('rect', {x: X, fill: 'none', stroke: 'var(--c)', 'stroke-width': 2.5}, s), tl = teks(s, 0, 0, '', {'text-anchor': 'middle', 'font-size': 16, 'font-weight': 800, fill: GELAP, stroke: '#fff', 'stroke-width': 5, 'paint-order': 'stroke'});
    const g = geser('Panjang sisi', 1, 6, .01, 2), r = g.querySelector('input'); kendali(isi, g);
    const h = el('<div class="deret"><button type="button" class="btn sm" data-d="-.01">− 0,01</button><button type="button" class="btn sm" data-d=".01">+ 0,01</button></div>'); isi.appendChild(h); const kata = kabar(isi);
    const segar = () => { const a = Math.round(nilai(g) * 100) / 100, L = Math.round(a * a * 1e4) / 1e4; hasil(g, tulis(a, 2) + ' m'); [p, lantai].forEach(x => { x.setAttribute('width', a * K); x.setAttribute('height', a * K); x.setAttribute('y', Y - a * K); }); ubin.setAttribute('transform', `translate(0 ${(a - 6) * K})`); tl.setAttribute('x', X + a * K / 2); tl.setAttribute('y', Y - a * K / 2 + 6); tl.textContent = tulis(L, 2);
      const dekat = Math.abs(L - 13) < .09; kata(`Luasnya ${tulis(a, 2)} × ${tulis(a, 2)} = <b>${tulis(L, Number.isInteger(L) ? 0 : 4)} m²</b>.` + (dekat ? ` ${L < 13 ? 'Sedikit kurang' : 'Sedikit lebih'} dari 13. Sisi yang tepat ada di antara 3,60 dan 3,61.` : ''), dekat ? 'ok' : ''); lapor(isi, {a, L}); };
    g.oninput = segar; h.querySelectorAll('button').forEach(b => b.onclick = () => { r.value = nilai(g) + +b.dataset.d; segar(); }); segar();
  });
  misi('sisi', {bulat: k => k.L === 25, tiga: k => k.a === 3.61});

  /* ---------- lantai persegi yang ditutup k × k ubin ---------- */
  buat('ubin-akar', isi => {
    const s = bidang(isi, 360, 232, 'Lantai persegi yang dibagi menjadi ubin persegi', 440), g0 = S('g', {}, s), U = 200, X = 80, Y = 8;
    const luas = pilihan(isi, 'Luas lantai', [[45, 'Luas 45'], [48, 'Luas 48'], [98, 'Luas 98']], 45, () => { g.querySelector('input').value = 1; segar(); });
    const g = geser('Banyak ubin di satu sisi', 1, 7, 1, 1); kendali(isi, g); const kata = kabar(isi);
    const segar = () => { const L = luas(), k = nilai(g), u = L / (k * k), bulat = Number.isInteger(u), habis = bulat && ![2, 3, 5, 7].some(q => u % (q * q) === 0); hasil(g, k); g0.replaceChildren(); const w = U / k;
      for(let i = 0; i < k; i++) for(let j = 0; j < k; j++) potong(g0, 'ubin', [180, 60], [(i + j) % 2 * 60, 0, 60, 60], X + i * w, Y + j * w, w, w, bulat ? {} : {style: 'filter:grayscale(1)', opacity: .6});
      teks(g0, 180, 226, `sisi lantai = √${L}${k > 1 && bulat ? ` = ${k}√${u}` : ''}`, {'text-anchor': 'middle', 'font-size': 15, 'font-weight': 700});
      kata(k === 1 ? `Satu ubin besar seluas ${L}. Tambah banyak ubinnya.` : !bulat ? `Luas tiap ubin ${L} : ${k * k} bukan bilangan bulat. Coba banyak ubin yang lain.` : habis ? `<b>Paling sederhana.</b> Luas tiap ubin ${u}, jadi √${L} = ${k}√${u}.` : `Luas tiap ubin ${u}, jadi √${L} = ${k}√${u}. Benar, tetapi ${u} masih bisa dibagi bilangan kuadrat. Coba lagi.`, k > 1 && habis ? 'ok' : ''); lapor(isi, {L, k, habis}); };
    g.oninput = segar; segar();
  });
  misi('ubin-akar', {a: k => k.L === 45 && k.k === 3, b: k => k.L === 48 && k.k === 4, c: k => k.L === 98 && k.k === 7});

  /* ---------- menyambung batang √3 ---------- */
  buat('batang', isi => {
    const D = {12: [['√12', 12]], 27: [['√27', 27]], jumlah: [['√12', 12], ['√27', 27]], beda: [['√2', 2], ['√3', 3]]}, K = 33, X = 14, LETAK = {'√12': 5, '√27': 145, '√2': 5, '√3': 75}, s = bidang(isi, 360, 146, 'Dua baris batang yang dibandingkan panjangnya', 560), g0 = S('g', {}, s);
    const pilih = pilihan(isi, 'Batang atas', [['12', '√12'], ['27', '√27'], ['jumlah', '√12 + √27'], ['beda', '√2 + √3']], '12', () => { g.querySelector('input').value = 0; segar(); });
    const g = geser('Banyak batang √3 di bawah', 0, 6, 1, 0); kendali(isi, g); const kata = kabar(isi);
    const batang = (x, y, t, p, w) => { potong(g0, 'batang', [360, 90], [w ? 145 : LETAK[t], p > 3 ? 4.5 : 49.5, p * K, 36], x, y, p * K, 36); teks(g0, x + p * K / 2, y + 22, t, {'text-anchor': 'middle', 'font-size': 15, 'font-weight': 700, fill: w ? '#fff' : GELAP}); };
    const segar = () => { const d = D[pilih()], n = nilai(g), P = d.reduce((j, x) => j + Math.sqrt(x[1]), 0), Q = n * Math.sqrt(3), pas = Math.abs(P - Q) < 1e-9, nama = d.map(x => x[0]).join(' + '); hasil(g, n); g0.replaceChildren(); let x = X;
      for(const [t, v] of d){ batang(x, 18, t, Math.sqrt(v), false); x += Math.sqrt(v) * K; } for(let i = 0; i < n; i++) batang(X + i * Math.sqrt(3) * K, 74, '√3', Math.sqrt(3), true);
      S('line', {x1: X + P * K - 1, y1: 8, x2: X + P * K - 1, y2: 118, stroke: pas ? 'var(--ok)' : 'var(--muted)', 'stroke-width': 2, 'stroke-dasharray': '5 4'}, g0); teks(g0, X, 138, `atas ${tulis(P, 2)} · bawah ${tulis(Q, 2)}`, {fill: 'var(--muted)'});
      kata(pas ? `<b>Sama panjang.</b> ${nama} = ${n}√3.` : pilih() === 'beda' && n > 1 ? '√2 + √3 tidak pernah sama dengan beberapa batang √3, karena √2 bukan kelipatannya.' : n === 0 ? `Pasang batang √3 sampai sepanjang ${nama}.` : Q < P ? 'Masih kurang panjang.' : 'Terlalu panjang.', pas ? 'ok' : ''); lapor(isi, {p: pilih(), n, pas}); };
    g.oninput = segar; segar();
  });
  misi('batang', {satu: k => k.p === '12' && k.pas, dua: k => k.p === 'jumlah' && k.pas});

  /* ---------- pengali mana yang menghilangkan akar tanpa mengubah nilai? ---------- */
  buat('pengali', isi => {
    const R = Math.SQRT2, D = {dua: ['2/2', 1, '2', '(2√2)', false], akar: ['√2/√2', 1, '√2', '2', true], satu: ['√2/1', R, '√2', '√2', false], bawah: ['1/√2', 1 / R, '1', '2', true]};
    const s = bidang(isi, 360, 118, 'Garis bilangan dari 0 sampai 1,2 dengan letak 1 per akar 2 dan hasil perkaliannya', 560), X = v => 24 + v * 260;
    S('line', {x1: 14, y1: 70, x2: 346, y2: 70, stroke: 'var(--ink)', 'stroke-width': 2}, s); [0, .5, 1].forEach(v => { S('line', {x1: X(v), y1: 64, x2: X(v), y2: 76, stroke: 'var(--ink)', 'stroke-width': 2}, s); teks(s, X(v), 96, tulis(v, v % 1 ? 1 : 0), {'text-anchor': 'middle', fill: 'var(--muted)'}); });
    S('line', {x1: X(1 / R), y1: 38, x2: X(1 / R), y2: 70, stroke: 'var(--muted)', 'stroke-width': 2, 'stroke-dasharray': '4 3'}, s); teks(s, X(1 / R), 28, '1/√2 ≈ 0,707', {'text-anchor': 'middle'});
    const titik = S('circle', {cy: 70, r: 9, stroke: 'var(--surface)', 'stroke-width': 2.5}, s); let sudah = false;
    const pilih = pilihan(isi, 'Pengali', Object.entries(D).map(([k, v]) => [k, '× ' + v[0]]), 'dua', () => { sudah = true; segar(); }); const kata = kabar(isi);
    const segar = () => { const id = pilih(), [t, f, a, b, r] = D[id], v = f / R, tetap = f === 1; titik.setAttribute('cx', X(v)); titik.setAttribute('fill', tetap ? 'var(--ok)' : 'var(--bad)');
      kata(`1/√2 × ${t} = <b>${a}/${b}</b>. Nilainya ${tetap ? 'tetap' : 'berubah menjadi ' + tulis(v, v % 1 > 1e-9 && v % 1 < 1 - 1e-9 ? 1 : 0)}, dan penyebutnya ${r ? 'sudah bulat' : 'masih berupa akar'}.${tetap && r ? ' Inilah yang kita cari.' : ''}`, tetap && r ? 'ok' : ''); if(sudah) lapor(isi, {id}); };
    segar();
  });
  misi('pengali', {tepat: k => k.id === 'akar', berubah: k => k.id === 'satu' || k.id === 'bawah'});
})();
