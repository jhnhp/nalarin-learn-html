/* Alat bab Gelombang dan Cahaya, bagian cahaya: cermin, lampu, lengkung, bias, lensa, kacamata.
   Bendanya render Blender, adegannya di contoh/blender/adegan_gelombang8.py. Sinar, sudut, dan angkanya digambar kode. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), RAD = Math.PI / 180;
  // sepotong gambar: lembar W x H satuan, diambil dari (sx, sy) seluas sw x sh, dipasang di (x, y) selebar w
  const potong = (nama, W, H, sx, sy, sw, sh, x, y, w = sw, a = '') => `<svg x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${(w * sh / sw).toFixed(1)}" viewBox="${sx} ${sy} ${sw} ${sh}" ${a}><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H}"/></svg>`;
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)" ${a}>${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const baris = (isi, atas = 12) => { const d = el(`<div style="margin-top:${atas}px"></div>`); isi.appendChild(d); return d; };
  const n1 = v => v.toFixed(1), garis = (P, w, tebal = 3, a = '') => `<path d="M${P.map(p => n1(p[0]) + ' ' + n1(p[1])).join('L')}" fill="none" stroke="${w}" stroke-width="${tebal}" stroke-linejoin="round" ${a}/>`;
  // sinar laser: inti terang dengan pendar di sekelilingnya
  const laser = (P, kuat = 1) => garis(P, '#ff4b3e', 9, `opacity="${.22 * kuat}" stroke-linecap="round"`) + garis(P, kuat < 1 ? '#ff7a6e' : '#ff5a4d', 3.2, `opacity="${kuat < 1 ? kuat : 1}"`);
  const mataPanah = (x, y, dx, dy, w) => { const L = Math.hypot(dx, dy), u = dx / L, v = dy / L; return `<path d="M${n1(x + u * 7)} ${n1(y + v * 7)}L${n1(x - u * 5 - v * 6)} ${n1(y - v * 5 + u * 6)}L${n1(x - u * 5 + v * 6)} ${n1(y - v * 5 - u * 6)}Z" fill="${w}"/>`; };
  const GELAP = '#141b31', senter = (x, y, sudut, w = 66) => `<g transform="translate(${n1(x)} ${n1(y)}) rotate(${n1(sudut)})">${potong('optik', 240, 40, 2, 6, 76, 28, -w, -w * 14 / 76, w)}</g>`;
  // busur sudut di titik (x, y) dari arah a ke arah b (derajat, 0 = kanan, searah jarum jam)
  const busur = (x, y, r, a, b, w) => `<path d="M${n1(x + r * Math.cos(a * RAD))} ${n1(y + r * Math.sin(a * RAD))}A${r} ${r} 0 0 ${b > a ? 1 : 0} ${n1(x + r * Math.cos(b * RAD))} ${n1(y + r * Math.sin(b * RAD))}" fill="none" stroke="${w}" stroke-width="2.4"/>`;

  /* ---------- 1. cermin datar: arahkan sinarnya ---------- */
  buat('cermin', isi => {
    const X = 190, Y = 200, arah = a => -45 + 2 * a, titik = (a, r) => [X + r * Math.cos(arah(a) * RAD), Y + r * Math.sin(arah(a) * RAD)], S = [titik(-11, 138), titik(13, 142)];
    const s = bidang(isi, 250, 'Sinar laser mengenai cermin datar yang bisa diputar. Ada dua sasaran.'), hasil = Alat.hasil(isi, ['Sudut datang', 'Sudut pantul']), k = kendali(isi), g = geser(k, 'Putar cermin', [-45, 28, 1, 0], v => v + '°', () => segar()), kata = kabar(isi);
    const segar = () => { const a = g.v, i = 45 + a, r = arah(a), kena = Math.abs(a + 11) <= 1 ? 0 : Math.abs(a - 13) <= 1 ? 1 : -1, pulang = i === 0, L = kena >= 0 ? [138, 142][kena] : pulang ? 141 : 230, ujung = [X + L * Math.cos(r * RAD), Y + L * Math.sin(r * RAD)], N = [X + 118 * Math.sin(a * RAD), Y - 118 * Math.cos(a * RAD)], n = -90 + a, putih = 'fill="#fff"';
      s.innerHTML = `<defs><clipPath id="kamarCermin"><rect width="360" height="250" rx="16"/></clipPath></defs><g clip-path="url(#kamarCermin)"><rect width="360" height="250" fill="${GELAP}"/>${garis([[X, Y], N], '#cfd8ee', 1.8, 'stroke-dasharray="6 5"')}` + S.map(([x, y], j) => (kena === j ? `<circle cx="${x}" cy="${y}" r="25" fill="#ffd44d" opacity=".45"/>` : '') + potong('optik', 240, 40, 190, 0, 40, 40, x - 18, y - 18, 36) + teks(x, y + (j ? 37 : -24), `sasaran ${j + 1}`, 'style="fill:#cfd8ee;font-size:13.5px"')).join('') + laser([[X - 99, Y - 99], [X, Y]]) + laser([[X, Y], ujung]) + mataPanah(X - 46, Y - 46, 1, 1, '#ff8a80') + (pulang ? '' : mataPanah(X + 66 * Math.cos(r * RAD), Y + 66 * Math.sin(r * RAD), Math.cos(r * RAD), Math.sin(r * RAD), '#ff8a80')) +
        (i > 5 ? busur(X, Y, 36, n, n - i, '#7fc4ff') + busur(X, Y, 36, n, n + i, '#ffd44d') : '') + `<g transform="rotate(${a} ${X} ${Y})">${potong('optik', 240, 40, 91, 12, 78, 14, X - 52, Y - 3, 104)}</g>` + senter(X - 99, Y - 99, 45) + '</g>';
      hasil(i + '°', i + '°'); kata(pulang ? '<b>Sinarnya pulang ke laser.</b> Sinar datang tegak lurus cermin, jadi sudut datang dan sudut pantulnya 0°.' : kena >= 0 ? `<b>Sasaran ${kena + 1} kena.</b> Sudut datang dan sudut pantulnya sama, ${i}°.` : 'Garis putus-putus adalah garis normal, yaitu garis yang tegak lurus permukaan cermin.', kena >= 0 || pulang ? 'ok' : ''); lapor(isi, {satu: kena === 0, dua: kena === 1, pulang}); };
    segar();
  });
  misi('cermin', {satu: k => k.satu, dua: k => k.dua, pulang: k => k.pulang});

  /* ---------- 2. benda yang disinari lampu berwarna ---------- */
  buat('lampu', isi => {
    const L = [['Putih', [1, 1, 1], 'Cahaya putih berisi semua warna. Setiap benda memantulkan warnanya sendiri.'], ['Merah', [1, .03, .03], 'Lampunya hanya mengirim cahaya merah. Yang memantulkan merah tampak terang, sisanya gelap.'], ['Hijau', [.03, 1, .06], 'Lampunya hanya mengirim cahaya hijau. Tidak ada cahaya merah yang bisa dipantulkan apel.'], ['Biru', [.03, .06, 1], 'Lampunya hanya mengirim cahaya biru. Cangkir dan anggur masih memantulkannya, apel dan pisang tidak.']];
    let i = 0; const tandai = segmen(isi, 'Warna lampu', L.map(l => l[0]), j => { i = j; segar(); }), s = bidang(isi, 180, 'Apel merah, pisang kuning, anggur ungu, dan cangkir biru di meja putih'); s.style.marginTop = '10px'; const kata = kabar(isi);
    const segar = () => { const [r, g, b] = L[i][1]; tandai(i); s.innerHTML = `<defs><filter id="warnaLampu" color-interpolation-filters="sRGB" x="0" y="0" width="1" height="1"><feColorMatrix values="${r} 0 0 0 0 0 ${g} 0 0 0 0 0 ${b} 0 0 0 0 0 1 0"/></filter><clipPath id="kamarLampu"><rect width="360" height="180" rx="16"/></clipPath></defs><g clip-path="url(#kamarLampu)"><image href="${GAMBAR}buah.webp" width="360" height="180" filter="url(#warnaLampu)"/></g>`; kata(`<b>Lampu ${L[i][0].toLowerCase()}.</b> ${L[i][2]}`); lapor(isi, {i}); };
    segar();
  });
  misi('lampu', {gelap: k => k.i > 1, merah: k => k.i === 1, hijau: k => k.i === 2});

  // lilin setinggi t satuan yang alasnya di (x, y); t negatif berarti terbalik
  const lilin = (x, y, t, a = '') => { const h = Math.abs(t), w = h / 2; return `<g transform="translate(${n1(x)} ${n1(y)}) scale(1 ${t < 0 ? -1 : 1})" ${a}>${potong('lilin', 30, 60, 0, 0, 30, 60, -w / 2, -h, w)}</g>`; };
  const BIRU = '#2f62d9', JINGGA = '#e07a10', sifat = (nyata, besar) => `${nyata ? 'nyata, terbalik' : 'maya, tegak'}, ${Math.abs(besar - 1) < .02 ? 'sama besar' : besar > 1 ? 'diperbesar' : 'diperkecil'}`;

  /* ---------- 3. cermin cekung dan cembung; fokusnya 10 cm, 1 cm = 5 satuan ---------- */
  buat('lengkung', isi => {
    const X = 244, Y = 128, S = 5, H = 34; let cembung = 0; const jauh = new Set(), tandai = segmen(isi, 'Pilih cermin', ['Cermin cekung', 'Cermin cembung'], i => { cembung = i; segar(); }), s = bidang(isi, 252, 'Lilin di depan cermin lengkung, dua sinar, dan bayangannya'); s.style.marginTop = '10px';
    const k = kendali(isi), g = geser(k, 'Jarak lilin ke cermin', [4, 40, 1, 30], v => v + ' cm', () => segar()), kata = kabar(isi);
    const segar = () => { const d = g.v, f = cembung ? -10 : 10, x = X - d * S, takhingga = d === f, b = takhingga ? 0 : d * f / (d - f), m = b / d, nyata = b > 0, xb = X - b * S, yb = Y + m * H, tampak = !takhingga && xb > 4 && xb < 356 && Math.abs(yb - Y) < 122; tandai(cembung);
      // dua sinar dari ujung api: sejajar sumbu, dan ke titik tengah cermin
      const pantul = (y, tx, ty) => { const u = -(X + 6), v = (ty - y) / (tx - X) * u; return [[X, y], [X + u, y + v]]; }, F = [X - f * S, Y], s1 = cembung ? pantul(Y - H, X + 50, Y).map((p, i) => i ? [X - 250, Y - H - H / 50 * 250] : p) : pantul(Y - H, F[0], F[1]), s2 = [[X, Y], [X - 250, Y + H / (d * S) * 250]];
      const lengkung = cembung ? `M${X + 15} ${Y - 88}Q${X - 15} ${Y} ${X + 15} ${Y + 88}` : `M${X - 15} ${Y - 88}Q${X + 15} ${Y} ${X - 15} ${Y + 88}`;
      s.innerHTML = `<defs><clipPath id="bidangLengkung"><rect width="360" height="252"/></clipPath></defs><g clip-path="url(#bidangLengkung)">${garis([[4, Y], [356, Y]], 'var(--muted)', 1.6)}<path d="${lengkung}" fill="none" stroke="#24304f" stroke-width="11" stroke-linecap="round" transform="translate(4 0)"/><path d="${lengkung}" fill="none" stroke="#b9dcf3" stroke-width="6" stroke-linecap="round"/>` +
        garis([[x, Y - H], [X, Y - H]], BIRU) + garis(s1, BIRU) + garis([[x, Y - H], [X, Y]], JINGGA) + garis(s2, JINGGA) + (nyata || takhingga ? '' : garis([[X, Y - H], [xb, yb]], BIRU, 2, 'stroke-dasharray="6 5"') + garis([[X, Y], [xb, yb]], JINGGA, 2, 'stroke-dasharray="6 5"')) + lilin(x, Y, H) + (tampak ? lilin(xb, Y, nyata ? -m * H : -m * H, nyata ? '' : 'opacity=".55"') : '') +
        `<circle cx="${F[0]}" cy="${Y}" r="5" fill="var(--ink)"/>` + teks(F[0], Y + 22, 'F', 'paint-order="stroke" stroke="var(--surface)" stroke-width="4"') + teks(56, 246, 'depan cermin', 'style="font-size:13.5px;fill:var(--muted)"') + teks(306, 246, 'belakang', 'style="font-size:13.5px;fill:var(--muted)"') + '</g>';
      if(cembung) jauh.add(d <= 9 ? 'dekat' : d >= 34 ? 'jauh' : '');
      kata(takhingga ? 'Sinar pantulnya sejajar dan tidak pernah bertemu, jadi <b>bayangannya tidak terbentuk</b>.' : `Bayangannya <b>${sifat(nyata, Math.abs(m))}</b>. ${nyata ? `Sinar pantulnya bertemu ${tulis(b, 1)} cm di depan cermin${tampak ? '' : ', di luar gambar ini'}.` : 'Sinar pantulnya menyebar. Hanya perpanjangannya, garis putus-putus, yang bertemu di belakang cermin.'}`); lapor(isi, {balik: !cembung && nyata && m > 1.02, rias: !cembung && !takhingga && !nyata, cembung: cembung && jauh.has('dekat') && jauh.has('jauh')}); };
    segar();
  });
  misi('lengkung', {balik: k => k.balik, rias: k => k.rias, cembung: k => k.cembung});

  /* ---------- 4. pembiasan ---------- */
  buat('bias', isi => {
    const B = [['Air', 1.333, '#1f78b8', '225.000'], ['Kaca', 1.52, '#3f9c8f', '197.000'], ['Intan', 2.419, '#8f7fe0', '124.000']], X = 180, Y = 124; let b = 0, dalam = 0; const tB = segmen(isi, 'Pilih bahan', B.map(x => x[0]), i => { b = i; segar(); }), tD = segmen(baris(isi, 8), 'Asal sinar', ['Dari udara', 'Dari dalam bahan'], i => { dalam = i; segar(); });
    const s = bidang(isi, 248, 'Sinar laser melewati batas antara udara dan bahan bening'); s.style.marginTop = '10px'; const hasil = Alat.hasil(isi, ['Sudut datang', 'Sudut bias', 'Laju di bahan']), k = kendali(isi), g = geser(k, 'Sudut datang', [0, 75, 1, 40], v => v + '°', () => segar()), kata = kabar(isi);
    const segar = () => { const [nama, n, w, laju] = B[b], i = g.v, x = dalam ? n * Math.sin(i * RAD) : Math.sin(i * RAD) / n, total = x > 1, r = total ? 90 : Math.asin(x) / RAD, v = dalam ? -1 : 1, L = 170, a = (q, arah) => [X + L * Math.sin(q * RAD) * arah[0], Y + L * Math.cos(q * RAD) * arah[1]], M = [X - 104 * Math.sin(i * RAD), Y - v * 104 * Math.cos(i * RAD)], sudut = Math.atan2(Y - M[1], X - M[0]) / RAD, pt = 'style="fill:#fff;font-size:14px"'; tB(b); tD(dalam);
      const naik = v > 0 ? -90 : 90; s.innerHTML = `<defs><clipPath id="kamarBias"><rect width="360" height="248" rx="16"/></clipPath></defs><g clip-path="url(#kamarBias)"><rect width="360" height="248" fill="${GELAP}"/><rect y="${Y}" width="360" height="${248 - Y}" fill="${w}" opacity=".62"/><path d="M0 ${Y}H360" stroke="#dff1ff" stroke-width="2" opacity=".8"/>${garis([[X, 10], [X, 238]], '#cfd8ee', 1.8, 'stroke-dasharray="6 5"')}${teks(322, 24, 'udara', pt)}${teks(322, 236, nama.toLowerCase(), pt)}` +
        laser([[X, Y], a(i, [1, -v])], total ? 1 : i ? .28 : 0) + (total ? '' : laser([[X, Y], a(r, [1, v])])) + laser([M, [X, Y]]) + (i > 7 ? busur(X, Y, 34, naik, naik - v * i, '#7fc4ff') : '') + (!total && r > 7 ? busur(X, Y, 34, -naik, -naik - v * r, '#ffd44d') : '') + (total || !i || r > 82 ? '' : `<path d="M${X} ${Y}L${n1(X + 150 * Math.sin(i * RAD))} ${n1(Y + v * 150 * Math.cos(i * RAD))}" stroke="#fff" stroke-width="1.6" stroke-dasharray="3 6" opacity=".55"/>`) + senter(M[0], M[1], sudut, 60) + '</g>';
      hasil(i + '°', total ? '–' : tulis(Math.round(r)) + '°', laju + ' km/s'); const ke = dalam ? 'menjauhi' : 'mendekati';
      kata(total ? `<b>Tidak ada sinar yang keluar.</b> Semuanya dipantulkan kembali ke dalam ${nama.toLowerCase()}.` : i === 0 ? '<b>Sinarnya lurus.</b> Lajunya tetap berubah, tetapi sinar yang datang tegak lurus tidak membelok.' : `Sinarnya membelok ${ke} garis normal, karena di ${dalam ? 'udara cahaya lebih cepat' : nama.toLowerCase() + ' cahaya lebih lambat'}. Garis titik-titik adalah jalurnya kalau tidak membelok.`, total ? 'ok' : ''); lapor(isi, {lurus: i === 0, intan: b === 2 && !dalam && i >= 40, pantul: total}); };
    segar();
  });
  misi('bias', {lurus: k => k.lurus, intan: k => k.intan, pantul: k => k.pantul});

  /* ---------- 5. lensa dan layar; fokusnya 8 cm, 1 cm = 5 satuan ---------- */
  buat('lensa', isi => {
    const X = 152, Y = 92, S = 5, H = 32; let cekung = 0; const tandai = segmen(isi, 'Pilih lensa', ['Lensa cembung', 'Lensa cekung'], i => { cekung = i; segar(); }), s = bidang(isi, 268, 'Lilin, lensa, dan layar di satu rel. Di bawahnya terlihat apa yang jatuh di layar.'); s.style.marginTop = '10px';
    const k = kendali(isi), g = geser(k, 'Jarak lilin ke lensa', [5, 28, 1, 24], v => v + ' cm', () => segar()), l = geser(k, 'Jarak layar ke lensa', [9, 38, .5, 26], v => tulis(v, v % 1 ? 1 : 0) + ' cm', () => segar()), kata = kabar(isi);
    const segar = () => { const d = g.v, p = l.v, f = cekung ? -8 : 8, tak = d === f, b = tak ? 1e4 : d * f / (d - f), m = b / d, nyata = b > 0 && !tak, x = X - d * S, xl = X + p * S, selisih = nyata ? Math.abs(p - b) : 99, tajam = nyata && selisih <= .55, kabur = tajam ? 0 : Math.min(13, 1.2 + 26 * Math.abs(1 - p / b) / 2), xb = X + b * S, yb = Y + m * H; tandai(cekung);
      const sampai = (x1, y1, x2, y2, xx) => [[x1, y1], [xx, y1 + (y2 - y1) / (x2 - x1) * (xx - x1)]], t1 = tak ? sampai(X, Y - H, X + 40, Y, xl) : sampai(X, Y - H, xb, yb, xl), t2 = sampai(X, Y, X + d * S, Y + H, xl), mp = Math.min(2.3, p / d), rel = 150;
      const maya = !nyata && !tak && xb > 2 && Math.abs(m) * H < 90;
      s.innerHTML = `<defs><filter id="kaburLayar" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="${n1(kabur)}"/></filter><clipPath id="layarLensa"><rect x="126" y="168" width="108" height="92" rx="10"/></clipPath></defs><path d="M6 ${rel}H354" stroke="#8a93a8" stroke-width="6" stroke-linecap="round"/>${garis([[4, Y], [356, Y]], 'var(--muted)', 1.4, 'stroke-dasharray="4 5"')}` + [[x, Y], [X, Y + 50], [xl, Y + 46]].map(([u, v]) => `<path d="M${u} ${v}V${rel}" stroke="#5d6780" stroke-width="4"/>`).join('') +
        garis([[x, Y - H], [X, Y - H], ...t1.slice(1)], BIRU, 2.6) + garis([[x, Y - H], ...t2.slice(1)], JINGGA, 2.6) + (maya ? garis([[X, Y - H], [xb, yb]], BIRU, 1.8, 'stroke-dasharray="5 5"') + (cekung ? '' : garis([[x, Y - H], [xb, yb]], JINGGA, 1.8, 'stroke-dasharray="5 5"')) + lilin(xb, Y, -m * H, 'opacity=".45"') : '') + potong('lensa', 120, 160, cekung ? 80 : 10, 8, 40, 144, X - 14.5, Y - 52, 29) + lilin(x, Y, H) + `<rect x="${xl - 3}" y="${Y - 48}" width="6" height="96" rx="2" fill="#fdfaf2" stroke="#8a93a8" stroke-width="1.6"/>` +
        [[X + 40, 'F'], [X - 40, 'F']].map(([u, t]) => `<circle cx="${u}" cy="${Y}" r="4" fill="var(--ink)"/>` + teks(u, Y + 19, t, 'paint-order="stroke" stroke="var(--surface)" stroke-width="4" style="font-size:14px"')).join('') +
        teks(62, 208, 'Yang jatuh', 'style="font-size:14px;fill:var(--muted)"') + teks(62, 226, 'di layar', 'style="font-size:14px;fill:var(--muted)"') + `<path d="M104 214h12m-6 -5l6 5l-6 5" stroke="var(--muted)" stroke-width="2" fill="none"/><g clip-path="url(#layarLensa)"><rect x="126" y="168" width="108" height="92" fill="#2a2433"/><g filter="url(#kaburLayar)" opacity="${n1(Math.max(.35, 1 - kabur / 18))}">${lilin(180, 214 - 17 * mp, -34 * mp)}</g></g><rect x="126" y="168" width="108" height="92" rx="10" fill="none" stroke="#8a93a8" stroke-width="2"/>`;
      kata(tajam ? `<b>Tajam.</b> Bayangannya ${sifat(true, m)}, di ${tulis(b, 1)} cm dari lensa.` : tak ? 'Lilin tepat di titik fokus. Sinarnya keluar sejajar dan tidak pernah bertemu.' : !nyata ? `Sinarnya menyebar setelah lewat lensa, jadi di layar selalu kabur. Bayangannya <b>${sifat(false, Math.abs(m))}</b>, dan hanya terlihat kalau kamu melihat lewat lensanya.` : `Masih kabur. ${p > b ? 'Sinarnya sudah bertemu sebelum layar. Dekatkan layarnya.' : 'Sinarnya belum bertemu saat mengenai layar. Jauhkan layarnya' + (b > 38 ? ', atau jauhkan lilinnya.' : '.')}`, tajam ? 'ok' : ''); lapor(isi, {tajam, besar: tajam && m > 1.05, maya: !cekung && !tak && !nyata}); };
    segar();
  });
  misi('lensa', {tajam: k => k.tajam, besar: k => k.besar, maya: k => k.maya});

  /* ---------- 6. mata dan kacamata ---------- */
  buat('kacamata', isi => {
    const RETINA = 300, KORNEA = 156, LENSA = 199, Y = 96, KACA = 118, POKOK = [[300, 300], [266, 300], [300, 330]]; let m = 1, b = 0, c = 0;
    const tM = segmen(isi, 'Keadaan mata', ['Normal', 'Rabun jauh', 'Rabun dekat'], i => { m = i; segar(); }), tB = segmen(baris(isi, 8), 'Benda yang dilihat', ['Papan tulis (jauh)', 'Buku (dekat)'], i => { b = i; segar(); }), s = bidang(isi, 192, 'Mata dibelah dari samping. Sinar dari benda masuk lewat kornea dan bertemu di satu titik.'); s.style.marginTop = '10px';
    const tC = segmen(baris(isi, 8), 'Kacamata', ['Tanpa', 'Lensa cekung', 'Lensa cembung'], i => { c = i; segar(); }), papan = el('<div style="margin-top:12px;border-radius:12px;overflow:hidden;text-align:center"><div style="padding:16px 10px;font-weight:800;letter-spacing:.04em"></div></div>'), kata = kabar(isi); isi.insertBefore(papan, isi.lastElementChild); const tulisan = papan.firstElementChild;
    const segar = () => { const f = POKOK[m][b] + [0, 34, -34][c], beda = f - RETINA, tajam = Math.abs(beda) < 8, t = 24, q = beda => Math.min(9, Math.abs(beda) / 6), awal = b ? [14, 0] : [0, t], k1 = b ? t * .78 : t, k2 = k1 + (c === 1 ? 5 : c === 2 ? -5 : b ? 6 : 0); tM(m); tB(b); tC(c);
      const sinar = v => { const y1 = Y + v * k1, y2 = Y + v * k2, y3 = Y + v * k2 * .74, g = (Y - y3) / (f - LENSA), akhir = [RETINA, y3 + g * (RETINA - LENSA)]; return garis([[awal[0], Y + v * awal[1]], [KACA, y1], [KORNEA, y2], [LENSA, y3], akhir], '#f0b42e', 2.8) + (beda > 8 ? garis([akhir, [f, Y]], '#f0b42e', 1.8, 'stroke-dasharray="4 4"') : ''); };
      s.innerHTML = potong('mata-belah', 360, 240, 40, 12, 320, 216, 100, Y - 82.5, 246) + (c ? `<g opacity=".95">${potong('lensa', 120, 160, c === 1 ? 80 : 10, 8, 40, 144, KACA - 11, Y - 40, 22)}</g>` : '') + sinar(1) + sinar(-1) + garis([[0, Y], [Math.min(f, RETINA), Y]], '#f0b42e', 2) + (b ? `<rect x="2" y="${Y - 24}" width="13" height="48" rx="2" fill="#2f62d9"/><rect x="13" y="${Y - 21}" width="4" height="42" fill="#fdfaf2"/>` : '') + `<circle cx="${Math.min(f, 336)}" cy="${Y}" r="5.5" fill="${tajam ? '#2f9e6e' : '#d92d20'}" stroke="#fff" stroke-width="1.8"/>`;
      papan.style.background = b ? '#fdfaf2' : '#28594a'; tulisan.style.cssText += `;color:${b ? '#2a2f3d' : '#fdfdf6'};font-size:${b ? 17 : 21}px;filter:blur(${tajam ? 0 : q(beda)}px)`; tulisan.textContent = b ? 'Cahaya merambat lurus' : 'Ulangan hari Senin';
      const cocok = tajam && c > 0, namaM = ['normal', 'rabun jauh', 'rabun dekat'][m];
      kata(tajam ? `<b>Tajam.</b> ${cocok ? `Lensa ${c === 1 ? 'cekung menyebarkan sinarnya sedikit, sehingga titik temunya mundur' : 'cembung mengumpulkan sinarnya lebih awal, sehingga titik temunya maju'} tepat ke retina.` : 'Sinarnya bertemu tepat di retina.'}` : `<b>Kabur.</b> Sinarnya bertemu di ${beda < 0 ? 'depan' : 'belakang'} retina.${c ? (POKOK[m][b] === RETINA ? ' Mata ini sebenarnya tidak memerlukan kacamata untuk melihat benda itu.' : ' Kacamata ini malah memperparah.') : ''}`, tajam ? 'ok' : 'no'); lapor(isi, {jauh: m === 1 && !b && c === 1, dekat: m === 2 && b === 1 && c === 2, salah: c > 0 && !tajam && POKOK[m][b] !== RETINA}); };
    segar();
  });
  misi('kacamata', {jauh: k => k.jauh, dekat: k => k.dekat, salah: k => k.salah});
})();
