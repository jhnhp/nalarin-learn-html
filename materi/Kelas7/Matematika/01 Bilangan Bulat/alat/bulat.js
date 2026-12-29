/* Alat bab Bilangan Bulat, pelajaran 1 sampai 8: acuan, jalan, lompat, keping, kartu, tandon, kotak, belah, urut.
   Bendanya render Blender, adegannya di contoh/blender/adegan_bulat7.py. Angka, garis, dan panahnya digambar kode.
   Di seluruh bab: biru = positif, jingga = negatif. */
(() => {
  const {el, buat, lapor, misi, bidang, geser, segmen, gerakkan, goyang, seret} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  // sepotong gambar: lembar W x H satuan, diambil dari (sx, sy) seluas sw x sh, dipasang di (x, y) selebar w
  const potong = (nama, W, H, sx, sy, sw, sh, x, y, w = sw, a = '') => `<svg x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${(w * sh / sw).toFixed(1)}" viewBox="${sx} ${sy} ${sw} ${sh}" ${a}><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H}"/></svg>`;
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)" ${a}>${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, nama, tekan) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return nama.map((n, i) => { const b = el(`<button type="button" class="btn sm">${n}</button>`); d.appendChild(b); b.onclick = () => tekan(i); return b; }); };
  const halus = u => u * u * (3 - 2 * u), b = n => String(n).replace('-', '−'), kurung = n => n < 0 ? `(${b(n)})` : b(n);   // −3 dan (−3)
  const utuh = t => String(t).replace(/ /g, '&nbsp;'), warna = n => n > 0 ? 'var(--w-d)' : n < 0 ? 'var(--w-j)' : 'var(--muted)';   // rumus pendek tidak terpotong di ujung baris
  // garis bilangan mendatar dari -m sampai m; nol di tengah; angkanya ditulis tiap `tiap` langkah
  const garis = (m, jarak, y, tiap = 1, f = 15) => { let o = `<path d="M${180 - m * jarak - 8} ${y}H${180 + m * jarak + 8}" stroke="var(--ink)" stroke-width="2"/>`; for(let n = -m; n <= m; n++){ const x = 180 + n * jarak, t = n % tiap === 0; o += `<path d="M${x} ${y - (t ? 6 : 4)}v${t ? 12 : 8}" stroke="${n ? 'var(--muted)' : 'var(--ink)'}" stroke-width="${n ? 1.6 : 2.6}"/>` + (t ? teks(x, y + 22, b(n), `style="font-size:${f}px;fill:${n ? warna(n) : 'var(--ink)'}"`) : ''); } return o; };
  // busur lompatan dari x1 ke x2 dengan mata panah di ujungnya
  const busur = (x1, x2, y, t, w) => { if(Math.abs(x2 - x1) < 2) return ''; const s = Math.sign(x2 - x1); return `<path d="M${x1.toFixed(1)} ${y}Q${((x1 + x2) / 2).toFixed(1)} ${(y - 2 * t).toFixed(1)} ${(x2 - s * 3).toFixed(1)} ${y - 5}" fill="none" stroke="${w}" stroke-width="3.5"/><path d="M${x2.toFixed(1)} ${y}l${-s * 11} ${-5}l${s * 6} ${-8}z" fill="${w}"/>`; };

  /* ---------- 1. satu garis bilangan untuk sungai, lift, dan termometer ---------- */
  buat('acuan', isi => {
    const T = [['m', n => n ? `Muka air ${Math.abs(n)} m di ${n > 0 ? 'atas' : 'bawah'} tinggi biasanya` : 'Airnya setinggi biasa. Sungainya tetap berair'], ['', n => n ? `Lift ${Math.abs(n)} lantai di ${n > 0 ? 'atas' : 'bawah'} lantai dasar` : 'Lift di lantai dasar'], ['°C', n => n ? `Suhunya ${Math.abs(n)} °C di ${n > 0 ? 'atas' : 'bawah'} titik beku air` : 'Suhunya tepat di titik beku air. Bukan berarti tidak ada suhu']];
    let t = 0, kini = 0, henti = () => {}; const letak = [0, 0, 0], tandai = segmen(isi, 'Pilih tempat', ['Sungai', 'Lift', 'Termometer'], i => { t = i; g.v = letak[i]; henti(); kini = letak[i]; segar(true); }), s = bidang(isi, 268, 'Sebuah gambar dan garis bilangan tegak dari −4 sampai 4'); s.style.marginTop = '10px';
    const k = kendali(isi), g = geser(k, 'Naik atau turun', [-4, 4, 1, 0], b, () => { letak[t] = g.v; segar(); }), kata = kabar(isi), Y = n => 134 - 24 * n;
    const gambar = () => { const y = Y(kini), n = letak[t]; let o = '';
      if(t === 0) o = `<rect x="28" y="${y}" width="160" height="${248 - y}" fill="#3f9fd0"/><rect x="28" y="${y}" width="160" height="7" fill="#9fdcf2"/>` + potong('gerak', 180, 50, 0, 0, 90, 50, 63, y - 25, 90) + potong('acuan', 600, 260, 0, 0, 200, 260, 8, 4);
      if(t === 1) o = potong('acuan', 600, 260, 200, 0, 200, 260, 8, 4) + `<path d="M169 14V${(y - 20).toFixed(1)}" stroke="#aab3c2" stroke-width="1.6"/>` + potong('gerak', 180, 50, 117, 22, 36, 28, 152.8, y - 22.6, 32.4);
      if(t === 2) o = potong('acuan', 600, 260, 404, 0, 194, 260, 12, 4) + `<path d="M108 234V${y.toFixed(1)}" stroke="#d92f25" stroke-width="9" stroke-linecap="round"/><path d="M105.6 228V${(y + 1).toFixed(1)}" stroke="#fff" stroke-opacity=".45" stroke-width="2" stroke-linecap="round"/>`;
      const x0 = [170, 184, 114][t]; o += `<path d="M${x0} ${y.toFixed(1)}H278" stroke="${warna(n)}" stroke-width="2.4" stroke-dasharray="6 5"/><path d="M286 26V242" stroke="var(--ink)" stroke-width="2.4"/>`;
      for(let i = -4; i <= 4; i++) o += `<path d="M280 ${Y(i)}h12" stroke="var(--ink)" stroke-width="${i ? 1.8 : 3}"/>` + teks(304, Y(i) + 6, b(i), `style="font-size:17px;text-anchor:start;font-weight:${i === n ? 800 : 600};fill:${i ? warna(i) : 'var(--ink)'}"`);
      s.innerHTML = o + `<circle cx="286" cy="${y.toFixed(1)}" r="8" fill="${warna(n)}" stroke="var(--surface)" stroke-width="2.5"/>`; };
    const segar = langsung => { const n = letak[t], [u, f] = T[t], dari = kini; henti(); if(langsung || dari === n){ kini = n; gambar(); } else henti = gerakkan(.35, w => { kini = dari + (n - dari) * halus(w / .35); gambar(); });
      kata(`${f(n)}${n ? ', ' : '. '}${n ? 'ditulis' : 'Ditulis'} <b>${utuh(`${b(n)} ${u}`.trim())}</b>.`); lapor(isi, {t, n}); };
    tandai(0); segar(true);
  });
  misi('acuan', {sungai: k => k.t === 0 && k.n === -3, lift: k => k.t === 1 && k.n === 2, beku: k => k.t === 2 && k.n === -4});

  /* ---------- 2. dua anak di jalan: letak dan jarak dari rumah ---------- */
  buat('jalan', isi => {
    const s = bidang(isi, 212, 'Jalan dengan rumah di angka 0. Anak berbaju hijau dan ungu berdiri di dua tempat pada garis bilangan'), [, atas] = Alat.lapis(s, `<clipPath id="tepi-jalan"><rect width="360" height="130" rx="12"/></clipPath><g clip-path="url(#tepi-jalan)"><image href="${GAMBAR}jalan.webp" width="360" height="130"/></g>${garis(10, 16, 142, 2)}`);
    const anak = [0, 1].map(i => { const e = Alat.svg('g', {tabindex: -1}, s); e.innerHTML = potong('anak', 180, 70, 60 * i, 0, 60, 70, -25, -55.4, 50); return e; }), k = kendali(isi), NAMA = ['Hijau', 'Ungu'], W = ['var(--w-s)', 'var(--w-r)'];
    const G = [3, 7].map((v, i) => geser(k, `Letak ${NAMA[i]}`, [-10, 10, 1, v], b, () => segar())), kata = kabar(isi); anak.forEach((e, i) => seret(s, e, x => { G[i].v = Math.max(-10, Math.min(10, Math.round((x - 180) / 16))); segar(); }));
    const segar = () => { const v = G.map(g => g.v), j = v.map(Math.abs); anak.forEach((e, i) => e.setAttribute('transform', `translate(${180 + 16 * v[i]} ${v[0] === v[1] && i ? 114 : 118}) scale(${v[i] < 0 ? -1 : 1} 1)`));
      atas.innerHTML = v.map((n, i) => `<path d="M180 ${180 + 20 * i}H${180 + 16 * n}" stroke="${W[i]}" stroke-width="6" stroke-linecap="round"/>` + teks(n < 0 ? 188 : 172, 185 + 20 * i, `${NAMA[i]}: ${j[i]} langkah`, `style="text-anchor:${n < 0 ? 'start' : 'end'};fill:${W[i]}"`)).join('');
      const [h, u] = v, beda = h === u ? `Keduanya di ${b(h)}.` : `<b>${utuh(`${b(Math.min(h, u))} &lt; ${b(Math.max(h, u))}`)}</b>, karena ${b(Math.min(h, u))} di sebelah kiri.`, sela = Math.max(0, Math.abs(h - u) - 1);
      kata(`${beda} Jarak ke rumah: <b>${utuh(`|${b(h)}| = ${j[0]}`)}</b> dan <b>${utuh(`|${b(u)}| = ${j[1]}`)}</b>${j[0] === j[1] ? ', sama jauh' : `, jadi ${NAMA[j[0] > j[1] ? 0 : 1]} lebih jauh`}. Di antara mereka ada ${sela} bilangan bulat.`); lapor(isi, {h, u, sela}); };
    segar();
  });
  misi('jalan', {kecil: k => k.h < k.u && Math.abs(k.h) > Math.abs(k.u), lawan: k => k.h === -k.u && k.h !== 0, antara: k => k.sela === 8});

  /* ---------- 3. dua lompatan di petak bernomor ---------- */
  buat('lompat', isi => {
    let balik = 0, henti = () => {}, posisi = 0, tinggi = 0, pernah = false; const s = bidang(isi, 176, 'Petak bernomor dari −14 sampai 14. Seorang anak mulai di 0 lalu melompat dua kali'), X = n => 180 + 12 * n, Y = 122;
    let dasar = ''; for(let n = -14; n <= 14; n++) dasar += `<rect x="${X(n) - 5.5}" y="${Y}" width="11" height="16" rx="2" fill="${n > 0 ? '#2f62d9' : n < 0 ? '#ee8a24' : '#fff3d6'}" stroke="${n ? 'none' : 'var(--ink)'}"/>` + (n % 2 || Math.abs(n) === 12 ? '' : teks(X(n), Y + 34, b(n), `style="font-size:${n < -9 || n > 9 ? 13 : 14}px;fill:${n ? warna(n) : 'var(--ink)'}"`));
    const [, atas] = Alat.lapis(s, dasar), ruang = el('<div style="margin-top:10px"></div>'); isi.appendChild(ruang); const tandai = segmen(ruang, 'Urutan lompatan', ['A dulu', 'B dulu'], i => { balik = i; pernah = true; segar(); });
    const k = kendali(isi), A = geser(k, 'Lompatan A', [-7, 7, 1, 4], b, () => segar()), B = geser(k, 'Lompatan B', [-7, 7, 1, 2], b, () => segar()), kata = kabar(isi);
    const gambar = tahap => { const [p, q] = balik ? [B.v, A.v] : [A.v, B.v], arah = tahap < 1 ? p : q, naik = tinggi > 1; atas.innerHTML = (tahap > 0 ? busur(X(0), X(Math.min(1, tahap) === 1 ? p : posisi), Y - 2, 30, warna(p)) : '') + (tahap > 1 ? busur(X(p), X(tahap >= 2 ? p + q : posisi), Y - 2, 52, warna(q)) : '')
      + `<g transform="translate(${X(posisi).toFixed(1)} ${(Y + 6 - tinggi).toFixed(1)}) scale(${(arah < 0 ? -1 : 1) * .8} .8)">${potong('anak', 180, 70, naik ? 120 : 0, 0, 60, 70, -30, -66, 60)}</g>`; };
    const segar = langsung => { const [p, q] = balik ? [B.v, A.v] : [A.v, B.v], h = p + q; henti(); if(langsung){ posisi = h; tinggi = 0; gambar(2); } else henti = gerakkan(1.5, w => { const t = w / 1.5 * 2, u = Math.min(1, t), v = Math.max(0, t - 1); posisi = p * halus(u) + q * halus(v); tinggi = (t < 1 ? (p ? 4 * u * (1 - u) * 26 : 0) : q ? 4 * v * (1 - v) * 26 : 0); gambar(t); });
      kata(`${utuh(`${b(p)} + ${kurung(q)} = ${b(h)}`)}. Mulai di 0, ${p ? `${p > 0 ? 'maju' : 'mundur'} ${Math.abs(p)}` : 'diam'}, lalu ${q ? `${q > 0 ? 'maju' : 'mundur'} ${Math.abs(q)}` : 'diam'}. Berhenti di <b>${b(h)}</b>.${pernah && p !== q ? ` Urutan sebaliknya, ${utuh(`${b(q)} + ${kurung(p)}`)}, juga ${b(h)}.` : ''}`);
      lapor(isi, {p, q, tukar: pernah && p !== q && p && q}); };
    tandai(0); segar(true);
  });
  misi('lompat', {tukar: k => k.tukar, kiri: k => k.p > 0 && k.p + k.q < 0, nol: k => k.p !== 0 && k.p + k.q === 0});

  /* ---------- 4. keping +1 dan −1 yang saling menghapus ---------- */
  buat('keping', isi => {
    let p = 5, m = 2, awal = [5, 2], buang = 0, henti = () => {}, hapus = 0; const s = bidang(isi, 118, 'Keping +1 biru di baris atas dan keping −1 jingga di baris bawah'), X = i => 12 + 33.6 * i, kp = (j, x, y, w, o = 1) => potong('keping', 80, 40, 40 * j, 0, 40, 40, x, y, w, `opacity="${o.toFixed(2)}"`);
    const [tp, tm, hp, ko] = deret(isi, ['Tambah +1', 'Tambah −1', 'Hilangkan satu pasangan', 'Mulai lagi'], i => { henti(); if(buang){ p--; m--; buang = 0; } if(i === 0) p++; if(i === 1) m++; if(i < 2){ awal = [p, m]; hapus = 0; } if(i === 3){ p = m = 0; awal = [0, 0]; hapus = 0; }
      if(i === 2){ hapus++; buang = .001; henti = gerakkan(.55, w => { buang = Math.max(.001, w / .55); gambar(); }, () => { p--; m--; buang = 0; segar(); }); } segar(); }), kata = kabar(isi);
    const gambar = () => { const n = Math.max(p, m), u = halus(buang); let o = `<rect x="4" y="8" width="352" height="100" rx="14" fill="var(--surface-2)" stroke="var(--line-2)"/>`; if(Math.min(p, m)) for(let i = 0; i < Math.min(p, m); i++) o += `<rect x="${X(i) - 1.5}" y="13" width="34" height="90" rx="12" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="4 4" opacity="${buang && i === Math.min(p, m) - 1 ? 1 - u : 1}"/>`;
      for(let i = 0; i < n; i++){ const t = buang && i === Math.min(p, m) - 1 ? u : 0; if(i < p) o += kp(0, X(i), 20 + 20 * t, 31, 1 - t); if(i < m) o += kp(1, X(i), 66 - 20 * t, 31, 1 - t); } if(!n) o += teks(180, 64, 'Belum ada keping', 'style="fill:var(--muted)"'); s.innerHTML = o; };
    const segar = () => { gambar(); const [a, c] = awal, h = p - m, habis = !Math.min(p, m), sisa = h ? `${Math.abs(h)} keping ${h > 0 ? '+1' : '−1'}` : 'tidak ada keping'; tp.disabled = p >= 10 || !!buang; tm.disabled = m >= 10 || !!buang; hp.disabled = habis || !!buang; ko.disabled = !p && !m;
      kata(!a && !c ? 'Taruh beberapa keping dulu.' : habis && a && c ? `Yang tersisa ${sisa}. Jadi <b>${utuh(`${a} + (−${c}) = ${b(h)}`)}</b>.` : habis ? `Nilainya ${b(h)}. Belum ada pasangan, karena kepingnya sejenis.` : `${utuh(`${a} + (−${c})`)}. Satu keping +1 dan satu keping −1 bernilai 0, jadi pasangannya boleh dihilangkan.`, habis && a && c ? 'ok' : ''); if(!buang) lapor(isi, {a, c, h, habis: habis && a > 0 && c > 0}); };
    segar();
  });
  misi('keping', {campur: k => k.habis && k.a === 3 && k.c === 8, delapan: k => k.a + k.c === 8 && k.h === -2 && k.a > 0});

  /* ---------- 5. menaruh dan mengambil kartu ---------- */
  buat('kartu', isi => {
    let rak, skor, lama, aksi, henti = () => {}, kini; const riwayat = new Set(), s = bidang(isi, 214, 'Rak kartu dan garis skor dari −12 sampai 12'), X = n => 180 + 14 * n;
    const tombol = deret(isi, ['Taruh 2', 'Taruh −2', 'Taruh 4', 'Taruh −4', 'Mulai lagi'], i => { if(i === 4) return mulai(); const n = [2, -2, 4, -4][i]; if(rak.length >= 7) return kata('Raknya penuh. Ambil satu kartu dengan menyentuhnya.', 'no'); if(Math.abs(skor + n) > 12) return kata('Skornya sudah di ujung garis. Coba kartu lain, atau tekan Mulai lagi.', 'no'); rak.push(n); jalan('taruh', n, n); }), kata = kabar(isi);
    const jalan = (jenis, n, d) => { lama = skor; skor += d; aksi = [jenis, n, d]; riwayat.add(`${jenis}${d}`); henti(); henti = gerakkan(.6, w => { kini = lama + d * halus(w / .6); gambar(); }); segar(); };
    const ambil = i => { const n = rak[i]; if(n == null) return; if(Math.abs(skor - n) > 12) return kata('Skornya sudah di ujung garis. Coba kartu lain, atau tekan Mulai lagi.', 'no'); rak.splice(i, 1); jalan('ambil', n, -n); };
    const gambar = () => { const m = rak.length, w = 45, x0 = 180 - (m * 50 - 5) / 2; let o = `<rect x="6" y="72" width="348" height="16" rx="6" fill="#a9743f"/><rect x="6" y="72" width="348" height="5" rx="2.5" fill="#d9a566"/>`;
      rak.forEach((n, i) => { const x = x0 + 50 * i; o += `<g data-k="${i}" role="button" tabindex="0" aria-label="Ambil kartu ${b(n)}" style="cursor:pointer">${potong('kartu', 120, 80, n > 0 ? 3 : 63, 2, 54, 76, x, 10, w)}<text x="${x + w / 2 - (n < 0 ? 1 : 0)}" y="${n < 0 ? 50 : 51}" font-size="${n < 0 ? 21 : 25}" font-weight="800" text-anchor="middle" fill="#fff">${b(n)}</text></g>`; });
      o += aksi ? busur(X(lama), X(skor), 164, 24, warna(aksi[2])) + teks((X(lama) + X(skor)) / 2, 134, `${aksi[2] > 0 ? 'naik' : 'turun'} ${Math.abs(aksi[2])}`, `style="fill:${warna(aksi[2])}"`) : ''; s.innerHTML = o + garis(12, 14, 172, 2, 14) + `<circle cx="${X(kini).toFixed(1)}" cy="172" r="8.5" fill="var(--w-r)" stroke="var(--surface)" stroke-width="2.5"/>`;
      s.querySelectorAll('[data-k]').forEach(e => { e.onclick = () => ambil(+e.dataset.k); e.onkeydown = v => { if(v.key === 'Enter' || v.key === ' '){ v.preventDefault(); ambil(+e.dataset.k); } }; }); };
    const segar = () => { gambar(); if(!aksi) kata(`Skormu <b>${utuh(`${rak.map((n, i) => i ? (n < 0 ? `− ${-n}` : `+ ${n}`) : b(n)).join(' ')} = ${b(skor)}`)}</b>. Sentuh satu kartu untuk mengambilnya, atau taruh kartu baru.`);
      else { const [j, n, d] = aksi, lain = j === 'ambil' ? 'taruh' : 'ambil', dua = riwayat.has(`${lain}${d}`); kata(`Kartu ${b(n)} ${j === 'ambil' ? 'diambil' : 'ditaruh'}: <b>${utuh(`${b(lama)} ${j === 'ambil' ? '−' : '+'} ${kurung(n)} = ${b(skor)}`)}</b>. Skor ${d > 0 ? 'naik' : 'turun'} ${Math.abs(d)}${dua ? `, sama seperti saat kartu ${b(-n)} ${lain === 'ambil' ? 'diambil' : 'ditaruh'}.` : '.'}`, dua ? 'ok' : ''); }
      lapor(isi, {ambil: [2, 4].some(d => riwayat.has(`ambil${d}`)), sama: [2, 4].some(d => riwayat.has(`ambil${d}`) && riwayat.has(`taruh${d}`)), turun: riwayat.has('ambil-2') && riwayat.has('taruh-2')}); };
    const mulai = () => { henti(); rak = [6, 3, -4]; skor = kini = 5; aksi = null; segar(); }; mulai();
  });
  misi('kartu', {ambil: k => k.ambil, sama: k => k.sama, turun: k => k.turun});

  /* ---------- 6. tandon: laju dikali waktu ---------- */
  buat('tandon', isi => {
    const s = bidang(isi, 272, 'Tandon air dengan garis nol di tengahnya, dan jam yang menunjukkan waktu lalu atau nanti'), k = kendali(isi); let kini = 0, henti = () => {}; const temu = new Set(), Y = n => 134 - 8 * n;
    const L = geser(k, 'Tinggi air berubah', [-3, 3, 1, -2], v => v ? `${v > 0 ? 'naik' : 'turun'} ${Math.abs(v)} cm tiap menit` : 'tidak berubah', () => segar()), W = geser(k, 'Lihat airnya pada', [-4, 4, 1, 0], v => v ? `${Math.abs(v)} menit ${v < 0 ? 'yang lalu' : 'lagi'}` : 'sekarang', () => segar()), kata = kabar(isi);
    const gambar = () => { const y = Y(kini), l = L.v, w = W.v, a = w * 30 * Math.PI / 180, h = l * w; let o = `<rect x="46" y="${y.toFixed(1)}" width="120" height="${(246 - y).toFixed(1)}" fill="#3f9fd0" fill-opacity=".85"/><rect x="46" y="${y.toFixed(1)}" width="120" height="6" fill="#bfe9f8"/>`;
      if(l > 0) o += `<path d="M60 26V${y.toFixed(1)}" stroke="#7cc7ea" stroke-width="${2 + 2 * l}"/>`; if(l < 0) o += `<path d="M191 242V266" stroke="#7cc7ea" stroke-width="${2 - 2 * l}" stroke-linecap="round"/>`;
      o += potong('tandon', 200, 260, 0, 0, 200, 260, 6, 4) + `<path d="M40 134H172" stroke="#e0382a" stroke-width="2.6" stroke-dasharray="7 5"/><path d="M218 38V230" stroke="var(--ink)" stroke-width="2.4"/>`;
      for(let n = -12; n <= 12; n += 3) o += `<path d="M212 ${Y(n)}h12" stroke="var(--ink)" stroke-width="${n ? 1.8 : 3}"/>` + teks(230, Y(n) + 5.5, b(n), `style="text-anchor:start;font-size:16px;fill:${n ? warna(n) : 'var(--ink)'}"`);
      o += `<circle cx="218" cy="${y.toFixed(1)}" r="7.5" fill="${warna(h)}" stroke="var(--surface)" stroke-width="2.5"/>`; const cx = 310, cy = 104;
      o += `<circle cx="${cx}" cy="${cy}" r="36" fill="var(--surface-2)" stroke="var(--ink)" stroke-width="2.6"/>` + (w ? `<path d="M${cx} ${cy}V${cy - 28}A28 28 0 0 ${w > 0 ? 1 : 0} ${(cx + 28 * Math.sin(a)).toFixed(1)} ${(cy - 28 * Math.cos(a)).toFixed(1)}Z" fill="${warna(w)}" fill-opacity=".32"/>` : ''); for(let i = 0; i < 12; i++){ const q = i * Math.PI / 6; o += `<path d="M${(cx + 32 * Math.sin(q)).toFixed(1)} ${(cy - 32 * Math.cos(q)).toFixed(1)}L${(cx + 28 * Math.sin(q)).toFixed(1)} ${(cy - 28 * Math.cos(q)).toFixed(1)}" stroke="var(--muted)" stroke-width="2"/>`; }
      o += `<path d="M${cx} ${cy}L${(cx + 25 * Math.sin(a)).toFixed(1)} ${(cy - 25 * Math.cos(a)).toFixed(1)}" stroke="var(--ink)" stroke-width="3.4" stroke-linecap="round"/><circle cx="${cx}" cy="${cy}" r="3.6" fill="var(--ink)"/>` + teks(cx, 162, w ? `${Math.abs(w)} menit` : 'sekarang') + (w ? teks(cx, 181, w < 0 ? 'yang lalu' : 'lagi') : '') + teks(cx, 212, b(w) + ' menit', `style="font-size:17px;font-weight:800;fill:${warna(w)}"`); s.innerHTML = o; };
    const segar = langsung => { const l = L.v, w = W.v, h = l * w || 0, dari = kini; henti(); if(langsung || dari === h){ kini = h; gambar(); } else henti = gerakkan(.45, q => { kini = dari + (h - dari) * halus(q / .45); gambar(); }); if(h === -12) temu.add(Math.sign(l)); const aksi = l > 0 ? 'naik' : 'turun';
      kata(!w ? 'Sekarang airnya tepat di garis 0. Geser waktunya ke belakang atau ke depan.' : !l ? `Airnya tidak berubah, jadi ${w < 0 ? 'dulu' : 'nanti'} pun tepat di garis 0. <b>${utuh(`${kurung(w)} × 0 = 0`)}</b>` : `Airnya ${aksi} ${Math.abs(l)} cm tiap menit. ${Math.abs(w)} menit ${w < 0 ? 'yang lalu airnya' : 'lagi airnya'} ${Math.abs(h)} cm di ${h > 0 ? 'atas' : 'bawah'} garis: <b>${utuh(`${kurung(w)} × ${kurung(l)} = ${b(h)}`)}</b>`); lapor(isi, {l, w, dua: temu.size === 2}); };
    segar(true);
  });
  misi('tandon', {lalu: k => k.l === -2 && k.w === -3, dua: k => k.dua});

  /* ---------- 7. kue ke dalam kotak: hasil bagi, sisa, dan nol ---------- */
  buat('kotak', isi => {
    const s = bidang(isi, 214, 'Kotak kue yang terisi dan kue yang tersisa'), k = kendali(isi); let kosong = 0; const pas = new Set();
    const N = geser(k, 'Banyak kue', [6, 18, 1, 14], v => v, () => { pas.clear(); segar(); }), I = geser(k, 'Isi tiap kotak', [0, 6, 1, 4], v => v + ' kue', () => { kosong = 0; segar(); }), [tambah] = deret(isi, ['Tambah satu kotak lagi'], () => { kosong = Math.min(18, kosong + 1); segar(); }), kata = kabar(isi);
    const kue = (x, y, w) => potong('kue', 100, 70, 1, 21, 28, 28, x, y, w), dus = (x, y, w) => potong('kue', 100, 70, 31.5, 1.5, 67, 67, x, y, w);
    const segar = () => { const n = N.v, i = I.v, kotak = i ? Math.floor(n / i) : kosong, sisa = i ? n % i : n, kol = kotak > 8 ? 6 : kotak > 4 ? 4 : Math.max(1, kotak), u = kotak > 12 ? 50 : kotak > 8 ? 56 : kotak > 4 ? 72 : 84; let o = ''; const y0 = kotak > 4 ? 4 : 38;
      for(let j = 0; j < kotak; j++){ const x = 180 + (j % kol - (Math.min(kol, kotak - Math.floor(j / kol) * kol) - 1) / 2) * (u + 3) - u / 2, y = y0 + Math.floor(j / kol) * (u + 3); o += dus(x, y, u); const c = i > 4 ? 3 : i > 1 ? 2 : 1, r = Math.ceil(i / c), d = u * (i > 4 ? .27 : i > 1 ? .36 : .5); for(let q = 0; q < i; q++) o += kue(x + u / 2 + (q % c - (c - 1) / 2) * d * 1.02 - d / 2, y + u / 2 + (Math.floor(q / c) - (r - 1) / 2) * d * 1.02 - d / 2, d); }
      if(!kotak && !i) o += teks(180, 74, 'Belum ada kotak', 'style="fill:var(--muted)"'); const w = Math.min(26, 330 / Math.max(1, sisa)); o += `<path d="M10 170H350" stroke="var(--line-2)" stroke-width="2"/>`; for(let j = 0; j < sisa; j++) o += kue(180 + (j - (sisa - 1) / 2) * w - w / 2, 192 - w / 2, w * .96); if(!sisa) o += teks(180, 197, 'Tidak ada sisa', 'style="fill:var(--w-s)"'); s.innerHTML = o; tambah.parentElement.style.display = i ? 'none' : '';
      if(i && !sisa) pas.add(i);
      kata(!i ? (kosong ? `Sudah ${kosong} kotak, tetapi kuenya masih ${n}. <b>${utuh(`${kosong} × 0 = 0`)}</b>, dan akan tetap 0 berapa pun kotaknya.` : 'Setiap kotak diisi 0 kue. Tambahkan kotak sampai kuenya habis. Bisa?') : sisa ? `${kotak} kotak penuh dan sisa ${sisa} kue: <b>${utuh(`${n} = ${kotak} × ${i} + ${sisa}`)}</b>. Sisanya selalu kurang dari ${i}.` : `Semua kue masuk: <b>${utuh(`${n} : ${i} = ${kotak}`)}</b>, karena ${utuh(`${kotak} × ${i} = ${n}`)}.`, i && !sisa ? 'ok' : ''); lapor(isi, {n, i, kosong, pas: pas.size}); };
    segar();
  });
  misi('kotak', {sisa: k => k.n === 17 && k.i === 5, habis: k => k.n === 18 && k.pas >= 3, nol: k => k.i === 0 && k.kosong >= 6});

  /* ---------- 8. baris kursi yang dibelah atau digenapkan ---------- */
  buat('belah', isi => {
    let cara = 0; const tandai = segmen(isi, 'Cara menghitung', ['Dibelah', 'Digenapkan ke 20'], i => { cara = i; segar(); }), s = bidang(isi, 176, 'Deretan kursi yang dibelah menjadi dua bagian'); s.style.marginTop = '10px';
    const k = kendali(isi), R = geser(k, 'Baris', [2, 8, 1, 4], v => v, () => segar()), C = geser(k, 'Kursi tiap baris', [11, 19, 1, 14], v => v, () => segar()), S = geser(k, 'Belah sesudah kursi ke-', [1, 18, 1, 5], v => Math.min(v, C.v - 1), () => segar()), kata = kabar(isi), kursi = (j, x, y, a = '') => potong('kursi', 120, 40, 40 * j, 0, 40, 40, x, y, 17, a);
    const segar = () => { const r = R.v, c = C.v, p = Math.min(S.v, c - 1), n = cara ? 20 : c, celah = cara ? 6 : 10, x0 = 180 - (n * 16.6 + celah) / 2, y0 = 20 + (8 - r) * 7.4; let o = ''; const pisah = cara ? c : p, tengah = (a, z) => x0 + (a + z) / 2 * 16.6 + (a >= pisah ? celah : 0);
      for(let i = 0; i < r; i++) for(let j = 0; j < n; j++) o += kursi(j < pisah ? 0 : cara ? 2 : 1, x0 + 16.6 * j + (j >= pisah ? celah : 0), y0 + 16.6 * i, cara && j >= c ? 'opacity=".75"' : ''); const yb = y0 + 16.6 * r + 18;
      o += teks(tengah(0, pisah), yb, `${r} × ${pisah}`, 'style="fill:var(--w-d)"') + teks(Math.min(338, tengah(pisah, n)), yb, `${r} × ${n - pisah}`, `style="fill:${cara ? 'var(--muted)' : 'var(--w-j)'}"`); if(cara) o += `<path d="M${x0 + 16.6 * c + celah - 2} ${y0 - 2}L${x0 + 16.6 * 20 + celah + 1} ${y0 + 16.6 * r + 1}" stroke="var(--bad)" stroke-width="3" stroke-linecap="round"/>`; s.innerHTML = o; S.g.style.display = cara ? 'none' : ''; S.v = p;
      kata(cara ? `Bayangkan tiap barisnya 20, lalu kurangi yang tidak ada: <b>${utuh(`${r} × ${c} = ${r} × 20 − ${r} × ${20 - c}`)}</b> ${utuh(`= ${r * 20} − ${r * (20 - c)} = ${r * c}`)}.` : `<b>${utuh(`${r} × ${c} = ${r} × ${p} + ${r} × ${c - p}`)}</b> ${utuh(`= ${r * p} + ${r * (c - p)} = ${r * c}`)}. ${p === 10 ? 'Membelah di 10 membuat hitungannya mudah.' : 'Di mana pun dibelah, jumlahnya sama.'}`); lapor(isi, {cara, r, c, p}); };
    tandai(0); segar();
  });
  misi('belah', {puluh: k => k.cara === 0 && k.r === 7 && k.c === 13 && k.p === 10, genap: k => k.cara === 1 && k.r === 6 && k.c === 19});

  /* ---------- 9. urutan operasi: tekan yang harus dikerjakan dulu ---------- */
  buat('urut', isi => {
    // bilangan ditulis sebagai angka, sisanya sebagai lambang; 'neg' = tanda minus di depan bilangan berpangkat
    const SOAL = [[5, '+', 3, '×', 2], ['(', 5, '+', 3, ')', '×', 2], [24, ':', 6, '×', 2], [10, '−', 4, '+', 3], ['neg', 3, '²', '+', 4, '×', 5], [-3, '²', '−', 2, '×', '(', 1, '−', 5, ')']], NAMA = {'+': 'Penjumlahan', '−': 'Pengurangan', '×': 'Perkalian', ':': 'Pembagian', '²': 'Pangkat', neg: 'Tanda minus'}, KUAT = {'+': 1, '−': 1, neg: 1, '×': 2, ':': 2, '²': 3};
    let n = 0, t, riwayat, salah = 0; const selesai = new Set(), tandai = segmen(isi, 'Pilih soal', SOAL.map((_, i) => i + 1), i => mulai(i)), papan = el('<div style="display:flex;flex-wrap:wrap;gap:7px;justify-content:center;align-items:center;min-height:74px;margin-top:12px;padding:12px 6px;border:1px solid var(--line-2);border-radius:14px;background:var(--surface-2)"></div>'), jejak = el('<div style="text-align:center;margin-top:10px;font-weight:600;line-height:1.7"></div>'); isi.append(papan, jejak);
    const [lagi] = deret(isi, ['Ulangi soal ini'], () => mulai(n)), kata = kabar(isi), bil = x => typeof x === 'number', satu = (x, i, u) => bil(x) ? (x < 0 && (i > 0 || u[1] === '²') ? `(${b(x)})` : b(x)) : x === 'neg' ? '−' : x, tulis = u => u.map((x, i) => (x === '²' || x === ')' || (i && (u[i - 1] === '(' || u[i - 1] === 'neg')) ? '' : i ? ' ' : '') + satu(x, i, u)).join('');
    // operasi i boleh dikerjakan kalau kedua sisinya sudah bilangan dan tetangganya tidak lebih kuat; yang setingkat dikerjakan dari kiri
    const halang = i => { const x = t[i]; if(x === '²') return null; const ka = t[i + 1], ki = t[i - 1]; if(x === 'neg') return t[i + 2] === '²' ? i + 2 : null; if(ka === '(') return t.findIndex((q, j) => j > i + 1 && KUAT[q]); if(ki === ')'){ for(let j = i - 1; j >= 0; j--) if(KUAT[t[j]]) return j; } const L = t[i - 2], R = t[i + 2]; if(R && KUAT[R] > KUAT[x]) return i + 2; if(L && KUAT[L] >= KUAT[x]) return i - 2; return null; };
    const hitung = i => { const x = t[i]; let h; if(x === '²'){ h = t[i - 1] ** 2; t.splice(i - 1, 2, h); } else if(x === 'neg'){ h = -t[i + 1]; t.splice(i, 2, h); } else { const [p, q] = [t[i - 1], t[i + 1]]; h = x === '+' ? p + q : x === '−' ? p - q : x === '×' ? p * q : p / q; t.splice(i - 1, 3, h); } for(let j = 0; j < t.length - 2; j++) if(t[j] === '(' && t[j + 2] === ')') t.splice(j, 3, t[j + 1]); if(t[0] === 'neg' && t[2] !== '²') t.splice(0, 2, -t[1]); return h; };
    const tekan = i => { const x = t[i], j = halang(i); if(j != null && j >= 0){ salah++; const y = t[j]; kata(t[i + 1] === '(' || t[i - 1] === ')' ? 'Yang di dalam kurung dikerjakan dulu.' : KUAT[y] > KUAT[x] ? `Tunggu dulu. ${NAMA[y]} dikerjakan sebelum ${NAMA[x].toLowerCase()}.` : `${NAMA[y]} dan ${NAMA[x].toLowerCase()} setingkat, jadi kerjakan dari kiri.`, 'no'); goyang(papan); return; }
      hitung(i); riwayat.push(tulis(t)); if(t.length === 1){ selesai.add(n); } segar(); };
    const segar = () => { papan.innerHTML = ''; t.forEach((x, i) => { const e = bil(x) || x === '(' || x === ')' || x === 'neg' ? el(`<b style="font-size:25px${x === 'neg' ? ';margin-right:-6px' : ''}">${satu(x, i, t)}</b>`) : el(`<button type="button" class="btn sm" style="min-width:46px;min-height:46px;padding:0;font-size:22px;border-radius:23px" aria-label="Kerjakan ${NAMA[x].toLowerCase()}">${x === '²' ? 'x²' : x}</button>`); if(e.tagName === 'BUTTON') e.onclick = () => tekan(i); papan.appendChild(e); });
      jejak.innerHTML = riwayat.map((r, i) => `<div>${i ? '= ' : ''}${utuh(r)}</div>`).join(''); lagi.disabled = riwayat.length < 2; const akhir = t.length === 1; kata(akhir ? `Hasilnya <b>${b(t[0])}</b>. ${['Bandingkan dengan soal 2: bilangannya sama, tetapi ada kurungnya.', 'Kurung membuat penjumlahan dikerjakan dulu.', 'Pembagian lebih dulu karena letaknya di kiri.', 'Pengurangan lebih dulu karena letaknya di kiri.', 'Pangkatnya hanya milik 3, jadi minusnya tetap ada.', 'Karena ada kurungnya, −3 dikali −3 menjadi 9.'][n]}` : riwayat.length > 1 ? 'Lanjutkan. Tekan operasi berikutnya.' : 'Tekan operasi yang harus dikerjakan paling dulu.', akhir ? 'ok' : ''); lapor(isi, {tiga: [0, 1, 2].every(i => selesai.has(i)), semua: selesai.size === SOAL.length}); };
    const mulai = i => { n = i; t = [...SOAL[i]]; riwayat = [tulis(t)]; salah = 0; tandai(i); segar(); }; mulai(0);
  });
  misi('urut', {tiga: k => k.tiga, semua: k => k.semua});
})();
