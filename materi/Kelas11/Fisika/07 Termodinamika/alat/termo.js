/* Alat bab Termodinamika. Bendanya render Blender, adegannya di contoh/blender/adegan_f11_termodinamika.py. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', BURUK = 'var(--bad)';
  const r1 = v => +v.toFixed(1), jepit = (v, a, b) => Math.max(a, Math.min(b, v)), DIAM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle', w = SAMAR) => teks(x, y, t, warna(w, `font-size:13px;font-weight:600;text-anchor:${a}`));
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  const gambar = (n, x, y, w, h, lain = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${lain}/>`;
  // rumus dan satuannya tidak boleh terpisah baris di HP
  const rapat = t => t.replace(/ ([=×+−:<>≈·]) /g, '\u00a0$1\u00a0').replace(/(\d) (?=(?:°C|K|kPa|Pa|atm|bar|J|kJ|MJ|W|kW|L|mL|m³|cm³|m|cm|kg|g|s|mol|kali|mmHg)(?![\p{L}\d]))/gu, '$1\u00a0');
  // campuran dua warna, t = 0..1
  const baur = (a, b, t) => 'rgb(' + [1, 3, 5].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - t) + parseInt(b.slice(i, i + 2), 16) * t)).join(',') + ')';
  // warna gas menurut suhunya: biru dingin, ungu, lalu jingga panas
  const warnaSuhu = (T, dingin = 200, panas = 700) => { const t = jepit((T - dingin) / (panas - dingin), 0, 1); return t < .5 ? baur('#3f8fe8', '#a07be0', t * 2) : baur('#a07be0', '#f2602c', t * 2 - 1); };
  let nomor = 0; const id = () => 'termo' + ++nomor;

  /* silinder kaca bertorak, digambar di kotak 140 x 200; gasnya setinggi h (0 sampai 14) satuan.
     Urutannya: alas, gas, isi, torak, kaca, lalu bibir cincin dan alas yang ada di depan. */
  const DASAR = 177.4, SATUAN = 9.903, atasGas = h => DASAR - SATUAN * h;
  const silinder = (x, y, s, h, {gas = '#3f8fe8', pekat = .3, isi = '', torak = true, beban = 0, kaca, lain = ''} = {}) => {
    const a = atasGas(h), b = 177.6, k = kaca || id(), t = Array.from({length: beban}, (_, i) => gambar('beban', 40, a - 127 - 19.6 * i, 60, 30)).join('');
    return `<g transform="translate(${r1(x)} ${r1(y)}) scale(${s})"><defs><linearGradient id="${k}"><stop offset="0" stop-color="#6f93ab" stop-opacity=".55"/><stop offset=".05" stop-color="#9fc0d2" stop-opacity=".16"/><stop offset=".13" stop-color="#fff" stop-opacity=".5"/><stop offset=".19" stop-color="#fff" stop-opacity=".06"/><stop offset=".8" stop-color="#9fc0d2" stop-opacity=".05"/><stop offset=".93" stop-color="#9fc0d2" stop-opacity=".2"/><stop offset="1" stop-color="#6f93ab" stop-opacity=".55"/></linearGradient></defs>`
      + gambar('silinder', 0, 0, 140, 200) + `<path d="M15 ${r1(a)}V${b}A55 7.6 0 0 0 125 ${b}V${r1(a)}Z" fill="${gas}" fill-opacity="${pekat}"/>` + isi + (torak ? gambar('torak', 0, a - 118.5, 140, 140) + t : '') + lain
      + `<path d="M11.8 14V${b}A58.2 8 0 0 0 128.2 ${b}V14Z" fill="url(#${k})"/><svg x="0" y="13" width="140" height="14" viewBox="0 13 140 14">${gambar('silinder', 0, 0, 140, 200)}</svg><svg x="0" y="181" width="140" height="19" viewBox="0 181 140 19">${gambar('silinder', 0, 0, 140, 200)}</svg></g>`;
  };
  // manometer 100 x 100 pada skala s; nilai dibanding maks memutar jarumnya
  const manometer = (x, y, s, nilai, maks, satuan, label = [0, .5, 1]) => { const a = -135 + 270 * jepit(nilai / maks, 0, 1.04); return `<g transform="translate(${r1(x)} ${r1(y)}) scale(${s})">` + gambar('manometer', 0, 0, 100, 100) + label.map(q => { const t = (-135 + 270 * q) * Math.PI / 180, j = q === .5 ? 22.5 : 23; return `<text x="${r1(50 + j * Math.sin(t))}" y="${r1(46.5 - j * Math.cos(t) + 4.4)}" font-size="${r1(12.5 / s)}" font-weight="700" text-anchor="middle" fill="#333a46">${tulis(maks * q)}</text>`; }).join('') + `<text x="50" y="78" font-size="${r1(12.5 / s)}" font-weight="700" text-anchor="middle" fill="#6a7383">${satuan}</text><g transform="rotate(${r1(a)} 50 46.5)"><path d="M48.4 53L49.4 17.5H50.6L51.6 53Z" fill="#d2342c"/></g><circle cx="50" cy="46.5" r="4.2" fill="#2b303b"/></g>`; };

  /* molekul yang memantul di dalam kotak (x0, y0, x1, y1); atur() memberi batas dan laju, tabrak(x, y, sisi) dipanggil saat mengenai dinding.
     Berjalan hanya selama alatnya terlihat di layar. */
  const kerumunan = (svg, wadah, {n, r = 3.6, isi, benih = 7, tabrak = () => {}}) => {
    let a = benih; const acak = () => (a = (a * 16807) % 2147483647) / 2147483647, normal = () => Math.sqrt(-2 * Math.log(acak() + 1e-9)) * Math.cos(2 * Math.PI * acak());
    const M = Array.from({length: n}, () => ({u: acak(), v: acak(), p: normal(), q: normal(), kilat: 0})), rata = Math.sqrt(M.reduce((t, m) => t + m.p * m.p + m.q * m.q, 0) / n); M.forEach(m => { m.p /= rata; m.q /= rata; });
    let kotak = [0, 0, 1, 1], laju = 60, tampak = n, lalu = 0, jalan = false;
    const lukis = () => { const [x0, y0, x1, y1] = kotak; wadah.innerHTML = M.slice(0, tampak).map(m => `<circle cx="${r1(x0 + r + m.u * (x1 - x0 - 2 * r))}" cy="${r1(y0 + r + m.v * (y1 - y0 - 2 * r))}" r="${r}" fill="${isi}" stroke="#fff" stroke-width=".7"/>`).join(''); };
    const detak = w => {
      if(!jalan) return; const dt = Math.min(.04, (w - lalu) / 1000 || 0); lalu = w; const [x0, y0, x1, y1] = kotak, W = x1 - x0 - 2 * r, T = y1 - y0 - 2 * r, C = wadah.children;
      for(let i = 0; i < tampak; i++){ const m = M[i]; m.u += m.p * laju * dt / W; m.v += m.q * laju * dt / T;
        if(m.u < 0 || m.u > 1){ m.p *= -1; m.u = m.u < 0 ? -m.u : 2 - m.u; tabrak(m.p > 0 ? x0 : x1, y0 + r + m.v * T, m.p > 0 ? 'kiri' : 'kanan'); }
        if(m.v < 0 || m.v > 1){ m.q *= -1; m.v = m.v < 0 ? -m.v : 2 - m.v; tabrak(x0 + r + m.u * W, m.q > 0 ? y0 : y1, m.q > 0 ? 'atas' : 'bawah'); }
        m.u = jepit(m.u, 0, 1); m.v = jepit(m.v, 0, 1); if(C[i]){ C[i].setAttribute('cx', r1(x0 + r + m.u * W)); C[i].setAttribute('cy', r1(y0 + r + m.v * T)); } }
      requestAnimationFrame(detak);
    };
    if(!DIAM) new IntersectionObserver(e => { const ya = e[0].isIntersecting; if(ya && !jalan){ jalan = true; lalu = performance.now(); requestAnimationFrame(detak); } else if(!ya) jalan = false; }).observe(svg);
    return {atur(k, v, banyak = tampak){ const ganti = banyak !== tampak || !jalan || DIAM; kotak = k; laju = v; tampak = banyak; if(ganti) lukis(); }};
  };
  const bolaIsi = (k, terang, gelap) => `<radialGradient id="${k}" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="${terang}"/><stop offset="1" stop-color="${gelap}"/></radialGradient>`;

  /* ---------- 1. tekanan dari tumbukan ---------- */
  buat('molekul', isi => {
    const s = bidang(isi, 232, 'Silinder berisi molekul gas yang bergerak dan menumbuk dinding, dengan manometer di sampingnya'), kiri = Alat.svg('g', {}, s), kanan = Alat.svg('g', {}, s), k = kendali(isi), kunci = id(), bk = id();
    const n = geser(k, 'Banyak molekul', [10, 40, 5, 20], v => v + ' buah', segar), t = geser(k, 'Suhu', [150, 600, 50, 300], v => v + ' K', segar), V = geser(k, 'Volume', [3, 9, 1, 6], v => v + ' L', segar), angka = hasil(isi, ['Seberapa sering', 'Seberapa keras', 'Tekanan']), kata = kabar(isi);
    const X = 6, Y = 46, S = .9; kiri.innerHTML = `<defs>${bolaIsi(bk, '#a9c8ff', '#1f55c9')}</defs><g></g><g transform="translate(${X} ${Y}) scale(${S})"><g></g><g></g></g>`; const [, tabung, isinya] = kiri.children, [bekas, titik] = isinya.children;
    const tanda = Array.from({length: 14}, () => Alat.svg('path', {d: 'M0 0', stroke: '#f2a51e', 'stroke-width': 2.6, 'stroke-linecap': 'round', opacity: 0}, bekas)); let ke = 0;
    const gerombol = kerumunan(s, titik, {n: 40, r: 4, isi: `url(#${bk})`, tabrak(x, y, sisi){ const e = tanda[ke = (ke + 1) % tanda.length]; e.setAttribute('d', sisi === 'kiri' || sisi === 'kanan' ? `M${r1(x)} ${r1(y - 6)}v12` : `M${r1(x - 6)} ${r1(y)}h12`); e.getAnimations().forEach(q => q.cancel()); e.animate([{opacity: 1}, {opacity: 0}], {duration: 420}); }});
    function segar(){
      const f = n.v / 20 * Math.sqrt(t.v / 300) * 6 / V.v, q = Math.sqrt(t.v / 300), p = 100 * f * q, h = V.v * 4 / 3, a = atasGas(h);
      tabung.innerHTML = silinder(X, Y, S, h, {gas: warnaSuhu(t.v, 150, 600), pekat: .22, kaca: kunci}); gerombol.atur([15, a + 6, 125, DASAR + 3], 95 * q, n.v);
      kanan.innerHTML = manometer(196, 0, 1.24, p, 800, 'kPa') + kecil(166, 160, 'sering', 'start') + `<rect x="212" y="148" width="${r1(23 * f)}" height="15" rx="4" fill="${D}"/>` + kecil(166, 184, 'keras', 'start') + `<rect x="212" y="172" width="${r1(23 * q)}" height="15" rx="4" fill="${J}"/>` + teks(258, 216, `sering × keras = ${desimal(p / 100, 1)}`.replace(/ /g, '\u00a0'), 'style="font-size:14px"');
      angka(desimal(f, 1) + '×', desimal(q, 1) + '×', desimal(p, 0) + ' kPa');
      kata(p > 640 ? 'Jarumnya masuk daerah merah. Wadah sungguhan bisa pecah.' : t.v !== 300 && n.v === 20 && V.v === 6 ? `Suhu mengubah dua-duanya: molekul ${t.v > 300 ? 'lebih' : 'kurang'} sering dan ${t.v > 300 ? 'lebih' : 'kurang'} keras menumbuk.` : t.v === 300 && f !== 1 ? 'Kerasnya tetap, karena lajunya tidak berubah. Yang berubah hanya seberapa sering dindingnya ditumbuk.' : f === 1 && q === 1 ? 'Setiap kilat kuning adalah satu tumbukan dengan dinding.' : 'Tekanan adalah hasil dari seberapa sering dan seberapa keras dinding ditumbuk.', p > 640 ? 'no' : ''); lapor(isi, {n: n.v, t: t.v, V: V.v, p});
    }
    segar();
  });
  misi('molekul', {sering: k => k.t === 300 && Math.abs(k.p - 200) < .5, panas: k => k.n === 20 && k.V === 6 && Math.abs(k.p - 200) < .5, tetap: k => k.n > 20 && Math.abs(k.p - 100) < .5});

  /* ---------- 2. balapan dua gas ---------- */
  buat('balap', isi => {
    const GAS = [['Helium', 4, '#ffd0a0', '#d9660f', 3.4], ['Oksigen', 32, '#ffb8b0', '#c1322a', 5]], NITRO = ['Nitrogen', 28, '#a9c8ff', '#1f55c9', 4.7], laju = (T, M) => Math.sqrt(3 * 8.31 * T / (M / 1000));
    const pilih = segmen(isi, 'Gas kedua', GAS.map(g => g[0]), i => { ke = i; segar(); }), s = bidang(isi, 244, 'Dua kotak gas. Kotak atas berisi nitrogen, kotak bawah gas kedua. Di sampingnya ada batang laju dan batang energi kinetik'), k = kendali(isi); let ke = 0;
    const suhu = ['Suhu nitrogen', 'Suhu gas kedua'].map((n, i) => geser(k, n, [200, 800, 10, i ? 500 : 300], v => v + ' K', segar)), kata = kabar(isi), warnaId = [id(), id(), id()];
    Alat.svg('defs', {}, s).innerHTML = [NITRO, ...GAS].map((g, i) => bolaIsi(warnaId[i], g[2], g[3])).join('');
    const jalur = [0, 1].map(i => { const g = Alat.svg('g', {}, s), kotak = Alat.svg('g', {}, g), rombongan = [NITRO, ...GAS].map((q, j) => (i ? j > 0 : !j) ? kerumunan(s, Alat.svg('g', {}, g), {n: 16, r: q[4], isi: `url(#${warnaId[j]})`, benih: 11 + 6 * j}) : null); return {kotak, rombongan}; });
    function segar(){
      const G = [NITRO, GAS[ke]], T = suhu.map(g => g.v), v = T.map((t, i) => laju(t, G[i][1]));
      jalur.forEach(({kotak, rombongan}, i) => {
        const y = 118 * i + 8, [nama, M] = G[i], w = warnaSuhu(T[i], 200, 800), E = T[i] * .0207;
        kotak.innerHTML = `<rect x="4" y="${y + 24}" width="216" height="86" rx="10" fill="${w}" fill-opacity=".2" stroke="var(--line-2)" stroke-width="2"/>` + kecil(6, y + 15, `<tspan style="fill:var(--ink)">${nama}</tspan>, ${M} g/mol`, 'start') + kecil(220, y + 15, T[i] + '\u00a0K', 'end', 'var(--ink)')
          + kecil(234, y + 38, `laju <tspan style="fill:var(--ink);font-weight:700">${tulis(Math.round(v[i]))}</tspan>\u00a0m/s`, 'start') + `<rect x="234" y="${y + 45}" width="${r1(120 * v[i] / 2240)}" height="14" rx="4" fill="${H}"/>`
          + kecil(234, y + 81, `energi <tspan style="fill:var(--ink);font-weight:700">${desimal(E, 1)}</tspan>`, 'start') + `<rect x="234" y="${y + 88}" width="${r1(120 * T[i] / 800)}" height="14" rx="4" fill="${J}"/>`;
        rombongan.forEach((r, j) => { if(r) r.atur([5, y + 25, 219, y + 109], v[i] / 8.5, i && j - 1 !== ke ? 0 : 16); });
      });
      const [a, b] = G.map(g => g[0]), n = b.toLowerCase(), panas = T[0] > T[1] ? 0 : 1, cepat = v[0] > v[1] ? 0 : 1, sama = Math.abs(v[0] - v[1]) / v[0] < .006;
      kata(T[0] === T[1] ? `Suhunya sama, jadi energi kinetik rata-ratanya sama. ${G[cepat][0]} lebih cepat karena molekulnya lebih ringan.` : sama ? `Lajunya sama. ${b} lebih berat, jadi suhunya harus lebih tinggi.` : T[0] === 800 ? '800 K adalah 4 kali 200 K. Energi nitrogen jadi 4 kali, tetapi lajunya hanya 2 kali.' : panas !== cepat ? `${G[panas][0]} lebih panas, tetapi ${cepat ? n : 'nitrogen'} lebih cepat karena molekulnya lebih ringan.` : `${G[panas][0]} lebih panas, energinya lebih besar, dan lajunya juga lebih besar.`, sama || T[0] === T[1] ? 'ok' : '');
      lapor(isi, {gas: ke, a: T[0], b: T[1], sama});
    }
    pilih(0); segar();
  });
  misi('balap', {energi: k => k.gas === 0 && k.a === k.b, laju: k => k.gas === 1 && k.sama, dobel: k => k.a === 800});
})();
