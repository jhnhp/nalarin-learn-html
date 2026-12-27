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
  const ATOM = {H: ['#eef1f7', 5.5, '#8a93a8'], C: ['#3a3f4a', 8.4, '#79829a'], O: ['#d9302c', 8, '#8f1d1a'], N: ['#3a62d8', 8.2, '#24409a'], S: ['#e8c22a', 10, '#9a7d0e'], Cl: ['#3fa34d', 10, '#236b2e'], Na: ['#8a55c8', 10, '#573089'], Mg: ['#9aa6b8', 9.6, '#5b6678'], Al: ['#a9b3c2', 9.6, '#667083'], Fe: ['#b8743c', 9.6, '#7a4a20'], Cu: ['#cf7a43', 9.6, '#8a4a22'], Ca: ['#7f8ea6', 11, '#4e5a70']};
  const BENTUK = {H2: [['H', -5, 0], ['H', 5, 0]], O2: [['O', -7, 0], ['O', 7, 0]], N2: [['N', -7, 0], ['N', 7, 0]], H2O: [['O', 0, -2], ['H', -8, 6], ['H', 8, 6]], CO2: [['O', -12, 0], ['O', 12, 0], ['C', 0, 0]], NH3: [['H', 0, 7], ['N', 0, -2], ['H', -9, 4], ['H', 9, 4]], CH4: [['H', -9, -6], ['H', 9, -6], ['C', 0, 0], ['H', -8, 8], ['H', 8, 8]]};
  if(!document.getElementById('kilau-atom')) document.body.insertAdjacentHTML('beforeend', '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><radialGradient id="kilau-atom" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#fff" stop-opacity=".8"/><stop offset=".42" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></radialGradient></defs></svg>');
  const atom = (a, x, y, s = 1) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(ATOM[a][1] * s)}" fill="${ATOM[a][0]}" stroke="${ATOM[a][2]}" stroke-width="${r1(1.1 * s)}"/><circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(ATOM[a][1] * s)}" fill="url(#kilau-atom)"/>`;
  const molekul = (j, x, y, s = 1, a = '') => `<g ${a}>${BENTUK[j].map(([t, u, v]) => atom(t, x + u * s, y + v * s, s)).join('')}</g>`;
  // kotak berisi molekul yang berjajar rapi; daftar = [['H2', 4], ['O2', 2]]
  const kotakMolekul = (daftar, x, y, w, h, kol = 4, tanda = '') => {
    const semua = daftar.flatMap(([j, n]) => [...Array(Math.floor(n + 1e-9)).fill([j, 1]), ...(n % 1 > 1e-9 ? [[j, .5]] : [])]), br = Math.max(1, Math.ceil(semua.length / kol)), u = w / kol, t = Math.min(40, (h - 10) / br), s = Math.min(1, t / 31, u / 35);
    return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="var(--surface-2)" ${tanda}/>` + semua.map(([j, q], i) => { const a = x + u * (i % kol + .5), b = y + h / 2 + (Math.floor(i / kol) - (br - 1) / 2) * t; return molekul(j, a, b, s, q < 1 ? 'opacity=".32"' : '') + (q < 1 ? `<circle cx="${r1(a)}" cy="${r1(b)}" r="${r1(16 * s)}" fill="none" stroke="var(--bad)" stroke-width="2" stroke-dasharray="4 3"/>` : ''); }).join('');
  };
  const persamaan = (kiri, kanan, kali = 1) => { const satu = ([z, c]) => `<span style="white-space:nowrap">${c * kali === 1 ? '' : `<span style="color:var(--w-j)">${desimal(c * kali)}</span> `}${rumus(z)}</span>`; return kiri.map(satu).join(' + ') + ' → ' + kanan.map(satu).join(' + '); };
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
  // sederet koefisien dengan tombol − dan +; v berisi nilainya
  const langkah = (isi, nama, maks, ubah) => {
    const d = el(`<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(138px,1fr));gap:8px;margin-top:10px">${nama.map(z => `<div style="display:grid;grid-template-columns:36px 1fr 36px;align-items:center;text-align:center;background:var(--surface-2);border-radius:13px;padding:6px"><button type="button" class="btn sm" aria-label="Kurangi koefisien ${z}" style="padding:0;height:40px;font-size:20px">−</button><span style="font-size:14px;line-height:1.25;white-space:nowrap"><b style="display:block;font:800 20px/1.15 var(--display)">1</b>${rumus(z)}</span><button type="button" class="btn sm" aria-label="Tambah koefisien ${z}" style="padding:0;height:40px;font-size:20px">+</button></div>`).join('')}</div>`), v = nama.map(() => 1);
    isi.appendChild(d); [...d.children].forEach((c, i) => { const [a, , b] = c.children, isiKan = () => { c.querySelector('b').textContent = v[i]; a.disabled = v[i] === 1; b.disabled = v[i] === maks; }; a.onclick = () => { v[i]--; isiKan(); ubah(); }; b.onclick = () => { v[i]++; isiKan(); ubah(); }; isiKan(); }); return v;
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
})();
