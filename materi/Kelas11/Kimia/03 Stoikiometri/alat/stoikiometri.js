/* Alat bab Stoikiometri. Bendanya render Blender, adegannya di contoh/blender/adegan_k11_stoikiometri.py.
   Warna atom sama dengan bab Kimia lain: H putih, C abu gelap, O merah, N biru, Cl hijau, S kuning, Na ungu.
   Warna lain: jingga yang diketahui dan yang tersisa, biru hasil hitungan, hijau hasil reaksi, ungu mol. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, panahTepi} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', TINTA = 'var(--ink)', AIR = '#4fa6d8';
  const r1 = v => +v.toFixed(1), batas = (v, a, b) => Math.max(a, Math.min(b, v)), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); }, kira = (v, maks = 2) => Math.abs(v - +v.toFixed(maks)) < 1e-9 ? '=' : '≈', sama = (a, b, beda = 1e-6) => Math.abs(a - b) < beda;
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle', w = SAMAR) => teks(x, y, t, warna(w, `font-size:13px;font-weight:600;text-anchor:${a}`));
  // angka dan satuannya, juga hitungan pendek, pindah baris bersama-sama
  const rapat = t => t.replace(/ ([=≈+−×÷:]) /g, '\u00a0$1\u00a0').replace(/(\d) (°C|mol|kg|g|mL|L|M|atm|kue|molekul|butir|kali|jam|hari|orang|persen)(?![\wÀ-ÿ])/g, '$1\u00a0$2');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = (isi, berpasangan) => { const k = el('<div class="geser"></div>'); if(berpasangan) k.style.gridTemplateColumns = 'repeat(auto-fit,minmax(min(100%,250px),1fr))'; isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el(`<div class="deret">${T.map(([t, , utama]) => `<button type="button" class="btn sm${utama ? ' primary' : ''}">${t}</button>`).join('')}</div>`); isi.appendChild(d); T.forEach(([, fn], i) => { d.children[i].onclick = fn; }); return [...d.children]; };
  const gambar = (n, x, y, w, h, a = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  // kotak ke-k dari lembar gambar berisi beberapa kotak u × v yang berjajar
  const potong = (n, banyak, k, u, v, x, y, w, a = '') => `<svg x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(w * v / u)}" viewBox="${k * u} 0 ${u} ${v}" ${a}><image href="${GAMBAR}${n}.webp" width="${u * banyak}" height="${v}"/></svg>`;
  const panahReaksi = (x, y, p = 24, w = TINTA) => `<path d="M${x} ${y}h${p}M${x + p - 8} ${y - 7}l8 7l-8 7" fill="none" stroke="${w}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>`;

  // gerak terus-menerus selama alatnya tampak di layar. Gambar pertamanya langsung ada. Nilai baliknya: apakah sedang bergerak
  const hidup = (s, fn) => { let n = 0, awal; fn(0); if(matchMedia('(prefers-reduced-motion: reduce)').matches) return () => false; const detak = kini => { awal ??= kini; fn((kini - awal) / 1000); n = requestAnimationFrame(detak); }; new IntersectionObserver(([e]) => { cancelAnimationFrame(n); n = e.isIntersecting ? requestAnimationFrame(detak) : 0; }).observe(s); return () => n > 0; };
  // tombol pilihan yang panjang tetap satu baris di HP
  const rapikanSegmen = isi => isi.querySelectorAll('.segmen button').forEach(b => { b.style.padding = '8px 9px'; });

  /* ---------- rumus dan model molekul ---------- */
  const rumus = t => t.replace(/([A-Za-z)])(\d+)/g, '$1<sub style="font-size:max(.7em,12px);line-height:0;vertical-align:-.26em">$2</sub>'), rumusSvg = t => t.replace(/([A-Za-z)])(\d+)/g, '$1<tspan dy="4" font-size=".78em">$2</tspan><tspan dy="-4">\u200b</tspan>');
  const ATOM = {H: ['#eef1f7', 5.5, '#8a93a8'], C: ['#3a3f4a', 8.4, '#79829a'], O: ['#d9302c', 8, '#8f1d1a'], N: ['#3a62d8', 8.2, '#24409a'], S: ['#e8c22a', 10, '#9a7d0e'], Cl: ['#3fa34d', 10, '#236b2e'], Na: ['#8a55c8', 10, '#573089'], Mg: ['#9aa6b8', 9.6, '#5b6678'], Al: ['#a9b3c2', 9.6, '#667083'], Fe: ['#b8743c', 9.6, '#7a4a20'], Cu: ['#cf7a43', 9.6, '#8a4a22'], Ca: ['#7f8ea6', 11, '#4e5a70'], K: ['#7553c4', 11, '#472c86']};
  const BENTUK = {H2: [['H', -5, 0], ['H', 5, 0]], O2: [['O', -7, 0], ['O', 7, 0]], N2: [['N', -7, 0], ['N', 7, 0]], H2O: [['O', 0, -2], ['H', -8, 6], ['H', 8, 6]], CO2: [['O', -12, 0], ['O', 12, 0], ['C', 0, 0]], NH3: [['H', 0, 7], ['N', 0, -2], ['H', -9, 4], ['H', 9, 4]], CH4: [['H', -9, -6], ['H', 9, -6], ['C', 0, 0], ['H', -8, 8], ['H', 8, 8]]};
  if(!document.getElementById('kilau-atom')) document.body.insertAdjacentHTML('beforeend', '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><radialGradient id="kilau-atom" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#fff" stop-opacity=".8"/><stop offset=".42" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></radialGradient></defs></svg>');
  const atom = (a, x, y, s = 1) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(ATOM[a][1] * s)}" fill="${ATOM[a][0]}" stroke="${ATOM[a][2]}" stroke-width="${r1(1.1 * s)}"/><circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(ATOM[a][1] * s)}" fill="url(#kilau-atom)"/>`;
  const molekul = (j, x, y, s = 1, a = '') => `<g ${a}>${BENTUK[j].map(([t, u, v]) => atom(t, x + u * s, y + v * s, s)).join('')}</g>`;
  // kotak berisi molekul yang berjajar rapi; daftar = [['H2', 4], ['O2', 2]]
  const kotakMolekul = (daftar, x, y, w, h, kol = 4, tanda = '') => {
    const semua = daftar.flatMap(([j, n]) => [...Array(Math.floor(n + 1e-9)).fill([j, 1]), ...(n % 1 > 1e-9 ? [[j, .5]] : [])]), br = Math.max(1, Math.ceil(semua.length / kol)), u = w / kol, t = Math.min(40, (h - 10) / br), s = Math.min(1, t / 31, u / 35);
    return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="var(--surface-2)" ${tanda}/>` + semua.map(([j, q], i) => { const a = x + u * (i % kol + .5), b = y + h / 2 + (Math.floor(i / kol) - (br - 1) / 2) * t; return molekul(j, a, b, s, q < 1 ? 'opacity=".32"' : '') + (q < 1 ? `<circle cx="${r1(a)}" cy="${r1(b)}" r="${r1(16 * s)}" fill="none" stroke="var(--bad)" stroke-width="2" stroke-dasharray="4 3"/>` : ''); }).join('');
  };
  const persamaan = (kiri, kanan, kali = 1) => { const satu = ([z, c]) => `<span style="white-space:nowrap">${c * kali === 1 ? '' : `<span style="color:color-mix(in srgb,var(--w-j) 74%,var(--ink))">${desimal(c * kali)}</span> `}${rumus(z)}</span>`; return kiri.map(satu).join(' + ') + ' → ' + kanan.map(satu).join(' + '); };
  const barisJudul = isi => { const j = el('<div style="font:800 19px/1.45 var(--display);text-align:center;margin:12px 0 4px;min-height:28px"></div>'); isi.appendChild(j); return j; };

  /* ---------- 1. resep kue dan resep reaksi ---------- */
  buat('resep', isi => {
    const R = [['Kue pancong'], ['Air', [['H2', 2], ['O2', 1]], [['H2O', 2]]], ['Amonia', [['N2', 1], ['H2', 3]], [['NH3', 2]]]], BAHAN = [['tepung beras', 300, 'g'], ['santan', 800, 'mL'], ['kelapa parut', 400, 'g']];
    let n = 0; const pilih = segmen(isi, 'Pilih resep', R.map(r => r[0]), i => { n = i; segar(); }), judul = barisJudul(isi), s = bidang(isi, 190, 'Bahan di kiri dan hasilnya di kanan, sebanyak resep yang dipilih'), k = kendali(isi), g = geser(k, 'Banyaknya resep', [.5, 5, .5, 1], v => desimal(v) + ' kali', segar), kata = kabar(isi);
    function segar(){
      const v = g.v, [, kiri, kanan] = R[n];
      if(!n){
        judul.textContent = `${tulis(100 * v)} kue pancong`; const m = Math.round(10 * v);
        s.innerHTML = BAHAN.map(([t, b, u], i) => potong('bahan-pancong', 4, i, 60, 60, 2 + 66 * i, 26, 62) + teks(33 + 66 * i, 112, `${tulis(b * v)} ${u}`, warna(J)) + kecil(33 + 66 * i, 131, t.split(' ')[0])).join('') + panahReaksi(203, 74, 20) + [...Array(m)].map((_, i) => potong('bahan-pancong', 4, 3, 60, 60, 229 + 25 * (i % 5), (m > 25 ? 8 : 26) + (m > 25 ? 15.6 : 21) * Math.floor(i / 5), 26)).join('') + kecil(291, 183, 'satu gambar = 10 kue');
        kata(v === 1 ? 'Satu resep menjadi 100 kue. Geser untuk memperbanyak resepnya.' : `Semua takaran dikali <b>${desimal(v)}</b>, dan kuenya juga.`, v === 2.5 ? 'ok' : '');
      }else{
        judul.innerHTML = persamaan(kiri, kanan, v); const L = kiri.map(([z, c]) => [z, c * v]), K = kanan.map(([z, c]) => [z, c * v]), pecah = [...L, ...K].some(([, c]) => c % 1);
        s.innerHTML = kotakMolekul(L, 2, 6, 164, 178, 4) + panahReaksi(171, 95, 20) + kotakMolekul(K, 196, 6, 162, 178, 4);
        kata(pecah ? `<b>${desimal([...L, ...K].find(([, c]) => c % 1)[1])} molekul</b> tidak ada. Molekul tidak bisa dibelah, jadi resepnya harus bilangan bulat.` : v === 1 ? 'Satu resep. Angka di depan rumus adalah takarannya.' : `Semua koefisien dikali <b>${desimal(v)}</b>. Perbandingannya tetap ${[...kiri, ...kanan].map(([, c]) => c).join(' : ')}.`, pecah ? 'no' : v > 1 ? 'ok' : '');
      }
      lapor(isi, {n, v});
    }
    pilih(0); segar();
  });
  misi('resep', {pesanan: k => !k.n && k.v === 2.5, air: k => k.n === 1 && k.v === 4, amonia: k => k.n === 2 && k.v === 5});
  /* ---------- 2. satu jungkat-jungkit untuk setiap unsur ---------- */
  const fpb = (a, b) => b ? fpb(b, a % b) : a;
  // sederet angka dengan tombol − dan +; v berisi nilainya. awal: nilai pertama, lompat: beda setiap tekan
  const langkah = (isi, nama, maks, ubah, apa = 'koefisien', awal = [], lompat = []) => {
    const d = el(`<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(138px,1fr));gap:8px;margin-top:10px">${nama.map(z => `<div style="display:grid;grid-template-columns:36px 1fr 36px;align-items:center;text-align:center;background:var(--surface-2);border-radius:13px;padding:6px"><button type="button" class="btn sm" aria-label="Kurangi ${apa} ${z}" style="padding:0;height:40px;font-size:20px">−</button><span style="font-size:14px;line-height:1.25;white-space:nowrap"><b style="display:block;font:800 20px/1.15 var(--display)">1</b>${rumus(z)}</span><button type="button" class="btn sm" aria-label="Tambah ${apa} ${z}" style="padding:0;height:40px;font-size:20px">+</button></div>`).join('')}</div>`), v = nama.map((_, i) => awal[i] || 1);
    isi.appendChild(d); [...d.children].forEach((c, i) => { const [a, , b] = c.children, q = lompat[i] || 1, isiKan = () => { c.querySelector('b').textContent = v[i]; a.disabled = v[i] <= q; b.disabled = v[i] + q > (maks[i] || maks); }; a.onclick = () => { v[i] -= q; isiKan(); ubah(); }; b.onclick = () => { v[i] += q; isiKan(); ubah(); }; isiKan(); }); return v;
  };
  buat('jungkat', isi => {
    const G = {C: ['Karbon', 'C'], H: ['Hidrogen', 'H'], O: ['Oksigen', 'O'], Al: ['Al', 'Al'], SO4: ['SO4', 'S'], Ca: ['Ca', 'Ca'], OH: ['OH', 'O']}, CO2 = ['CO2', {C: 1, O: 2}], H2O = ['H2O', {H: 2, O: 1}], O2 = ['O2', {O: 2}];
    const R = [['Elpiji', [['C3H8', {C: 3, H: 8}], O2], [CO2, H2O], 'Satu molekul propana butuh <b>5 molekul oksigen</b>.'], ['Spiritus', [['CH3OH', {C: 1, H: 4, O: 1}], O2], [CO2, H2O], 'Satu metanol butuh 1½ oksigen. Supaya bulat, semuanya dikali 2.'], ['Penjernih air', [['Al2(SO4)3', {Al: 2, SO4: 3}], ['Ca(OH)2', {Ca: 1, OH: 2}]], [['Al(OH)3', {Al: 1, OH: 3}], ['CaSO4', {Ca: 1, SO4: 1}]], 'Aluminium hidroksida yang terbentuk berupa gumpalan putih.']];
    let n = 0, v = [], T = []; const pilih = segmen(isi, 'Pilih reaksi', R.map(r => r[0]), i => { n = i; susun(); }), judul = barisJudul(isi), s = bidang(isi, 176, 'Satu jungkat-jungkit untuk setiap unsur. Kiri untuk pereaksi, kanan untuk hasil reaksi'), tempat = el('<div></div>'); isi.appendChild(tempat); const kata = kabar(isi);
    const hitung = (Z, c) => { const t = {}; Z.forEach(([, a], i) => { for(const x in a) t[x] = (t[x] || 0) + a[x] * c[i]; }); return t; };
    // tumpukan butir di satu lengan; x = tengah lengan, dasarnya di y = 0
    const tumpuk = (u, k, x, lebar) => { const kol = k <= 4 ? 2 : k <= 9 ? 3 : k <= 20 ? 4 : 6, r = Math.min(8, lebar / kol / 2), br = Math.ceil(k / kol); return [...Array(k)].map((_, i) => { const b = Math.floor(i / kol), isiBr = b === br - 1 ? k - kol * b : kol; return `<circle cx="${r1(x + ((i % kol) - (isiBr - 1) / 2) * r * 2)}" cy="${r1(-r - 3 - b * r * 1.9)}" r="${r1(r - .3)}" fill="${ATOM[G[u][1]][0]}" stroke="${ATOM[G[u][1]][2]}" stroke-width=".9"/>`; }).join(''); };
    function susun(){
      const [, kiri, kanan] = R[n], U_ = Object.keys(hitung(kiri, [1, 1])), W = 360 / U_.length; tempat.innerHTML = ''; v = langkah(tempat, [...kiri, ...kanan].map(z => z[0]), 8, segar); s.innerHTML = '';
      T = U_.map((u, i) => { const x = W * (i + .5), e = Alat.svg('g', {}, s); e.innerHTML = `<path d="M${r1(x)} 122l13 24h-26z" fill="var(--muted)"/>` + teks(x, 17, rumusSvg(G[u][0])) + `<g transform="translate(${r1(x)} 121)"><g class="tuas" style="transition:transform .35s"></g></g><text x="${r1(x)}" y="168" font-size="15" font-weight="800" text-anchor="middle"></text>`; return {u, L: W * .42, tuas: e.querySelector('.tuas'), angka: e.lastElementChild}; }); segar();
    }
    function segar(){
      const [, kiri, kanan, akhir] = R[n], A = hitung(kiri, v), B = hitung(kanan, v.slice(kiri.length)), miring = T.filter(t => A[t.u] !== B[t.u]), pas = !miring.length, bagi = v.reduce(fpb);
      judul.innerHTML = persamaan(kiri.map(([z], i) => [z, v[i]]), kanan.map(([z], i) => [z, v[i + kiri.length]]));
      T.forEach(({u, L, tuas, angka}) => { const d = B[u] - A[u], w = d ? 'var(--bad)' : 'var(--ok)'; tuas.style.transform = `rotate(${r1(13 * Math.tanh(d / 4))}deg)`; tuas.innerHTML = `<rect x="${r1(-L)}" y="-3" width="${r1(2 * L)}" height="6" rx="3" fill="${d ? 'var(--ink)' : 'var(--ok)'}"/>` + tumpuk(u, A[u], -L * .54, L * .84) + tumpuk(u, B[u], L * .54, L * .84); angka.textContent = `${A[u]} : ${B[u]}`; angka.style.fill = w; });
      kata(pas ? (bagi === 1 ? 'Setara. ' + akhir : `Sudah mendatar, tetapi semua koefisiennya masih bisa dibagi ${bagi}.`) : `Belum setara: ${miring.map(t => rumus(G[t.u][0]).replace(/^[KHO](?=[a-z])/, c => c.toLowerCase())).join(', ').replace(/, ([^,]*)$/, miring.length > 2 ? ', dan $1' : ' dan $1')}.`, pas && bagi === 1 ? 'ok' : ''); lapor(isi, {n, pas: pas && bagi === 1});
    }
    pilih(0); susun();
  });
  misi('jungkat', {elpiji: k => !k.n && k.pas, spiritus: k => k.n === 1 && k.pas, tawas: k => k.n === 2 && k.pas});

  /* ---------- 3. kubus beras sampai satu mol ---------- */
  buat('tangga', isi => {
    const NA = 6.02214076e23, SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹', pangkat = k => '10' + String(k).replace(/\d/g, d => SUP[d]), ilmiah = v => { const p = Math.floor(Math.log10(v) + 1e-9), a = v / 10 ** p; return (sama(a, 1, 1e-6) ? '' : desimal(a, 1) + ' × ') + pangkat(p); };
    const JARAK = v => v < .01 ? [v * 1000, 'mm'] : v < 1 ? [v * 100, 'cm'] : v < 1000 ? [v, 'm'] : [v / 1000, 'km'], jarak = v => { const [a, u] = JARAK(v); return `${desimal(a, a < 10 ? 1 : 0)} ${u}`; }, berat = g => g < 1000 ? [desimal(g, 2), 'g'] : g < 1e6 ? [desimal(g / 1000, 0), 'kg'] : [g < 1e12 ? tulis(g / 1e6) : ilmiah(+(g / 1e6).toPrecision(2)), 'ton'];
    // pembanding: nama, tinggi sebenarnya dalam meter, dan tingginya di sel gambarnya
    const P = [['uang logam', .024, 116], ['telur', .055, 122], ['galon', .49, 130], ['orang dewasa', 1.65, 126], ['pohon kelapa', 20, 128], ['Monas', 132, 132], ['Gunung Semeru', 3676, 63], ['stasiun luar angkasa', 4e5, 1]];
    let lama = 0, henti = () => {}, kini = 0; const s = bidang(isi, 214, 'Kubus berisi butiran beras di samping benda pembanding'), k = kendali(isi), g = geser(k, 'Banyaknya butir', [0, 24, 1, 0], v => v === 24 ? '1 mol' : v < 6 ? tulis(10 ** v) : pangkat(v), () => segar()), angka = hasil(isi, ['Sisi kubus', 'Massa']), labelMassa = isi.querySelectorAll('.angka div')[1].firstChild, kata = kabar(isi);
    const banyak = v => v === 24 ? NA : 10 ** v, sisi = N => Math.cbrt(N * .02e-3 / 850);
    function gambarkan(N){
      const L = sisi(N), p = P.reduce((a, b) => Math.abs(Math.log(b[1] / L)) < Math.abs(Math.log(a[1] / L)) ? b : a), i = P.indexOf(p), S = Math.min(150 / Math.max(L * 1.12, p[1]), 118 / L, 1.5 * p[2] / p[1]), a = L * S, h = p[1] * S, x0 = 92, y0 = 182;
      const kubusnya = N < 2 ? potong('skala', 9, 0, 120, 144, x0 - 24, y0 - 55, 48) : a < 5 ? `<rect x="${r1(x0 - a / 2)}" y="${r1(y0 - a)}" width="${r1(a)}" height="${r1(a)}" fill="#e9dfc4" stroke="var(--w-j)" stroke-width="1.5"/>` : potong('kubus-beras', 1, 0, 120, 120, x0 - a * .78, y0 - a * 1.44, a * 1.56);
      const w = h / p[2] * 120, lawan = i === 7 ? `<path d="M262 ${y0}V${r1(y0 - h + 18)}" stroke="var(--muted)" stroke-width="2" stroke-dasharray="5 5"/>` + potong('skala', 9, 8, 120, 144, 222, y0 - h - 48, 80) : potong('skala', 9, i + 1, 120, 144, 262 - w / 2, y0 - w * 137 / 120, w);
      s.innerHTML = `<path d="M8 ${y0}H352" stroke="var(--line)" stroke-width="3" stroke-linecap="round"/>` + kubusnya + lawan + teks(x0, 206, jarak(+L.toPrecision(2)), warna(D)) + kecil(262, 206, `${p[0]}, ${jarak(p[1])}`);
    }
    function segar(langsung){
      const v = g.v, N = banyak(v), L = sisi(N); henti(); if(langsung){ kini = Math.log(N); gambarkan(N); } else { const a = kini, b = Math.log(N); henti = gerakkan(.45, t => { kini = a + (b - a) * (t / .45); gambarkan(t >= .45 ? N : Math.exp(kini)); }); }
      const [m, u] = berat(N * .02); labelMassa.data = `Massa (${u})`; angka(v ? jarak(+L.toPrecision(2)) : '–', m);
      kata(v === 24 ? 'Satu mol beras setinggi <b>240 km</b>, lebih dari separuh ketinggian Stasiun Luar Angkasa.' : v === 0 ? 'Baru sebutir. Geser untuk menambah.' : v === 14 ? 'Sedikit lebih tinggi daripada Monas, dan isinya baru seperenam miliar mol.' : v >= 18 ? 'Sudah setinggi gunung, tetapi belum satu mol.' : v === 9 ? 'Satu miliar butir baru memenuhi satu kamar.' : `Isinya ${v < 6 ? tulis(N) : pangkat(v)} butir. Masih jauh dari satu mol.`, v === 24 ? 'ok' : ''); lapor(isi, {v});
    }
    segar(true);
  });
  misi('tangga', {kamar: k => k.v === 9, monas: k => k.v === 14, mol: k => k.v === 24});

  /* ---------- 4. neraca lengan: menimbang satu mol ---------- */
  buat('satumol', isi => {
    const Z = [['1 mol air', 'H2O', 18, 'H = 1, O = 16', 18, 'mol air'], ['2 mol garam', 'NaCl', 117, 'Na = 23, Cl = 35,5', 58.5, 'mol garam'], ['½ mol gula', 'C12H22O11', 171, 'C = 12, H = 1, O = 16', 342, 'mol gula']], BEBAN = [200, 100, 50, 20, 20, 10, 5, 2, 2, 1], LEBAR = {200: 24, 100: 20, 50: 17, 20: 14, 10: 12, 5: 10.5, 2: 9, 1: 8};
    let n = 0, sudut = -11, henti = () => {}; const pasang = BEBAN.map(() => false), pilih = segmen(isi, 'Pilih zat', Z.map(z => z[0]), i => { n = i; pasang.fill(false); segar(); }); rapikanSegmen(isi);
    const judul = barisJudul(isi), petunjuk = el('<p style="text-align:center;font-size:15px;color:var(--muted);margin:0 0 4px"></p>'); isi.appendChild(petunjuk);
    const s = bidang(isi, 204, 'Neraca lengan. Zatnya di piring kiri, anak timbangan di piring kanan'), tombol = el(`<div role="group" aria-label="Anak timbangan dalam gram" style="display:grid;grid-template-columns:repeat(5,1fr);gap:7px;margin-top:10px">${BEBAN.map(b => `<button type="button" class="btn sm" aria-pressed="false" style="padding:9px 2px">${b} g</button>`).join('')}</div>`); isi.appendChild(tombol); const kata = kabar(isi);
    const berat = () => BEBAN.reduce((a, b, i) => a + (pasang[i] ? b : 0), 0);
    [...tombol.children].forEach((b, i) => { b.onclick = () => { pasang[i] = !pasang[i]; segar(); }; });
    function gambarkan(){
      const q = sudut * Math.PI / 180, kait = p => [180 + p * 110 * Math.cos(q), 26 + p * 110 * Math.sin(q)], [xk, yk] = kait(-1), [xn, yn] = kait(1), B = BEBAN.filter((_, i) => pasang[i]), total = B.reduce((a, b) => a + LEBAR[b], 0), padat = Math.min(1, 66 / Math.max(1, total)); let x = xn - Math.min(total, 66) / 2, o = '';
      for(const b of B){ const w = LEBAR[b]; o += gambar('anak-timbangan', x, yn + 93 - w * 1.2, w, w * 1.2); x += w * padat; }
      s.innerHTML = gambar('neraca-tiang', 120, 14, 120, 170) + gambar('neraca-piring', xk - 42, yk - 3, 84, 100) + potong('zat', 3, n, 76, 60, xk - 35, yk + 40, 70) + gambar('neraca-piring', xn - 42, yn - 3, 84, 100) + o + `<g transform="rotate(${r1(sudut)} 180 26)">${gambar('neraca-palang', 60, 14, 240, 24)}</g>` + teks(xk, 200, Z[n][0]) + teks(xn, 200, `${tulis(berat())} g`, warna(J));
    }
    function segar(){
      const [nama, r, m, ar, M, satuan] = Z[n], b = berat(), tuju = 11 * Math.tanh((b - m) / 22); judul.innerHTML = rumus(r); petunjuk.textContent = ar; [...tombol.children].forEach((t, i) => { t.setAttribute('aria-pressed', pasang[i]); t.style.background = pasang[i] ? 'color-mix(in srgb,var(--w-j) 24%,var(--surface))' : ''; t.style.borderColor = pasang[i] ? 'var(--w-j)' : ''; });
      henti(); const dari = sudut; henti = gerakkan(.4, t => { sudut = dari + (tuju - dari) * (t / .4); gambarkan(); });
      kata(b === m ? `Seimbang. Satu mol ${satuan.slice(4)} ${desimal(M)} g, jadi ${nama} <b>${tulis(m)} g</b>.` : !b ? `Berapa gram ${nama}? Pasang anak timbangannya.` : b < m ? 'Anak timbangannya masih terlalu ringan.' : 'Anak timbangannya terlalu berat.', b === m ? 'ok' : ''); lapor(isi, {n, pas: b === m});
    }
    pilih(0); segar();
  });
  misi('satumol', {air: k => !k.n && k.pas, garam: k => k.n === 1 && k.pas, gula: k => k.n === 2 && k.pas});

  /* ---------- 5. piston berisi gas ---------- */
  buat('gas', isi => {
    const G = [['Helium', 4, [['H', 0, 0]]], ['Oksigen', 32, [['O', -3.4, 0], ['O', 3.4, 0]]], ['Karbon dioksida', 44, [['O', -6, 0], ['O', 6, 0], ['C', 0, 0]]]], X0 = 92, W = 176, Y1 = 236, SK = 2.5, R = .082057;
    let n = 0, dulu = null, pernah = false, ganti = false; const pilih = segmen(isi, 'Pilih gas', G.map(g => g[0]), i => { ganti = pernah && i !== n; n = i; isiButir(); segar(true); }); rapikanSegmen(isi);
    const s = bidang(isi, 262, 'Tabung berpiston berisi butir gas yang bergerak'), k = kendali(isi), ubah = () => { ganti = false; segar(); }, gn = geser(k, 'Banyaknya gas', [.5, 2.5, .5, .5], v => desimal(v) + ' mol', ubah), gt = geser(k, 'Suhu', [-50, 100, 25, 50], v => tulis(v) + ' °C', ubah), gp = geser(k, 'Tekanan', [1, 2.5, .5, 1], v => desimal(v) + ' atm', ubah), angka = hasil(isi, ['Volume', 'Massa gas']), kata = kabar(isi);
    s.innerHTML = `<rect x="${X0}" y="6" width="${W}" height="${Y1 - 6}" fill="${AIR}" fill-opacity=".1"/><g class="butir"></g><g class="atas"></g><path d="M${X0 - 3} 4V${Y1 + 3}H${X0 + W + 3}V4" fill="none" stroke="var(--muted)" stroke-width="5" stroke-linejoin="round"/>`; const [butir, atas] = s.querySelectorAll('g'), a = [...Array(40)].map((_, i) => ({x: (i * 37 % 40 + .5) / 40, y: (i * 23 % 40 + .5) / 40, q: i * 2.4, w: (i % 2 ? 1 : -1) * (.6 + i % 5 * .2), e: Alat.svg('g', {}, butir)}));
    const volume = () => gn.v * R * (gt.v + 273.15) / gp.v; let tinggi = volume() * SK, bergerak = null;
    const isiButir = () => a.forEach(p => { p.e.innerHTML = G[n][2].map(([t, x, y]) => `<circle cx="${x}" cy="${y}" r="${n ? 3.6 : 3.8}" fill="${n ? ATOM[t][0] : '#e58fb0'}" stroke="${n ? ATOM[t][2] : '#a34a70'}" stroke-width=".9"/>`).join(''); });
    function gerak(q){
      const dt = dulu == null ? 0 : Math.min(.05, q - dulu); dulu = q; const tuju = volume() * SK; tinggi += (tuju - tinggi) * Math.min(1, dt * 7); if(Math.abs(tuju - tinggi) < .05) tinggi = tuju;
      const laju = 150 * Math.sqrt((gt.v + 273.15) / 273.15 / G[n][1] * 4) + 26, tepi = 8, w = W - 2 * tepi, h = Math.max(4, tinggi - 2 * tepi + 4);
      a.forEach((p, i) => { const ada = i < gn.v * 16; p.e.style.display = ada ? '' : 'none'; if(!ada) return; p.x += Math.cos(p.q) * laju * dt / w; p.y += Math.sin(p.q) * laju * dt / h; if(p.x < 0 || p.x > 1){ p.q = Math.PI - p.q; p.x = batas(p.x, 0, 1); } if(p.y < 0 || p.y > 1){ p.q = -p.q; p.y = batas(p.y, 0, 1); } p.e.setAttribute('transform', `translate(${r1(X0 + tepi + p.x * w)} ${r1(Y1 - tepi + 2 - p.y * h)}) rotate(${Math.round(q * p.w * 60 + i * 50)})`); });
      const y = Y1 - tinggi; atas.innerHTML = gambar('piston', X0, y - 40, W, 40) + `<path d="M${X0 + W + 14} ${r1(y)}h10m-5 0V${Y1}m-5 0h10" fill="none" stroke="var(--w-d)" stroke-width="2.4"/>` + teks(X0 + W + 27, (y + Y1) / 2 + 5, `${desimal(volume(), 1)} L`, warna(D, 'text-anchor:start'));
    }
    function segar(){
      const V = volume(), v1 = +V.toFixed(1), pas = v1 === 22.4, ruang = gn.v === 1 && gt.v === 25 && gp.v === 1; angka(`${desimal(V, 1)} L`, `${desimal(gn.v * G[n][1])} g`);
      kata(pas && ganti ? `Gasnya berganti menjadi ${G[n][0].toLowerCase()} dan massanya berubah, tetapi volumenya tetap 22,4 L.` : pas ? 'Volumenya 22,4 L. Sekarang coba ganti gasnya.' : ruang ? 'Pada suhu ruang, satu mol gas volumenya sekitar 24,5 L.' : 'Lebih banyak mol atau lebih panas: piston naik. Tekanan lebih besar: piston turun.', pas || ruang ? 'ok' : ''); pernah = pas; if(bergerak && !bergerak()){ tinggi = V * SK; gerak(dulu); } lapor(isi, {pas, jenis: pas && ganti, ruang});
    }
    pilih(0); isiButir(); segar(); bergerak = hidup(s, gerak);
  });
  misi('gas', {stp: k => k.pas, jenis: k => k.jenis, ruang: k => k.ruang});

  /* ---------- 6. peta jembatan mol ---------- */
  buat('jembatan', isi => {
    const T = {gram: [62, 40, 'massa', J], mol: [180, 118, 'mol', U], partikel: [298, 40, 'partikel', D], liter: [180, 208, 'volume gas (STP)', H]}, NA = 6.02;
    const S = [['Sesendok air, 9 g. Berapa molekulnya?', 18, 'gram', 'partikel', ['9 g', '0,5 mol', '3,01 × 10²³'], 'massa molar air 18 g/mol'], ['Gas metana 4,48 L pada STP. Berapa gram?', 16, 'liter', 'gram', ['4,48 L', '0,2 mol', '3,2 g'], 'massa molar metana 16 g/mol'], ['Ada 9,03 × 10²³ molekul nitrogen. Berapa liter pada STP?', 28, 'partikel', 'liter', ['9,03 × 10²³', '1,5 mol', '33,6 L'], 'massa molar nitrogen 28 g/mol'], ['Gas belerang dioksida 19,2 g. Berapa liter pada STP?', 64, 'gram', 'liter', ['19,2 g', '0,3 mol', '6,72 L'], 'massa molar belerang dioksida 64 g/mol']];
    const OP = [['÷ massa molar', 'gram', 'mol'], ['× massa molar', 'mol', 'gram'], ['÷ 6,02 · 10²³', 'partikel', 'mol'], ['× 6,02 · 10²³', 'mol', 'partikel'], ['÷ 22,4', 'liter', 'mol'], ['× 22,4', 'mol', 'liter']];
    let n = 0, jejak = [], salah = 0, tuntas = 0, henti = () => {}, jalan = 1; const nomor = el('<p style="text-align:center;font-size:14px;color:var(--muted);margin:0"></p>'), soal = el('<p style="font:800 18px/1.35 var(--display);text-align:center;margin:4px 0 0;min-height:50px;display:grid;place-items:center"></p>'), ket = el('<p style="text-align:center;font-size:14px;color:var(--muted);margin:2px 0 6px"></p>'); isi.append(nomor, soal, ket);
    const s = bidang(isi, 240, 'Peta: mol di tengah, terhubung ke massa, partikel, dan volume gas'), grid = el(`<div style="display:grid;grid-template-columns:1fr 1fr;gap:7px;margin-top:8px">${OP.map(o => `<button type="button" class="btn sm" style="padding:9px 4px">${o[0]}</button>`).join('')}</div>`); isi.appendChild(grid); const kata = kabar(isi), [lagi] = deret(isi, ['Soal berikutnya', () => { if(n === S.length - 1){ n = 0; salah = tuntas = 0; }else n++; mulai(); }, 1]);
    [...grid.children].forEach((b, i) => { b.onclick = () => { const kini = jejak[jejak.length - 1], [nama, dari, ke] = OP[i], tuju = S[n][3]; if(kini === tuju) return; if(dari !== kini){ salah++; kata(kini === 'mol' ? `Kamu sudah di mol. Langkah <b>${nama}</b> menuju mol, bukan meninggalkannya.` : `Kamu sedang di ${T[kini][2].replace(' (STP)', '')}. Langkah <b>${nama}</b> dimulai dari ${T[dari][2].replace(' (STP)', '')}.`, 'no'); lapor(isi, {}); return; }
      if(ke !== 'mol' && ke !== tuju){ salah++; kata(ke === S[n][2] ? 'Itu kembali ke tempat semula.' : `Itu menuju ${T[ke][2]}. Yang ditanyakan ${T[tuju][2]}.`, 'no'); return; }
      jejak.push(ke); jalan = 0; henti(); henti = gerakkan(.6, t => { jalan = t / .6; gambarkan(); }, segar); }; });
    function mulai(){ jejak = [S[n][2]]; jalan = 1; henti(); segar(); }
    const garis = (p, q, aktif) => `<path d="M${T[p][0]} ${T[p][1]}L${T[q][0]} ${T[q][1]}" stroke="${aktif ? 'var(--w-d)' : 'var(--line)'}" stroke-width="${aktif ? 7 : 6}" stroke-linecap="round"/>`;
    function gambarkan(){
      const [, , awal, tuju, V] = S[n], lewat = p => jejak.includes(p); let o = ['gram', 'partikel', 'liter'].map(p => garis(p, 'mol', false)).join('');
      jejak.slice(1).forEach((p, i) => { const a = T[jejak[i]], b = T[p], f = i === jejak.length - 2 ? jalan : 1; o += `<path d="M${a[0]} ${a[1]}L${r1(a[0] + (b[0] - a[0]) * f)} ${r1(a[1] + (b[1] - a[1]) * f)}" stroke="var(--ok)" stroke-width="7" stroke-linecap="round"/>`; });
      o += kecil(96, 96, 'massa', 'end') + kecil(96, 111, 'molar', 'end') + kecil(262, 96, '6,02', 'start') + kecil(262, 111, '· 10²³', 'start') + kecil(192, 170, '22,4 L/mol', 'start');
      for(const p in T){ const [x, y, t, w] = T[p], i = jejak.indexOf(p), ada = i >= 0 && !(i === jejak.length - 1 && jalan < 1), W = p === 'liter' ? 136 : 108; o += `<rect x="${x - W / 2}" y="${y - 24}" width="${W}" height="48" rx="13" fill="color-mix(in srgb,${w} ${ada ? 24 : 9}%,var(--surface))" stroke="${p === tuju ? w : 'none'}" stroke-width="2.4" stroke-dasharray="${ada ? 'none' : '6 5'}"/>` + kecil(x, y - 6, t) + teks(x, y + 14, ada ? V[i] : p === tuju ? '?' : '', warna('var(--ink)', 'stroke:none')); }
      s.innerHTML = o;
    }
    function segar(){
      const [t, , awal, tuju, V, k] = S[n], tiba = jejak[jejak.length - 1] === tuju; nomor.textContent = `Soal ${n + 1} dari ${S.length}`; soal.textContent = t; ket.textContent = k; gambarkan(); Alat.tampil(lagi.parentNode, tiba); lagi.textContent = n === S.length - 1 ? 'Ulangi dari awal' : 'Soal berikutnya'; if(tiba) tuntas = Math.max(tuntas, n + 1);
      kata(tiba ? `Sampai. Jawabannya <b>${V[jejak.length - 1]}</b>${tuju === 'partikel' ? ' molekul' : ''}.` : jejak.length > 1 ? 'Sudah di mol. Sekarang menuju yang ditanyakan.' : 'Pilih langkah pertamanya.', tiba ? 'ok' : ''); lapor(isi, {tuntas: tiba ? tuntas : 0, salah});
    }
    mulai();
  });
  misi('jembatan', {sendok: k => k.tuntas >= 1, semua: k => k.tuntas === 4, mulus: k => k.tuntas === 4 && !k.salah});

  /* ---------- 7. membagi atom menjadi kelompok yang sama ---------- */
  buat('kelompok', isi => {
    const M = [['Asetilena', {C: 2, H: 2}], ['Benzena', {C: 6, H: 6}], ['Vitamin C', {C: 6, H: 8, O: 6}], ['Air', {H: 2, O: 1}]], tulisR = a => Object.entries(a).map(([x, k]) => x + (k > 1 ? k : '')).join(''); const kenal = {};
    let n = 0; const pilih = segmen(isi, 'Pilih zat', M.map(m => m[0]), i => { n = i; g.v = 1; segar(); }); rapikanSegmen(isi); const judul = barisJudul(isi), s = bidang(isi, 206, 'Atom satu molekul yang dibagi menjadi beberapa kelompok'), k = kendali(isi), g = geser(k, 'Banyaknya kelompok', [1, 6, 1, 1], v => tulis(v), () => segar()), kata = kabar(isi);
    function segar(){
      const [nama, a] = M[n], q = g.v, unsur = Object.keys(a), sisa = Object.fromEntries(unsur.map(x => [x, a[x] % q])), pas = unsur.every(x => !sisa[x]), terbesar = unsur.reduce((p, x) => fpb(p, a[x]), 0), habis = pas && q === terbesar, isiK = Object.fromEntries(unsur.map(x => [x, Math.floor(a[x] / q)]));
      judul.innerHTML = `${rumus(tulisR(a))}${pas && q > 1 ? ` = <span style="color:${habis ? 'var(--ok)' : 'var(--w-d)'}">${q} × ${rumus(tulisR(isiK))}</span>` : ''}`;
      const kol = q === 1 ? 1 : q === 2 || q === 4 ? 2 : 3, br = Math.ceil(q / kol), adaSisa = !pas, H1 = adaSisa ? 150 : 200, w = 356 / kol, h = H1 / br; let o = '';
      for(let i = 0; i < q; i++){
        const x = 2 + w * (i % kol) + 4, y = 3 + h * Math.floor(i / kol) + 3, W1 = w - 8, H2 = h - 6, [baris, u] = [1, 2, 3, 4, 5, 6, 7, 8].map(per => { const L = unsur.flatMap(z => Array.from({length: Math.ceil(isiK[z] / per)}, (_, j) => [z, Math.min(per, isiK[z] - per * j)])); return [L, Math.min(27, (W1 - 12) / Math.max(1, ...L.map(l => l[1])), (H2 - 10) / Math.max(1, L.length))]; }).reduce((p, c) => c[1] >= p[1] ? c : p);
        o += `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(W1)}" height="${r1(H2)}" rx="12" fill="var(--surface-2)" stroke="${habis ? 'var(--ok)' : 'none'}" stroke-width="2.2"/>` + baris.flatMap(([z, m], b) => Array.from({length: m}, (_, j) => atom(z, x + W1 / 2 + (j - (m - 1) / 2) * u, y + H2 / 2 + (b - (baris.length - 1) / 2) * u, u / 24))).join('');
      }
      if(adaSisa){ const B = unsur.flatMap(x => Array(sisa[x]).fill(x)); o += `<rect x="6" y="156" width="348" height="44" rx="12" fill="none" stroke="var(--bad)" stroke-width="2" stroke-dasharray="6 5"/>` + kecil(20, 183, 'sisa', 'start', 'var(--bad)') + B.map((b, j) => atom(b, 74 + j * 25, 178, 1)).join(''); }
      s.innerHTML = o; if(habis) kenal[nama] = tulisR(isiK); const sama_ = Object.values(kenal), kembar = sama_.some((x, i) => sama_.indexOf(x) !== i);
      kata(!pas ? `Tidak bisa dibagi rata menjadi ${q} kelompok. Ada atom yang tersisa.` : habis ? `Tidak bisa dibagi lebih kecil lagi. Rumus empiris ${nama[0].toLowerCase() + nama.slice(1)} <b>${rumus(tulisR(isiK))}</b>${q === 1 ? ', sama dengan rumus molekulnya' : ''}.` : q === 1 ? 'Ini semua atom dalam satu molekul. Bisakah dibagi rata?' : 'Rata, tetapi setiap kelompok masih bisa dibagi lagi.', habis ? 'ok' : !pas ? 'no' : ''); lapor(isi, {n, habis, kembar: habis && kembar});
    }
    pilih(0); segar();
  });
  misi('kelompok', {benzena: k => k.n === 1 && k.habis, vitamin: k => k.n === 2 && k.habis, kembar: k => k.kembar});

  /* ---------- 8. bagian unsur: dari satu mol ke satu karung ---------- */
  buat('pupuk', isi => {
    const P = [['Urea', 'CO(NH2)2', {N: 28, O: 16, C: 12, H: 4}], ['ZA', '(NH4)2SO4', {N: 28, S: 32, O: 64, H: 8}], ['Kalium nitrat', 'KNO3', {N: 14, K: 39, O: 48}]], NAMA = {N: 'nitrogen', O: 'oksigen', C: 'karbon', H: 'hidrogen', S: 'belerang', K: 'kalium'};
    let n = 0, u = 'N', tandaiU = () => {}; const pilih = segmen(isi, 'Pilih pupuk', P.map(p => p[0]), i => { n = i; u = 'N'; susun(); }), judul = barisJudul(isi), s = bidang(isi, 262, 'Balok massa satu mol pupuk yang dibagi menurut unsurnya, isi karung dengan perbandingan yang sama, dan keadaan padinya'), tempat = el('<div></div>'); isi.appendChild(tempat);
    const k = kendali(isi), g = geser(k, 'Pupuk yang ditebar', [0, 160, 1, 20], v => v + ' kg', segar), angka = hasil(isi, ['Persen massa', 'Nitrogen (kg)']), label = isi.querySelectorAll('.angka div')[1].firstChild, kata = kabar(isi);
    function susun(){ const U_ = Object.keys(P[n][2]).filter(x => x !== 'H'); tempat.innerHTML = ''; tandaiU = segmen(tempat, 'Pilih unsur yang dihitung', U_.map(x => NAMA[x][0].toUpperCase() + NAMA[x].slice(1)), i => { u = U_[i]; segar(); }); rapikanSegmen(tempat); tandaiU(U_.indexOf(u)); segar(); }
    function segar(){
      const [nama, r, a] = P[n], M = Object.values(a).reduce((p, q) => p + q, 0), f = a[u] / M, kg = g.v * f, S = 1.02, y0 = 252; let x = 6, o = '';
      judul.innerHTML = `${rumus(r)} <span style="font-size:15px;font-weight:600;color:var(--muted)">${M} g/mol</span>`;
      for(const z in a){ const w = 348 * a[z] / M, ya = z === u; o += `<rect x="${r1(x)}" y="6" width="${r1(w - 2)}" height="40" rx="6" data-u="${z}" style="cursor:pointer" fill="${ATOM[z][0]}" stroke="${ya ? 'var(--ink)' : ATOM[z][2]}" stroke-width="${ya ? 3 : 1}" opacity="${ya ? 1 : .5}"/>` + teks(x + w / 2 - 1, 31, w > 62 ? `${z} ${a[z]} g` : z, 'pointer-events="none"'); x += w; }
      // karung: tingginya sebanding dengan massa pupuk, bagian bawahnya unsur yang dipilih
      const h = g.v * S, hu = kg * S, kr = (t, w, lain) => t > .5 ? `<path d="M44 ${y0}q-5 ${r1(-t / 2)} 0 ${r1(-t)}h86q5 ${r1(t / 2)} 0 ${r1(t)}z" fill="${w}" ${lain}/>` : '';
      o += [50, 100, 150].map(v => `<path d="M36 ${r1(y0 - v * S)}h4" stroke="var(--muted)" stroke-width="2"/>` + kecil(32, y0 - v * S + 4.5, v, 'end')).join('') + kecil(34, 82, 'kg', 'end') + `<path d="M40 ${r1(y0 - 160 * S)}V${y0}H138" fill="none" stroke="var(--muted)" stroke-width="2"/>` + kr(h, '#efece2', 'stroke="#b9b29c" stroke-width="1.5"') + kr(hu, ATOM[u][0], `stroke="${ATOM[u][2]}" stroke-width="1.5"`);
      if(kg > 0) o += `<path d="M136 ${y0}h8M136 ${r1(y0 - hu)}h8M140 ${y0}V${r1(y0 - hu)}" stroke="var(--w-d)" stroke-width="2.2"/>` + teks(148, y0 - hu / 2 + 5, `${desimal(kg, 1)} kg`, warna(D, 'text-anchor:start'));
      const kgN = g.v * a.N / M, sel = kgN < 14 ? 0 : kgN > 28 ? 2 : 1; o += potong('padi', 3, sel, 70, 80, 214, 88, 142) + kecil(286, 78, ['kurang nitrogen', 'cukup nitrogen', 'berlebihan, rebah'][sel]);
      s.innerHTML = o; s.querySelectorAll('[data-u]').forEach(b => { b.onclick = () => { u = b.dataset.u; tandaiU(Object.keys(a).filter(x => x !== 'H').indexOf(u)); segar(); }; }); label.data = `${NAMA[u][0].toUpperCase() + NAMA[u].slice(1)} (kg)`; angka(`${desimal(100 * f, 1)}%`, desimal(kg, 1));
      const pas = u === 'N' && Math.abs(kg - 21) < .05, bel = u === 'S' && Math.abs(kg - 16) < .05;
      kata(pas ? `Pas. Di ${g.v} kg ${n === 1 ? 'ZA' : nama.toLowerCase()} ada 21 kg nitrogen, cukup untuk sawah ini.` : bel ? `Di ${g.v} kg ZA ada 16 kg belerang, dan ${desimal(kgN)} kg nitrogen.` : `Setiap ${M} g ${n === 1 ? 'ZA' : nama.toLowerCase()} berisi ${a[u]} g ${NAMA[u]}. Sawah ini butuh 21 kg nitrogen.`, pas || bel ? 'ok' : ''); lapor(isi, {n, pas, bel});
    }
    pilih(0); susun();
  });
  misi('pupuk', {urea: k => !k.n && k.pas, za: k => k.n === 1 && k.pas, belerang: k => k.bel});

  /* ---------- grafik kecil ---------- */
  // tx dan ty = [awal, akhir, jarak angka]; X dan Y menaruh titiknya
  const grafik = (x, y, w, h, tx, ty, nx, ny, fx = v => desimal(v), fy = v => desimal(v)) => {
    const urut = ([a, b, j]) => [...Array(Math.floor((b - a) / j + 1e-9) + 1)].map((_, i) => a + i * j), X = v => r1(x + (v - tx[0]) / (tx[1] - tx[0]) * w), Y = v => r1(y + h - (v - ty[0]) / (ty[1] - ty[0]) * h);
    return {X, Y, o: urut(ty).map(v => `<path d="M${x} ${Y(v)}h${w}" stroke="var(--line)"/>` + kecil(x - 6, Y(v) + 4.5, fy(v), 'end')).join('') + urut(tx).map(v => kecil(X(v), y + h + 17, fx(v))).join('') + `<path d="M${x} ${y}V${y + h}H${x + w}" fill="none" stroke="var(--ink)" stroke-width="1.6"/>` + kecil(x - 4, y - 10, ny, 'start') + kecil(x + w, y + h + 34, nx, 'end')};
  };
  const bulat = (x, y, w, r = 5) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;

  /* ---------- 9. membakar logam, lalu mencari rumus abunya ---------- */
  buat('krus', isi => {
    // nama, lambang, massa atom, x : y yang benar, warna logam, warna abu
    const Z = [['Magnesium', 'Mg', 24, 1, 1, '#b9c1ce', '#fbfbfa'], ['Aluminium', 'Al', 27, 2, 3, '#aeb8c6', '#f3f3ef'], ['Tembaga', 'Cu', 64, 2, 1, '#cf7a43', '#9c3626']], UKUR = [1, .975, 1.02, .985, 1.015, .99];
    let n = 0, v = [1, 1], P = [], terang = 0, matang = false, henti = () => {}; const pilih = segmen(isi, 'Pilih logam', Z.map(z => z[0]), i => { n = i; susun(); }), judul = barisJudul(isi), s = bidang(isi, 214, 'Cawan berisi logam di kiri, dan grafik mol oksigen terhadap mol logam di kanan');
    const k = kendali(isi), g = geser(k, 'Massa logam', [1, 8, 1, 2], w => `${desimal(w * .025 * Z[n][2])} g`, () => { matang = false; segar(); }); deret(isi, ['Bakar', bakar, 1], ['Hapus titik', () => { P = []; matang = false; segar(); }]);
    const angka = hasil(isi, ['Massa abu (g)', 'Oksigennya (g)']), tempat = el('<div></div>'); isi.appendChild(tempat); const kata = kabar(isi);
    function susun(){ henti(); P = []; matang = false; terang = 0; tempat.innerHTML = ''; v = langkah(tempat, [Z[n][1], 'O'], 4, segar, 'angka'); g.v = g.v; segar(); }
    function bakar(){ henti(); henti = gerakkan(1.1, t => { terang = Math.sin(Math.PI * t / 1.1); if(t > .6) matang = true; gambarkan(); }, () => { const nl = g.v * .025, [, , , x, y] = Z[n], lama = P.findIndex(p => p[0] === nl); if(lama < 0) P.push([nl, nl * y / x * UKUR[P.length % UKUR.length]]); terang = 0; segar(); }); }
    const tulisR = () => Z[n][1] + (v[0] > 1 ? v[0] : '') + 'O' + (v[1] > 1 ? v[1] : ''), cocok = () => v[0] * Z[n][4] === v[1] * Z[n][3];
    function gambarkan(){
      const G = grafik(164, 26, 178, 142, [0, .2, .1], [0, .3, .1], `mol ${Z[n][1]}`, 'mol O'), m = v[1] / v[0], x2 = Math.min(.2, .3 / m), pas = P.length > 1 && cocok(), w = 26 + 3 * g.v;
      s.innerHTML = gambar('krus-alat', 6, 74, 122, 110) + `<ellipse cx="67" cy="103" rx="${w * .8}" ry="${r1(w * .24)}" fill="${matang ? Z[n][6] : Z[n][5]}" stroke="${matang ? 'rgba(90,60,50,.35)' : 'rgba(40,50,70,.5)'}" stroke-width="1.2"/>` + kecil(67, 204, matang ? 'abu' : Z[n][0].toLowerCase()) + (terang ? `<defs><radialGradient id="kilau-krus"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="${n === 2 ? '#ffb45e' : '#f4f8ff'}" stop-opacity=".9"/><stop offset="1" stop-color="${n === 2 ? '#ff8a2a' : '#cfe0ff'}" stop-opacity="0"/></radialGradient></defs><circle cx="67" cy="92" r="66" fill="url(#kilau-krus)" opacity="${r1(terang)}"/>` : '')
        + G.o + `<path d="M${G.X(0)} ${G.Y(0)}L${G.X(x2)} ${G.Y(x2 * m)}" stroke="${pas ? H : D}" stroke-width="3" stroke-dasharray="${pas ? 'none' : '7 5'}" stroke-linecap="round"/>` + P.map(([a, b]) => bulat(G.X(a), G.Y(b), J, 6)).join('');
    }
    function segar(){
      const [nama, l, ar, x, y] = Z[n], ml = g.v * .025 * ar, titik = P.find(p => sama(p[0], g.v * .025)), mo = titik ? titik[1] * 16 : 0, bagi = fpb(v[0], v[1]), pas = P.length > 1 && cocok(); gambarkan();
      judul.innerHTML = rumus(tulisR()); angka(titik ? desimal(ml + mo) : '–', titik ? desimal(mo) : '–');
      kata(!P.length ? 'Pilih massa logamnya, lalu bakar.' : P.length < 2 ? `Selisih massanya ${desimal(mo || P[0][1] * 16)} g, itulah oksigennya. Bakar lagi dengan massa lain.` : pas && bagi > 1 ? `Garisnya cocok, tetapi kedua angkanya masih bisa dibagi ${bagi}.` : pas ? `Cocok. Rumus abu ${nama.toLowerCase()} <b>${rumus(tulisR())}</b>.` : `Garis untuk ${rumus(tulisR())} ${v[1] / v[0] > y / x ? 'terlalu curam' : 'terlalu landai'}. Ubah angkanya.`, pas && bagi === 1 ? 'ok' : ''); lapor(isi, {n, pas: pas && bagi === 1});
    }
    pilih(0); susun();
  });
  misi('krus', {magnesium: k => !k.n && k.pas, aluminium: k => k.n === 1 && k.pas, tembaga: k => k.n === 2 && k.pas});

  /* ---------- 10. menyusun kelompok atom sampai puncak spektrometer ---------- */
  buat('spektrum', isi => {
    // atom [lambang, x, y] dan ikatan [a, b, rangkap] tiap molekul
    const Z = [['Cuka', {C: 1, H: 2, O: 1}, 30, 60, 'asam asetat', [['C', -28, 6], ['C', 6, -8], ['O', 8, -40], ['O', 38, 8], ['H', 60, -3], ['H', -50, -6], ['H', -40, 28], ['H', -18, 29]], [[0, 1], [1, 2, 2], [1, 3], [3, 4], [0, 5], [0, 6], [0, 7]]],
      ['Yoghurt', {C: 1, H: 2, O: 1}, 30, 90, 'asam laktat', [['C', -58, 6], ['C', -24, -8], ['C', 12, 8], ['O', 14, 40], ['O', 46, -8], ['H', 67, 4], ['O', -24, -40], ['H', -3, -48], ['H', -26, 16], ['H', -80, -6], ['H', -70, 28], ['H', -48, 29]], [[0, 1], [1, 2], [2, 3, 2], [2, 4], [4, 5], [1, 6], [6, 7], [1, 8], [0, 9], [0, 10], [0, 11]]],
      ['Bayam', {C: 1, H: 1, O: 2}, 45, 90, 'asam oksalat', [['C', -17, 0], ['C', 17, 0], ['O', -34, -29], ['O', 34, 29], ['O', -40, 24], ['H', -62, 15], ['O', 40, -24], ['H', 62, -15]], [[0, 1], [0, 2, 2], [1, 3, 2], [0, 4], [4, 5], [1, 6], [6, 7]]]];
    let n = 0, x = 1; const pilih = segmen(isi, 'Pilih zat', Z.map(z => z[0]), i => { n = i; x = 1; segar(); }); rapikanSegmen(isi); const judul = barisJudul(isi), s = bidang(isi, 254, 'Kelompok atom yang dijajarkan pada sumbu massa sampai puncak dari spektrometer massa');
    const [kurang, tambah] = deret(isi, ['− Kurangi', () => { x--; segar(); }], ['+ Tambah kelompok', () => { x++; segar(); }, 1]), angka = hasil(isi, ['Massa tersusun', 'Puncaknya']), kata = kabar(isi), tulisR = (a, q = 1) => Object.entries(a).map(([z, m]) => z + (m * q > 1 ? m * q : '')).join('');
    function segar(){
      const [nama, a, m, M, kimia, A, B] = Z[n], X = v => 16 + v * 3.24, y0 = 206, pas = m * x === M, lewat = m * x > M; let o = ''; kurang.disabled = x === 1; tambah.disabled = m * (x + 1) > 100;
      judul.innerHTML = `${x > 1 ? x + ' × ' : ''}${rumus(tulisR(a))}${x > 1 ? ` = <span style="color:${pas ? 'var(--ok)' : 'var(--w-d)'}">${rumus(tulisR(a, x))}</span>` : ''}`;
      if(pas){ const cx = 150, cy = 58; o += `<g stroke="var(--muted)" stroke-width="3">${B.map(([p, q, dua]) => { const [, x1, y1] = A[p], [, x2, y2] = A[q], L = Math.hypot(x2 - x1, y2 - y1), u = (y1 - y2) / L * 3, w = (x2 - x1) / L * 3; return (dua ? [1, -1] : [0]).map(t => `<path d="M${r1(cx + x1 + u * t)} ${r1(cy + y1 + w * t)}L${r1(cx + x2 + u * t)} ${r1(cy + y2 + w * t)}"/>`).join(''); }).join('')}</g>` + A.map(([z, p, q]) => atom(z, cx + p, cy + q, 1.25)).join(''); }
      else o += teks(150, 62, '?', 'style="font-size:44px;fill:var(--line)"');
      const kelompok = Object.entries(a).flatMap(([z, q]) => Array(q).fill(z));
      for(let i = 0; i < x; i++) o += `<rect x="${r1(X(m * i) + 1)}" y="152" width="${r1(m * 3.24 - 2)}" height="52" rx="8" fill="color-mix(in srgb,${lewat ? 'var(--bad)' : pas ? 'var(--w-s)' : 'var(--w-d)'} 16%,var(--surface))" stroke="${lewat ? 'var(--bad)' : pas ? 'var(--w-s)' : 'var(--w-d)'}" stroke-width="1.8"/>` + kelompok.map((z, j) => atom(z, X(m * (i + .5)) + (j - (kelompok.length - 1) / 2) * 21, 170, 1.05)).join('') + kecil(X(m * (i + .5)), 197, m);
      o += `<path d="M${X(0)} ${y0}H${X(100)}" stroke="var(--ink)" stroke-width="2"/>` + [0, 20, 40, 60, 80, 100].map(v => `<path d="M${r1(X(v))} ${y0}v5" stroke="var(--ink)" stroke-width="2"/>` + kecil(X(v), y0 + 20, v)).join('') + kecil(X(100), y0 + 40, 'massa (g/mol)', 'end');
      o += `<path d="M${r1(X(M) - 5)} ${y0}L${r1(X(M))} 128L${r1(X(M) + 5)} ${y0}z" fill="var(--w-r)"/>` + teks(X(M), 121, M, warna(U)); s.innerHTML = o; angka(m * x, M);
      kata(pas ? `Tepat di puncaknya. Rumus molekul ${kimia} <b>${rumus(tulisR(a, x))}</b>.` : lewat ? `Kelebihan. ${x} × ${m} = ${x * m}, padahal puncaknya di ${M}.` : `Baru ${x} × ${m} = ${x * m}. Puncaknya di ${M}.`, pas ? 'ok' : lewat ? 'no' : ''); lapor(isi, {n, pas});
    }
    pilih(0); segar();
  });
  misi('spektrum', {cuka: k => !k.n && k.pas, yoghurt: k => k.n === 1 && k.pas, bayam: k => k.n === 2 && k.pas});

  /* ---------- 11. memanaskan kristal sampai airnya habis ---------- */
  buat('terusi', isi => {
    const Z = [['Terusi', 'CuSO4', 3.19, 5, 1], ['Garam Inggris', 'MgSO4', 2.4, 7, 2], ['Gips', 'CaSO4', 2.72, 2, 2]], SISA = [1, .5, .2, .05, 0, 0, 0], N = .02;
    let n = 0, kali = 0, kini = 1, v = [1], henti = () => {}; const pilih = segmen(isi, 'Pilih kristal', Z.map(z => z[0]), i => { n = i; susun(); }), judul = barisJudul(isi), s = bidang(isi, 298, 'Cawan di atas neraca, grafik massa setiap kali selesai dipanaskan, dan dua balok untuk membandingkan mol air dengan mol garam'), massa = f => Z[n][2] + N * Z[n][3] * 18 * f;
    const [panas] = deret(isi, ['Panaskan 5 menit', () => { if(kali < 6){ kali++; henti(); const dari = kini, ke = SISA[kali]; henti = gerakkan(.7, t => { kini = dari + (ke - dari) * t / .7; gambarkan(t < .7); }, segar); } }, 1], ['Ulangi', () => { kali = 0; kini = 1; henti(); segar(); }]), tempat = el('<div style="max-width:210px;margin:0 auto"></div>'); isi.appendChild(tempat); const kata = kabar(isi);
    function susun(){ henti(); kali = 0; kini = 1; tempat.innerHTML = ''; v = langkah(tempat, ['H2O'], 10, segar, 'jumlah'); segar(); }
    const tetap = () => kali > 0 && SISA[kali] === SISA[kali - 1], pas = () => tetap() && v[0] === Z[n][3];
    function gambarkan(api){
      const G = grafik(212, 26, 140, 116, [0, 6, 2], [0, 6, 2], 'kali dipanaskan', 'massa (g)'), air = (massa(1) - massa(kini)) / 18, S = 1330, X0 = 84, ya = pas();
      let o = potong('cawan', 4, 0, 120, 80, 18, 32, 144) + potong('cawan', 4, Z[n][4], 120, 80, 18, 32, 144, `opacity="${r1(Math.min(1, kini * 1.3))}"`) + potong('cawan', 4, 3, 120, 80, 18, 32, 144, `opacity="${r1(1 - kini)}"`);
      if(api) o += [60, 90, 120].map((x, i) => `<path d="M${x} 44c-7 -9 7 -13 0 -24" fill="none" stroke="var(--muted)" stroke-width="2.4" stroke-linecap="round" opacity="${.5 + .2 * i}"/>`).join('');
      o += `<rect x="22" y="126" width="136" height="38" rx="9" fill="var(--surface-2)" stroke="var(--line)" stroke-width="1.5"/><rect x="48" y="132" width="84" height="26" rx="5" fill="#b9d6b4"/><text x="90" y="151" font-size="17" font-weight="800" text-anchor="middle" fill="#1b2a1b">${desimal(+massa(kini).toFixed(2), 2)} g</text>`;
      o += G.o + SISA.slice(0, kali + 1).map((f, i, a) => (i ? `<path d="M${G.X(i - 1)} ${G.Y(massa(a[i - 1]))}L${G.X(i)} ${G.Y(massa(f))}" stroke="${J}" stroke-width="2.4"/>` : '')).join('') + SISA.slice(0, kali + 1).map((f, i) => bulat(G.X(i), G.Y(massa(f)), J, 4.6)).join('');
      o += teks(76, 216, 'mol air', warna(D, 'text-anchor:end')) + `<rect x="${X0}" y="198" width="${r1(Math.max(1, air * S))}" height="26" rx="5" fill="${D}"/>` + teks(76, 256, `${v[0]} × garam`, warna(J, 'text-anchor:end')) + [...Array(v[0])].map((_, i) => `<rect x="${r1(X0 + i * N * S + .8)}" y="238" width="${r1(N * S - 1.6)}" height="26" rx="5" fill="${ya ? H : J}"/>`).join('');
      o += tetap() ? kecil(X0, 290, `garam ${tulis(N, 2)} mol, air ${tulis(air, 2)} mol`, 'start') : kecil(X0, 290, 'massanya belum tetap', 'start'); s.innerHTML = o;
    }
    function segar(){
      kini = SISA[kali]; gambarkan(); const [nama, r, , x] = Z[n], ok = pas(); panas.disabled = kali === 6; judul.innerHTML = `${rumus(r)} · ${tetap() ? '' : '<i>x</i> '}${tetap() ? (v[0] > 1 ? v[0] : '') : ''}${rumus('H2O')}`;
      kata(!kali ? `Massa awalnya ${desimal(massa(1))} g. Panaskan untuk mengusir airnya.` : !tetap() ? `Massanya masih turun. Panaskan lagi sampai tidak berubah.` : ok ? `Sama panjang. Setiap satu ${rumus(r)} ditemani <b>${x} molekul air</b>.` : `Massanya sudah tetap. Airnya ${v[0] < x ? 'masih lebih banyak' : 'lebih sedikit'} daripada ${v[0]} kali garamnya.`, ok ? 'ok' : ''); lapor(isi, {n, pas: ok});
    }
    pilih(0); susun();
  });
  misi('terusi', {terusi: k => !k.n && k.pas, inggris: k => k.n === 1 && k.pas, gips: k => k.n === 2 && k.pas});

  /* ---------- 12. balok mol yang saling terkait ---------- */
  Object.assign(BENTUK, {CaC2: [['Ca', -13, 0], ['C', 6, -4], ['C', 18, 3]], 'Ca(OH)2': [['H', -26, -6], ['H', 26, -6], ['O', -17, 1], ['O', 17, 1], ['Ca', 0, 0]], C2H2: [['H', -18, 0], ['H', 18, 0], ['C', -6.5, 0], ['C', 6.5, 0]], C3H8: [['H', -4, -14], ['H', 5, -14], ['H', -25, -3], ['H', 25, -3], ['C', -14, 3], ['C', 14, 3], ['C', 0, -4], ['H', -20, 13], ['H', -10, 14], ['H', 10, 14], ['H', 20, 13]], CO: [['C', -6.5, 0], ['O', 7, 0]], Fe: [['Fe', 0, 0]], Fe2O3: [['O', -1, -12], ['O', -19, 6], ['O', 18, -5], ['Fe', -9, -2], ['Fe', 9, 5]]});
  buat('rantai', isi => {
    // nama reaksi, lalu pereaksi dan hasil [rumus, koefisien, nama, nama di tombol], dan mol reaksi terbesar
    const R = [['Karbit', [['CaC2', 1, 'karbit', 'Karbit'], ['H2O', 2, 'air', 'Air']], [['Ca(OH)2', 1, 'kapur', 'Kapur'], ['C2H2', 1, 'asetilena', 'Asetilena']], 5], ['Elpiji', [['C3H8', 1, 'propana', 'Propana'], ['O2', 5, 'oksigen', 'Oksigen']], [['CO2', 3, 'karbon dioksida', 'CO₂'], ['H2O', 4, 'air', 'Air']], 3], ['Bijih besi', [['Fe2O3', 1, 'bijih besi', 'Bijih'], ['CO', 3, 'karbon monoksida', 'CO']], [['Fe', 2, 'besi', 'Besi'], ['CO2', 3, 'karbon dioksida', 'CO₂']], 4]], UKURAN = {CaC2: .92, 'Ca(OH)2': .72, C3H8: .78, Fe2O3: .82};
    let n = 0, a = 0, g; const pilih = segmen(isi, 'Pilih reaksi', R.map(r => r[0]), i => { n = i; a = 0; susun(); }), judul = barisJudul(isi), s = bidang(isi, 232, 'Balok mol setiap zat. Setiap balok terbagi menurut koefisiennya, dan semua potongannya sama panjang'), tZat = el('<div></div>'), tGeser = el('<div></div>'); isi.append(tZat, tGeser); const kata = kabar(isi), Z = () => [...R[n][1], ...R[n][2]];
    function susun(){ tZat.innerHTML = ''; const tandai = segmen(tZat, 'Zat yang digeser', Z().map(z => z[3]), i => { a = i; pasangGeser(g.v / Z()[lama][1]); }); rapikanSegmen(tZat); tandai(a); judul.innerHTML = persamaan(R[n][1], R[n][2]); pasangGeser(1); }
    let lama = 0;
    function pasangGeser(x){ const [, c, nama] = Z()[a]; lama = a; tGeser.innerHTML = ''; g = geser(kendali(tGeser), `Mol ${nama}`, [0, c * R[n][3], .5, Math.round(x * c * 2) / 2], v => desimal(v) + ' mol', segar); segar(); }
    function segar(){
      const L = Z(), x = g.v / L[a][1], S = 292 / Math.max(...L.map(z => z[1])) / R[n][3];
      s.innerHTML = L.map(([r, c, nama], i) => { const y = 6 + 48 * i + (i > 1 ? 30 : 0), w = i === a ? J : i > 1 ? H : D, p = x * S; return molekul(r, 26, y + 23, UKURAN[r] || 1) + kecil(56, y + 13, nama, 'start') + teks(354, y + 13, `${kira(c * x) === '=' ? '' : '≈ '}${desimal(c * x)} mol`, warna(w, 'text-anchor:end')) + `<rect x="56" y="${y + 20}" width="292" height="17" rx="5" fill="var(--surface-2)"/>` + [...Array(c)].map((_, j) => `<rect x="${r1(56 + j * p + .8)}" y="${y + 20}" width="${r1(Math.max(0, p - 1.6))}" height="17" rx="${r1(Math.min(5, p / 3))}" fill="${w}"/>`).join(''); }).join('') + `<path d="M26 104v18m-6 -6l6 7l6 -7" fill="none" stroke="var(--ink)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>` + kecil(56, 119, 'menjadi', 'start');
      const f = i => `${kira(L[i][1] * x) === '=' ? '' : 'sekitar '}${desimal(L[i][1] * x)} mol ${L[i][2]}`, tepat = (m, z, v) => n === m && sama(x * L[z][1], v), capai = tepat(0, 3, 4) || tepat(1, 0, 2.5) || tepat(2, 2, 5);
      kata(!g.v ? 'Geser untuk mengisi baloknya.' : a > 1 ? `Untuk mendapat ${f(a)}, perlu ${f(0)} dan ${f(1)}.` : `${f(a)[0].toUpperCase() + f(a).slice(1)} butuh ${f(1 - a)} dan menghasilkan ${f(n ? 2 : 3)}.`, capai ? 'ok' : ''); lapor(isi, {asetilena: tepat(0, 3, 4), oksigen: tepat(1, 0, 2.5), besi: tepat(2, 2, 5)});
    }
    pilih(0); susun();
  });
  misi('rantai', {asetilena: k => k.asetilena, oksigen: k => k.oksigen, besi: k => k.besi});

  /* ---------- 13. penyerap karbon dioksida di dalam kapsul ---------- */
  buat('kabin', isi => {
    // setiap awak 1 kg CO2 sehari; 2 LiOH (24 g/mol) untuk 1 CO2 (44 g/mol)
    let n = 2; const LAJU = 2 * 24 / 44, pilih = segmen(isi, 'Banyaknya awak', ['1 awak', '2 awak', '3 awak'], i => { n = i; segar(); }), s = bidang(isi, 264, 'Jalur hitungan dari massa karbon dioksida ke massa litium hidroksida, dan grafik keduanya terhadap waktu'), k = kendali(isi, true), h = geser(k, 'Lama perjalanan', [1, 14, 1, 6], v => v + ' hari', segar), m = geser(k, 'LiOH yang dibawa', [0, 50, .5, 12], v => desimal(v) + ' kg', segar), kata = kabar(isi);
    function segar(){
      const o = n + 1, D_ = h.v, co2 = o * D_, perlu = co2 * LAJU, sisa = m.v - perlu, aman = sisa > -1e-9, habis = m.v / (o * LAJU), pas = aman && sisa < 1 - 1e-9, G = grafik(92, 104, 256, 118, [0, 14, 2], [0, 50, 10], 'hari', 'kg'), M = 'var(--bad)';
      const kotak = (i, a, b, w) => `<rect x="${1 + 94 * i}" y="3" width="76" height="46" rx="10" fill="color-mix(in srgb,${w} 15%,var(--surface))"/>` + kecil(39 + 94 * i, 21, a) + `<text x="${39 + 94 * i}" y="40" font-size="14.5" font-weight="800" text-anchor="middle" fill="${w}">${b}</text>`, antar = (i, t) => `<path d="M${80 + 94 * i} 26h11m-4 -4.5l4.5 4.5l-4.5 4.5" fill="none" stroke="var(--ink)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>` + kecil(86 + 94 * i, 67, t);
      let g = kotak(0, 'CO₂', `${co2} kg`, J) + kotak(1, 'CO₂', `${tulis(co2 / .044, 0)} mol`, U) + kotak(2, 'LiOH', `${tulis(2 * co2 / .044, 0)} mol`, U) + kotak(3, 'LiOH', `${desimal(perlu, 1)} kg`, H) + antar(0, '÷ 44') + antar(1, '× 2') + antar(2, '× 24');
      for(let i = 0; i < 3; i++) g += gambar('helm', 10, 88 + 48 * i, 46, 46, i < o ? '' : 'opacity=".12"');
      const x1 = G.X(Math.min(D_, habis)); g += G.o + teks(196, 92, 'LiOH tersisa', warna(J, 'font-size:13px')) + teks(348, 92, 'CO₂ menumpuk', warna(M, 'font-size:13px;text-anchor:end')) + `<path d="M${G.X(D_)} 104V222" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="4 4"/>` + `<path d="M${G.X(0)} ${G.Y(m.v)}L${x1} ${G.Y(Math.max(0, sisa))}" stroke="${J}" stroke-width="3.4" stroke-linecap="round"/>` + bulat(x1, G.Y(Math.max(0, sisa)), J, 5) + (aman ? '' : `<path d="M${x1} ${G.Y(0)}L${G.X(D_)} ${G.Y((D_ - habis) * o)}" stroke="${M}" stroke-width="3.4" stroke-linecap="round"/>` + bulat(G.X(D_), G.Y((D_ - habis) * o), M, 5)); s.innerHTML = g;
      kata(!aman ? `LiOH habis sesudah ${desimal(habis, 1)} hari. Setelah itu karbon dioksida menumpuk sampai ${desimal((D_ - habis) * o, 1)} kg.` : pas ? (sisa < .05 ? 'Pas. LiOH-nya habis tepat saat pulang.' : `Cukup sampai pulang, dan hanya tersisa ${desimal(sisa, 1)} kg.`) : `Cukup, tetapi tersisa ${desimal(sisa, 1)} kg. Di roket, setiap kilogram yang tidak perlu harus dikurangi.`, !aman ? 'no' : pas ? 'ok' : ''); lapor(isi, {o, D: D_, m: m.v, aman, pas});
    }
    pilih(2); segar();
  });
  misi('kabin', {sepuluh: k => k.o === 3 && k.D === 10 && k.pas, panjang: k => k.o === 2 && k.D === 14 && k.pas, sendiri: k => k.o === 1 && k.m === 12 && k.D === 11 && k.aman});

  /* ---------- 14. bereaksi sampai salah satunya habis ---------- */
  buat('pembatas', isi => {
    const R = [['Air', ['H2', 2, 8, 4], ['O2', 1, 6, 1], ['H2O', 2], ['hidrogen', 'oksigen']], ['Amonia', ['N2', 1, 6, 1], ['H2', 3, 9, 6], ['NH3', 2], ['nitrogen', 'hidrogen']]];
    let n = 0, v = [], kali = 0, kilat = 0, henti = () => {}; const pilih = segmen(isi, 'Pilih reaksi', R.map(r => r[0]), i => { n = i; susun(); }), judul = barisJudul(isi), s = bidang(isi, 246, 'Kotak pereaksi, kotak hasil reaksi, dan dua balok yang menunjukkan setiap pereaksi cukup untuk berapa kali reaksi'), tempat = el('<div></div>'); isi.appendChild(tempat);
    const [satu] = deret(isi, ['Reaksikan sekali', () => { if(bisa() > kali){ kali++; henti(); henti = gerakkan(.45, t => { kilat = 1 - t / .45; gambarkan(); }, () => { kilat = 0; segar(); }); segar(); } }, 1], ['Ulangi', () => { kali = 0; segar(); }]), kata = kabar(isi), bisa = () => Math.min(v[0] / R[n][1][1], v[1] / R[n][2][1]);
    function susun(){ henti(); kali = kilat = 0; const [, A, B, C] = R[n]; judul.innerHTML = persamaan([A, B], [C]); tempat.innerHTML = ''; v = langkah(tempat, [A[0], B[0]], [A[2], B[2]], () => { kali = 0; segar(); }, 'molekul', [A[3], B[3]], [A[1], B[1]]); segar(); }
    function gambarkan(){
      const [, A, B, C] = R[n], t = [v[0] / A[1], v[1] / B[1]], S = 25, X0 = 104;
      s.innerHTML = kotakMolekul([[A[0], v[0] - A[1] * kali], [B[0], v[1] - B[1] * kali]], 2, 4, 196, 146, 5) + panahReaksi(203, 77, 22) + kotakMolekul([[C[0], C[1] * kali]], 232, 4, 126, 146, 3) + (kilat ? `<circle cx="214" cy="77" r="${r1(12 + 26 * (1 - kilat))}" fill="#ffc44d" opacity="${r1(kilat * .85)}"/>` : '') + kecil(2, 173, 'Cukup untuk berapa kali reaksi?', 'start')
        + [A, B].map((z, i) => { const y = 184 + 32 * i, w = t[i] <= t[1 - i] ? J : D; return teks(96, y + 16, `${v[i]} ${rumusSvg(z[0])}${z[1] > 1 ? ` ÷ ${z[1]}` : ''}`, 'style="text-anchor:end"') + [...Array(t[i])].map((_, j) => `<rect x="${X0 + S * j + 1}" y="${y}" width="${S - 2}" height="22" rx="5" fill="${w}" opacity="${j < kali ? .25 : 1}"/>`).join('') + teks(X0 + S * t[i] + 8, y + 16, `${t[i]} kali`, warna(w, 'text-anchor:start')); }).join('');
    }
    function segar(){
      const [, A, B, C, N] = R[n], q = bisa(), selesai = kali === q, sisa = [v[0] - A[1] * kali, v[1] - B[1] * kali], pas = selesai && !sisa[0] && !sisa[1], i = sisa[0] ? 1 : 0; satu.disabled = selesai; if(!kilat) gambarkan();
      kata(!kali ? `Baru dicampur. Satu kali reaksi memakai ${A[1]} ${rumus(A[0])} dan ${B[1]} ${rumus(B[0])}.` : !selesai ? `Sudah ${kali} kali bereaksi. Bahannya masih cukup.` : pas ? 'Keduanya habis bersamaan. Tidak ada yang tersisa.' : `<b>${N[i][0].toUpperCase() + N[i].slice(1)} habis</b>, jadi reaksinya berhenti. Tersisa ${sisa[1 - i]} ${rumus([A, B][1 - i][0])}, dan terbentuk ${C[1] * kali} ${rumus(C[0])}.`, selesai && kali ? 'ok' : ''); lapor(isi, {n, selesai: selesai && kali > 0, a: sisa[0], b: sisa[1], a0: v[0], b0: v[1]});
    }
    pilih(0); susun();
  });
  misi('pembatas', {pas: k => !k.n && k.selesai && !k.a && !k.b, sisa: k => !k.n && k.selesai && k.b === 2, banyak: k => k.n === 1 && k.selesai && !k.b && k.a > 0 && k.b0 > k.a0});

  /* ---------- 15. soda kue, cuka, dan balon ---------- */
  buat('soda', isi => {
    // NaHCO3 84 g/mol, satu banding satu dengan asam cuka; satu mol gas 24,5 L pada 25 °C
    const J_ = {}, s = bidang(isi, 258, 'Labu berisi cuka dan soda kue dengan balon di lehernya, dan grafik volume gas terhadap massa soda kue'), k = kendali(isi, true), g = geser(k, 'Soda kue', [0, 21, 2.1, 0], v => desimal(v) + ' g', segar), c = geser(k, 'Asam cuka', [.05, .2, .05, .1], v => desimal(v) + ' mol', segar), angka = hasil(isi, ['Volume gas (L)', 'Soda sisa (g)']), kata = kabar(isi);
    function segar(){
      const ns = g.v / 84, nc = c.v, nr = Math.min(ns, nc), V = nr * 24.5, sisa = (ns - nr) * 84, asam = nc - nr, pas = ns > 0 && sama(ns, nc), kunci = nc.toFixed(2); (J_[kunci] ??= new Set()).add(+g.v.toFixed(1));
      const G = grafik(206, 34, 142, 172, [0, 21, 7], [0, 5, 1], 'soda kue (g)', 'gas (L)'), yl = 246 - 16 - 190 * nc, hw = y => 15 + (y - 166) / 68 * 39, w = V > 0 ? 116 * (V / 4.9) ** (1 / 3) : 24, vol = q => Math.min(q / 84, nc) * 24.5;
      let o = `<path d="M${r1(80 - hw(yl))} ${r1(yl)}H${r1(80 + hw(yl))}L134 234Q138 246 126 246H34Q22 246 26 234z" fill="${asam > 1e-9 ? '#f2d77c' : '#a9d6ea'}" opacity=".85"/>`;
      if(sisa > .01){ const r = 12 + 7 * Math.sqrt(sisa); o += `<path d="M${r1(80 - r)} 245A${r1(r)} ${r1(r * .42)} 0 0 1 ${r1(80 + r)} 245z" fill="#fff" stroke="#9aa3b5" stroke-width="1.4"/>`; }
      o += `<path d="M65 142V166L26 234Q22 246 34 246H126Q138 246 134 234L95 166V142" fill="none" stroke="var(--muted)" stroke-width="2.6" stroke-linejoin="round"/>` + gambar('balon', 80 - w / 2, 148 - 1.2 * w, w, 1.2 * w) + `<rect x="62" y="141" width="36" height="13" rx="5" fill="#d8433a" stroke="#a52c26" stroke-width="1"/>`;
      for(const q in J_) if(q !== kunci) o += [...J_[q]].map(m => `<circle cx="${G.X(m)}" cy="${G.Y(Math.min(m / 84, +q) * 24.5)}" r="3" fill="var(--muted)" opacity=".45"/>`).join('');
      const T = [...J_[kunci]].sort((a, b) => a - b); o += G.o + `<path d="M${T.map(m => `${G.X(m)} ${G.Y(vol(m))}`).join('L')}" fill="none" stroke="${D}" stroke-width="2.6" stroke-linejoin="round"/>` + T.map(m => bulat(G.X(m), G.Y(vol(m)), D, 4.4)).join('') + bulat(G.X(g.v), G.Y(V), J, 7); s.innerHTML = o; angka(desimal(V), desimal(sisa, 1));
      kata(!ns ? 'Tambahkan soda kue sedikit demi sedikit.' : pas ? 'Soda kue dan asamnya habis bersamaan.' : asam > 1e-9 ? `Soda kuenya habis. Asamnya masih ${desimal(asam)} mol, jadi balonnya masih bisa membesar.` : `<b>Asamnya habis.</b> Soda kue tersisa ${desimal(sisa, 1)} g, dan balonnya berhenti membesar.`, pas ? 'ok' : ''); lapor(isi, {pas, sisa: sama(sisa, 4.2, .01), balon: sama(V, 4.9, .01)});
    }
    segar();
  });
  misi('soda', {pas: k => k.pas, sisa: k => k.sisa, balon: k => k.balon});
})();
