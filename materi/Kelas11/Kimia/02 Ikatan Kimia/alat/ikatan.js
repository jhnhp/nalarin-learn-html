/* Alat bab Ikatan Kimia. Bola atom, elektron, dan molekulnya digambar di sini; latar Blender ada di contoh/blender/adegan_k11_ikatan.py.
   Warna: elektron biru, dan jingga kalau asalnya dari atom pasangannya. Muatan positif merah, negatif biru. Hijau gaya tarik, ungu resultan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, panahTepi} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', M = 'var(--bad)', SAMAR = 'var(--muted)', TINTA = 'var(--ink)';
  const r1 = v => +v.toFixed(1), batas = (v, a, b) => Math.max(a, Math.min(b, v)), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const kecil = (x, y, t, a = 'middle', w = SAMAR) => teks(x, y, t, `style="fill:${w};font-size:13px;font-weight:600;text-anchor:${a}"`);
  const rapat = t => t.replace(/ ([=≈+−×:]) /g, '\u00a0$1\u00a0').replace(/(\d) (°C|pm|kJ|elektron|pasang|atom)(?![\wÀ-ÿ])/g, '$1\u00a0$2');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el(`<div class="deret">${T.map(([t, , utama, ket]) => `<button type="button" class="btn sm${utama ? ' primary' : ''}"${ket ? ` aria-label="${ket}"` : ''}>${t}</button>`).join('')}</div>`); isi.appendChild(d); T.forEach(([, fn], i) => { d.children[i].onclick = fn; }); return [...d.children]; };
  const pilihan = (isi, label, nama, fn) => { const t = segmen(isi, label, nama, fn); isi.lastChild.querySelectorAll('button').forEach(b => { b.style.cssText = 'padding:8px 9px;min-width:36px'; }); return t; };
  // gerak terus-menerus selama alatnya tampak di layar; satu gambar diam kalau siswa memilih mengurangi gerak
  const hidup = (s, fn) => { let n = 0, awal; if(matchMedia('(prefers-reduced-motion: reduce)').matches) return fn(.3); const detak = kini => { awal ??= kini; fn((kini - awal) / 1000); n = requestAnimationFrame(detak); }; new IntersectionObserver(([e]) => { cancelAnimationFrame(n); if(e.isIntersecting) n = requestAnimationFrame(detak); }).observe(s); };

  /* ---------- atom ---------- */
  document.body.insertAdjacentHTML('beforeend', '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><radialGradient id="ik-kilap" cx=".34" cy=".28" r=".78"><stop offset="0" stop-color="#fff" stop-opacity=".8"/><stop offset=".42" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="#000" stop-opacity=".34"/></radialGradient></defs></svg>');
  const ATOM = {H: '#eef1f6', C: '#3d434f', N: '#3a62d8', O: '#d9302c', F: '#8fce5a', Cl: '#3a9f47', Br: '#9c3b22', I: '#5b2d82', S: '#e8c22a', P: '#ee8a2c', B: '#eaa49c', Be: '#a9c38c', Si: '#cdb38b', Xe: '#3fa9b5', Li: '#b08be6', Na: '#8a5bd0', K: '#7040bd', Mg: '#7b83cf', Ca: '#6a72b8', Al: '#a3adc0'}, GELAP = ['H', 'F', 'S', 'P', 'B', 'Be', 'Si', 'Al', 'Li'];
  const NAMA = {H: 'Hidrogen', He: 'Helium', Li: 'Litium', Be: 'Berilium', B: 'Boron', C: 'Karbon', N: 'Nitrogen', O: 'Oksigen', F: 'Fluorin', Ne: 'Neon', Na: 'Natrium', Mg: 'Magnesium', Al: 'Aluminium', Si: 'Silikon', P: 'Fosfor', S: 'Belerang', Cl: 'Klorin', Ar: 'Argon', K: 'Kalium', Ca: 'Kalsium', Br: 'Bromin', I: 'Iodin', Xe: 'Xenon'};
  const bola = (x, y, r, sim, t = sim, a = '') => `<g ${a}><circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r)}" fill="${ATOM[sim] || sim}"/><circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r)}" fill="url(#ik-kilap)"/>${t ? `<text x="${r1(x)}" y="${r1(y + Math.max(13, Math.min(18, r * .8)) * .36)}" font-size="${r1(Math.max(13, Math.min(18, r * .8)))}" font-weight="800" text-anchor="middle" fill="${GELAP.includes(sim) ? '#1b2136' : '#fff'}">${t}</text>` : ''}</g>`;
  const elektron = (x, y, w = D, r = 5.2, a = '') => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" style="fill:${w}" stroke="var(--surface)" stroke-width="1.5" ${a}/>`;
  const susun = n => { const k = []; for(const muat of [2, 8, 8, 2]){ if(n <= 0) break; k.push(Math.min(n, muat)); n -= muat; } return k; };   // cukup untuk nomor atom 1–20
  // atom dengan kulitnya; elektron ke-i di kulit terluar memakai warna(i)
  const letakKulit = (cx, cy, r, n, i, putar = 0) => { const a = 2 * Math.PI * i / Math.max(n, 1) - Math.PI / 2 + putar; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; };
  const kulit = (cx, cy, isi, sim, {r0 = 30, jarak = 20, inti = 19, warna = () => D, redup = 1} = {}) => `<g opacity="${redup}">` + isi.map((n, k) => { const r = r0 + k * jarak, luar = k === isi.length - 1; return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="var(--line-2)" stroke-width="1.6"/>` + [...Array(n)].map((_, i) => { const [x, y] = letakKulit(cx, cy, r, n, i, k * .3); return elektron(x, y, luar ? warna(i) : D, luar ? 5.6 : 4.4); }).join(''); }).join('') + bola(cx, cy, inti, sim) + '</g>';
  const muatan = q => q ? (Math.abs(q) > 1 ? Math.abs(q) : '') + (q > 0 ? '+' : '−') : '0';
  // lencana muatan di dekat atom
  const lencana = (x, y, q, r = 10) => { const t = muatan(q), w = t.length > 1 ? 30 : 21; return q ? `<rect x="${r1(x - w / 2)}" y="${r1(y - r)}" width="${w}" height="${2 * r}" rx="${r}" style="fill:${q > 0 ? M : D}" stroke="var(--surface)" stroke-width="2"/><text x="${r1(x)}" y="${r1(y + 5)}" font-size="14" font-weight="800" text-anchor="middle" fill="#fff">${t}</text>` : ''; };

  /* ---------- 1. melepas atau menerima elektron sampai susunannya seperti gas mulia ---------- */
  buat('stabil', isi => {
    const Z = {Li: 3, O: 8, Na: 11, Mg: 12, S: 16, Cl: 17, K: 19}, S = Object.keys(Z), MULIA = {2: 'He', 10: 'Ne', 18: 'Ar'}, cx = 118, cy = 118; let i = 6, q = 0, henti = () => {};
    const tandai = pilihan(isi, 'Pilih atom', S, k => { i = k; q = 0; segar(); }), s = bidang(isi, 236, 'Atom dengan kulit elektronnya, dan gas mulia terdekat sebagai pembanding'); s.style.marginTop = '10px';
    const [lepas, terima] = deret(isi, ['Lepas 1', () => pindah(1)], ['Terima 1', () => pindah(-1)], ['↺', () => { q = 0; segar(); }, 0, 'Ulangi']), angka = hasil(isi, ['Susunan', 'Muatan']), kata = kabar(isi);
    const dekat = z => [2, 10, 18].reduce((a, b) => Math.abs(b - z) <= Math.abs(a - z) ? b : a);
    function pindah(d){
      henti(); const r = 30 + 20 * (susun(Z[S[i]] - Math.min(q, q + d)).length - 1); q += d; segar(); const dekatInti = [cx + r * .7, cy - r * .7], jauh = [cx + r * .7 + 60, cy - r * .7 - 34], [a, b] = d > 0 ? [dekatInti, jauh] : [jauh, dekatInti], g = Alat.svg('g', {}, s);
      henti = gerakkan(.5, t => { const u = t / .5; g.innerHTML = u < 1 ? elektron(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, J, 6, `opacity="${r1(d > 0 ? 1 - u : 1)}"`) : ''; });
    }
    function segar(){
      const sim = S[i], z = Z[sim], e = z - q, k = susun(e), target = dekat(z), penuh = MULIA[e], mulia = MULIA[penuh ? e : target], valensi = susun(z).at(-1), n = Math.abs(q), cara = q > 0 ? 'melepas' : 'menerima'; lepas.disabled = e <= 1 || q >= 7; terima.disabled = q <= -7 || e >= 18;
      s.innerHTML = kulit(cx, cy, k, sim, {warna: () => penuh ? H : J}) + lencana(cx + 19, cy - 18, q)
        + kulit(294, 118, susun(penuh ? e : target), '#8b93a8', {r0: 24, jarak: 15, inti: 15, warna: () => H, redup: .85}).replace(/<text[^]*?<\/text>/, '') + `<text x="294" y="123" font-size="14" font-weight="800" text-anchor="middle" fill="#fff">${mulia}</text>` + kecil(294, 196, NAMA[mulia]) + teks(228, 126, penuh ? '=' : '≠', `style="font-size:24px;fill:${penuh ? H : SAMAR}"`);
      angka(k.join('.'), q ? n + (q > 0 ? '+' : '−') : 'netral');
      kata(!q ? `${NAMA[sim]} punya ${valensi} elektron di kulit luar. Buat susunannya sama dengan gas mulia.` : penuh ? (e === target ? `Setelah ${cara} ${n} elektron, susunannya sama dengan <b>${NAMA[penuh].toLowerCase()}</b>.${e === 2 ? ' Kulit luarnya cukup berisi 2.' : ''}` : `Susunannya juga penuh, tetapi harus ${cara} ${n} elektron. Cari jalan yang lebih pendek.`) : `Baru ${cara} ${n} elektron. Kulit luarnya belum seperti gas mulia.`, penuh && e === target ? 'ok' : ''); lapor(isi, {sim, q});
    }
    tandai(i); segar();
  });
  misi('stabil', {kalium: k => k.sim === 'K' && k.q === 1, belerang: k => k.sim === 'S' && k.q === -2, litium: k => k.sim === 'Li' && k.q === 1});
})();
