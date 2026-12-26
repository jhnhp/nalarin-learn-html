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
})();
