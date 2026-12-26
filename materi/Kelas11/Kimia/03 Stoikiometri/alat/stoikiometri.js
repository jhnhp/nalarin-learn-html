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
  const rumus = t => t.replace(/([A-Za-z)])(\d+)/g, '$1<sub style="font-size:.68em;line-height:0;vertical-align:-.26em">$2</sub>'), rumusSvg = t => t.replace(/([A-Za-z)])(\d+)/g, '$1<tspan dy="4" font-size=".78em">$2</tspan><tspan dy="-4">\u200b</tspan>');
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
})();
