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
  const manometer = (x, y, s, nilai, maks, satuan, label = [0, .5, 1]) => { const a = -135 + 270 * jepit(nilai / maks, 0, 1.04); return `<g transform="translate(${r1(x)} ${r1(y)}) scale(${s})">` + gambar('manometer', 0, 0, 100, 100) + label.map(q => { const t = (-135 + 270 * q) * Math.PI / 180, j = q === .5 ? 22.5 : 23; return `<text x="${r1(50 + j * Math.sin(t))}" y="${r1(46.5 - j * Math.cos(t) + 4.4)}" font-size="${r1(13.2 / s)}" font-weight="700" text-anchor="middle" fill="#333a46">${tulis(maks * q)}</text>`; }).join('') + `<text x="50" y="${s < 1 ? 82 : 78}" font-size="${r1(13.2 / s)}" font-weight="700" text-anchor="middle" fill="#5b6472">${satuan}</text><g transform="rotate(${r1(a)} 50 46.5)"><path d="M48.4 53L49.4 17.5H50.6L51.6 53Z" fill="#d2342c"/></g><circle cx="50" cy="46.5" r="4.2" fill="#2b303b"/></g>`; };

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

  /* sumbu grafik di kotak (x0, y0)-(x1, y1); fx dan fy mengubah nilai menjadi letak. cx dan cy: angka di sumbunya */
  const sumbu = ({x0, y0, x1, y1, fx, fy, cx = [], cy = [], nx = '', ny = ''}) => cx.map(v => `<path d="M${r1(fx(v))} ${y0}v5" stroke="var(--ink)" stroke-width="1.5"/>` + kecil(fx(v), y0 + 18, tulis(v))).join('') + cy.map(v => `<path d="M${x0} ${r1(fy(v))}h-5" stroke="var(--ink)" stroke-width="1.5"/>` + kecil(x0 - 8, fy(v) + 4.5, tulis(v), 'end')).join('')
    + `<path d="M${x0} ${y1}V${y0}H${x1}" fill="none" stroke="var(--ink)" stroke-width="1.8"/><path d="M${x0 - 4} ${y1 + 6}L${x0} ${y1 - 2}L${x0 + 4} ${y1 + 6}ZM${x1 - 6} ${y0 - 4}L${x1 + 2} ${y0}L${x1 - 6} ${y0 + 4}Z" fill="var(--ink)"/>` + kecil(x1, y0 + 34, nx, 'end', 'var(--ink)') + kecil(x0 + 9, y1 + 8, ny, 'start', 'var(--ink)');
  const jejak = (P, w, lain = '') => `<path d="M${P.map(([x, y]) => r1(x) + ' ' + r1(y)).join('L')}" fill="none" stroke="${w}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" ${lain}/>`;
  const rentang = (a, b, n) => Array.from({length: n + 1}, (_, i) => a + (b - a) * i / n);

  /* ---------- 3. suntikan tertutup ---------- */
  buat('boyle', isi => {
    const s = bidang(isi, 270, 'Suntikan tertutup berisi udara, terhubung ke manometer. Di atasnya grafik tekanan terhadap volume'), kc = id(), bk = id(), grafik = Alat.svg('g', {}, s), alat = Alat.svg('g', {}, s);
    const X = 80, Y = 218, L = 2, T = 23, skala = {x0: 134, y0: 142, x1: 350, y1: 8, fx: v => 134 + 3.35 * v, fy: p => 142 - .36 * p}, tercatat = new Set();
    alat.innerHTML = `<defs><linearGradient id="${kc}" x2="0" y2="1"><stop offset="0" stop-color="#6f93ab" stop-opacity=".5"/><stop offset=".12" stop-color="#fff" stop-opacity=".55"/><stop offset=".25" stop-color="#cfe2ee" stop-opacity=".12"/><stop offset=".8" stop-color="#9fc0d2" stop-opacity=".08"/><stop offset="1" stop-color="#6f93ab" stop-opacity=".5"/></linearGradient>${bolaIsi(bk, '#a9c8ff', '#1f55c9')}</defs><path d="M46 156V190Q46 ${Y} 70 ${Y}" fill="none" stroke="#5b6472" stroke-width="7" stroke-linecap="round"/><path d="M46 156V190Q46 ${Y} 70 ${Y}" fill="none" stroke="#8f9aa9" stroke-width="2.4" stroke-linecap="round"/><path d="M66 ${Y - 5}L${X - 2} ${Y - 9}V${Y + 9}L66 ${Y + 5}Z" fill="#dfe7ee" stroke="#8fa3b3" stroke-width="1.2"/><g></g><g></g><g style="cursor:ew-resize;touch-action:none"></g><g></g><g></g>`;
    const [udara, titik, tongkat, tabung, jarum] = [...alat.children].slice(4), molekul = kerumunan(s, titik, {n: 18, r: 3.2, isi: `url(#${bk})`, benih: 5});
    tongkat.innerHTML = gambar('tongkat', 0, Y - 33.8, 154.4, 67.5);
    tabung.innerHTML = `<path d="M${X - 3} ${Y - T}H222V${Y + T}H${X - 3}Z" fill="url(#${kc})" stroke="#8fa3b3" stroke-width="1.4"/><rect x="221" y="${Y - 33}" width="5" height="66" rx="2.5" fill="#e6edf3" stroke="#8fa3b3" stroke-width="1.2"/>` + rentang(10, 60, 5).map(v => `<path d="M${X + L * v} ${Y + T}v${v % 20 ? -7 : -11}" stroke="#3c4654" stroke-width="1.4"/>` + (v % 20 ? '' : kecil(X + L * v, Y + T + 17, v))).join('') + kecil(X + 156, Y + T + 17, 'mL');
    const k = kendali(isi), g = geser(k, 'Volume udara', [10, 60, 1, 30], v => v + ' mL', segar), angka = hasil(isi, ['Tekanan', 'p × V']), kata = kabar(isi);
    Alat.seret(s, tongkat, x => { g.r.value = jepit(Math.round((x - X - 70) / L), 10, 60); g.r.dispatchEvent(new Event('input', {bubbles: true})); });
    function segar(){
      const V = g.v, p = 3000 / V, x = X + L * V; tercatat.add(V); const {fx, fy} = skala, banyak = tercatat.size;
      tongkat.setAttribute('transform', `translate(${r1(x - 3.9)} 0)`); udara.innerHTML = `<rect x="${X - 2}" y="${Y - T + 1}" width="${r1(L * V + 2)}" height="${2 * T - 2}" fill="#3f8fe8" fill-opacity="${r1(100 * jepit(3.6 / V + .02, .06, .5)) / 100}"/>`; molekul.atur([X, Y - T + 1, x, Y + T - 1], 62);
      jarum.innerHTML = manometer(0, 64, .92, p, 400, 'kPa');
      grafik.innerHTML = (banyak > 4 ? jejak(rentang(10, 60, 40).map(v => [fx(v), fy(3000 / v)]), D, 'opacity=".45"') : '') + `<path d="M${r1(fx(V))} 142V${r1(fy(p))}H134" fill="none" stroke="${J}" stroke-width="1.6" stroke-dasharray="4 4"/>` + sumbu({...skala, cx: [20, 40, 60], cy: [100, 200, 300], nx: 'volume (mL)', ny: 'tekanan (kPa)'}) + [...tercatat].map(v => `<circle cx="${r1(fx(v))}" cy="${r1(fy(3000 / v))}" r="3.2" fill="${D}"/>`).join('') + `<circle cx="${r1(fx(V))}" cy="${r1(fy(p))}" r="6" fill="${J}" stroke="var(--surface)" stroke-width="2"/>`;
      angka(desimal(p, 0) + ' kPa', '3.000'); const KATA = {30: 'Ujungnya tertutup, jadi udaranya tidak bisa keluar. Tarik atau tekan penghisapnya.', 15: 'Volumenya setengah, tekanannya dua kali.', 10: 'Volumenya sepertiga, tekanannya tiga kali.', 60: 'Volumenya dua kali, tekanannya setengah.'};
      kata(KATA[V] || (V < 30 ? 'Makin sempit, makin sering dindingnya ditumbuk. Tetapi p × V tetap 3.000.' : 'Makin luas, makin jarang dindingnya ditumbuk. Tetapi p × V tetap 3.000.'), V !== 30 && KATA[V] ? 'ok' : ''); lapor(isi, {V});
    }
    segar();
  });
  misi('boyle', {dua: k => k.V === 15, setengah: k => k.V === 60, cari: k => k.V === 12});

  /* ---------- 3b. paru-paru dari botol ---------- */
  buat('napas', isi => {
    const s = bidang(isi, 262, 'Model paru-paru: botol berisi balon, bagian bawahnya ditutup karet yang bisa ditarik'), a = id(), b = id(), c = id(), kaca = id(), latar = Alat.svg('g', {}, s), gerak = Alat.svg('g', {}, s), depan = Alat.svg('g', {}, s);
    const k = kendali(isi), g = geser(k, 'Karet ditarik', [0, 10, .5, 0], v => v ? desimal(v, 1) : 'lepas', () => { if(!jalan){ jalan = true; lalu = performance.now(); requestAnimationFrame(detak); } }), kata = kabar(isi); let paru = 0, jalan = false, lalu = 0, terakhir = '';
    latar.innerHTML = `<defs>${bolaIsi(a, '#ffb3bd', '#d8455f')}<linearGradient id="${b}" x2="0" y2="1"><stop offset="0" stop-color="#ffcf8a"/><stop offset="1" stop-color="#e08a1e"/></linearGradient><linearGradient id="${kaca}"><stop offset="0" stop-color="#6f93ab" stop-opacity=".5"/><stop offset=".1" stop-color="#fff" stop-opacity=".6"/><stop offset=".2" stop-color="#cfe2ee" stop-opacity=".14"/><stop offset=".85" stop-color="#9fc0d2" stop-opacity=".1"/><stop offset="1" stop-color="#6f93ab" stop-opacity=".5"/></linearGradient></defs>`;
    depan.innerHTML = `<path d="M100 40V62Q100 76 78 86Q50 98 50 126V202H190V126Q190 98 162 86Q140 76 140 62V40Z" fill="url(#${kaca})" stroke="#8fa3b3" stroke-width="2" stroke-linejoin="round"/><rect x="96" y="32" width="48" height="16" rx="4" fill="#b98a5a" stroke="#8a6137" stroke-width="1.4"/><rect x="114" y="10" width="12" height="80" rx="3" fill="#dfe9f2" fill-opacity=".75" stroke="#7f93a6" stroke-width="1.4"/>`;
    const label = (x, y, t, X, Y) => `<path d="M${x - 4} ${y - 4}L${X} ${Y}" stroke="var(--muted)" stroke-width="1.4"/><circle cx="${X}" cy="${Y}" r="2.6" fill="var(--muted)"/>` + kecil(x, y, t, 'start', 'var(--ink)');
    const lukis = () => {
      const d = g.v, p = 760 + jepit((paru - d) / 3, -1, 1), y = 206 + 3.6 * d, q = 15 + 2.5 * paru, arus = Math.abs(p - 760) > .06, masuk = p < 760;
      gerak.innerHTML = `<path d="M50 202Q52 ${r1(y + 8)} 120 ${r1(y + 8)}Q188 ${r1(y + 8)} 190 202Z" fill="url(#${b})" stroke="#b5690f" stroke-width="1.6" fill-opacity=".9"/><path d="M50 203Q120 ${r1(203 - 6)} 190 203" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1.6"/><circle cx="120" cy="${r1(y + 14)}" r="6" fill="#d9831a" stroke="#b5690f" stroke-width="1.4"/><path d="M116.5 86C${r1(120 - q * 1.5)} ${r1(90 + q * .2)} ${r1(120 - q * 1.35)} ${r1(92 + q * 2.2)} 120 ${r1(92 + q * 2.2)}C${r1(120 + q * 1.35)} ${r1(92 + q * 2.2)} ${r1(120 + q * 1.5)} ${r1(90 + q * .2)} 123.5 86Z" fill="url(#${a})" stroke="#b22f49" stroke-width="1.4"/>`
        + label(214, 60, 'udara luar: 760\u00a0mmHg', 214, 60).replace(/<path.*?<circle.*?\/>/, '') + label(214, 118, 'balon = paru-paru', 119 + q * .97, 94 + q * .9) + label(214, 226, 'karet = diafragma', 184, 206)
        + `<rect x="208" y="136" width="146" height="54" rx="10" fill="${arus ? masuk ? D : J : SAMAR}" fill-opacity=".14"/>` + kecil(281, 156, 'di dalam balon') + teks(281, 180, desimal(p, 1) + '\u00a0mmHg', 'style="font-size:17px"')
        + (arus ? Alat.panahTepi(156, masuk ? 6 : 34, 156, masuk ? 34 : 6, masuk ? D : J, 5) + kecil(170, 24, masuk ? 'udara masuk' : 'udara keluar', 'start', masuk ? D : J) : '');
      kata(arus ? masuk ? 'Ruangnya membesar, tekanannya turun di bawah 760 mmHg. Udara luar terdorong masuk.' : 'Ruangnya mengecil, tekanannya naik di atas 760 mmHg. Udara terdorong keluar.' : d > 8.9 ? 'Balonnya penuh dan tekanannya sudah sama dengan udara luar. Udaranya berhenti mengalir.' : 'Tekanan di dalam dan di luar sama. Tidak ada udara yang mengalir.', arus ? 'ok' : '');
      const kini = (arus ? masuk ? 'masuk' : 'keluar' : '') + d; if(kini !== terakhir){ terakhir = kini; lapor(isi, {arus: arus ? masuk ? 'masuk' : 'keluar' : '', d}); }
    };
    function detak(w){ const dt = Math.min(.05, (w - lalu) / 1000 || 0); lalu = w; paru += (g.v - paru) * (1 - Math.exp(-dt / .7)); if(Math.abs(g.v - paru) < .04){ paru = g.v; jalan = false; } lukis(); if(jalan) requestAnimationFrame(detak); }
    lukis();
  });
  misi('napas', {tarik: k => k.arus === 'masuk', embus: k => k.arus === 'keluar', tahan: k => !k.arus && k.d > 8.9});

  /* ---------- 4. gas dipanaskan: torak bebas atau dikunci ---------- */
  buat('charles', isi => {
    let kunci = 0; const pilih = segmen(isi, 'Torak', ['Torak bebas', 'Torak dikunci'], i => { kunci = i; segar(); }), s = bidang(isi, 268, 'Silinder bertorak di atas tungku atau es, dan grafik volume atau tekanan terhadap suhu'), kiri = Alat.svg('g', {}, s), kanan = Alat.svg('g', {}, s), kc = id(), bk = id();
    const k = kendali(isi), t = geser(k, 'Suhu gas', [-73, 327, 10, 27], v => tulis(v) + ' °C', segar), angka = hasil(isi, ['Volume', 'Tekanan']), kata = kabar(isi), catatan = [new Set(), new Set()], X = 4, Y = 62, S = .78;
    kiri.innerHTML = `<defs>${bolaIsi(bk, '#a9c8ff', '#1f55c9')}</defs><g></g><g></g><g transform="translate(${X} ${Y}) scale(${S})"></g>`; const [bawah, tabung, titik] = [...kiri.children].slice(1), molekul = kerumunan(s, titik, {n: 22, r: 4, isi: `url(#${bk})`, benih: 9});
    const skala = {x0: 160, y0: 208, x1: 352, y1: 10, fx: v => 160 + (v + 273) * .3, fy: q => 208 - 17 * q};
    function segar(){
      const T = t.v + 273, V = kunci ? 5 : 5 * T / 300, p = kunci ? T / 3 : 100, h = 1.3 * V, a = atasGas(h), {fx, fy} = skala, C = catatan[kunci]; C.add(t.v); const nilai = c => 5 * (c + 273) / 300;   // tekanan memakai skala yang sama: 100 kPa setinggi 5 L
      const panas = t.v > 27, dingin = t.v < 27, api = jepit((t.v - 27) / 300, 0, 1);
      bawah.innerHTML = dingin ? gambar('es', X, 214, 140 * S, 50 * S) : gambar('kompor', X, 222, 140 * S, 50 * S) + (panas ? gambar('api', X + 12 * S, 222 - (14 + 15 * api) + 6, 116 * S, 14 + 15 * api, 'preserveAspectRatio="none"') : '');
      tabung.innerHTML = silinder(X, Y - 8, S, h, {gas: warnaSuhu(T, 200, 600), pekat: .26, kaca: kc, lain: kunci ? [3, 125].map(x => `<rect x="${x}" y="${r1(a - 28)}" width="12" height="9" rx="2" fill="#d2342c" stroke="#8f1f19" stroke-width="1"/>`).join('') : ''}); titik.setAttribute('transform', `translate(${X} ${Y - 8}) scale(${S})`); molekul.atur([15, a + 6, 125, DASAR + 3], 80 * Math.sqrt(T / 300));
      const w = kunci ? J : D, lurus = C.size > 2;
      kanan.innerHTML = (lurus ? jejak([[fx(-273), fy(0)], [fx(-73), fy(nilai(-73))]], w, 'stroke-dasharray="2 6"') + jejak([[fx(-73), fy(nilai(-73))], [fx(327), fy(nilai(327))]], w, 'opacity=".5"') + `<circle cx="${fx(-273)}" cy="${fy(0)}" r="5" fill="var(--surface)" stroke="${w}" stroke-width="2.4"/>` : '')
        + `<path d="M${r1(fx(t.v))} 208V${r1(fy(nilai(t.v)))}H160" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="4 4"/>` + sumbu({...skala, cx: [], cy: [], nx: '', ny: kunci ? 'tekanan (kPa)' : 'volume (L)'}) + [[-273, '−273'], [0, '0'], [300, '300']].map(([v, n]) => `<path d="M${r1(fx(v))} 208v5" stroke="var(--ink)" stroke-width="1.5"/>` + kecil(fx(v), 226, n)).join('') + kecil(352, 243, 'suhu (°C)', 'end', 'var(--ink)') + (kunci ? [100, 200] : [5, 10]).map((v, i) => `<path d="M160 ${r1(fy(5 * (i + 1)))}h-5" stroke="var(--ink)" stroke-width="1.5"/>` + kecil(152, fy(5 * (i + 1)) + 4.5, tulis(v), 'end')).join('')
        + [...C].map(c => `<circle cx="${r1(fx(c))}" cy="${r1(fy(nilai(c)))}" r="3" fill="${w}"/>`).join('') + `<circle cx="${r1(fx(t.v))}" cy="${r1(fy(nilai(t.v)))}" r="6" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
      angka(desimal(V, 1) + ' L', desimal(p, 0) + ' kPa');
      kata(t.v === 327 ? `Dari 300 K menjadi 600 K. Suhu mutlaknya dua kali, ${kunci ? 'tekanannya' : 'volumenya'} juga dua kali.` : lurus && dingin ? `Garis putus-putusnya sampai ke nol di −273 °C. Itulah suhu nol mutlak, 0 K.` : kunci ? 'Toraknya dikunci, jadi ruangnya tetap. Yang berubah tekanannya.' : panas ? 'Torak bebas bergerak, jadi gas mengembang dan tekanannya tetap.' : dingin ? 'Gasnya menyusut, tetapi tekanannya tetap.' : 'Panaskan atau dinginkan gasnya. Setiap suhu yang kamu coba tercatat di grafik.', t.v === 327 || lurus && dingin ? 'ok' : ''); lapor(isi, {kunci, t: t.v, lurus});
    }
    pilih(0); segar();
  });
  misi('charles', {dua: k => !k.kunci && k.t === 327, setengah: k => k.kunci === 1 && k.t === 177, nol: k => k.lurus && k.t <= -53});

  /* ---------- 5. udara di dalam tabung selam ---------- */
  buat('selam', isi => {
    const s = bidang(isi, 254, 'Tabung selam 12 liter dengan manometer. Di sampingnya penyelam dan kubus sebesar udara itu di kedalaman yang dipilih'), g = Alat.svg('g', {}, s), k = kendali(isi), air = id(), gb = id();
    const p = geser(k, 'Tekanan di dalam tabung', [20, 200, 10, 100], v => v + ' bar', segar), d = geser(k, 'Kedalaman', [0, 40, 5, 20], v => v ? v + ' m' : 'permukaan', segar), angka = hasil(isi, ['Isi tabung', 'Cukup untuk']), kata = kabar(isi);
    function segar(){
      const luar = 1 + d.v / 10, V = p.v * 12 / luar, n = p.v * 1e5 * .012 / (8.31 * 300), menit = V / 20, a = Math.cbrt(V / 1000) * 60, q = a * .32, x = 236, y = 236, tepi = d.v ? '#fff' : '#3f8fb8', gelap = d.v / 40;
      g.innerHTML = `<defs><linearGradient id="${air}" x2="0" y2="1"><stop offset="0" stop-color="${baur('#c9ecfa', '#2f7fb0', gelap)}"/><stop offset="1" stop-color="${baur('#7cc9e8', '#123f66', gelap)}"/></linearGradient><linearGradient id="${gb}" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#d8f1fc" stop-opacity=".4"/></linearGradient></defs>`
        + `<rect x="112" y="4" width="244" height="246" rx="12" fill="${d.v ? `url(#${air})` : '#dff1fb'}"/><path d="M112 ${y}h244v2a12 12 0 0 1 -12 12h-220a12 12 0 0 1 -12 -12Z" fill="${d.v ? baur('#e6d3a3', '#8f8a6a', gelap) : '#c39a66'}"/>`
        + gambar('penyelam-berdiri', 116, y - 143, 103, 172) + `<path d="M${x} ${r1(y - a)}l${r1(q)} ${r1(-q)}h${r1(a)}v${r1(a)}l${r1(-q)} ${r1(q)}h${r1(-a)}Z"  fill="url(#${gb})" stroke="${tepi}" stroke-width="2" stroke-linejoin="round"/><path d="M${x} ${r1(y - a)}h${r1(a)}v${r1(a)}M${r1(x + a)} ${r1(y - a)}l${r1(q)} ${r1(-q)}" fill="none" stroke="${tepi}" stroke-width="2" stroke-linejoin="round"/>`
        + `<rect x="124" y="12" width="222" height="24" rx="12" fill="#fff" fill-opacity=".9"/><text x="235" y="29" text-anchor="middle" font-size="13" font-weight="700" fill="#17324a">tekanan di sini ${desimal(luar, 1)}\u00a0bar</text><rect x="${r1(jepit(x + a / 2 + q / 2 - 38, 200, 272))}" y="${r1(y - a - q - 30)}" width="76" height="22" rx="11" fill="#fff"/><text x="${r1(jepit(x + a / 2 + q / 2, 238, 310))}" y="${r1(y - a - q - 14)}" text-anchor="middle" font-size="14" font-weight="700" fill="#17324a">${tulis(Math.round(V))}\u00a0L</text>`
        + gambar('tangki', 12, 88, 91, 164) + manometer(20, 0, .86, p.v, 200, 'bar') + `<path d="M63 86V98" stroke="#5b6472" stroke-width="5" stroke-linecap="round"/>` + `<text x="57" y="206" text-anchor="middle" font-size="15" font-weight="700" fill="#3b2a05">12\u00a0L</text>`;
      angka(desimal(n, 0) + ' mol', desimal(menit, 0) + ' menit');
      kata(d.v === 0 ? `Di permukaan, udara di tabung sekecil itu mengembang menjadi ${tulis(Math.round(V))} L.` : `Tekanan air memampatkan udaranya jadi ${desimal(V, 0)} L. Makin dalam, setiap tarikan napas berisi makin banyak molekul.`, menit === 60 && p.v === 200 || p.v === 200 && !d.v ? 'ok' : ''); lapor(isi, {p: p.v, d: d.v});
    }
    segar();
  });
  misi('selam', {penuh: k => k.p === 200 && k.d === 0, sejam: k => k.p === 200 && k.d === 10, hemat: k => k.p === 150 && k.d === 20});

  /* ---------- 6. sup di dalam panci: sistem terbuka, tertutup, terisolasi ---------- */
  buat('sup', isi => {
    const s = bidang(isi, 236, 'Panci sup di atas timbangan digital dengan termometer. Tutup dan busanya bisa dipasang'), g = Alat.svg('g', {}, s), hb = id(); let tutup = false, busa = false;
    const [bt, bb] = tombol(isi, ['Pasang tutup', b => { tutup = !tutup; b.textContent = tutup ? 'Lepas tutup' : 'Pasang tutup'; segar(); }], ['Pasang busa', b => { busa = !busa; b.textContent = busa ? 'Lepas busa' : 'Pasang busa'; segar(); }]);
    const k = kendali(isi), t = geser(k, 'Waktu', [0, 60, 5, 0], v => v + ' menit', segar), kata = kabar(isi);
    const uap = (x, y, h) => `<path d="M${x} ${y}q-7 ${-h / 4} 0 ${-h / 2}t0 ${-h / 2}" fill="none" stroke="var(--w-d)" stroke-width="3" stroke-linecap="round" opacity=".55"/>`;
    function segar(){
      const laju = tutup && busa ? 0 : tutup ? 1 / 48 : busa ? 1 / 60 : 1 / 30, T = 28 + 62 * Math.exp(-laju * t.v), m = tutup ? 1000 : 1000 - 150 * (1 - Math.exp(-t.v / (busa ? 55 : 40))), X = 72, Y = 62, P = Y + (busa ? 0 : 16), dingin = T < 89.5, susut = m < 999.5;
      g.innerHTML = `<defs><pattern id="${hb}" width="9" height="9" patternUnits="userSpaceOnUse"><rect width="9" height="9" fill="#fbf3dc"/><circle cx="2.4" cy="2.6" r="1.3" fill="#e2d2a4"/><circle cx="6.8" cy="6.6" r="1.1" fill="#e2d2a4"/></pattern></defs>`
        + (busa ? `<rect x="${X + 11}" y="${tutup ? Y - 34 : Y + 6}" width="168" height="${tutup ? 146 : 106}" rx="12" fill="url(#${hb})" stroke="#c9b67e" stroke-width="2"/>` : '')
        + `<rect x="${X + 6}" y="${Y + 112}" width="178" height="13" rx="4" fill="#cfd6e0" stroke="#8d97a6" stroke-width="1.4"/><rect x="${X + 16}" y="${Y + 125}" width="158" height="36" rx="8" fill="#4a5261"/><rect x="${X + 51}" y="${Y + 131}" width="88" height="24" rx="5" fill="#c9e4c6"/><text x="${X + 95}" y="${Y + 149}" text-anchor="middle" font-size="16" font-weight="700" fill="#17301c">${tulis(Math.round(m))}\u00a0g</text>`
        + gambar('panci', X, P, 190, 107) + `<ellipse cx="${X + 95}" cy="${r1(P + 17 + (1000 - m) * .03)}" rx="59" ry="5.4" fill="#d99a3e"/>`
        + (tutup ? gambar('tutup', X, P - 26, 190, 59.4) : '')
        + `<rect x="288" y="58" width="68" height="46" rx="9" fill="#4a5261"/><rect x="294" y="64" width="56" height="26" rx="5" fill="#c9e4c6"/><text x="322" y="83" text-anchor="middle" font-size="16" font-weight="700" fill="#17301c">${desimal(T, 0)}\u00a0°C</text><path d="M290 96Q262 122 ${X + 137} ${P + 14}" fill="none" stroke="#4a5261" stroke-width="3"/><path d="M${X + 139} ${P + 9}L${X + 128} ${P + 62}" stroke="#9aa5b4" stroke-width="3" stroke-linecap="round" opacity="${tutup ? 0 : 1}"/>`
        + (susut || !tutup ? uap(X + 70, P + 6, 40) + uap(X + 95, P, 46) + uap(X + 118, P + 6, 40) + kecil(X + 95, P - 50, 'uap air', 'middle', D) : '')
        + (tutup && busa ? '' : (busa ? [] : [[X + 24, P + 58, X - 22, P + 58], [X + 24, P + 84, X - 22, P + 84], [X + 166, P + 84, X + 212, P + 84]]).map(q => Alat.panahTepi(...q, J, 5)).join('') + (busa ? '' : kecil(X - 24, P + 40, 'energi', 'middle', J)));
      const nama = tutup && busa ? 'terisolasi' : tutup ? 'tertutup' : 'terbuka';
      kata(tutup && busa ? '<b>Sistem terisolasi.</b> Zat dan energi tidak bisa lewat, jadi massa dan suhunya tetap.' : tutup ? '<b>Sistem tertutup.</b> Uapnya tertahan, jadi massanya tetap. Energinya masih lolos lewat dinding panci.' : busa ? '<b>Masih sistem terbuka.</b> Busanya menahan dinding, tetapi uap panas keluar dari atas dan membawa zat sekaligus energi.' : '<b>Sistem terbuka.</b> Uap keluar membawa zat dan energi. Dinding panci juga melepas energi.', t.v ? 'ok' : ''); lapor(isi, {nama, t: t.v, dingin, susut});
    }
    segar();
  });
  misi('sup', {terbuka: k => k.nama === 'terbuka' && k.t >= 30, tertutup: k => k.nama === 'tertutup' && k.t >= 30, terisolasi: k => k.nama === 'terisolasi' && k.t === 60});

  /* ---------- 7. energi dibagi rata ke setiap derajat kebebasan ---------- */
  buat('kebebasan', isi => {
    let getar = 0; const pilih = segmen(isi, 'Keadaan oksigen', ['Oksigen biasa', 'Oksigen panas'], i => { getar = i; segar(); }), s = bidang(isi, 262, 'Dua baris tabung: helium punya 3 tabung energi, oksigen punya 5 atau 7. Tinggi isinya menunjukkan suhu'), a = id(), b = id(), g = Alat.svg('g', {}, s), k = kendali(isi);
    const E = [['Energi untuk helium', 500], ['Energi untuk oksigen', 2500]].map(([n, v]) => geser(k, n, [0, 3500, 100, v], x => tulis(x) + ' J', segar)), kata = kabar(isi);
    const KEL = [['translasi', 3, D], ['rotasi', 2, H], ['vibrasi', 2, J]];
    function segar(){
      const f = [3, getar ? 7 : 5], T = E.map((e, i) => 2 * e.v / (f[i] * .1 * 8.31)), satu = `<circle cx="38" cy="60" r="15" fill="url(#${a})"/>`, dua = `<path d="M22 60H56" stroke="#8d96a6" stroke-width="7"/><circle cx="22" cy="60" r="13" fill="url(#${b})"/><circle cx="56" cy="60" r="13" fill="url(#${b})"/>`;
      g.innerHTML = `<defs>${bolaIsi(a, '#ffd0a0', '#d9660f')}${bolaIsi(b, '#ffb8b0', '#c1322a')}</defs>` + T.map((t, i) => {
        const y0 = 100, tinggi = 82, h = jepit(t / 1700, 0, 1.02) * tinggi; let x = 86, o = '';
        KEL.forEach(([n, m, w], j) => { if(j * 2 + 3 > f[i]) return; for(let q = 0; q < m; q++) o += `<rect x="${x + q * 27}" y="${y0 - tinggi}" width="21" height="${tinggi}" rx="5" fill="var(--surface-2)" stroke="var(--line-2)" stroke-width="1.5"/>` + (h > 1 ? `<rect x="${x + q * 27 + 1}" y="${r1(y0 - h)}" width="19" height="${r1(h)}" rx="4" fill="${w}" fill-opacity=".85"/>` : ''); o += kecil(x + m * 13.5 - 3, y0 + 16, n, 'middle', w); x += m * 27 + 4; });
        return `<g transform="translate(0 ${132 * i})">` + (i ? dua : satu) + kecil(38, 96, i ? 'oksigen' : 'helium', 'middle', 'var(--ink)') + o + `<path d="M82 ${r1(y0 - h)}H288" stroke="var(--ink)" stroke-width="1.6" stroke-dasharray="4 4"/>` + teks(294, jepit(y0 - h + 5, 24, 98), `${tulis(Math.round(t))}\u00a0K`, 'style="font-size:15px;text-anchor:start"') + '</g>';
      }).join('');
      const samaE = E[0].v === E[1].v && E[0].v > 0, samaT = Math.abs(T[0] - T[1]) < 4 && E[0].v > 0, belum = getar && T[1] < 1000;
      kata(belum ? 'Getaran molekul oksigen baru aktif di suhu sangat tinggi, di atas sekitar 1.000 K. Tambah energinya.' : samaT ? `Suhunya sama, tetapi oksigen menyimpan energi ${getar ? '7/3' : '5/3'} kali lebih banyak, karena punya ${f[1]} tempat.` : samaE ? `Energinya sama. Helium lebih panas karena energinya hanya dibagi ke 3 tempat, bukan ${f[1]}.` : 'Energi selalu terbagi rata ke semua tabung. Tinggi isinya menunjukkan suhu.', !belum && (samaT || samaE) ? 'ok' : ''); lapor(isi, {getar, samaE, samaT, T: T[1], E: E[0].v});
    }
    pilih(0); segar();
  });
  misi('kebebasan', {energi: k => !k.getar && k.samaE && k.E >= 1000, suhu: k => !k.getar && k.samaT, getar: k => k.getar === 1 && k.samaT && k.T > 1000});

  /* ---------- 8. usaha sebagai luas di bawah grafik p-V ---------- */
  buat('pv', isi => {
    let jalur = 1, henti = () => {}, maju = 1; const pilih = segmen(isi, 'Jalur', ['Atas', 'Lurus', 'Bawah'], i => { jalur = i; pernah.add(kunciB() + i); segar(); }), pernah = new Set();
    const s = bidang(isi, 250, 'Silinder bertorak dan grafik tekanan terhadap volume. Luas di bawah jalurnya adalah usaha'), grafik = Alat.svg('g', {}, s), kiri = Alat.svg('g', {}, s), kc = id(), pegang = Alat.svg('circle', {r: 20, fill: 'transparent', tabindex: 0}, s);
    const [putar] = tombol(isi, ['▶ Jalankan', () => { henti(); henti = gerakkan(2.4, t => { maju = t / 2.4; lukis(); }, () => { maju = 1; lukis(); }); }]), k = kendali(isi), V = geser(k, 'Volume akhir', [2, 9, 1, 6], v => v + ' L', segar), P = geser(k, 'Tekanan akhir', [.5, 5, .5, 2], v => desimal(v, 1) + ' × 10⁵ Pa', segar), angka = hasil(isi, ['ΔV', 'Usaha gas']), kata = kabar(isi);
    const A = [4, 3], skala = {x0: 138, y0: 208, x1: 352, y1: 8, fx: v => 138 + 20.5 * v, fy: p => 208 - 36 * p}, {fx, fy} = skala, kunciB = () => V.v + ';' + P.v + ';';
    Alat.seret(s, pegang, (x, y) => { V.v = jepit(Math.round((x - 138) / 20.5), 2, 9); P.v = jepit(Math.round((208 - y) / 18) / 2, .5, 5); segar(); });
    const titik = () => { const B = [V.v, P.v], atas = Math.max(A[1], B[1]), bawah = Math.min(A[1], B[1]), sudut = q => q === A[1] ? [[B[0], q]] : [[A[0], q]]; return jalur === 1 ? [A, B] : [A, ...sudut(jalur ? bawah : atas), B]; };
    function lukis(){
      const L = titik(), pj = L.slice(1).map((q, i) => Math.hypot((q[0] - L[i][0]) * 20.5, (q[1] - L[i][1]) * 36)), total = pj.reduce((a, b) => a + b, 0) || 1; let sisa = maju * total, J1 = [A], kini = A;
      for(let i = 0; i < pj.length; i++){ const t = pj[i] ? Math.min(1, sisa / pj[i]) : 1; kini = [0, 1].map(j => L[i][j] + (L[i + 1][j] - L[i][j]) * t); J1.push(kini); sisa -= pj[i] * t; if(t < 1) break; }
      let W = 0; J1.slice(1).forEach((q, i) => { W += (q[0] - J1[i][0]) * (q[1] + J1[i][1]) / 2 * 100; }); const w = W < 0 ? J : D, px = q => r1(fx(q[0])) + ' ' + r1(fy(q[1])), B = L[L.length - 1];
      let o = ''; for(let i = 1; i <= 10; i++) o += `<path d="M${r1(fx(i))} 208V${fy(5)}" stroke="var(--line)" stroke-width="1"/>`; for(let i = 1; i <= 5; i++) o += `<path d="M138 ${fy(i)}H${r1(fx(10))}" stroke="var(--line)" stroke-width="1"/>`;
      grafik.innerHTML = o + `<path d="M${r1(fx(A[0]))} 208L${J1.map(px).join('L')}L${r1(fx(kini[0]))} 208Z" fill="${w}" fill-opacity=".24"/>` + jejak(L.map(q => [fx(q[0]), fy(q[1])]), w, 'stroke-dasharray="2 6"') + jejak(J1.map(q => [fx(q[0]), fy(q[1])]), w) + sumbu({...skala, cx: [2, 4, 6, 8], cy: [1, 2, 3, 4, 5], nx: 'volume (L)', ny: ''}) + kecil(146, 14, 'tekanan (10⁵ Pa)', 'start', 'var(--ink)')
        + `<circle cx="${r1(fx(A[0]))}" cy="${fy(A[1])}" r="6" fill="var(--ink)" stroke="var(--surface)" stroke-width="2"/>` + teks(fx(A[0]) + (L[1][0] < A[0] ? 15 : -15), fy(A[1]) + 5, 'A') + `<circle cx="${r1(fx(B[0]))}" cy="${fy(B[1])}" r="9" fill="${w}" stroke="var(--surface)" stroke-width="2.5"/>` + teks(fx(B[0]) + (B[0] < L[L.length - 2][0] ? -17 : 17), fy(B[1]) + 5, 'B') + (maju < 1 ? `<circle cx="${r1(fx(kini[0]))}" cy="${r1(fy(kini[1]))}" r="5" fill="var(--surface)" stroke="${w}" stroke-width="3"/>` : '');
      const h = kini[0] * 1.42, a = atasGas(h), S = .68; kiri.innerHTML = silinder(4, 78, S, h, {gas: '#3f8fe8', pekat: jepit(.08 + kini[1] * .075, .1, .5), kaca: kc}) + [-24, 24].map(d => Alat.panahTepi(51.6 + d, 78 + S * a + 2, 51.6 + d, 78 + S * a - 12 - kini[1] * 5, D, 5)).join('');
      pegang.setAttribute('cx', r1(fx(B[0]))); pegang.setAttribute('cy', fy(B[1])); angka((kini[0] - 4 > 0 ? '+' : '') + desimal(kini[0] - 4, 1).replace('-', '−') + ' L', (W > .5 ? '+' : '') + tulis(Math.round(W)).replace('-', '−') + ' J'); return W;
    }
    function segar(){
      henti(); maju = 1; const W = Math.round(lukis()), dV = V.v - 4; pernah.add(kunciB() + jalur); const semua = [0, 1, 2].every(i => pernah.has(kunciB() + i)) && dV && P.v !== 3;
      kata(!dV ? P.v === 3 ? 'Keadaannya tidak berubah.' : 'Volumenya tetap, jadi toraknya diam. Tidak ada usaha.' : semua ? 'Titik A dan B-nya sama, tetapi usahanya berbeda di setiap jalur. Jalur yang lebih tinggi luasnya lebih besar.' : dV > 0 ? 'Gas mendorong torak. Usahanya positif, sebesar luas daerah biru. Satu kotak penuh 100 J.' : 'Torak menekan gas. Usaha gas negatif, sebesar luas daerah jingga.', !dV && P.v !== 3 || semua ? 'ok' : ''); lapor(isi, {W, dV, p: P.v, jalur, semua});
    }
    pilih(1); segar();
  });
  misi('pv', {besar: k => k.W === 800, nol: k => k.dV === 0 && k.p !== 3, negatif: k => k.W < 0, jalur: k => k.semua});

  /* ---------- 9. neraca energi: kalor masuk dari bawah, usaha keluar lewat torak ---------- */
  buat('neraca', isi => {
    const s = bidang(isi, 252, 'Silinder gas di atas tungku atau es. Di sampingnya tangki energi dalam: kalor masuk atau keluar dari bawah, usaha masuk atau keluar dari atas'), g = Alat.svg('g', {}, s), k = kendali(isi), kc = id(), kt = id(), tanda = v => (v > 0 ? '+' : '') + tulis(v).replace('-', '−');
    const Q = geser(k, 'Kalor yang diterima gas (Q)', [-600, 600, 100, 500], v => tanda(v) + ' J', segar), W = geser(k, 'Usaha oleh gas (W)', [-600, 600, 100, 200], v => tanda(v) + ' J', segar), angka = hasil(isi, ['ΔU = Q − W']), kata = kabar(isi), X = 4, Y = 36, S = .74, TX = 182, TL = 80, T0 = 70, T1 = 184;
    function segar(){
      const q = Q.v, w = W.v, u = q - w, h = 7.2 + w / 140, y = v => T1 - (T1 - T0) * (1500 + v) / 3000, tebal = v => 5 + Math.abs(v) / 75, api = q / 600, wg = warnaSuhu(450 + u / 4.8, 200, 700), tengah = TX + TL / 2;
      g.innerHTML = (q < 0 ? gambar('es', X, Y + 152, 140 * S, 50 * S) : gambar('kompor', X, Y + 160, 140 * S, 50 * S) + (q ? gambar('api', X + 12 * S, Y + 152 - 15 * api, 116 * S, 14 + 15 * api, 'preserveAspectRatio="none"') : '')) + silinder(X, Y, S, h, {gas: wg, pekat: .34, kaca: kc})
        + `<defs><clipPath id="${kt}"><rect x="${TX}" y="${T0}" width="${TL}" height="${T1 - T0}" rx="10"/></clipPath></defs><rect x="${TX}" y="${T0}" width="${TL}" height="${T1 - T0}" rx="10" fill="var(--surface-2)"/><rect x="${TX}" y="${r1(y(u))}" width="${TL}" height="${r1(T1 - y(u))}" fill="${wg}" fill-opacity=".7" clip-path="url(#${kt})"/><rect x="${TX}" y="${T0}" width="${TL}" height="${T1 - T0}" rx="10" fill="none" stroke="var(--line-2)" stroke-width="2.4"/>`
        + kecil(tengah, T1 - 22, 'energi', 'middle', 'var(--ink)') + kecil(tengah, T1 - 7, 'dalam', 'middle', 'var(--ink)') + `<path d="M${TX - 8} ${y(0)}H${TX + TL + 26}" stroke="var(--ink)" stroke-width="1.6" stroke-dasharray="4 4"/>` + kecil(TX - 12, y(0) + 4.5, 'awal', 'end')
        + (q ? Alat.panahTepi(tengah, q > 0 ? 246 : 190, tengah, q > 0 ? 190 : 246, J, tebal(q)) : '') + kecil(tengah + 24, 224, q ? `kalor ${tulis(Math.abs(q))}\u00a0J` : 'tanpa kalor', 'start', J)
        + (w ? Alat.panahTepi(tengah, w > 0 ? 64 : 8, tengah, w > 0 ? 8 : 64, D, tebal(w)) : '') + kecil(tengah + 24, 40, w ? `usaha ${tulis(Math.abs(w))}\u00a0J` : 'tanpa usaha', 'start', D)
        + (u ? Alat.panahTepi(TX + TL + 14, y(0), TX + TL + 14, y(u), U, 5) : '') + teks(TX + TL + 27, y(0) + (u < 0 ? 24 : -27), 'ΔU', `style="fill:${U};text-anchor:start"`) + teks(TX + TL + 27, y(0) + (u < 0 ? 42 : -9), tanda(u) + '\u00a0J', `style="fill:${U};text-anchor:start;font-size:15px"`);
      angka(`${tulis(q).replace('-', '−')} − ${w < 0 ? `(${tanda(w)})` : tulis(w)} = ${tanda(u)} J`.replace(/ /g, '\u00a0'));
      kata(!q && !w ? 'Tidak ada energi yang keluar atau masuk.' : q > 0 && u === 0 ? 'Semua kalor menjadi usaha. Energi dalam dan suhu gas tetap.' : q > 0 && w > q ? 'Gas menerima kalor, tetapi usahanya lebih besar. Kekurangannya diambil dari energi dalam, jadi gasnya mendingin.' : !q && w < 0 ? 'Tidak ada api, tetapi gasnya memanas. Energinya datang dari dorongan torak, seperti paku yang dipukul.' : !q ? 'Gas bekerja tanpa menerima kalor. Energinya diambil dari simpanannya sendiri, jadi gasnya mendingin.' : !w ? `Torak diam, jadi semua kalor ${q > 0 ? 'masuk ke' : 'keluar dari'} energi dalam.` : q > 0 && w > 0 ? `Dari ${tulis(q)} J kalor, ${tulis(w)} J keluar sebagai usaha. Sisanya memanaskan gas.` : q > 0 ? 'Kalor dan dorongan torak sama-sama memberi energi. Gasnya jauh lebih panas.' : w > 0 ? 'Energi keluar sebagai kalor dan sebagai usaha. Gasnya jauh lebih dingin.' : u === 0 ? 'Energi dari dorongan torak langsung keluar sebagai kalor. Suhu gas tetap.' : u > 0 ? 'Energi dari dorongan torak lebih besar daripada kalor yang keluar. Gasnya memanas.' : 'Kalor yang keluar lebih besar daripada energi dari dorongan torak. Gasnya mendingin.', q >= 0 && (!q && w < 0 || q > 0 && w >= q) ? 'ok' : ''); lapor(isi, {q, w, u});
    }
    segar();
  });
  misi('neraca', {mampat: k => !k.q && k.u === 300, habis: k => k.q === 400 && !k.u, dingin: k => k.q > 0 && k.u < 0});

  /* ---------- 10. empat proses dari keadaan awal yang sama ---------- */
  buat('proses', isi => {
    const NAMA = ['isobarik', 'isokhorik', 'isotermal', 'adiabatik'], W = [D, U, J, H], CARA = ['Bebannya tetap, jadi tekanannya tetap.', 'Toraknya dikunci, jadi volumenya tetap.', 'Silindernya direndam bak air, jadi suhunya tetap.', 'Silindernya dibungkus busa, jadi kalor tidak bisa lewat.'], jauh = [2, 4, 2, 2]; let j = 0;
    const pilih = segmen(isi, 'Proses', ['p tetap', 'V tetap', 'T tetap', 'Q = 0'], i => { j = i; V.v = i === 1 ? 2 : jauh[i]; P.v = jauh[1]; tampil(); segar(); }); isi.querySelectorAll('.segmen button').forEach(b => { b.style.padding = '8px 9px'; }); const s = bidang(isi, 264, 'Silinder bertorak dan grafik tekanan terhadap volume. Semua proses berangkat dari titik A yang sama'), kiri = Alat.svg('g', {}, s), kanan = Alat.svg('g', {}, s), kc = id(), pola = id(), k = kendali(isi);
    const V = geser(k, 'Volume gas', [2, 6, .5, 2], v => desimal(v, 1) + ' L', segar), P = geser(k, 'Tekanan gas', [1, 4, .5, 4], v => desimal(v, 1) + ' × 10⁵ Pa', segar), batang = Alat.svg('g', {}, bidang(isi, 84, 'Batang kalor, usaha, dan perubahan energi dalam')), kata = kabar(isi), tampil = () => { V.g.hidden = j === 1; P.g.hidden = j !== 1; V.g.style.display = j === 1 ? 'none' : ''; P.g.style.display = j === 1 ? '' : 'none'; };
    const skala = {x0: 138, y0: 204, x1: 352, y1: 8, fx: v => 138 + 25 * v, fy: p => 204 - 42 * p}, tekan = [() => 4, null, v => 8 / v, v => 4 * Math.pow(2 / v, 5 / 3)], lintas = (i, u) => i === 1 ? [[2, 4], [2, u]] : rentang(2, u, i ? 30 : 1).map(v => [v, tekan[i](v)]), X = 6, Y = 46, S = .74, bulat = v => tulis(Math.round(v / 10) * 10);
    const plus = v => (v > 4 ? '+' : '') + bulat(v).replace('-', '−') + ' J';
    function segar(){
      const v = j === 1 ? 2 : V.v, p = j === 1 ? P.v : tekan[j](v), {fx, fy} = skala, T = 300 * p * v / 8, dU = 150 * (p * v - 8), w = [400 * (v - 2), 0, 800 * Math.log(v / 2), -dU][j], q = j === 3 ? 0 : dU + w, h = v * 1.75, a = atasGas(h), jalan = Math.abs(v - 2) + Math.abs(p - 4) > .01; jauh[j] = j === 1 ? Math.min(jauh[1], p) : Math.max(jauh[j], v);
      const L = lintas(j, j === 1 ? p : v), ujung = L[L.length - 1], pxy = ([x, y]) => r1(fx(x)) + ' ' + r1(fy(y));
      kiri.innerHTML = `<defs><pattern id="${pola}" width="9" height="9" patternUnits="userSpaceOnUse"><rect width="9" height="9" fill="#fbf3dc"/><circle cx="2.4" cy="2.6" r="1.3" fill="#e2d2a4"/><circle cx="6.8" cy="6.6" r="1.1" fill="#e2d2a4"/></pattern></defs>`
        + (j === 3 ? `<path d="M${X - 4} ${Y + 14}h${140 * S + 8}v${200 * S - 6}a6 6 0 0 1 -6 6h${-140 * S + 4}a6 6 0 0 1 -6 -6Z" fill="url(#${pola})" stroke="#c9b67e" stroke-width="2"/><rect x="${X + 10 * S}" y="${Y + 8}" width="${120 * S}" height="${184 * S}" fill="var(--surface)"/>` : j === 2 ? '' : gambar(j === 1 && jalan ? 'es' : 'kompor', X, Y + (j === 1 && jalan ? 152 : 160), 140 * S, 50 * S) + (!j && jalan ? gambar('api', X + 12 * S, Y + 140, 116 * S, 26, 'preserveAspectRatio="none"') : ''))
        + silinder(X, Y, S, h, {gas: warnaSuhu(T, 120, 700), pekat: .36, kaca: kc, beban: j ? 0 : 1, lain: j === 1 ? [3, 125].map(x => `<rect x="${x}" y="${r1(a - 28)}" width="12" height="9" rx="2" fill="#d2342c" stroke="#8f1f19" stroke-width="1"/>`).join('') : ''})
        + (j === 2 ? `<path d="M${X - 5} ${Y + 40}V${Y + 152}a6 6 0 0 0 6 6H${X + 140 * S - 1}a6 6 0 0 0 6 -6V${Y + 40}" fill="#7cc9e8" fill-opacity=".34" stroke="#5f9fbd" stroke-width="2.4" stroke-linecap="round"/>` : '') + kecil(X + 70 * S, 259, `suhu ${tulis(Math.round(T))}\u00a0K`, 'middle', 'var(--ink)');
      const label = [[fx(jauh[0]) + 11, fy(4) + 4.5], [fx(2) + 10, fy(jauh[1]) + 13], [fx(jauh[2]) + 11, fy(tekan[2](jauh[2])) + 1], [fx(jauh[3]) + 11, fy(tekan[3](jauh[3])) + 8]];
      kanan.innerHTML = (j === 1 || !jalan ? '' : `<path d="M${r1(fx(2))} 204L${L.map(pxy).join('L')}L${r1(fx(v))} 204Z" fill="${W[j]}" fill-opacity=".22"/>`) + NAMA.map((n, i) => { const pernah = i === 1 ? jauh[1] < 4 : jauh[i] > 2; return pernah ? jejak(lintas(i, jauh[i]).map(([x, y]) => [fx(x), fy(y)]), W[i], i === j ? '' : 'opacity=".55"') + kecil(...label[i], n, 'start', W[i]) : ''; }).join('')
        + sumbu({...skala, cx: [2, 4, 6], cy: [1, 2, 3, 4], nx: 'volume (L)', ny: 'tekanan (10⁵ Pa)'}) + `<circle cx="${fx(2)}" cy="${fy(4)}" r="6" fill="var(--ink)" stroke="var(--surface)" stroke-width="2"/>` + teks(fx(2) - 14, fy(4) + 5, 'A') + (jalan ? `<circle cx="${r1(fx(ujung[0]))}" cy="${r1(fy(ujung[1]))}" r="7" fill="${W[j]}" stroke="var(--surface)" stroke-width="2.5"/>` : '');
      batang.innerHTML = [['kalor Q', q, J], ['usaha W', w, D], ['ΔU', dU, U]].map(([n, e, c], i) => { const y = 6 + 26 * i, L = e * .045; return kecil(4, y + 14, n, 'start', 'var(--ink)') + `<rect x="${r1(Math.min(112, 112 + L))}" y="${y}" width="${r1(Math.abs(L))}" height="18" rx="3" fill="${c}"/>` + kecil(Math.max(112, 112 + L) + 8, y + 14, plus(e), 'start', 'var(--ink)'); }).join('') + '<path d="M112 0V84" stroke="var(--ink)" stroke-width="1.6"/>'; const semua = jauh[1] === 1 && [0, 2, 3].every(i => jauh[i] === 6);
      kata(!jalan ? `<b>Proses ${NAMA[j]}.</b> ${CARA[j]} Geser penggesernya.` : [`<b>Isobarik.</b> Kalornya dibagi dua: sebagian menjadi usaha, sisanya memanaskan gas.`, `<b>Isokhorik.</b> Usahanya nol. Kalor yang keluar semuanya diambil dari energi dalam.`, `<b>Isotermal.</b> Energi dalamnya tetap. Semua kalor dari bak air menjadi usaha.`, `<b>Adiabatik.</b> Tidak ada kalor. Usahanya diambil dari energi dalam, jadi gasnya mendingin.`][j], jalan ? 'ok' : ''); lapor(isi, {j, v, semua});
    }
    pilih(0); tampil(); segar();
  });
  misi('proses', {semua: k => k.semua, besar: k => k.j === 0 && k.v === 6, dingin: k => k.j === 3 && k.v > 2});

  /* ---------- 11. gobek api: udara dimampatkan cepat atau pelan ---------- */
  buat('gobek', isi => {
    let pelan = 0; const pilih = segmen(isi, 'Kecepatan dorongan', ['Dorong cepat', 'Dorong pelan'], i => { pelan = i; segar(); }), s = bidang(isi, 276, 'Gobek api yang dibelah, berisi udara dan serabut di ujung batangnya. Di bawahnya grafik suhu terhadap volume'), bk = id(), pj = id();
    Alat.svg('defs', {}, s).innerHTML = bolaIsi(bk, '#fff', '#8fb6ff') + `<radialGradient id="${pj}"><stop offset="0" stop-color="#fff3b0"/><stop offset=".35" stop-color="#ff9a2e"/><stop offset="1" stop-color="#ff5a1f" stop-opacity="0"/></radialGradient>`;
    const [tabung, titik, torak, nyala, grafik] = [0, 0, 0, 0, 0].map(() => Alat.svg('g', {}, s)), k = kendali(isi), V = geser(k, 'Volume udara', [2, 64, 1, 64], v => v + ' mL', segar), angka = hasil(isi, ['Suhu udara', 'Tekanan']), kata = kabar(isi), jauh = [64, 64], Y = 42, molekul = kerumunan(s, titik, {n: 16, r: 3, isi: `url(#${bk})`, benih: 13});
    const skala = {x0: 48, y0: 236, x1: 350, y1: 98, fx: v => 48 + 4.4 * v, fy: T => 236 - .1 * T}, suhu = (v, p) => p ? 300 : 300 * Math.pow(64 / v, .4); torak.innerHTML = gambar('gobek-torak', -2, Y - 34, 180, 68);
    Alat.seret(s, torak, x => { V.r.value = jepit(Math.round((x - 186) / 2), 2, 64); V.r.dispatchEvent(new Event('input', {bubbles: true})); });
    function segar(){
      const v = V.v, T = suhu(v, pelan), p = pelan ? 64 / v : Math.pow(64 / v, 1.4), x = 24 + 2 * v, bara = T >= 533, {fx, fy} = skala; jauh[pelan] = Math.min(jauh[pelan], v);
      tabung.innerHTML = gambar('gobek-tabung', 4, Y - 34, 168, 68) + `<rect x="24" y="${Y - 16}" width="${2 * v + 2}" height="32" fill="${warnaSuhu(T, 200, 1000)}" fill-opacity=".72"/>`; molekul.atur([24, Y - 15, x, Y + 15], 60 * Math.sqrt(T / 300)); torak.setAttribute('transform', `translate(${x} 0)`);
      nyala.innerHTML = bara ? `<circle cx="${x + 1}" cy="${Y}" r="20" fill="url(#${pj})"/>` : ''; nyala.style.pointerEvents = 'none';
      grafik.innerHTML = `<path d="M48 ${fy(533)}H346" stroke="${BURUK}" stroke-width="1.8" stroke-dasharray="5 5"/>` + kecil(346, fy(533) - 7, 'serabut menyala: 533\u00a0K (260\u00a0°C)', 'end', BURUK) + [0, 1].map(i => jauh[i] < 64 ? jejak(rentang(jauh[i], 64, 60).map(q => [fx(q), fy(suhu(q, i))]), i ? D : J, i === pelan ? '' : 'opacity=".45"') : '').join('')
        + sumbu({...skala, cx: [16, 32, 48, 64], cy: [300, 600, 900, 1200], nx: 'volume udara (mL)', ny: 'suhu (K)'}) + `<circle cx="${r1(fx(v))}" cy="${r1(fy(T))}" r="7" fill="${pelan ? D : J}" stroke="var(--surface)" stroke-width="2.5"/>`;
      angka(tulis(Math.round(T)) + ' K', desimal(p, p < 10 ? 1 : 0) + ' atm');
      kata(v === 64 ? `Udaranya 64 mL, bersuhu 300 K atau 27 °C. Tekan batangnya ${pelan ? 'pelan-pelan' : 'dengan cepat'}.` : pelan ? 'Kalornya sempat keluar lewat dinding kayu. Suhunya tetap 300 K, sekuat apa pun kamu menekannya.' : v === 2 ? 'Volumenya jadi 1/32, suhunya jadi 4 kali. Hitungan ini menganggap tidak ada kalor yang lolos. Gobek sungguhan tidak sepanas ini.' : bara ? `Serabutnya membara! Udaranya ${tulis(Math.round(T - 273))} °C, padahal tidak ada api.` : 'Usaha tanganmu masuk ke energi dalam udara, jadi suhunya naik.', bara || pelan && v === 2 ? 'ok' : ''); lapor(isi, {v, T, pelan});
    }
    pilih(0); segar();
  });
  misi('gobek', {nyala: k => k.T >= 533, dobel: k => Math.abs(k.T - 600) < 14, pelan: k => k.pelan === 1 && k.v === 2});

  /* ---------- 12. torak dikunci dan torak bebas: C_V dan C_p ---------- */
  buat('dua-tabung', isi => {
    const GAS = [['helium', 3, 5, 3], ['nitrogen', 5, 7, 5]]; let j = 0; const pilih = segmen(isi, 'Jenis gas', ['Helium', 'Nitrogen'], i => { j = i; segar(); }), s = bidang(isi, 196, 'Dua silinder berisi satu mol gas. Torak kiri dikunci, torak kanan bebas. Masing-masing dipanaskan tungku'), g = Alat.svg('g', {}, s), k = kendali(isi), kc = [id(), id()];
    const Q = ['Kalor, torak dikunci', 'Kalor, torak bebas'].map(n => geser(k, n, [0, 3500, 100, 0], v => tulis(v) + ' J', segar)), batang = Alat.svg('g', {}, bidang(isi, 92, 'Batang energi: kalor silinder kiri semuanya menjadi energi dalam, kalor silinder kanan terbagi menjadi energi dalam dan usaha')), kata = kabar(isi), S = .66, Y = 18;
    function segar(){
      const [nama, f, a, b] = GAS[j], C = [f / 2 * 8.31, (f / 2 + 1) * 8.31], naik = Q.map((q, i) => q.v / C[i]), T = naik.map(d => 300 + d), U = naik.map(d => d * C[0]), W = Q[1].v - U[1];
      g.innerHTML = [0, 1].map(i => { const x = i ? 196 : 10, h = 5 * (i ? T[1] / 300 : 1), api = Q[i].v / 3500; return gambar('kompor', x, Y + 143, 140 * S, 50 * S) + (Q[i].v ? gambar('api', x + 12 * S, Y + 138 - 14 * api, 116 * S, 12 + 14 * api, 'preserveAspectRatio="none"') : '') + silinder(x, Y, S, h, {gas: warnaSuhu(T[i], 250, 620), pekat: .36, kaca: kc[i], lain: i ? '' : [3, 125].map(q => `<rect x="${q}" y="${r1(atasGas(h) - 28)}" width="12" height="9" rx="2" fill="#d2342c" stroke="#8f1f19" stroke-width="1"/>`).join('')}) + kecil(x + 102, Y + 74, 'torak', 'start') + kecil(x + 102, Y + 90, i ? 'bebas' : 'dikunci', 'start') + teks(x + 102, Y + 116, Math.round(T[i]) + '\u00a0K', 'style="font-size:18px;text-anchor:start"'); }).join('');
      const L = .078, kotak = (x, y, w, c, t) => w < 1 ? '' : `<rect x="${r1(x)}" y="${y}" width="${r1(w)}" height="22" fill="${c}"/>` + (w > 34 ? `<text x="${r1(x + w / 2)}" y="${y + 16}" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">${t}</text>` : '');
      batang.innerHTML = kecil(4, 22, 'dikunci', 'start', 'var(--ink)') + kecil(4, 54, 'bebas', 'start', 'var(--ink)') + kotak(66, 6, U[0] * L, 'var(--w-r)', 'ΔU') + kotak(66, 38, U[1] * L, 'var(--w-r)', 'ΔU') + kotak(66 + U[1] * L, 38, W * L, 'var(--w-d)', 'W') + '<path d="M66 0V66" stroke="var(--ink)" stroke-width="1.6"/>' + `<rect x="66" y="76" width="12" height="12" rx="3" fill="var(--w-r)"/>` + kecil(84, 87, 'energi dalam', 'start') + `<rect x="190" y="76" width="12" height="12" rx="3" fill="var(--w-d)"/>` + kecil(208, 87, 'usaha', 'start');
      const ada = Q[0].v > 0 && Q[1].v > 0, kalor = ada && Q[0].v === Q[1].v, suhu = ada && Math.abs(naik[0] - naik[1]) < 1.5 && naik[0] > 50;
      kata(suhu ? `Suhunya sama. Kalornya ${tulis(Q[1].v)} J dan ${tulis(Q[0].v)} J, berbanding ${a} : ${b}.` : kalor ? 'Kalornya sama, tetapi gas di silinder yang dikunci lebih panas. Di silinder bebas, sebagian kalor menjadi usaha.' : !Q[0].v && !Q[1].v ? `Setiap silinder berisi 1 mol ${nama} bersuhu 300 K. Beri kalor.` : naik[0] > naik[1] ? 'Silinder yang dikunci lebih panas.' : naik[0] < naik[1] ? 'Silinder yang bebas lebih panas.' : '', suhu || kalor ? 'ok' : ''); lapor(isi, {j, kalor, suhu});
    }
    pilih(0); segar();
  });
  misi('dua-tabung', {kalor: k => k.kalor, suhu: k => k.suhu && k.j === 0, nitro: k => k.suhu && k.j === 1});

  /* ---------- 13. mesin kalor yang mengangkat beban ke rak ---------- */
  buat('mesin', isi => {
    const s = bidang(isi, 236, 'Silinder bertorak mengangkat beban ke rak. Di sampingnya grafik tekanan terhadap volume dengan siklus berbentuk persegi panjang'), kiri = Alat.svg('g', {}, s), kanan = Alat.svg('g', {}, s), kc = id(); let u = 0, henti = () => {}, pernah = false;
    const jalan = (a, b) => { henti(); henti = gerakkan((b - a) * 1.1, t => { u = a + t / 1.1; lukis(); cerita(); }, () => { u = b; pernah = pernah || b === 4; selesai(); }); };
    tombol(isi, ['▶ Satu langkah', () => { const a = u >= 4 ? 0 : Math.floor(u + 1e-6); jalan(a, a + 1); }], ['▶ Satu putaran', () => jalan(0, 4)]);
    const k = kendali(isi), ubah = () => { henti(); u = pernah ? 4 : 0; selesai(); }, B = geser(k, 'Banyak beban', [1, 3, 1, 2], v => v + ' buah', ubah), V = geser(k, 'Volume terbesar', [2, 5, 1, 3], v => v + ' L', ubah), bawah = Alat.svg('g', {}, bidang(isi, 54, 'Batang kalor: kalor masuk terbagi menjadi usaha dan kalor yang dibuang')), kata = kabar(isi), X = 4, Y = 58, S = .62;
    const skala = {x0: 172, y0: 194, x1: 354, y1: 12, fx: v => 172 + 28 * v, fy: p => 194 - 38 * p}, {fx, fy} = skala, hitung = () => { const p = 1 + B.v, v = V.v; return {p, v, W: 100 * (p - 1) * (v - 1), masuk: [150 * (p - 1), 250 * p * (v - 1)], keluar: [150 * v * (p - 1), 250 * (v - 1)]}; };
    function lukis(){
      const {p, v, W, masuk, keluar} = hitung(), Qh = masuk[0] + masuk[1], Qc = keluar[0] + keluar[1], f = i => jepit(u - i, 0, 1), vol = 1 + (v - 1) * (f(1) - f(3)), tek = 1 + (p - 1) * (f(0) - f(2)), h = 1.9 * vol, a = atasGas(h), rak = Y + S * (atasGas(1.9 * v) - 97), geserX = 52 * S + 62 * S * f(2) * 1.35, naik = u > 0 && u < 2, turun = u > 2 && u < 4;
      kiri.innerHTML = (turun ? gambar('es', X, Y + 126, 140 * S, 50 * S) : gambar('kompor', X, Y + 134, 140 * S, 50 * S) + (naik ? gambar('api', X + 12 * S, Y + 118, 116 * S, 22, 'preserveAspectRatio="none"') : '')) + `<path d="M124 ${r1(rak + 3)}V220" stroke="#8a93a3" stroke-width="5"/><rect x="101" y="${r1(rak)}" width="43" height="6" rx="2" fill="#b98a5a" stroke="#7d5a35" stroke-width="1"/><path d="M96 221H148" stroke="var(--line-2)" stroke-width="2"/>`
        + silinder(X, Y, S, h, {gas: warnaSuhu(150 + 45 * tek * vol, 100, 800), pekat: .4, kaca: kc}) + Array.from({length: B.v}, (_, i) => gambar('beban', u <= 2 ? X + 40 * S : X + 40 * S + (103 - X - 40 * S) * f(2), Y + S * ((u <= 2 ? a : atasGas(1.9 * v)) - 127 - 19.6 * i), 60 * S, 30 * S)).join('');
      const P = [[1, 1], [1, p], [v, p], [v, 1], [1, 1]], L = [P[0]], n = Math.min(3, Math.floor(u)); for(let i = 0; i <= n && u > 0; i++){ const q = f(i); L.push([0, 1].map(j => P[i][j] + (P[i + 1][j] - P[i][j]) * q)); } const px = q => [fx(q[0]), fy(q[1])];
      kanan.innerHTML = `<rect x="${fx(1)}" y="${fy(p)}" width="${28 * (v - 1)}" height="${38 * (p - 1)}" fill="${D}" fill-opacity="${u >= 4 ? .28 : .08}"/>` + jejak(P.map(px), SAMAR, 'stroke-dasharray="3 6" opacity=".7"') + jejak(L.slice(0, 3).map(px), J) + (L.length > 3 ? jejak(L.slice(2).map(px), D) : '') + sumbu({...skala, cx: [1, 2, 3, 4, 5], cy: [1, 2, 3, 4], nx: 'volume (L)', ny: 'tekanan (10⁵ Pa)'})
        + (u >= 4 ? teks(fx((1 + v) / 2), fy((1 + p) / 2) + 6, 'W', `style="fill:${D};font-size:18px"`) : '') + `<circle cx="${r1(fx(vol))}" cy="${r1(fy(tek))}" r="7" fill="${naik ? J : turun ? D : 'var(--ink)'}" stroke="var(--surface)" stroke-width="2.5"/>`;
      const qi = masuk[0] * f(0) + masuk[1] * f(1), qo = keluar[0] * f(2) + keluar[1] * f(3), m = 348 / Qh, isiTeks = (x, y, t, w = '#fff', c = 'start') => `<text x="${r1(x)}" y="${y}" font-size="13" font-weight="700" fill="${w}" text-anchor="${c}">${t}</text>`;
      bawah.innerHTML = `<rect x="6" y="2" width="348" height="22" rx="4" fill="var(--surface-2)"/><rect x="6" y="28" width="348" height="22" rx="4" fill="var(--surface-2)"/><rect x="6" y="2" width="${r1(qi * m)}" height="22" rx="4" fill="${J}"/>` + (qi * m > 150 ? isiTeks(14, 18, `kalor masuk ${tulis(Math.round(qi))}\u00a0J`) : '') + `<rect x="${r1(354 - qo * m)}" y="28" width="${r1(qo * m)}" height="22" rx="4" fill="${J}" fill-opacity=".42"/>` + (qo * m > 130 ? isiTeks(346, 44, `dibuang ${tulis(Math.round(qo))}\u00a0J`, 'var(--ink)', 'end') : '') + (u >= 4 ? `<rect x="6" y="28" width="${r1(W * m)}" height="22" rx="4" fill="${D}"/>` + isiTeks(6 + W * m / 2, 44, `${tulis(W)}\u00a0J`, '#fff', 'middle') : '');
      return {W, Qh, Qc, eta: W / Qh};
    }
    const TAHAP = ['', '<b>Langkah 1.</b> Gas dipanaskan. Tekanannya naik sampai cukup kuat untuk mengangkat beban.', '<b>Langkah 2.</b> Gas masih menerima kalor sambil mengembang dan mengangkat beban.', '<b>Langkah 3.</b> Beban sudah pindah ke rak. Gas didinginkan, jadi tekanannya turun.', '<b>Langkah 4.</b> Gas terus didinginkan. Gasnya menyusut dan torak turun lagi.'];
    let tahap = -1;
    function cerita(){
      const n = u >= 4 ? 5 : Math.ceil(u - 1e-6); if(n === tahap && n > 0 && n < 5) return; tahap = n;
      const {W, masuk} = hitung(), Qh = masuk[0] + masuk[1];
      kata(n === 0 ? `${['Satu', 'Dua', 'Tiga'][B.v - 1]} beban menunggu di atas torak. Jalankan mesinnya.` : n === 5 ? `Gasnya kembali seperti semula, tetapi bebannya sudah naik. Dari ${tulis(Qh)}\u00a0J kalor, ${tulis(W)}\u00a0J menjadi usaha: efisiensinya ${desimal(W / Qh * 100, 0)}%.` : TAHAP[n], n === 5 ? 'ok' : '');
    }
    function selesai(){ const {W, eta} = lukis(); cerita(); lapor(isi, {putar: u >= 4, W, eta}); }
    selesai();
  });
  misi('mesin', {putar: k => k.putar, usaha: k => k.putar && k.W === 800, efisien: k => k.putar && k.eta > .25});

  /* ---------- 14. molekul yang menyebar dan (hampir) tidak pernah kembali ---------- */
  buat('acak', isi => {
    const DAFTAR = [1, 2, 3, 5, 10, 20, 40, 60], X0 = 5, X1 = 355, Y0 = 8, Y1 = 124, T = 180, R = 5, LAMA = 20, s = bidang(isi, 258, 'Kotak yang dibagi dua oleh sekat, berisi molekul yang bergerak acak. Di bawahnya grafik banyak molekul di sisi kiri'), bk = id(), latar = Alat.svg('g', {}, s), butir = Alat.svg('g', {}, s), depan = Alat.svg('g', {}, s), grafik = Alat.svg('g', {}, s);
    const [bBuka] = tombol(isi, ['Buka sekat', () => mulai(true)], ['Kumpulkan di kiri', () => mulai(false)]), k = kendali(isi), G = geser(k, 'Banyak molekul', [0, 7, 1, 5], i => DAFTAR[i] + ' buah', () => mulai(buka)), kata = kabar(isi), acak = (a, b) => a + (b - a) * Math.random();
    let M = [], buka = false, t = 0, riwayat = [], pulang = 0, bintang = [], pernahKanan = false, tampak = false, jalan = false, lalu = 0, status = '';
    latar.innerHTML = `<defs>${bolaIsi(bk, '#a9c8ff', '#1f55c9')}</defs><rect x="${X0}" y="${Y0}" width="${X1 - X0}" height="${Y1 - Y0}" rx="8" fill="var(--surface-2)" stroke="var(--line-2)" stroke-width="2.5"/><path d="M${T} ${Y0 + 1.3}V${Y1 - 1.3}H${X0 + 8}Q${X0 + 1.3} ${Y1 - 1.3} ${X0 + 1.3} ${Y1 - 8}V${Y0 + 8}Q${X0 + 1.3} ${Y0 + 1.3} ${X0 + 8} ${Y0 + 1.3}Z" fill="${D}" fill-opacity=".1"/>`;
    const fx = q => 66 + 286 * q / LAMA, fy = q => 246 - 74 * q, kiri = () => M.filter(m => m.x < T).length;
    // lama menunggu rata-rata, dicocokkan dengan 1.000 menit simulasi gerak yang sama
    const tunggu = n => { const d = 1.75 * 2 ** n / n, [b, nama] = d < 90 ? [1, 'detik'] : d < 5400 ? [60, 'menit'] : d < 172800 ? [3600, 'jam'] : d < 3e7 ? [86400, 'hari'] : [31557600, 'tahun'], v = d / b; return v >= 1e8 ? `${desimal(v / 1e9, 0)}\u00a0miliar\u00a0tahun` : `${tulis(+v.toPrecision(v < 10 ? 1 : 2))}\u00a0${nama}`; };
    function mulai(terbuka){
      const n = DAFTAR[G.v]; buka = terbuka; if(terbuka) tampak = true; t = 0; riwayat = [[0, 1]]; pulang = 0; bintang = []; pernahKanan = false; status = '';
      M = Array.from({length: n}, () => { const a = acak(0, 2 * Math.PI), v = acak(240, 420); return {x: acak(X0 + R + 2, T - R - 2), y: acak(Y0 + R, Y1 - R), p: v * Math.cos(a), q: v * Math.sin(a), v}; });
      butir.innerHTML = M.map(() => `<circle r="${R}" fill="url(#${bk})" stroke="#fff" stroke-width=".7"/>`).join(''); bBuka.disabled = terbuka; if(DIAM && terbuka) for(let i = 0; i < LAMA * 60; i++) langkah(1 / 60); lukis(); gerak();
    }
    function langkah(dt){
      const kanan = buka ? X1 - R : T - R - 2;
      for(const m of M){ let a = 0, b = 0; m.x += m.p * dt; m.y += m.q * dt; if(m.x < X0 + R){ m.x = X0 + R; a = 1; } else if(m.x > kanan){ m.x = kanan; a = -1; } if(m.y < Y0 + R){ m.y = Y0 + R; b = 1; } else if(m.y > Y1 - R){ m.y = Y1 - R; b = -1; }
        if(a || b){ const u = Math.atan2(b, a) + Math.asin(acak(-1, 1)); m.p = m.v * Math.cos(u); m.q = m.v * Math.sin(u); } }   // dinding memantulkan ke arah acak
      if(!buka) return; t += dt; const n = kiri(); if(n < M.length) pernahKanan = true; else if(pernahKanan){ pernahKanan = false; pulang++; bintang.push(t); } if(t - riwayat[riwayat.length - 1][0] > .08) riwayat.push([t, n / M.length]); while(riwayat.length > 2 && riwayat[1][0] < t - LAMA) riwayat.shift(); bintang = bintang.filter(b => b > t - LAMA);
    }
    function lukis(){
      const n = M.length, a = kiri(), C = butir.children, awal = Math.max(0, t - LAMA); M.forEach((m, i) => { C[i].setAttribute('cx', r1(m.x)); C[i].setAttribute('cy', r1(m.y)); });
      depan.innerHTML = (buka ? `<path d="M${T} ${Y0}v9M${T} ${Y1}v-9" stroke="var(--ink)" stroke-width="4"/>` : `<path d="M${T} ${Y0}V${Y1}" stroke="var(--ink)" stroke-width="5"/>`) + kecil(92, Y1 + 18, `kiri: <tspan style="fill:var(--ink);font-weight:700">${a}</tspan>`) + kecil(268, Y1 + 18, `kanan: <tspan style="fill:var(--ink);font-weight:700">${n - a}</tspan>`);
      const L = riwayat.map(([w, q]) => [fx(Math.max(0, w - awal)), fy(q)]); if(buka) L.push([fx(t - awal), fy(a / n)]);
      grafik.innerHTML = kecil(66, 162, 'Banyak molekul di kiri', 'start', 'var(--ink)') + [[1, 'semua'], [.5, 'setengah'], [0, 'kosong']].map(([q, w]) => `<path d="M66 ${fy(q)}H352" stroke="var(--line-2)" stroke-width="1.5" ${q ? 'stroke-dasharray="4 4"' : ''}/>` + kecil(60, fy(q) + 4.5, w, 'end')).join('') + jejak(L, D) + bintang.map(b => `<circle cx="${r1(fx(b - awal))}" cy="${fy(1)}" r="5.5" fill="${J}" stroke="var(--surface)" stroke-width="2"/>`).join('');
      const rata = buka && t > 1.5 && Math.abs(a / n - .5) < .16, baru = !buka ? 'tutup' : pulang ? 'pulang' + pulang : t > 4 ? 'lama' : rata || status === 'rata' ? 'rata' : 'sebar'; if(baru === status) return; status = baru;
      kata(!buka ? `${n} molekul ada di kiri, sisi kanan kosong. Buka sekatnya.` : pulang ? `Semuanya kebetulan ada di kiri lagi, sudah ${pulang} kali. Dengan ${n} molekul, itu terjadi kira-kira setiap ${tunggu(n)}.` : t > 4 ? n < 6 ? `Belum kembali semua. Dengan ${n} molekul, tunggu saja: itu terjadi kira-kira setiap ${tunggu(n)}.` : `Tidak ada yang melarang semuanya kembali ke kiri. Tetapi dengan ${n} molekul, kamu harus menunggu kira-kira ${tunggu(n)}.` : 'Setiap molekul bergerak acak, tanpa tujuan. Lihat grafik banyaknya di kiri.', pulang ? 'ok' : '');
      lapor(isi, {n, merata: buka && n >= 10 && (rata || t > 4), pulang, sabar: buka && n >= 40 && t > 4});
    }
    function detak(w){ if(!jalan) return; const dt = Math.min(.05, (w - lalu) / 1000 || 0); lalu = w; for(let i = 0; i < 2; i++) langkah(dt / 2); lukis(); requestAnimationFrame(detak); }
    function gerak(){ if(DIAM || !tampak || jalan) return; jalan = true; lalu = performance.now(); requestAnimationFrame(detak); }
    if(!DIAM) new IntersectionObserver(e => { tampak = e[0].isIntersecting; if(tampak) gerak(); else jalan = false; }).observe(s);
    mulai(false);
  });
  misi('acak', {merata: k => k.merata, pulang: k => k.pulang > 0, sabar: k => k.sabar});

  /* ---------- 14b. entropi dua benda ---------- */
  buat('entropi', isi => {
    const s = bidang(isi, 236, 'Dua benda dengan suhu berbeda dan panah kalor di antaranya. Di bawahnya batang perubahan entropi benda kiri, benda kanan, dan totalnya'), g = Alat.svg('g', {}, s), k = kendali(isi), Q = 6000, A = geser(k, 'Suhu benda kiri', [200, 600, 50, 500], v => v + ' K', segar), B = geser(k, 'Suhu benda kanan', [200, 600, 50, 300], v => v + ' K', segar), arah = segmen(isi, 'Kalor 6.000 J mengalir', ['ke kanan', 'ke kiri'], i => { balik = i; segar(); }), kata = kabar(isi); let balik = 0;
    const kotak = (x, T, nama) => `<rect x="${x}" y="22" width="104" height="72" rx="12" fill="${warnaSuhu(T, 200, 600)}" stroke="#0002" stroke-width="2"/><text x="${x + 52}" y="66" font-size="20" font-weight="800" text-anchor="middle" fill="#fff">${T}\u00a0K</text>` + kecil(x + 52, 14, nama);
    function segar(){
      if(!arah) return; const dari = balik ? B.v : A.v, ke = balik ? A.v : B.v, a = (balik ? 1 : -1) * Q / A.v, b = (balik ? -1 : 1) * Q / B.v, S = a + b, nol = Math.abs(S) < 1e-9, mustahil = S < -1e-9, x = 206, m = 3.6, y = i => 112 + 42 * i;
      const batang = (i, v, nama, w) => kecil(6, y(i) + 20, nama, 'start', 'var(--ink)') + (Math.abs(v) < 1e-9 ? '' : `<rect x="${r1(v < 0 ? x + m * v : x)}" y="${y(i) + 4}" width="${r1(m * Math.abs(v))}" height="24" rx="4" fill="${w}"/>`) + teks(v < 0 ? x + m * v - 7 : x + m * Math.max(v, 0) + 7, y(i) + 21, (v < -1e-9 ? '−' : v > 1e-9 ? '+' : '') + desimal(Math.abs(v), 1), `style="font-size:15px;text-anchor:${v < 0 ? 'end' : 'start'}"`);
      g.innerHTML = kotak(6, A.v, 'benda kiri') + kotak(250, B.v, 'benda kanan') + Alat.panahTepi(balik ? 242 : 118, 66, balik ? 118 : 242, 66, J, 12) + teks(180, 40, '6.000\u00a0J', `style="fill:${J}"`) + (mustahil ? `<g stroke="${BURUK}" stroke-width="7" stroke-linecap="round"><path d="M167 53L193 79M193 53L167 79"/></g>` : '')
        + `<path d="M${x} 108V232" stroke="var(--ink)" stroke-width="1.8"/>` + batang(0, a, 'kiri', a < 0 ? SAMAR : U) + batang(1, b, 'kanan', b < 0 ? SAMAR : U) + `<path d="M6 194.5H354" stroke="var(--line-2)" stroke-width="1.5"/>` + batang(2, S, 'total (J/K)', mustahil ? BURUK : H);
      kata(nol ? 'Suhunya sama, jadi entropi totalnya tetap. Kalor bisa mengalir ke dua arah: prosesnya reversibel.' : mustahil ? `Kalor dari ${dari} K ke ${ke} K membuat entropi total berkurang. Ini tidak pernah terjadi dengan sendirinya.` : `Benda yang lebih dingin mendapat entropi lebih banyak daripada yang hilang dari benda panas. Totalnya bertambah, jadi ini bisa terjadi sendiri.`, nol ? '' : mustahil ? 'no' : 'ok');
      lapor(isi, {S, nol, mustahil, dari, ke});
    }
    arah(0); segar();
  });
  misi('entropi', {mustahil: k => k.mustahil, nol: k => k.nol, besar: k => Math.abs(k.S - 20) < 1e-6});

  /* ---------- 15. siklus Carnot ---------- */
  buat('carnot', isi => {
    const s = bidang(isi, 246, 'Silinder bertorak yang bergantian menyentuh tempat panas, dibungkus busa, dan menyentuh tempat dingin. Di sampingnya grafik tekanan terhadap volume dengan siklus Carnot'), kiri = Alat.svg('g', {}, s), kanan = Alat.svg('g', {}, s), kc = id(); let u = 0, henti = () => {}, pernah = false, tahap = -1; const dicoba = new Set();
    const jalan = (a, b) => { henti(); henti = gerakkan((b - a) * 1.3, t => { u = a + t / 1.3; lukis(); cerita(); }, () => { u = b; pernah = pernah || b === 4; selesai(); }); };
    tombol(isi, ['▶ Satu langkah', () => { const a = u >= 4 ? 0 : Math.floor(u + 1e-6); jalan(a, a + 1); }], ['▶ Satu siklus', () => jalan(0, 4)]);
    const k = kendali(isi), ubah = () => { henti(); u = pernah ? 4 : 0; selesai(); }, A = geser(k, 'Suhu tempat panas', [400, 700, 20, 500], v => v + ' K', ubah), B = geser(k, 'Suhu tempat dingin', [200, 360, 20, 300], v => v + ' K', ubah), bawah = Alat.svg('g', {}, bidang(isi, 54, 'Batang kalor: 1.000 joule kalor masuk terbagi menjadi usaha dan kalor yang dibuang')), kata = kabar(isi), X = 14, Y = 56, S = .62, Q = 1000, M = 9.6;
    // bentuk siklusnya diskalakan supaya selalu memenuhi grafik; suhunya mengikuti penggeser
    function bentuk(){ const Th = A.v, Tc = B.v, f = (Th / Tc) ** 1.5, b = M / f, a = b / 2.1, P = (V, T) => T / V, titik = [[a, Th], [b, Th], [M, Tc], [M / 2.1, Tc]], q = P(...titik[0]); const jalur = [0, 1, 2, 3].map(i => { const [v0, t0] = titik[i], v1 = titik[(i + 1) % 4][0]; return c => { const V = v0 * (v1 / v0) ** c, T = i % 2 ? t0 * (v0 / V) ** (2 / 3) : t0; return [V, T, P(V, T) / q]; }; }); return {Th, Tc, jalur, titik, eta: 1 - Tc / Th, q}; }
    const fx = V => 138 + 20.5 * V, fy = p => 212 - 166 * p, busa = (x, y) => `<path d="M${r1(x - 9)} ${r1(y + 14 * S)}V${r1(y + 205 * S)}H${r1(x + 140 * S + 9)}V${r1(y + 14 * S)}H${r1(x + 140 * S - 5)}V${r1(y + 188 * S)}H${r1(x + 5)}V${r1(y + 14 * S)}Z" fill="#e9d9b8" stroke="#b79f6c" stroke-width="1.6"/>` + rentang(0, 8, 8).map(i => `<circle cx="${r1(x - 2)}" cy="${r1(y + (30 + 19 * i) * S)}" r="1.8" fill="#cdb684"/><circle cx="${r1(x + 140 * S + 2)}" cy="${r1(y + (38 + 19 * i) * S)}" r="1.8" fill="#cdb684"/>`).join('');
    function lukis(){
      const c = bentuk(), {Th, Tc, jalur, titik, eta, q} = c, n = Math.min(3, Math.floor(u)), [V, T, p] = u >= 4 ? jalur[0](0) : jalur[n](u - n), panas = u < 1 || u >= 4, dingin = u >= 2 && u < 3, y = Y + 128;
      kiri.innerHTML = `<rect x="${X}" y="${y}" width="${r1(140 * S)}" height="36" rx="8" fill="${panas ? warnaSuhu(Th, 200, 700) : dingin ? warnaSuhu(Tc, 200, 700) : 'var(--surface-2)'}" stroke="${panas || dingin ? '#0003' : 'var(--line-2)'}" stroke-width="2"/><text x="${r1(X + 70 * S)}" y="${y + 24}" font-size="15" font-weight="800" text-anchor="middle" fill="${panas || dingin ? '#fff' : 'var(--ink)'}">${panas ? Th + '\u00a0K' : dingin ? Tc + '\u00a0K' : 'dibungkus'}</text>`
        + silinder(X, Y, S, .95 * V, {gas: warnaSuhu(T, 200, 700), pekat: .42, kaca: kc}) + (panas || dingin ? '' : busa(X, Y)) + (u > 0 && u < 1 ? Alat.panahTepi(X + 70 * S, y + 4, X + 70 * S, y - 24, J, 9) : dingin && u > 2 ? Alat.panahTepi(X + 70 * S, y - 26, X + 70 * S, y + 3, J, 9) : '') + teks(X + 70 * S, 16, `gas: ${Math.round(T)}\u00a0K`, 'style="font-size:15px"');
      const kurva = i => rentang(0, 1, 24).map(jalur[i]).map(([V, , p]) => [fx(V), fy(p)]), isoterm = (T, w) => jejak(rentang(T === Th ? titik[0][0] * .92 : titik[3][0] * .72, 10.4, 40).map(V => [fx(V), fy(T / V / q)]).filter(q => q[1] > 40), w, 'stroke-dasharray="3 5" opacity=".55" stroke-width="1.6"'), W4 = [J, SAMAR, J, SAMAR], L = [0, 1, 2, 3].map(kurva);
      kanan.innerHTML = isoterm(Th, J) + isoterm(Tc, D) + `<path d="M${L.flat().map(([x, y]) => r1(x) + ' ' + r1(y)).join('L')}Z" fill="${D}" fill-opacity="${u >= 4 ? .26 : .07}"/>` + L.map((P, i) => { const m = jepit(u - i, 0, 1), k = Math.round(24 * m); return jejak(P, 'var(--line-2)', 'stroke-width="2"') + (k ? jejak(P.slice(0, k + 1), W4[i], i === 2 ? 'opacity=".6"' : '') : ''); }).join('') + sumbu({x0: 134, y0: 212, x1: 354, y1: 14, fx, fy, ny: 'tekanan'}) + kecil(354, 230, 'volume', 'end', 'var(--ink)')
        + titik.map(([V, T], i) => { const x = fx(V), y = fy(T / V / q), d = [[9, 1], [10, -6], [6, -9], [-9, 15]][i]; return `<circle cx="${r1(x)}" cy="${r1(y)}" r="3" fill="var(--ink)"/>` + kecil(x + d[0], y + d[1], 'abcd'[i], i === 3 ? 'middle' : 'start', 'var(--ink)'); }).join('') + `<circle cx="${r1(fx(V))}" cy="${r1(fy(p))}" r="6.5" fill="${warnaSuhu(T, 200, 700)}" stroke="var(--ink)" stroke-width="2"/>`;
      const Qi = Q * jepit(u, 0, 1), Qo = Q * (1 - eta) * jepit(u - 2, 0, 1), W = Q * eta, m = .348, isiTeks = (x, y, t, w = '#fff', a = 'start') => `<text x="${r1(x)}" y="${y}" font-size="13" font-weight="700" fill="${w}" text-anchor="${a}">${t}</text>`;
      bawah.innerHTML = `<rect x="6" y="2" width="348" height="22" rx="4" fill="var(--surface-2)"/><rect x="6" y="28" width="348" height="22" rx="4" fill="var(--surface-2)"/><rect x="6" y="2" width="${r1(Qi * m)}" height="22" rx="4" fill="${J}"/>` + (Qi > 480 ? isiTeks(14, 18, `kalor masuk ${tulis(Math.round(Qi))}\u00a0J`) : '') + `<rect x="${r1(354 - Qo * m)}" y="28" width="${r1(Qo * m)}" height="22" rx="4" fill="${J}" fill-opacity=".42"/>` + (Qo > 330 ? isiTeks(346, 44, `dibuang ${tulis(Math.round(Qo))}\u00a0J`, 'var(--ink)', 'end') : u >= 4 ? isiTeks(346, 44, `${tulis(Math.round(Qo))}\u00a0J`, 'var(--ink)', 'end') : '') + (u >= 4 ? `<rect x="6" y="28" width="${r1(W * m)}" height="22" rx="4" fill="${D}"/>` + (W > 240 ? isiTeks(6 + W * m / 2, 44, `usaha ${tulis(Math.round(W))}\u00a0J`, '#fff', 'middle') : isiTeks(12 + W * m, 44, `usaha ${tulis(Math.round(W))}\u00a0J`, 'var(--ink)')) : '');
      return c;
    }
    function cerita(){
      const n = u >= 4 ? 5 : Math.ceil(u - 1e-6); if(n === tahap && n > 0 && n < 5) return; tahap = n; const Th = A.v, Tc = B.v, e = 1 - Tc / Th;
      kata([`Gas bersuhu ${Th} K siap di atas tempat panas. Jalankan siklusnya.`, `<b>a ke b, isotermal.</b> Kalor masuk dan gas mengembang. Suhunya tetap ${Th} K.`, `<b>b ke c, adiabatik.</b> Gas dibungkus busa dan terus mengembang. Suhunya turun sampai ${Tc} K.`, `<b>c ke d, isotermal.</b> Gas ditekan dan kalornya dibuang. Suhunya tetap ${Tc} K.`, `<b>d ke a, adiabatik.</b> Gas dibungkus lagi dan ditekan sampai suhunya kembali ${Th} K.`, `Di antara ${Th} K dan ${Tc} K, efisiensi terbesar yang mungkin adalah ${desimal(e * 100, 0)}%. Sisanya harus dibuang.`][n], n === 5 ? 'ok' : '');
    }
    function selesai(){ const {Th, Tc, eta} = lukis(); cerita(); if(u >= 4) dicoba.add(Th + '/' + Tc); lapor(isi, {putar: u >= 4, eta, banding: dicoba.has('700/300') && dicoba.has('600/200')}); }
    selesai();
  });
  misi('carnot', {putar: k => k.putar, setengah: k => k.putar && Math.abs(k.eta - .5) < 1e-9, banding: k => k.banding});


  /* ---------- 16. kulkas yang dibelah ---------- */
  buat('kulkas', isi => {
    const X0 = 84, Y0 = 62, px = (x, z) => [X0 + 10 * (x + 7.4), Y0 + 10 * (17.6 - z)], bk = id(), bl = id(), s = bidang(isi, 254, 'Kulkas yang dibelah di dalam dapur. Bulatan jingga adalah kalor: sebagian di dalam kulkas, sebagian di dapur. Setiap siklus, pipa memindahkan empat bulatan dari dalam ke dapur dengan tambahan satu bulatan energi listrik'), latar = Alat.svg('g', {}, s), diam = Alat.svg('g', {}, s), gerak = Alat.svg('g', {}, s), tulisan = Alat.svg('g', {}, s);
    const [bJalan, bPintu, bUlang] = tombol(isi, ['▶ Satu siklus', () => siklus()], ['Buka pintu', () => pintu()], ['↺', () => ulang()]), bawah = Alat.svg('g', {transform: 'translate(0 8)'}, bidang(isi, 104, 'Kotak energi pada satu siklus: 200 joule dari dalam kulkas dan 50 joule listrik menjadi 250 joule yang dilepas ke dapur')), kata = kabar(isi);
    bUlang.setAttribute('aria-label', 'Ulangi dari awal'); bUlang.title = 'Ulangi dari awal'; let dalam, dapur, buka = false, putar = 0, terbuka = 0, sibuk = false, henti = () => {}; const AWAL = 14, PENUH = 16;
    // letak bulatan: 16 di dalam kulkas, sisanya di kiri dan kanan kulkas; urutannya diacak supaya terisi merata
    const susun = (n, k) => Array.from({length: n}, (_, i) => (i * k) % n), goyang = i => [3.4 * Math.sin(i * 2.7), 3.4 * Math.cos(i * 4.1)], T = (P, k) => susun(P.length, k).map(i => { const [a, b] = goyang(i); return [P[i][0] + a, P[i][1] + b]; });
    const DALAM = T([0, 1, 2, 3].flatMap(i => [0, 1, 2, 3].map(j => [171 + 18.5 * j, 106 + 30 * i])), 7), kisi = (x, n, m) => Array.from({length: n * m}, (_, i) => [x + 17 * (i % n), 72 + 19.5 * Math.floor(i / n)]), KIRI = T(kisi(20, 4, 8), 13), KANAN = T(kisi(289, 4, 7), 9), DAPUR = Array.from({length: 60}, (_, i) => i % 2 ? KANAN[(i - 1) / 2] : KIRI[i / 2]).filter(Boolean);
    const dingin = [[7.4, 15.0], [7.75, 13.6], [7.75, 5], [7.6, 3.4], [7.3, 1.6]].map(p => px(...p)), panas = [[7.3, 1.6], [9.6, 1.5], [10.9, 1.9]].concat([0, 1, 2, 3, 4, 5].flatMap(i => [[10.9, 2.7 + 2.05 * i], [9.6, 2.7 + 2.05 * i], [9.6, 3.72 + 2.05 * i], [10.9, 3.72 + 2.05 * i]])).map(p => px(...p)), kabel = [[345, 222], [318, 240], [276, 240], px(7.3, 1.6)], atas = [[268, 53], [120, 53]];
    const bulat = ([x, y], w = bk) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="5.6" fill="url(#${w})" stroke="#fff" stroke-width=".9"/>`, halus = t => t * t * (3 - 2 * t);
    const ikut = (P, t) => { const d = P.slice(1).map((p, i) => Math.hypot(p[0] - P[i][0], p[1] - P[i][1])); let l = halus(jepit(t, 0, 1)) * d.reduce((a, b) => a + b, 0), i = 0; while(i < d.length - 1 && l > d[i]) l -= d[i++]; const q = d[i] ? jepit(l / d[i], 0, 1) : 1; return [P[i][0] + (P[i + 1][0] - P[i][0]) * q, P[i][1] + (P[i + 1][1] - P[i][1]) * q]; };
    const keDapur = (a, b) => b[0] < 160 ? [a, ...atas, b] : [a, b], keDalam = (a, b) => a[0] > 160 ? [a, ...atas, [132, b[1]], b] : [a, [Math.max(a[0], 100), b[1]], b];
    latar.innerHTML = `<defs>${bolaIsi(bk, '#ffd9a0', '#df6c0c')}${bolaIsi(bl, '#a9c8ff', '#1f55c9')}</defs><rect x="4" y="4" width="352" height="246" rx="10" fill="var(--surface-2)" stroke="var(--line-2)" stroke-width="2"/><rect x="4" y="4" width="352" height="246" rx="10" fill="${J}"/><path d="M5 244.5H355" stroke="var(--line-2)" stroke-width="3"/><path d="M${kabel.map(p => p.map(r1).join(' ')).join('L')}" fill="none" stroke="#4b5563" stroke-width="3" stroke-linejoin="round"/><rect x="335" y="210" width="19" height="24" rx="4" fill="#f4f6f8" stroke="#8a93a3" stroke-width="1.5"/><circle cx="341.5" cy="222" r="1.8" fill="#4b5563"/><circle cx="347.5" cy="222" r="1.8" fill="#4b5563"/><g></g>`;
    const panasnya = latar.children[2], tempat = latar.lastElementChild; let pasang = null;
    const suhu = () => 28 - 2 * (PENUH - dalam), tanda = v => (v > 0 ? '+' : v < 0 ? '−' : '') + tulis(Math.abs(v)) + '\u00a0J';
    function lukis(nd = dalam, np = dapur, isiGerak = '', f = 0){
      if(pasang !== buka){ pasang = buka; tempat.innerHTML = gambar(buka ? 'kulkas-buka' : 'kulkas-tutup', X0, Y0, 190, 182); }
      panasnya.setAttribute('fill-opacity', r1(100 * jepit(.02 + .014 * (dapur - AWAL), .02, .3)) / 100); const L = DALAM.slice(0, nd).concat(DAPUR.slice(0, np));
      diam.innerHTML = [0, 1, 2].map(j => `<g>${DIAM ? '' : `<animateTransform attributeName="transform" type="translate" values="${['0 0;2.4 -1.6;-1.4 1.8;0 0', '0 0;-2 -1.8;1.8 1.2;0 0', '0 0;1.2 2.2;-2.2 -1;0 0'][j]}" dur="${2.6 + .5 * j}s" repeatCount="indefinite"/>`}${L.filter((_, i) => i % 3 === j).map(p => bulat(p)).join('')}</g>`).join(''); gerak.innerHTML = isiGerak;
      tulisan.innerHTML = kecil(14, 23, 'dapur', 'start') + teks(14, 42, tanda(50 * (dapur - AWAL)), 'style="font-size:16px;text-anchor:start"') + kecil(203, 23, `isi kulkas ${suhu()}\u00a0°C`) + teks(203, 42, tanda(-50 * (PENUH - dalam)), 'style="font-size:16px"');
      const kotak = (i, y, w, a) => `<rect x="${6 + 70 * i}" y="${y}" width="66" height="20" rx="4" fill="${a > .5 ? w : 'var(--surface-2)'}" ${w === J && y < 40 && a > .5 ? 'fill-opacity=".5"' : ''}/>`, q = f || (putar ? 1 : 0);
      bawah.innerHTML = kecil(6, 13, 'masuk: 200\u00a0J dari dalam + 50\u00a0J listrik', 'start', 'var(--ink)') + [0, 1, 2, 3].map(i => kotak(i, 20, J, q > .1 + .06 * i ? 1 : 0)).join('') + kotak(4, 20, D, q > .5 ? 1 : 0) + kecil(6, 63, 'keluar: 250\u00a0J ke dapur', 'start', 'var(--ink)') + [0, 1, 2, 3, 4].map(i => kotak(i, 70, J, q > .72 + .05 * i ? 1 : 0)).join('');
      bJalan.disabled = sibuk || (!buka && dalam <= 4) || dapur > 52; bPintu.disabled = sibuk; bPintu.textContent = buka ? 'Tutup pintu' : 'Buka pintu';
    }
    const lapisan = () => lapor(isi, {T: suhu(), buka, putar, terbuka, dapur: 50 * (dapur - AWAL)});
    function siklus(){
      const a = dalam, b = dapur, ambil = [0, 1, 2, 3].map(i => DALAM[a - 4 + i]), masuk = buka ? [0, 1, 2, 3].map(i => DAPUR[b - 4 + i]) : [], lepas = [0, 1, 2, 3, 4].map(i => DAPUR[b - masuk.length + i]); const lama = [4.6, 3.2][putar] || 2.1; let babak = -1; sibuk = true; henti();
      henti = gerakkan(lama, t => {
        const p = t / lama, w = (a, b) => jepit((p - a) / (b - a), 0, 1), tahap = p < .36 ? 0 : p < .6 ? 1 : 2;
        const kiri = ambil.map((P, i) => w(.03 * i, .52 + .02 * i) >= 1 ? '' : bulat(ikut([P, px(1.6 + 1.5 * i, 14.7), ...dingin], w(.03 * i, .52 + .02 * i)))), listrik = w(.3, .55) > 0 && w(.3, .55) < 1 ? bulat(ikut(kabel, w(.3, .55)), bl) : '';
        const luar = lepas.map((P, i) => { const u = w(.56 + .03 * i, .9 + .025 * i), r = panas.slice(0, 7 + 4 * i); return u > 0 ? bulat(ikut([...r, ...keDapur(r[r.length - 1], P).slice(1)], u)) : ''; }), balik = masuk.map((P, i) => bulat(ikut(keDalam(P, DALAM[a - 4 + i]), w(.12 + .05 * i, .6 + .06 * i))));
        lukis(a - 4, b - masuk.length, kiri.join('') + listrik + balik.join('') + luar.join(''), p);
        if(tahap !== babak){ babak = tahap; kata(['Cairan dingin di pipa biru menyerap 200 J dari dalam kulkas.', 'Kompresor menekannya dengan 50 J listrik. Suhunya naik sampai lebih panas daripada dapur.', 'Pipa panas di punggung kulkas melepas semuanya ke dapur.'][tahap]); }
      }, () => { sibuk = false; putar++; if(buka) terbuka++; dalam = buka ? a : a - 4; dapur = b - masuk.length + 5; lukis(); kata(buka ? `Yang diambil 200 J, yang dilepas 250 J, dan keduanya di dapur yang sama. Setiap siklus, dapur bertambah 50 J.` : dalam <= 4 ? 'Isi kulkas sudah 4 °C, jadi kompresornya berhenti. Sekarang coba buka pintunya.' : 'Isi kulkas berkurang 200 J, tetapi dapur bertambah 250 J. Selisihnya dari listrik.', 'ok'); lapisan(); });
    }
    function pintu(){
      if(buka){ buka = false; lukis(); kata('Pintunya tertutup. Kalor dapur tidak bisa masuk lagi.'); return lapisan(); }
      buka = true; const m = PENUH - dalam, a = dalam, b = dapur; if(!m){ lukis(); kata('Pintunya terbuka: kalor dapur bebas masuk. Jalankan mesinnya.'); return lapisan(); }
      sibuk = true; henti(); kata('Udara dapur yang hangat masuk lewat pintu.');
      henti = gerakkan(2, t => lukis(a, b - m, Array.from({length: m}, (_, i) => bulat(ikut(keDalam(DAPUR[b - m + i], DALAM[a + i]), jepit((t / 2 - .02 * i) / .74, 0, 1)))).join('')), () => { sibuk = false; dalam = PENUH; dapur = b - m; lukis(); kata(`Isi kulkas hangat lagi. Yang tersisa di dapur hanya energi dari listrik: ${tanda(50 * (dapur - AWAL))}.`); lapisan(); });
    }
    function ulang(){ henti(); dalam = PENUH; dapur = AWAL; buka = false; putar = terbuka = 0; sibuk = false; lukis(); kata('Isi kulkas masih sehangat dapur, 28 °C. Setiap bulatan jingga mewakili 50 J kalor.'); lapisan(); }
    ulang();
  });
  misi('kulkas', {dingin: k => !k.buka && k.T === 4, buka: k => k.terbuka >= 3, tepat: k => k.buka && k.dapur === 400});

  /* ---------- 16b. AC dan pompa kalor: mesin yang sama ---------- */
  /* pemandangannya terang di kedua tema, jadi tulisan dan panahnya selalu memakai warna tema terang */
  buat('pompa', isi => {
    const s = bidang(isi, 214, 'Rumah yang dibelah. Di dinding kamar ada unit dalam, di halaman ada unit luar. Panah menunjukkan arah kalor dipindahkan'), udara = Alat.svg('g', {}, s), salju = Alat.svg('g', {}, s), rumah = Alat.svg('g', {}, s), depan = Alat.svg('g', {style: '--ink:#0a0f2c;--surface:#fff;--w-d:#2447f9;--w-j:#d98200'}, s), k = kendali(isi), potong = id();
    const A = geser(k, 'Suhu kamar', [16, 28, 1, 20], v => v + ' °C', segar), B = geser(k, 'Suhu di luar', [-10, 40, 1, 35], v => tulis(v) + ' °C', segar), bawah = Alat.svg('g', {}, bidang(isi, 54, 'Batang energi: 100 joule listrik dibanding kalor yang dipindahkan mesin ideal')), kata = kabar(isi), dicoba = new Set(), Y = 8;
    const WARNA = [[-10, '#9cc4f2'], [8, '#cfe5f7'], [22, '#eaf4ee'], [30, '#ffe7ba'], [40, '#ffb978']], langit = t => { let i = 0; while(i < WARNA.length - 2 && t > WARNA[i + 1][0]) i++; return baur(WARNA[i][1], WARNA[i + 1][1], jepit((t - WARNA[i][0]) / (WARNA[i + 1][0] - WARNA[i][0]), 0, 1)); };
    salju.innerHTML = `<defs><clipPath id="${potong}"><rect x="4" y="4" width="352" height="190" rx="10"/></clipPath></defs><g clip-path="url(#${potong})"><g>${Array.from({length: 46}, (_, i) => `<circle cx="${r1((i * 83.7) % 356 + 2)}" cy="${r1((i * 47.3) % 190 - 190)}" r="${1.6 + i % 3 * .6}" fill="#fff"/><circle cx="${r1((i * 83.7) % 356 + 2)}" cy="${r1((i * 47.3) % 190)}" r="${1.6 + i % 3 * .6}" fill="#fff"/>`).join('')}${DIAM ? '' : '<animateTransform attributeName="transform" type="translate" from="0 0" to="0 190" dur="9s" repeatCount="indefinite"/>'}</g></g>`;
    function segar(){
      const a = A.v, b = B.v, Tk = a + 273, To = b + 273, d = Math.abs(a - b), ac = b > a, Tc = Math.min(Tk, To), Th = Math.max(Tk, To), cop = d ? (ac ? Tc : Th) / d : Infinity, W = 100, ambil = d ? W * Tc / d : 0, lepas = d ? W * Th / d : 0, bulat = v => tulis(Math.round(v / (v >= 1000 ? 10 : 1)) * (v >= 1000 ? 10 : 1));
      udara.innerHTML = `<rect x="4" y="4" width="352" height="196" rx="10" fill="${langit(b)}"/>` + (b >= 26 ? `<g transform="translate(326 34)"><circle r="13" fill="#ffc93c"/>${rentang(0, 7, 7).map(i => `<path d="M0 -17V-22" transform="rotate(${45 * i})" stroke="#ffc93c" stroke-width="3.4" stroke-linecap="round"/>`).join('')}</g>` : '');
      salju.style.display = b <= 0 ? '' : 'none';
      rumah.innerHTML = `<rect x="23" y="70" width="203" height="120" fill="${langit(a)}"/>` + gambar('rumah-ac', 0, Y, 360, 200) + (b <= 0 ? '<path d="M8 65L124 20.5L240 65" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><path d="M4 191.5H20M233 191.5H356" stroke="#fff" stroke-width="7" stroke-linecap="round"/>' : '');
      const tebal = 7 + 9 * jepit(Math.log10(Math.max(cop, 5) / 5) / 1.3, 0, 1), [x0, x1] = ac ? [128, 290] : [290, 128];
      depan.innerHTML = teks(60, 100, `${tulis(a)}\u00a0°C`, 'style="font-size:19px"') + teks(b >= 26 ? 276 : 300, 42, `${tulis(b)}\u00a0°C`, 'style="font-size:19px"') + (d ? Alat.panahTepi(x0, 118, x1, 118, J, tebal) + kecil(150, 102, ac ? 'diambil' : 'dilepas', 'middle', 'var(--ink)') + kecil(300, 102, ac ? 'dilepas' : 'diambil', 'middle', 'var(--ink)') + Alat.panahTepi(350, 166, 304, 166, D, 7) + kecil(352, 186, 'listrik', 'end', D) : '');
      const m = .035, cari = ac ? ambil : lepas, p = Math.min(348, cari * m), isiTeks = (x, y, t, w = '#fff', c = 'start') => `<text x="${r1(x)}" y="${y}" font-size="13" font-weight="700" fill="${w}" text-anchor="${c}">${t}</text>`, nama = `${ac ? 'dari' : 'ke'} kamar ${d < 3 ? 'lebih dari 9.000' : bulat(cari)}\u00a0J`;
      bawah.innerHTML = `<rect x="6" y="2" width="${100 * m}" height="22" rx="3" fill="${D}"/>` + isiTeks(22, 18, 'listrik 100\u00a0J', 'var(--ink)') + (d ? `<rect x="6" y="28" width="${r1(p)}" height="22" rx="4" fill="${J}"/>` + (p > 145 ? isiTeks(14, 44, nama) : isiTeks(6 + p + 6, 44, nama, 'var(--ink)')) : '');
      kata(!d ? 'Suhunya sama, jadi tidak ada kalor yang perlu dipompa.' : `${ac ? 'Di luar lebih panas. Mesinnya menjadi <b>AC</b>: kalor diambil dari kamar' : 'Di luar lebih dingin. Mesinnya menjadi <b>pompa kalor</b>: kalor diambil dari udara luar'} lalu dilepas ke ${ac ? 'luar' : 'kamar'}. COP idealnya ${d < 3 ? 'lebih dari 90' : desimal(cop, 1)}.`);
      if(b === 35) dicoba.add(a); lapor(isi, {mode: d ? ac ? 'ac' : 'pompa' : 'diam', cari, d, banding: dicoba.has(16) && dicoba.has(25)});
    }
    segar();
  });
  misi('pompa', {hangat: k => k.mode === 'pompa', banding: k => k.banding, besar: k => k.d > 0 && k.cari > 5000});
})();
