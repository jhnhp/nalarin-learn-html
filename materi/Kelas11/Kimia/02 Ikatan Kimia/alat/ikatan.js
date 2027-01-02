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

  /* ---------- 2. elektron pindah dari logam ke nonlogam sampai tidak ada yang tersisa ---------- */
  buat('serah', isi => {
    const L = {Na: 1, K: 1, Mg: 2, Ca: 2, Al: 3}, N = {Cl: 1, O: 2, S: 2, N: 3}, SL = Object.keys(L), SN = Object.keys(N); let a = 0, b = 0, t = 0, henti = () => {};
    const ta = pilihan(isi, 'Pilih logam', SL, i => { a = i; ulang(); }), tb = pilihan(isi, 'Pilih nonlogam', SN, i => { b = i; ulang(); }); isi.children[1].style.marginTop = '8px';
    const s = bidang(isi, 248, 'Atom logam di kiri dan atom nonlogam di kanan, masing-masing dengan elektron valensinya'); s.style.marginTop = '8px'; const k = kendali(isi), na = geser(k, 'Banyak atom logam', [1, 3, 1, 1], v => v + ' atom', ulang), nb = geser(k, 'Banyak atom nonlogam', [1, 3, 1, 1], v => v + ' atom', ulang);
    deret(isi, ['Pindahkan elektron', jalan, 1]); const angka = hasil(isi, ['Elektron pindah', 'Rumus']), kata = kabar(isi), Y = n => n === 1 ? [124] : n === 2 ? [76, 172] : [44, 124, 204];
    // delapan tempat di sekeliling nonlogam; yang kosong selalu di sisi kiri, menghadap logam
    const TEMPAT = [[34, -7], [34, 7], [-7, -34], [7, -34], [7, 34], [-7, 34], [-34, 7], [-34, -7]], dariLogam = (v, i) => { const q = (i - (v - 1) / 2) * .62; return [35 * Math.cos(q), 35 * Math.sin(q)]; };
    function segar(){
      const l = SL[a], n = SN[b], v = L[l], c = N[n], yl = Y(na.v), yn = Y(nb.v), beri = [], lubang = []; yl.forEach((y, j) => { for(let i = 0; i < v; i++) beri.push([j, 78 + dariLogam(v, i)[0], y + dariLogam(v, i)[1]]); }); yn.forEach((y, j) => { for(let i = 8 - c; i < 8; i++) lubang.push([j, 282 + TEMPAT[i][0], y + TEMPAT[i][1]]); });
      const pindah = Math.min(beri.length, lubang.length), jadi = t >= 1, qL = yl.map((_, j) => beri.slice(0, pindah).filter(e => e[0] === j).length), qN = yn.map((_, j) => lubang.slice(0, pindah).filter(e => e[0] === j).length); let o = '';
      yl.forEach((y, j) => { o += bola(78, y, jadi && qL[j] ? 19 : 24, l) + (jadi ? lencana(98, y - 21, qL[j]) : ''); }); yn.forEach((y, j) => { o += bola(282, y, jadi && qN[j] ? 26 : 24, n) + TEMPAT.slice(0, 8 - c).map(p => elektron(282 + p[0], y + p[1])).join(''); });
      lubang.forEach(([, x, y], i) => { if(!(jadi && i < pindah)) o += `<circle cx="${r1(x)}" cy="${r1(y)}" r="5.4" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="2.5 2.5"/>`; });
      beri.forEach(([, x, y], i) => { const [, X, W] = lubang[i] || [0, x, y], u = i < pindah ? batas(t * 1.5 - i / Math.max(1, pindah) * .5, 0, 1) : 0, e = u * u * (3 - 2 * u); o += elektron(x + (X - x) * e, y + (W - y) * e - 26 * Math.sin(Math.PI * e), J, 5.8); }); if(jadi) yn.forEach((y, j) => { o += lencana(311, y - 26, -qN[j]); });
      s.innerHTML = o + (t === 0 ? kecil(180, 122, 'elektron') + panahTepi(152, 134, 208, 134, H, 4) : ''); const sisa = beri.length - lubang.length, bagi = (p, q) => q ? bagi(q, p % q) : p, f = bagi(na.v, nb.v), x = na.v / f, y = nb.v / f, kecilkan = n => n > 1 ? `<sub>${n}</sub>` : '', rumus = `${l}${kecilkan(x)}${n}${kecilkan(y)}`;
      angka(jadi ? String(pindah) : '–', '–'); if(jadi && !sisa) isi.querySelectorAll('.angka b')[1].innerHTML = rumus;
      kata(!jadi ? `Tiap atom ${l} bisa melepas ${v} elektron. Tiap atom ${n} butuh ${c}.` : sisa > 0 ? `Masih ada ${sisa} elektron yang belum punya tempat. Tambah atom ${n}.` : sisa < 0 ? `Masih ada ${-sisa} tempat kosong. Tambah atom ${l}.` : f > 1 ? `Sudah pas. Perbandingan ${na.v} : ${nb.v} disederhanakan, jadi rumusnya <b>${rumus}</b>.` : `Pas! Semua ion sudah oktet, dan rumusnya <b>${rumus}</b>.`, jadi ? sisa ? 'no' : 'ok' : ''); if(jadi) lapor(isi, {pas: !sisa, x, y});
    }
    function jalan(){ henti(); henti = gerakkan(1.1, d => { t = Math.min(.999, d / 1.1); segar(); }, () => { t = 1; segar(); }); }
    function ulang(){ henti(); t = 0; segar(); }
    ta(0); tb(0); segar();
  });
  misi('serah', {satudua: k => k.pas && k.x === 1 && k.y === 2, duasatu: k => k.pas && k.x === 2 && k.y === 1, tigadua: k => k.pas && k.x === 3 && k.y === 2});

  /* ---------- 3. lapisan ion yang digeser ---------- */
  buat('kisi', isi => {
    const s = bidang(isi, 226, 'Empat baris ion yang berselang-seling. Dua baris atas bisa digeser.'), k = kendali(isi), g = geser(k, 'Geser lapisan atas', [0, 100, 5, 0], v => v ? v + '% jarak antarion' : 'belum digeser', ubah), kata = kabar(isi), P = 42; let renggang = 0, henti = () => {};
    const ion = (x, y, na, a = '') => bola(x, y, na ? 15 : 20, na ? 'Na' : 'Cl', na ? '+' : '−', a);
    function gambarnya(){
      const v = g.v / 100, dx = v * P, pecah = v >= .7; let o = ''; for(let r = 0; r < 4; r++) for(let c = 0; c < 7; c++) o += ion(32 + c * P + (r < 2 ? dx : 0), 61 + r * 40 + (r < 2 ? -renggang : 9), (r + c) % 2 === 0);
      if(v < .7) for(let c = 0; c < 7; c++) o += `<path d="M${r1(32 + c * P + dx)} ${119}L${r1(32 + c * P)} ${133}" style="stroke:${H}" stroke-width="${r1(5 - v * 5)}" stroke-linecap="round"/>`; else for(let c = 1; c < 7; c++){ const x = 32 + c * P + (dx > 40 ? 0 : dx * .5), y = 122 - renggang / 2; o += panahTepi(x, y - 2, x, y - 20, M, 4) + panahTepi(x, y + 6, x, y + 24, M, 4); }
      s.innerHTML = o; kata(v === 0 ? 'Setiap ion berhadapan dengan ion yang muatannya berlawanan. Tarikannya (hijau) kuat.' : v < .7 ? 'Tarikannya melemah karena ion yang berlawanan mulai menjauh.' : 'Ion yang bermuatan <b>sama</b> berhadapan dan saling tolak. Kristalnya terbelah rata.', pecah ? 'no' : '');
    }
    function ubah(){ const tuju = g.v >= 70 ? 40 : 0, dari = renggang; henti(); if(tuju === dari){ gambarnya(); return kirim(); } henti = gerakkan(.35, t => { renggang = dari + (tuju - dari) * t / .35; gambarnya(); }, () => { renggang = tuju; gambarnya(); kirim(); }); }
    const kirim = () => lapor(isi, {v: g.v}); gambarnya();
  });
  misi('kisi', {hadap: k => k.v === 100});

  /* ---------- 3b. uji daya hantar: ion yang bebas bergerak menyalakan lampu ---------- */
  document.body.insertAdjacentHTML('beforeend', '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><radialGradient id="ik-cahaya"><stop offset="0" stop-color="#ffd84a" stop-opacity=".95"/><stop offset=".4" stop-color="#ffd84a" stop-opacity=".35"/><stop offset="1" stop-color="#ffd84a" stop-opacity="0"/></radialGradient></defs></svg>');
  // lampu dan baterai: rangkaian uji dengan dua batang karbon di x = 128 dan 232
  const rangkaian = nyala => '<path d="M20 35H10V10H336V57H306M298 62V71H232V96M104 35H128V96" fill="none" stroke="var(--ink)" stroke-width="2.4" stroke-linejoin="round"/><rect x="15" y="29" width="8" height="12" rx="2" fill="#aab2c2"/><rect x="22" y="22" width="84" height="26" rx="6" fill="#2d3344"/><path d="M28 22H74V48H28a6 6 0 0 1-6-6V28a6 6 0 0 1 6-6Z" fill="#e9b23c"/><text x="46" y="41" text-anchor="middle" font-size="17" font-weight="800" fill="#1b2136">+</text><text x="90" y="41" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">−</text>'
    + (nyala ? '<circle cx="298" cy="38" r="46" fill="url(#ik-cahaya)"/>' : '') + `<rect x="289" y="50" width="18" height="13" rx="3" fill="#8b93a8"/><circle cx="298" cy="37" r="16" fill="${nyala ? '#fff1a8' : 'var(--surface-2)'}" stroke="${nyala ? '#e0a100' : 'var(--line-2)'}" stroke-width="2"/><path d="M291 47V38l3.5-5 3.5 5 3.5-5 3.5 5v9" fill="none" stroke="${nyala ? '#d98200' : 'var(--muted)'}" stroke-width="2" stroke-linejoin="round"/>`;
  buat('hantar', isi => {
    const Z = ['Kristal', 'Lelehan', 'Larutan', 'Air gula']; let i = 0; const tandai = pilihan(isi, 'Pilih zat yang diuji', Z, n => { i = n; segar(); }), s = bidang(isi, 236, 'Dua batang karbon dicelupkan ke zat yang diuji, dihubungkan ke baterai dan lampu'); s.style.marginTop = '10px'; const angka = hasil(isi, ['Lampu', 'Ionnya']), kata = kabar(isi);
    s.innerHTML = '<g></g><g></g><g></g>'; const [dasar, isiGelas, depan] = s.children, acak = n => { const x = Math.sin(n * 91.7) * 4375.5; return x - Math.floor(x); };
    const air = (x, y, q) => `<g transform="translate(${r1(x)} ${r1(y)}) rotate(${r1(q)})" opacity=".5"><circle cx="-4" cy="3" r="2.6" fill="#eef1f6" stroke="#8b93a8" stroke-width=".6"/><circle cx="4" cy="3" r="2.6" fill="#eef1f6" stroke="#8b93a8" stroke-width=".6"/><circle r="4" fill="#d9302c"/></g>`;
    let kini = .3; function gerak(w){
      kini = w; let o = ''; const x0 = 100, l = 160;
      if(i === 0) for(let r = 0; r < 4; r++) for(let c = 0; c < 5; c++) o += bola(146 + c * 17 + Math.sin(w * 13 + r * 3 + c) * .7, 164 + r * 17 + Math.cos(w * 12 + c * 2 + r) * .7, (r + c) % 2 ? 9.4 : 7.6, (r + c) % 2 ? 'Cl' : 'Na', '');
      else{
        if(i > 1) for(let n = 0; n < 26; n++) o += air(106 + 148 * acak(n) + 4 * Math.sin(w * 1.3 + n), 132 + 92 * acak(n + 40) + 3 * Math.cos(w + n), 360 * acak(n + 80) + 40 * Math.sin(w * .8 + n));
        const banyak = i === 1 ? 18 : i === 2 ? 10 : 7; for(let n = 0; n < banyak; n++){ const y = 134 + 86 * ((n * .618 + .1) % 1) + 3 * Math.sin(w * 2 + n * 2), kation = n % 2; if(i === 3){ const x = 116 + 128 * acak(n + 7) + 7 * Math.sin(w * .9 + n * 1.7); o += `<path d="M9 0L4.5 7.8H-4.5L-9 0L-4.5 -7.8H4.5Z" transform="translate(${r1(x)} ${r1(y)}) rotate(${r1(30 * Math.sin(w * .7 + n))})" fill="#fbf3df" stroke="#b58a45" stroke-width="2"/>`; } else{ const f = (acak(n + 3) + w * (.09 + .05 * acak(n + 9))) % 1, x = kation ? x0 + l * (1 - f) : x0 + l * f, pudar = Math.min(1, f * 9, (1 - f) * 9); o += bola(x, y, kation ? 7.8 : 10, kation ? 'Na' : 'Cl', kation ? '+' : '−', `opacity="${r1(pudar)}"`); } }
      }
      isiGelas.innerHTML = o;
    }
    function segar(){
      const nyala = i === 1 || i === 2, warna = ['', '#ffb35a', '#9fd4ee', '#9fd4ee'][i]; dasar.innerHTML = rangkaian(nyala) + (warna ? `<path d="M92 124H268V218a10 10 0 0 1-10 10H102a10 10 0 0 1-10-10Z" fill="${warna}" fill-opacity=".34"/>` : '') + [128, 232].map(x => `<rect x="${x - 5}" y="92" width="10" height="122" rx="3" fill="#3a3f4c"/><rect x="${x - 3.5}" y="92" width="2.5" height="122" fill="#fff" opacity=".25"/>`).join('');
      depan.innerHTML = '<path d="M84 100Q92 102 92 112V218a10 10 0 0 0 10 10H258a10 10 0 0 0 10-10V112Q268 102 276 100" fill="none" stroke="var(--line-2)" stroke-width="3" stroke-linecap="round"/>' + kecil(112, 90, 'negatif', 'end') + kecil(248, 90, 'positif', 'start');
      angka(nyala ? 'menyala' : 'mati', ['terkunci', 'bergerak', 'bergerak', 'tidak ada'][i]); kata(['Ionnya ada, tetapi terkunci di kisi. Tidak ada yang membawa muatan.', 'Panas melepaskan ion dari kisinya. Ion positif bergerak ke batang negatif, ion negatif ke batang positif.', 'Molekul air memisahkan ion-ionnya, jadi ionnya bebas bergerak.', 'Gula larut sebagai molekul yang netral. Tidak ada ion yang membawa muatan.'][i], nyala ? 'ok' : ''); gerak(kini); lapor(isi, {i});
    }
    tandai(0); segar(); hidup(s, gerak);
  });
  misi('hantar', {leleh: k => k.i === 1, larut: k => k.i === 2, gula: k => k.i === 3});

  /* ---------- 4. dua atom hidrogen didekatkan; energinya kurva Morse dengan 436 kJ/mol, 74 pm, dan a = 1,94 per ångström ---------- */
  const jalur = (P, w, a = '') => `<path d="M${P.map(p => r1(p[0]) + ' ' + r1(p[1])).join('L')}" fill="none" stroke="${w}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" ${a}/>`;
  buat('dekat', isi => {
    const E = r => 436 * ((1 - Math.exp(-.0194 * (r - 74))) ** 2 - 1), s = bidang(isi, 288, 'Dua atom hidrogen, dan grafik energinya terhadap jarak kedua inti'), k = kendali(isi), g = geser(k, 'Jarak kedua inti', [30, 300, 2, 260], v => v + ' pm', segar), angka = hasil(isi, ['Jarak', 'Energi (kJ/mol)']), kata = kabar(isi), X = r => 46 + (r - 30) / 270 * 300, Y = e => 268 - (batas(e, -500, 260) + 500) / 760 * 128;
    s.innerHTML = '<g></g><g></g><g></g>'; const [atas, titik, grafik] = s.children; let kini = 0;
    function gerak(w){ kini = w; const r = g.v, d = r * .62 / 2, campur = batas((190 - r) / 80, 0, 1), c = 66; titik.innerHTML = [0, 1].map(i => { const q = w * 2.6 + i * Math.PI, sx = i ? d : -d, sendiri = [sx + 27 * Math.cos(q), 27 * Math.sin(q)], bersama = [(d + 26) * Math.cos(q * .8), 24 * Math.sin(q * 1.6 + i)]; return elektron(180 + sendiri[0] * (1 - campur) + bersama[0] * campur, c + sendiri[1] * (1 - campur) + bersama[1] * campur, i ? J : D, 5.6); }).join(''); }
    function segar(){
      const r = g.v, e = E(r), d = r * .62 / 2, tumpang = batas((200 - r) / 130, 0, 1), c = 66; atas.innerHTML = [-1, 1].map(i => `<circle cx="${r1(180 + i * d)}" cy="${c}" r="46" style="fill:${D}" fill-opacity=".13"/><circle cx="${r1(180 + i * d)}" cy="${c}" r="28" style="fill:${D}" fill-opacity=".14"/>`).join('') + `<ellipse cx="180" cy="${c}" rx="${r1(12 + d * .5)}" ry="24" style="fill:${D}" fill-opacity="${r1(tumpang * .34)}"/>` + [-1, 1].map(i => `<circle cx="${r1(180 + i * d)}" cy="${c}" r="9" style="fill:${M}"/><text x="${r1(180 + i * d)}" y="${c + 5}" text-anchor="middle" font-size="15" font-weight="800" fill="#fff">+</text>`).join('')
        + (r < 60 ? panahTepi(180 - d - 14, c, 180 - d - 44, c, M, 4) + panahTepi(180 + d + 14, c, 180 + d + 44, c, M, 4) : r > 84 && r < 220 ? panahTepi(180 - d - 34, c + 40, 180 - d - 6, c + 40, H, 4) + panahTepi(180 + d + 34, c + 40, 180 + d + 6, c + 40, H, 4) : '');
      const P = [...Array(91)].map((_, i) => 30 + i * 3).filter(v => E(v) < 260).map(v => [X(v), Y(E(v))]); grafik.innerHTML = `<path d="M46 ${r1(Y(0))}H350" stroke="var(--line-2)" stroke-dasharray="4 4"/><path d="M46 136V270H350" fill="none" stroke="var(--ink)" stroke-width="1.6"/>` + kecil(4, 130, 'energi', 'start') + kecil(350, 286, 'jarak kedua inti', 'end') + kecil(40, Y(0) + 4.5, '0', 'end') + jalur(P, D) + `<circle cx="${r1(X(r))}" cy="${r1(Y(e))}" r="7" style="fill:${e > 0 ? M : Math.abs(r - 74) < 5 ? H : J}" stroke="var(--surface)" stroke-width="2.5"/>`;
      angka(r + ' pm', tulis(e, 0)); const pas = Math.abs(r - 74) <= 2; kata(r > 200 ? 'Masih jauh. Elektronnya milik atom masing-masing.' : r > 84 ? 'Setiap inti mulai menarik elektron atom sebelah. Energinya turun.' : r >= 64 ? (pas ? '<b>Energinya paling rendah.</b> Di jarak ini ikatannya terbentuk. Panjang ikatan hidrogen 74 pm.' : 'Hampir sampai di dasar lembah.') : e > 0 ? 'Terlalu dekat! Kedua inti saling tolak dan energinya melonjak.' : 'Kedua inti mulai saling tolak. Energinya naik lagi.', pas ? 'ok' : e > 0 ? 'no' : ''); gerak(kini); lapor(isi, {r, e});
    }
    segar(); hidup(s, gerak);
  });
  misi('dekat', {lembah: k => Math.abs(k.r - 74) <= 2, tolak: k => k.e > 0});

  /* ---------- 4b. dua karbon: makin banyak pasangan yang dibagi, makin sedikit tempat untuk hidrogen. Panjang dan energi dari OpenStax Chemistry 2e ---------- */
  buat('rangkap', isi => {
    const DATA = [0, [154, 345, 'etana', 'C₂H₆'], [134, 611, 'etena', 'C₂H₄'], [120, 837, 'etuna', 'C₂H₂']], s = bidang(isi, 190, 'Dua atom karbon dengan pasangan elektron yang dipakai bersama, dan atom hidrogen di tepinya'), k = kendali(isi), a = geser(k, 'Pasangan di antara karbon', [1, 3, 1, 1], v => v + ' pasang', segar), b = geser(k, 'Hidrogen tiap karbon', [0, 3, 1, 1], v => v + ' atom', segar), angka = hasil(isi, ['Panjang C–C (pm)', 'Energi (kJ/mol)']), kata = kabar(isi), ABU = '#7d8598';
    function segar(){
      const n = a.v, h = b.v, e = 2 * (n + h), pas = e === 8, d = DATA[n][0] * .66 / 2, SUDUT = [[], [180], [125, 235], [90, 180, 270]][h]; let o = '';
      [-1, 1].forEach(i => { const x = 180 + i * d, w = i < 0 ? D : J; SUDUT.forEach(q => { const t = q * Math.PI / 180, u = -i * Math.cos(t), v = -Math.sin(t), px = -v, py = u; o += bola(x + u * 62, 95 + v * 62, 15, 'H'); [-1, 1].forEach(z => { o += elektron(x + u * 37 + px * z * 5.8, 95 + v * 37 + py * z * 5.8, z < 0 ? w : ABU, 4.8); }); }); });
      [-1, 1].forEach(i => { o += bola(180 + i * d, 95, 23, 'C'); }); for(let j = 0; j < n; j++){ const y = 95 + (j - (n - 1) / 2) * 15; o += elektron(174, y, D, 5.4) + elektron(186, y, J, 5.4); }
      s.innerHTML = o; angka(pas ? DATA[n][0] + '' : '–', pas ? DATA[n][1] + '' : '–');
      kata(pas ? `Oktet! Ini <b>${DATA[n][2]}</b>, ${DATA[n][3]}. ${n === 1 ? 'Ikatannya tunggal, paling panjang dan paling lemah.' : n === 2 ? 'Ikatannya rangkap dua, lebih pendek dan lebih kuat.' : 'Ikatannya rangkap tiga, paling pendek dan paling kuat.'}` : `Setiap karbon dikelilingi ${e} elektron. ${e < 8 ? `Masih kurang ${8 - e}.` : `Kelebihan ${e - 8}.`}`, pas ? 'ok' : e > 8 ? 'no' : ''); lapor(isi, {n, pas});
    }
    segar();
  });
  misi('rangkap', {tunggal: k => k.pas && k.n === 1, dua: k => k.pas && k.n === 2, tiga: k => k.pas && k.n === 3});

  /* ---------- 5. menyusun struktur Lewis: ketuk garis untuk menambah ikatan, ketuk atom untuk menambah pasangan bebas ---------- */
  buat('lewis', isi => {
    const V = {H: 1, C: 4, N: 5, O: 6, F: 7, S: 6}, SOAL = {
      nf3: {t: 'NF₃', A: [['N', 180, 88, [90, 45, 135]], ['F', 84, 88, [180, 90, 270]], ['F', 276, 88, [0, 90, 270]], ['F', 180, 176, [180, 0, 270]]]},
      ch2o: {t: 'CH₂O', A: [['C', 180, 116, [270, 225, 315]], ['O', 180, 34, [180, 0, 90]], ['H', 100, 176, [180, 270, 90]], ['H', 260, 176, [0, 270, 90]]]},
      hcn: {t: 'HCN', A: [['C', 180, 108, [90, 270, 45]], ['H', 88, 108, [180, 90, 270]], ['N', 276, 108, [0, 90, 270]]]},
      cs2: {t: 'CS₂', A: [['C', 180, 108, [90, 270, 45]], ['S', 84, 108, [180, 90, 270]], ['S', 276, 108, [0, 90, 270]]]}}, K = Object.keys(SOAL); let n = 0, I = [], B = [];
    const tandai = pilihan(isi, 'Pilih molekul', K.map(x => SOAL[x].t), i => { n = i; mulai(); }), s = bidang(isi, 212, 'Kerangka molekul. Ketuk garis untuk menambah ikatan, dan ketuk atom untuk menambah pasangan elektron bebas.'); s.style.marginTop = '10px'; const angka = hasil(isi, ['Elektron dipakai', 'Sudah stabil']), kata = kabar(isi);
    const mulai = () => { const A = SOAL[K[n]].A; I = A.slice(1).map(() => 1); B = A.map(() => 0); segar(); };
    const ketuk = (g, fn, ket) => { g.setAttribute('tabindex', '0'); g.setAttribute('role', 'button'); g.setAttribute('aria-label', ket); g.style.cursor = 'pointer'; g.onclick = fn; g.onkeydown = e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); fn(); } }; };
    function segar(){
      const A = SOAL[K[n]].A, total = A.reduce((t, a) => t + V[a[0]], 0), pakai = 2 * (I.reduce((x, y) => x + y, 0) + B.reduce((x, y) => x + y, 0)), sekitar = A.map((a, i) => 2 * (B[i] + (i ? I[i - 1] : I.reduce((x, y) => x + y, 0)))), butuh = A.map(a => a[0] === 'H' ? 2 : 8), baik = sekitar.map((v, i) => v === butuh[i]); let o = '';
      const [, cx, cy] = A[0]; A.slice(1).forEach(([, x, y], i) => { const L = Math.hypot(x - cx, y - cy), ux = (x - cx) / L, uy = (y - cy) / L; o += `<g data-ikatan="${i}">` + `<path d="M${r1(cx + ux * 26)} ${r1(cy + uy * 26)}L${r1(x - ux * 26)} ${r1(y - uy * 26)}" stroke="transparent" stroke-width="34"/>` + [...Array(I[i])].map((_, j) => { const p = (j - (I[i] - 1) / 2) * 8; return `<path d="M${r1(cx + ux * 27 - uy * p)} ${r1(cy + uy * 27 + ux * p)}L${r1(x - ux * 27 - uy * p)} ${r1(y - uy * 27 + ux * p)}" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/>`; }).join('') + '</g>'; });
      A.forEach(([t, x, y, S], i) => { o += `<g data-atom="${i}"><circle cx="${x}" cy="${y}" r="25" fill="none" style="stroke:${baik[i] ? H : sekitar[i] > butuh[i] ? M : 'transparent'}" stroke-width="3"/>` + bola(x, y, 21, t) + [...Array(B[i])].map((_, j) => { const q = S[j] * Math.PI / 180, ux = Math.cos(q), uy = -Math.sin(q); return elektron(x + ux * 32 - uy * 5.6, y + uy * 32 + ux * 5.6, D, 4.6) + elektron(x + ux * 32 + uy * 5.6, y + uy * 32 - ux * 5.6, D, 4.6); }).join('') + '</g>'; });
      s.innerHTML = o; s.querySelectorAll('[data-ikatan]').forEach((g, i) => ketuk(g, () => { I[i] = I[i] % 3 + 1; segar(); }, `Ikatan ke ${A[i + 1][0]}, sekarang ${I[i]} pasang`)); s.querySelectorAll('[data-atom]').forEach((g, i) => ketuk(g, () => { B[i] = (B[i] + 1) % 4; segar(); }, `Atom ${A[i][0]}, sekarang ${B[i]} pasangan bebas`));
      angka(`${pakai} dari ${total}`, `${baik.filter(x => x).length} dari ${A.length}`); const semua = baik.every(x => x), belum = A[baik.indexOf(false)], jadi = semua && pakai === total;
      kata(jadi ? `Selesai! Semua atom stabil dan ke-${total} elektronnya pas.` : semua ? `Semua atom stabil, tetapi elektronnya kelebihan ${pakai - total}. Ganti sebagian pasangan bebas dengan ikatan rangkap.` : pakai > total ? `Elektronnya hanya ada ${total}. Kurangi pasangan bebasnya.` : pakai === total ? `Elektronnya habis, tetapi ${belum[0]} baru dikelilingi ${sekitar[baik.indexOf(false)]}. Ubah pasangan bebas di sebelahnya menjadi ikatan.` : `Masih ada ${total - pakai} elektron yang belum dipasang.`, jadi ? 'ok' : semua || pakai > total ? 'no' : ''); lapor(isi, {m: jadi ? K[n] : ''});
    }
    tandai(0); mulai();
  });
  misi('lewis', {nf3: k => k.m === 'nf3', ch2o: k => k.m === 'ch2o', hcn: k => k.m === 'hcn'});

  /* ---------- 6. pasangan bebas yang disumbangkan; ikatannya terbentuk hanya kalau pasangan itu menghadap tempat kosong ---------- */
  // sudut dalam derajat, 0 ke kanan dan berputar melawan jarum jam
  const arah = (x, y, r, q) => [x + r * Math.cos(q * Math.PI / 180), y - r * Math.sin(q * Math.PI / 180)], selisih = q => Math.abs(((q % 360) + 540) % 360 - 180);
  const sepasang = (x, y, r, q, w = D, w2 = w, renggang = 6) => { const [a, b] = arah(x, y, r, q), u = q * Math.PI / 180; return elektron(a + renggang * Math.sin(u), b + renggang * Math.cos(u), w, 5) + elektron(a - renggang * Math.sin(u), b - renggang * Math.cos(u), w2, 5); };
  const kelopak = (x, y, r, q, w = D) => { const [a, b] = arah(x, y, r, q); return `<ellipse cx="${r1(a)}" cy="${r1(b)}" rx="20" ry="14" transform="rotate(${-q} ${r1(a)} ${r1(b)})" style="fill:${w}" fill-opacity=".16"/>`; };
  buat('sumbang', isi => {
    const KASUS = [{n: 'NH₃ + BF₃', p: 'N', nama: 'nitrogen', D: [0], H: [100, 180, 260], t: 'B', tujuan: 'boron', ada: 6}, {n: 'H₂O + H⁺', p: 'O', nama: 'oksigen', D: [-50, 50], H: [140, 220], t: 'H', tujuan: 'hidrogen', ada: 0}, {n: 'CH₄ + H⁺', p: 'C', nama: 'karbon', D: [], H: [0, 90, 180, 270], t: 'H', tujuan: 'hidrogen', ada: 0}], X0 = 112, Y0 = 104; let n = 0;
    const tandai = pilihan(isi, 'Pilih pasangan', KASUS.map(k => k.n), i => { n = i; putar.v = 130; dekat.v = 0; segar(); }), s = bidang(isi, 208, 'Molekul penyumbang di kiri dan penerima di kanan'); s.style.marginTop = '10px'; const k = kendali(isi), putar = geser(k, 'Putar molekul kiri', [0, 350, 10, 130], v => v + '°', segar), dekat = geser(k, 'Dekatkan', [0, 100, 5, 0], v => v + '%', segar), angka = hasil(isi, ['Yang menghadap', 'Elektron penerima']), kata = kabar(isi);
    function segar(){
      const K = KASUS[n], q0 = putar.v, D1 = K.D.map(q => q + q0), H1 = K.H.map(q => q + q0), bebas = D1.some(q => selisih(q) <= 10), hidro = H1.some(q => selisih(q) <= 30), rapat1 = dekat.v >= 90, jadi = bebas && rapat1, akhir = X0 + (K.t === 'B' ? 78 : 60), mulai = K.t === 'B' ? 290 : 298, x = mulai + (akhir + (bebas ? 0 : 58) - mulai) * dekat.v / 100; let o = '';
      H1.forEach(q => { const [a, b] = arah(X0, Y0, 56, q); o += sepasang(X0, Y0, 34, q, D, '#8b93a8') + bola(a, b, 14, 'H'); }); D1.forEach(q => { const sumbang = jadi && selisih(q) <= 10; o += (sumbang ? '' : kelopak(X0, Y0, 34, q)) + sepasang(X0, Y0, sumbang ? (akhir - X0 + 4) / 2 : 35, sumbang ? 0 : q); }); o += bola(X0, Y0, 23, K.p);
      if(K.t === 'B') [90, 0, -90].forEach(q => { const [a, b] = arah(x, Y0, 50, q); o += sepasang(x, Y0, 29, q, '#8b93a8') + bola(a, b, 15, 'F'); }); if(!jadi) o += [-6, 6].map(d => `<circle cx="${r1(x - (K.t === 'B' ? 30 : 24))}" cy="${Y0 + d}" r="5" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="2.5 2.5"/>`).join('');
      o += bola(x, Y0, K.t === 'B' ? 20 : 15, K.t) + (K.t === 'H' ? jadi ? lencana(X0 + 92, 26, 1) : lencana(x + 15, Y0 - 17, 1) : '');
      if(jadi) o += panahTepi(X0 + 4, Y0 + 78, akhir, Y0 + 78, H, 4) + kecil((X0 + akhir) / 2, Y0 + 98, 'menyumbang'); else if(rapat1) o += panahTepi(x - 40, 182, x + 14, 182, M, 4);
      s.innerHTML = o; angka(bebas ? 'PEB' : hidro ? 'atom H' : 'di antaranya', jadi ? K.ada + 2 + '' : K.ada + '');
      kata(jadi ? `<b>Ikatan koordinasi terbentuk.</b> Kedua elektronnya dari ${K.nama}, dan ${K.tujuan} sekarang ${K.t === 'B' ? 'oktet' : 'duplet'}.` : !K.D.length ? rapat1 ? 'Metana tidak punya pasangan bebas. Diputar ke mana pun, tidak ada yang bisa disumbangkan.' : 'Cari pasangan bebas di metana, lalu dekatkan.' : bebas ? 'Pasangan bebasnya sudah menghadap tempat kosong. Dekatkan!' : rapat1 ? 'Tidak menyambung, karena yang menghadap bukan pasangan bebasnya.' : `Putar sampai pasangan bebas ${K.nama} (titik biru) menghadap ke kanan.`, jadi ? 'ok' : rapat1 ? 'no' : ''); lapor(isi, {n, jadi, rapat1});
    }
    tandai(0); segar();
  });
  misi('sumbang', {boron: k => k.jadi && k.n === 0, hidronium: k => k.jadi && k.n === 1, gagal: k => k.n === 2 && k.rapat1});

  /* ---------- 7. berapa fluorin yang muat di sekeliling atom tengah ---------- */
  buat('muat', isi => {
    const V = {Be: 2, B: 3, C: 4, N: 5, P: 5, S: 6}, S = Object.keys(V), KECIL = ['Be', 'B', 'C', 'N'], ADA = {Be: [2], B: [3], C: [4], N: [3], P: [3, 5], S: [2, 4, 6]}; let i = 4;
    const tandai = pilihan(isi, 'Pilih atom tengah', S, k => { i = k; segar(); }), s = bidang(isi, 236, 'Atom tengah dikelilingi fluorin dan pasangan elektron'); s.style.marginTop = '10px'; const k = kendali(isi), f = geser(k, 'Banyak fluorin', [1, 6, 1, 1], v => v + ' atom', segar), angka = hasil(isi, ['Rumus', 'Elektron di tengah']), kata = kabar(isi);
    function segar(){
      const a = S[i], v = V[a], n = f.v, sisa = v - n, peb = sisa > 0 ? Math.floor(sisa / 2) : 0, ganjil = sisa > 0 && sisa % 2, e = 2 * n + Math.max(sisa, 0), ada = ADA[a].includes(n), cx = 180, cy = 118, r = KECIL.includes(a) ? 20 : 27, tempat = n + peb + (ganjil ? 1 : 0), sudut = j => 90 - 360 * j / tempat, ada1 = 'F' + (n > 1 ? '₂₃₄₅₆'[n - 2] : '');
      // fluorin dan pasangan bebas disebar bergantian, supaya pasangan bebasnya tidak berkumpul di satu sisi
      const jenis = Array(tempat).fill('F'); for(let j = 0; j < tempat - n; j++) jenis[Math.floor((j + .5) * tempat / (tempat - n))] = j === peb ? '1' : 'P'; let o = '', ke = 0;
      jenis.forEach((x, j) => { const q = sudut(j); if(x === 'F'){ const [p, w] = arah(cx, cy, r + 58, q), lebih = ke++ >= v; o += sepasang(cx, cy, r + 21, q, lebih ? M : D, J) + bola(p, w, 17, 'F', 'F', lebih ? 'opacity=".45"' : ''); } else if(x === 'P') o += kelopak(cx, cy, r + 14, q) + sepasang(cx, cy, r + 14, q); else { const [p, w] = arah(cx, cy, r + 14, q); o += elektron(p, w, M, 5.4); } });
      s.innerHTML = o + bola(cx, cy, r, a); angka(ada ? a + ada1 : 'tidak ada', e + '');
      const nama = NAMA[a].toLowerCase(); kata(ada ? e < 8 ? `${a + ada1} ada, dan ${nama} hanya dikelilingi ${e} elektron. Ini <b>kurang dari oktet</b>.` : e > 8 ? `${a + ada1} ada, dan ${nama} dikelilingi ${e} elektron. Ini <b>lebih dari oktet</b>.` : `${a + ada1} ada, dan ${nama} tepat oktet.` : KECIL.includes(a) && e > 8 && sisa >= 0 ? `Kulit luar ${nama} hanya muat 8 elektron, jadi molekul ini tidak pernah ditemukan.` : sisa < 0 ? `Elektron valensi ${nama} hanya ${v}, jadi tidak ada lagi yang bisa dibagi.` : ganjil ? 'Tersisa satu elektron tanpa pasangan (merah), jadi molekulnya tidak tahan lama.' : `${NAMA[a]} masih punya tempat untuk mengikat lagi. Tambah fluorinnya.`, ada ? 'ok' : (e > 8 || sisa < 0) ? 'no' : ''); lapor(isi, {a, n, e, ada});
    }
    tandai(i); segar();
  });
  misi('muat', {kurang: k => k.ada && k.e < 8, lebih: k => k.ada && k.e > 8, batas: k => k.a === 'N' && k.n === 5});

  /* ---------- 8. awan elektron yang condong ke atom yang lebih elektronegatif (skala Pauling yang dibulatkan, seperti di buku) ---------- */
  buat('tarik', isi => {
    const A = [['Na', .9], ['H', 2.1], ['P', 2.1], ['C', 2.5], ['S', 2.5], ['I', 2.5], ['Br', 2.8], ['Cl', 3], ['N', 3], ['O', 3.5], ['F', 4]], s = bidang(isi, 262, 'Dua atom dengan awan elektron di antaranya, dan skala selisih keelektronegatifan'), k = kendali(isi), nama = v => `${NAMA[A[v][0]].toLowerCase()} ${tulis(A[v][1], 1)}`, kiri = geser(k, 'Atom kiri', [0, 10, 1, 1], nama, segar), kanan = geser(k, 'Atom kanan', [0, 10, 1, 1], nama, segar), angka = hasil(isi, ['Selisih', 'Ikatan']), kata = kabar(isi);
    function segar(){
      const [a, ea] = A[kiri.v], [b, eb] = A[kanan.v], d = +(eb - ea).toFixed(1), z = Math.abs(d), logam = (a === 'Na') + (b === 'Na'), ion = logam === 1, jenis = logam === 2 ? 'logam' : ion ? 'ion' : z < .4 ? 'nonpolar' : 'polar', u = batas(d / 1.9, -1, 1), y = 104, x1 = ion ? 104 : 124, x2 = ion ? 256 : 236, rk = ion ? d > 0 ? 34 : 64 : 52 - 20 * u, rn = ion ? d > 0 ? 64 : 34 : 52 + 20 * u;
      const wk = d > 0 ? M : D, wn = d < 0 ? M : D, pekat = .16 + .34 * Math.abs(u), q = Math.asin((rn - rk) / (x2 - x1)), t = i => [[x1 - rk * Math.sin(q), y + i * rk * Math.cos(q)], [x2 - rn * Math.sin(q), y + i * rn * Math.cos(q)]], [p1, p2] = t(-1), [p3, p4] = t(1), T = p => r1(p[0]) + ' ' + r1(p[1]);
      const awan = ion ? `<circle cx="${x1}" cy="${y}" r="${r1(rk)}" style="fill:${wk}" fill-opacity=".34"/><circle cx="${x2}" cy="${y}" r="${r1(rn)}" style="fill:${wn}" fill-opacity=".34"/>` : `<defs><linearGradient id="ik-awan"><stop offset="0" style="stop-color:${wk}" stop-opacity="${r1(pekat * 100) / 100}"/><stop offset=".5" style="stop-color:${D}" stop-opacity=".18"/><stop offset="1" style="stop-color:${wn}" stop-opacity="${r1(pekat * 100) / 100}"/></linearGradient></defs><path d="M${T(p1)}L${T(p2)}A${r1(rn)} ${r1(rn)} 0 ${rn > rk ? 1 : 0} 1 ${T(p4)}L${T(p3)}A${r1(rk)} ${r1(rk)} 0 ${rk > rn ? 1 : 0} 1 ${T(p1)}Z" fill="url(#ik-awan)"/>`;
      const tanda = (x, r, w, i) => ion ? lencana(x + (i ? 20 : -20), y - 22, w === M ? 1 : -1) : z >= .4 ? teks(x, y - r - 9, w === M ? 'δ+' : 'δ−', `style="fill:${w};font-size:19px"`) : '', mata = ion ? d > 0 ? x2 - 34 : x1 + 34 : 180 + u * 26, X = v => 30 + v / 3.2 * 300;
      s.innerHTML = awan + bola(x1, y, 23, a) + bola(x2, y, 23, b) + elektron(mata, y - 7, D, 6) + elektron(mata, y + 7, J, 6) + tanda(x1, rk, wk, 0) + tanda(x2, rn, wn, 1)
        + `<rect x="30" y="210" width="300" height="14" rx="7" fill="var(--line)"/><rect x="${r1(X(.4))}" y="210" width="${r1(X(1.8) - X(.4))}" height="14" style="fill:${U}" fill-opacity=".45"/><path d="M${X(1.8)} 210H323a7 7 0 0 1 0 14H${X(1.8)}Z" style="fill:${M}" fill-opacity=".5"/><path d="M${r1(X(z))} 206l-8 -12h16z" fill="var(--ink)"/>` + kecil(22, 244, 'nonpolar', 'start') + kecil(X(1.1), 244, 'polar') + kecil(X(2.55), 244, 'ion');
      angka(tulis(z, 1), jenis); const pihak = x => NAMA[x].toLowerCase();
      kata(jenis === 'logam' ? 'Dua atom logam membentuk ikatan logam. Itu cerita pelajaran berikutnya.' : ion ? z >= 1.8 ? 'Elektronnya pindah sepenuhnya. Ini ikatan ion.' : `Selisihnya kurang dari 1,8. Namun natrium itu logam, jadi elektronnya tetap pindah.` : z >= 1.8 ? 'Selisihnya lebih dari 1,8. Namun keduanya nonlogam, jadi elektronnya masih dipakai bersama.' : z >= .4 ? `Elektronnya condong ke ${pihak(d > 0 ? b : a)}. ${d > 0 === true ? NAMA[b] : NAMA[a]} sedikit negatif.` : z ? 'Bedanya kecil sekali. Elektronnya hampir tepat di tengah.' : a === b ? 'Dua atom yang sama menarik sama kuat. Elektronnya tepat di tengah.' : 'Atomnya berbeda, tetapi menarik sama kuat. Elektronnya tepat di tengah.', jenis === 'nonpolar' ? 'ok' : ''); lapor(isi, {a, b, z, jenis});
    }
    segar();
  });
  misi('tarik', {nonpolar: k => k.jenis === 'nonpolar' && k.a !== k.b && !k.z, klorin: k => k.z === .9 && (k.a === 'Cl' || k.b === 'Cl'), pindah: k => k.jenis === 'ion'});

  /* ---------- 9. lapisan logam yang didorong: tembaga, perunggu, dan garam sebagai pembanding ---------- */
  const acak = i => { const x = Math.sin(i * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x); };   // angka acak yang selalu sama
  buat('tempa', isi => {
    const P = 44, Y = [40, 82, 124, 166]; let b = 0, celah = 0;
    const tandai = pilihan(isi, 'Pilih bahan', ['Tembaga', 'Perunggu', 'Garam'], i => { b = i; dorong.v = 0; segar(); }), s = bidang(isi, 208, 'Empat lapisan ion; dua lapisan atas didorong ke kanan'); s.style.marginTop = '10px'; s.innerHTML = '<svg width="360" height="208"><g></g><g></g></svg><g></g>'; const [kotak, panahnya] = s.children, [ionnya, laut] = kotak.children, k = kendali(isi), dorong = geser(k, 'Dorongan', [0, 100, 5, 0], v => v + '%', segar), angka = hasil(isi, ['Pergeseran', 'Keadaan']), kata = kabar(isi);
    function segar(){
      const f = dorong.v, pecah = b === 2 && f > 30, d = b === 0 ? f / 100 * 3 : b === 1 ? f / 100 : pecah ? 1 : f / 30 * .15; let o = ''; celah = pecah ? 16 : 0;
      Y.forEach((y, j) => { const atas = j < 2, geserX = atas ? d * P : 0; for(let i = -5; i < 9; i++){ const x = 26 + i * P + geserX, yy = y + (atas ? -celah / 2 : celah / 2); if(x < -24 || x > 384) continue; if(b === 2){ const na = (i + j) % 2 === 0; o += bola(x, yy, na ? 14 : 20, na ? 'Na' : 'Cl', na ? '+' : '−'); } else { const timah = b === 1 && [[0, 1], [4, 0], [2, 2], [6, 3], [-3, 0], [7, 1], [-1, 2], [5, 2]].some(([p, q]) => p === i && q === j); o += bola(x, yy, timah ? 20.5 : 16.5, timah ? '#aeb8c8' : '#c8733a', '+'); } } });
      ionnya.innerHTML = o; laut.style.display = b === 2 ? 'none' : ''; panahnya.innerHTML = f ? panahTepi(6, 61 - celah / 2, 22 + f * .6, 61 - celah / 2, b === 2 && pecah ? M : H, 6) : ''; angka(pecah ? 'terlepas' : desimal(d, 1) + ' atom', pecah ? 'pecah' : 'utuh');
      kata(b === 2 ? pecah ? '<b>Pecah!</b> Ion yang sejenis berhadapan dan saling tolak.' : f ? 'Garam masih bertahan. Dorong sedikit lagi.' : 'Garam tidak punya elektron bebas. Dorong lapisan atasnya.' : !f ? b ? 'Atom timah lebih besar daripada tembaga. Dorong lapisan atasnya.' : 'Dorong lapisan atasnya, dan perhatikan elektronnya.' : b ? `Atom timah mengganjal. Dorongan ${f}% hanya menggeser ${desimal(d, 1)} atom.` : `Bergeser ${desimal(d, 1)} atom dan tidak pecah. Elektronnya tetap menahan kedua lapisan.`, pecah ? 'no' : f === 100 ? 'ok' : ''); lapor(isi, {b, d, f, pecah});
    }
    tandai(0); segar(); hidup(s, w => { laut.innerHTML = b === 2 ? '' : [...Array(26)].map((_, i) => { const x = (acak(i) * 392 + w * 16 * (acak(i + 50) - .5) + 3920) % 392 - 16 + 9 * Math.sin(w * (1.3 + acak(i + 9)) + i * 2), y = 18 + acak(i + 31) * 170 + 9 * Math.cos(w * (1.1 + acak(i + 70)) + i); return elektron(x, y, D, 4.6); }).join(''); });
  });
  misi('tempa', {tembaga: k => k.b === 0 && k.d >= 3, perunggu: k => k.b === 1 && k.f === 100, garam: k => k.b === 2 && k.pecah});

  /* ---------- 9b. elektron mengalir di kawat; hambatannya naik 0,4% setiap derajat, seperti tembaga ---------- */
  buat('arus', isi => {
    const s = bidang(isi, 214, 'Kawat logam berisi ion positif dan elektron, disambung ke lampu dan baterai'), k = kendali(isi), v = geser(k, 'Tegangan', [0, 3, .5, 0], x => tulis(x, 1) + ' V', segar), suhu = geser(k, 'Suhu kawat', [20, 520, 50, 20], x => x + ' °C', segar), angka = hasil(isi, ['Arus (A)', 'Lampu']), kata = kabar(isi); s.innerHTML = '<g></g><g></g>'; const [diam, gerak] = s.children; let I = 0, pernah = 9, lalu = 0; const X = [...Array(15)].map((_, i) => acak(i) * 222);
    const kawat = 'var(--muted)';
    function segar(){
      I = v.v / (1 + .004 * (suhu.v - 20)); const terang = I >= 1.6, nyala = I >= .4; if(terang && suhu.v <= 70) pernah = Math.min(pernah, v.v);
      diam.innerHTML = `<path d="M18 94H8V188H164M196 188H350V94H336M252 94H292" fill="none" stroke="${kawat}" stroke-width="3.5"/><path d="M170 180V196M190 172V204" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/>` + kecil(158, 180, '−', 'end') + kecil(204, 180, '+', 'start') + `<rect x="18" y="38" width="234" height="112" rx="18" fill="#c8733a" fill-opacity=".2" stroke="#c8733a" stroke-width="2"/>`
        + (nyala ? `<circle cx="314" cy="86" r="${r1(28 + 7 * I)}" fill="#ffc93a" fill-opacity="${r1(Math.min(.55, .12 + I * .15) * 100) / 100}"/>` : '') + `<circle cx="314" cy="86" r="22" fill="${nyala ? '#ffe08a' : 'var(--surface)'}" stroke="var(--ink)" stroke-width="2.4"/><path d="M302 104V94L308 80L314 92L320 80L326 94V104" fill="none" stroke="${nyala ? '#c46a00' : 'var(--muted)'}" stroke-width="2.4" stroke-linejoin="round"/><rect x="301" y="106" width="26" height="14" rx="4" fill="var(--muted)"/>`;
      angka(tulis(I, 1), terang ? 'terang' : nyala ? 'redup' : 'padam'); const redup = !terang && v.v >= pernah;
      kata(!v.v ? 'Tanpa tegangan, elektronnya bergerak ke segala arah. Tidak ada arus.' : redup ? 'Ionnya bergetar lebih kuat dan menghalangi elektron. Arusnya mengecil.' : terang ? 'Elektronnya mengalir ke satu arah. Ionnya tetap di tempat.' : 'Elektronnya mulai mengalir. Tambah tegangannya.', terang ? 'ok' : redup ? 'no' : ''); lapor(isi, {terang, redup}); gambarGerak(lalu);
    }
    function gambarGerak(w){
      const dt = batas(w - lalu, 0, .1); lalu = w; const g = .6 + (suhu.v - 20) / 500 * 4.4; let o = ''; for(let j = 0; j < 3; j++) for(let i = 0; i < 6; i++) o += bola(40 + i * 38 + g * Math.sin(w * 19 + i * 5 + j * 3), 60 + j * 34 + g * Math.cos(w * 23 + i * 3 + j * 7), 11.5, '#c8733a', '+');
      gerak.innerHTML = o + X.map((x, i) => { X[i] = (x + dt * I * 34) % 222; return elektron(24 + X[i] + 5 * Math.sin(w * 3 + i), 48 + acak(i + 40) * 92 + 6 * Math.cos(w * 3.4 + i * 2), D, 4.6); }).join('');
    }
    segar(); hidup(s, gambarGerak);
  });
  misi('arus', {nyala: k => k.terang, redup: k => k.redup});

  /* ---------- 10. empat zat tanpa nama: dipanaskan, dialiri listrik, dipukul, lalu ditebak ---------- */
  buat('misteri', isi => {
    const ZAT = [{t: 770, p: 0, l: 1, k: 'pecah', j: 0, n: 'kalium klorida', w: '#f1f4fa'}, {t: 80, p: 0, l: 0, k: 'remuk', j: 2, n: 'kapur barus', w: '#e6eaf2'}, {t: 660, p: 1, l: 1, k: 'penyok', j: 1, n: 'aluminium', w: '#a9b3c4'}, {t: 1710, p: 0, l: 0, k: 'pecah', j: 3, n: 'kuarsa', w: '#dfe9f5'}], JENIS = ['Ion', 'Logam', 'Molekul', 'Jaringan'];
    const ALASAN = ['menghantar hanya setelah meleleh', 'menghantar saat padat dan penyok saat dipukul', 'mudah meleleh dan tidak pernah menghantar', 'sangat sulit meleleh dan tidak menghantar']; let z = 0, suhu = 20, nyala = null, palu = 0, benar = new Set(), henti = () => {}; const catat = ZAT.map(() => ({}));
    const tandai = pilihan(isi, 'Pilih zat', ['Zat A', 'Zat B', 'Zat C', 'Zat D'], i => { henti(); z = i; suhu = 20; nyala = null; palu = 0; segar(); }), s = bidang(isi, 196, 'Zat di atas pelat pemanas, dengan termometer di kiri dan lampu di kanan'); s.style.marginTop = '10px'; const [bPanas, bListrik, bPukul] = deret(isi, ['Panaskan', panaskan, 1], ['Listrik', listrik], ['Pukul', pukul]), angka = hasil(isi, ['Titik leleh', 'Saat dipukul', 'Listrik, padat', 'Listrik, leleh']);
    const tj = pilihan(isi, 'Tebak jenis ikatannya', JENIS, tebak); isi.lastChild.style.marginTop = '12px'; const kata = kabar(isi);
    const cair = () => suhu >= ZAT[z].t;
    function gambarnya(){
      const Z = ZAT[z], c = cair(), membara = batas((suhu - 500) / 900, 0, 1), warna = membara > 0 ? `color-mix(in srgb, ${Z.w} ${r1(100 - membara * 75)}%, #ff7a1a)` : Z.w, garis = 'stroke="var(--muted)" stroke-width="1.4" stroke-linejoin="round"', yT = 150 - batas(suhu / 2000, 0, 1) * 112;
      const pecah = palu >= 1 && !c, B = pecah ? Z.k === 'penyok' ? 'M120 150V134Q126 126 150 130T206 128Q230 130 236 150Z' : null : 'M130 150L138 112L166 96L204 100L226 122L230 150Z';
      const pecahan = 'M112 150l6 -16 16 -4 8 20ZM146 150l2 -22 18 -8 12 14 -4 16ZM184 150l8 -18 16 2 4 16ZM216 150l4 -12 14 0 8 12ZM158 116l8 -6 8 6 -4 8Z';
      s.innerHTML = `<rect x="86" y="150" width="184" height="15" rx="5" fill="var(--muted)"/><rect x="108" y="165" width="140" height="20" rx="4" fill="var(--line-2)"/>` + (suhu > 60 ? `<path d="M120 158h116" stroke="#ff6a1a" stroke-width="4" stroke-linecap="round" stroke-opacity="${r1(batas(suhu / 700, .3, 1))}"/>` : '')
        + (c ? `<path d="M104 150Q112 138 178 138T252 150Z" style="fill:${warna}" ${garis}/>` : B ? `<path d="${B}" style="fill:${warna}" ${garis}/>${pecah ? '' : `<path d="M138 112L170 118L166 96M170 118L178 150M170 118L226 122" fill="none" stroke="var(--muted)" stroke-opacity=".55" stroke-width="1.2"/>`}` : `<path d="${pecahan}" style="fill:${warna}" ${garis}/>`)
        + `<rect x="33" y="30" width="14" height="128" rx="7" fill="var(--surface)" stroke="var(--muted)" stroke-width="1.8"/><circle cx="40" cy="162" r="13" style="fill:${M}"/><path d="M40 160V${r1(yT)}" style="stroke:${M}" stroke-width="6" stroke-linecap="round"/>` + teks(40, 20, tulis(Math.round(suhu / 10) * 10, 0) + ' °C')
        + `<path d="M${c ? 116 : 128} ${c ? 146 : 142}H98V60H286M${c ? 240 : 230} ${c ? 146 : 142}H262V84H286" fill="none" stroke="var(--muted)" stroke-width="2.6" ${nyala === null ? 'stroke-opacity=".35" stroke-dasharray="4 5"' : ''}/>` + (nyala ? '<circle cx="312" cy="72" r="38" fill="#ffc93a" fill-opacity=".35"/>' : '') + `<circle cx="312" cy="72" r="22" fill="${nyala ? '#ffe08a' : 'var(--surface)'}" stroke="var(--ink)" stroke-width="2.2"/><path d="M301 88V80L307 66L312 78L317 66L323 80V88" fill="none" stroke="${nyala ? '#c46a00' : 'var(--muted)'}" stroke-width="2.2" stroke-linejoin="round"/><rect x="300" y="92" width="24" height="12" rx="3" fill="var(--muted)"/>`
        + (palu > 0 && palu < 1 ? (() => { const q = -58 + palu * 58; return `<g transform="rotate(${r1(q)} 262 96)"><path d="M262 96L186 86" stroke="#a8703f" stroke-width="8" stroke-linecap="round"/><rect x="166" y="66" width="24" height="40" rx="4" fill="#6f7787"/></g>`; })() : '');
    }
    function segar(pesan, jenis = ''){
      const C = catat[z], c = cair(); gambarnya(); angka(C.t ? tulis(C.t, 0) + ' °C' : '?', C.k || '?', C.p === undefined ? '?' : C.p ? 'ya' : 'tidak', C.l === undefined ? '?' : C.l ? 'ya' : 'tidak'); bPanas.textContent = c ? 'Dinginkan' : 'Panaskan'; bPukul.disabled = c;
      isi.querySelectorAll('.segmen')[1].querySelectorAll('button').forEach((b, i) => b.setAttribute('aria-pressed', benar.has(z) && ZAT[z].j === i)); kata(pesan || (benar.has(z) ? `<b>Zat ${'ABCD'[z]} adalah ${ZAT[z].n}.</b> Zat ini ${ALASAN[ZAT[z].j]}.` : 'Kumpulkan dulu buktinya, lalu tebak.'), pesan ? jenis : benar.has(z) ? 'ok' : '');
    }
    function panaskan(){ henti(); nyala = null; palu = 0; if(cair()){ suhu = 20; return segar('Zatnya kembali padat.'); } const t = ZAT[z].t, lama = .5 + t / 900; henti = gerakkan(lama, d => { suhu = 20 + (t - 20) * d / lama; gambarnya(); }, () => { suhu = t; catat[z].t = t; segar(`Meleleh di ${z === 3 ? 'sekitar ' : ''}${tulis(t, 0)} °C.`); }); }
    function listrik(){ henti(); palu = 0; const c = cair(); if(!c) suhu = 20; nyala = !!(c ? ZAT[z].l : ZAT[z].p); catat[z][c ? 'l' : 'p'] = +nyala; segar(`${c ? 'Lelehannya' : 'Padatannya'} ${nyala ? 'menghantar listrik.' : 'tidak menghantar listrik.'}`); }
    function pukul(){ henti(); nyala = null; suhu = 20; henti = gerakkan(.45, d => { palu = Math.min(.999, d / .45); gambarnya(); }, () => { palu = 1; catat[z].k = ZAT[z].k; segar(ZAT[z].k === 'penyok' ? 'Penyok, tetapi tidak pecah.' : ZAT[z].k === 'remuk' ? 'Remuk dengan pukulan pelan.' : 'Pecah menjadi beberapa bongkah.'); }); }
    function tebak(i){ const C = catat[z], bukti = Object.keys(C).length; if(benar.has(z)) return segar(); if(bukti < 2) return segar('Baru ada ' + bukti + ' bukti. Lakukan paling sedikit dua uji dulu.', 'no'); if(i === ZAT[z].j){ benar.add(z); segar(); } else segar(`Belum cocok. Zat ${JENIS[i].toLowerCase()} biasanya ${ALASAN[i]}.`, 'no'); lapor(isi, {n: benar.size}); }
    tandai(0); tj(-1); segar();
  });
  misi('misteri', {satu: k => k.n >= 1, empat: k => k.n === 4});

  /* ---------- molekul tiga dimensi: arah satuan [x, y, z] diputar, lalu digambar dari yang paling belakang ---------- */
  const RAD = Math.PI / 180, putar3 = ([x, y, z], yaw, naik) => { const a = yaw * RAD, b = naik * RAD, p = x * Math.cos(a) + z * Math.sin(a), q = z * Math.cos(a) - x * Math.sin(a); return [p, y * Math.cos(b) - q * Math.sin(b), y * Math.sin(b) + q * Math.cos(b)]; };
  // isi: [{v arah, j 'X' atom atau 'E' pasangan bebas, sim, r, i nomor untuk diketuk}]
  const molekul3 = (cx, cy, isi, tengah, {yaw = 0, naik = 16, L = 74, r = 22} = {}) => {
    const B = isi.map(o => ({...o, p: putar3(o.v, yaw, naik)})).sort((a, b) => a.p[2] - b.p[2]); let s = '', sudah = false; const inti = bola(cx, cy, r, tengah, ''), nama = teks(cx, cy + 5, tengah, `style="fill:${GELAP.includes(tengah) ? '#1b2136' : '#fff'};stroke:none;font-size:15px;font-weight:800"`);
    for(const o of B){
      const [x, y, z] = o.p, n = Math.hypot(x, y); if(!sudah && z > (o.j === 'E' ? .3 : .02)){ s += inti; sudah = true; } const ketuk = o.i === undefined ? '' : `data-i="${o.i}"`;
      if(o.j === 'X'){ const X = cx + L * x, Y = cy - L * y, q = Math.min(.9, r * .75 / L / Math.max(n, .01)); s += `<g ${ketuk}><path d="M${r1(cx + L * x * q)} ${r1(cy - L * y * q)}L${r1(X)} ${r1(Y)}" stroke="var(--muted)" stroke-width="${r1(7 + 1.6 * z)}" stroke-linecap="round"/>${bola(X, Y, (o.r || 15) * (1 + .15 * z), o.sim)}</g>`; }
      else { const d = L * .56; s += `<g ${ketuk} transform="translate(${r1(cx + d * x)} ${r1(cy - d * y)}) rotate(${r1(-Math.atan2(y, x) / RAD)})"><ellipse rx="${r1(17 + 13 * n)}" ry="19" style="fill:${D};stroke:${D}" fill-opacity=".3" stroke-width="1.6"/>${elektron(7, -7, D, 4.4)}${elektron(7, 7, D, 4.4)}</g>`; }
    }
    return s + (sudah ? '' : inti) + nama;
  };
  const ketukkan = (g, fn, ket) => { g.setAttribute('tabindex', '0'); g.setAttribute('role', 'button'); g.setAttribute('aria-label', ket); g.style.cursor = 'pointer'; g.onclick = fn; g.onkeydown = e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); fn(); } }; };
  const mendatar = q => [Math.cos(q * RAD), 0, Math.sin(q * RAD)], LIMA = [[0, 1, 0], [0, -1, 0], mendatar(20), mendatar(140), mendatar(260)], ENAM = [[0, 1, 0], [0, -1, 0], mendatar(0), mendatar(180), mendatar(90), mendatar(270)], TETRA = [[0, 1, 0], ...[90, 210, 330].map(q => { const t = Math.acos(-1 / 3); return [Math.sin(t) * Math.cos(q * RAD), Math.cos(t), Math.sin(t) * Math.sin(q * RAD)]; })];

  /* ---------- 12. mengganti atom dengan pasangan bebas di tempat yang paling lega ---------- */
  buat('cabut', isi => {
    const JENIS = [{arah: LIMA, tengah: 'P', sim: 'Cl', maks: 3, nama: ['bipiramida segitiga', 'jungkat-jungkit', 'huruf T', 'linear'], rumus: ['AX₅', 'AX₄E', 'AX₃E₂', 'AX₂E₃'], contoh: ['PCl₅', 'SF₄', 'BrF₃', 'XeF₂']}, {arah: ENAM, tengah: 'S', sim: 'F', maks: 2, nama: ['oktahedron', 'piramida segi empat', 'segi empat datar'], rumus: ['AX₆', 'AX₅E', 'AX₄E₂'], contoh: ['SF₆', 'BrF₅', 'XeF₄']}]; let n = 0, E = new Set();
    const tandai = pilihan(isi, 'Pilih banyak pasangan elektron', ['Lima pasang', 'Enam pasang'], i => { n = i; E.clear(); segar(); }), s = bidang(isi, 236, 'Molekul yang atomnya bisa diketuk'); s.style.marginTop = '10px'; const k = kendali(isi), g = geser(k, 'Putar molekul', [0, 350, 10, 20], v => v + '°', segar), angka = hasil(isi, ['PEB–PEB 90°', 'PEB–atom 90°']), kata = kabar(isi);
    const siku = (a, b) => Math.abs(a[0] * b[0] + a[1] * b[1] + a[2] * b[2]) < .1;
    // desakan bersudut 90°: [pasangan bebas dengan pasangan bebas, pasangan bebas dengan atom]
    const desak = (A, P) => { let a = 0, b = 0; A.forEach((v, i) => A.forEach((w, j) => { if(!siku(v, w) || !P.has(i)) return; if(P.has(j)) a += .5; else b++; })); return [a, b]; };
    const terbaik = (A, m) => { let h = [9, 99]; const coba = (mulai, P) => { if(P.length === m){ const d = desak(A, new Set(P)); if(d[0] < h[0] || d[0] === h[0] && d[1] < h[1]) h = d; return; } for(let i = mulai; i < A.length; i++) coba(i + 1, [...P, i]); }; coba(0, []); return h; };
    function segar(){
      const J = JENIS[n], A = J.arah, m = E.size, [a, b] = desak(A, E), [p, q] = terbaik(A, m), lega = a === p && b === q; s.innerHTML = molekul3(180, 118, A.map((v, i) => ({v, i, j: E.has(i) ? 'E' : 'X', sim: J.sim})), J.tengah, {yaw: g.v});
      s.querySelectorAll('[data-i]').forEach(x => { const i = +x.dataset.i; ketukkan(x, () => { if(E.has(i)) E.delete(i); else if(E.size < J.maks) E.add(i); else return kata(`Paling banyak ${J.maks} pasangan bebas di sini. Ketuk balon biru untuk mengembalikan atomnya.`, 'no'); segar(); }, E.has(i) ? 'Pasangan bebas, ketuk untuk mengembalikan atom' : `Atom ${J.sim}, ketuk untuk menggantinya`); });
      angka(a + '', b + ''); kata(!m ? `Semua tempat diisi atom. Bentuknya <b>${J.nama[0]}</b>, ${J.rumus[0]}, seperti ${J.contoh[0]}.` : lega ? `<b>Paling lega!</b> Bentuknya ${J.nama[m]}, ${J.rumus[m]}, seperti ${J.contoh[m]}.` : a > p ? 'Dua pasangan bebas terlalu dekat, hanya 90°. Pindahkan salah satunya.' : `Masih sesak. Ada ${b} desakan bersudut 90°, padahal bisa hanya ${q}.`, lega ? m ? 'ok' : '' : 'no'); lapor(isi, {n, m, lega});
    }
    tandai(0); segar();
  });
  misi('cabut', {jungkat: k => !k.n && k.m === 1 && k.lega, huruft: k => !k.n && k.m === 2 && k.lega, datar: k => k.n === 1 && k.m === 2 && k.lega});

  /* ---------- 13. mencampur satu orbital s dengan orbital p dan d ---------- */
  buat('hibrid', isi => {
    const HASIL = {1: ['sp', '180°', 'linear'], 2: ['sp²', '120°', 'segitiga datar'], 3: ['sp³', '109,5°', 'tetrahedron'], 4: ['sp³d', '90°, 120°', 'bipiramida segitiga'], 5: ['sp³d²', '90°', 'oktahedron']}, ARAH = {1: [[-1, 0, 0], [1, 0, 0]], 2: [90, 210, 330].map(q => [Math.cos(q * RAD), Math.sin(q * RAD), 0]), 3: TETRA, 4: LIMA, 5: ENAM};
    const s = bidang(isi, 262, 'Orbital yang dicampur di atas, dan orbital hibrid hasilnya di bawah'), k = kendali(isi), p = geser(k, 'Orbital p yang ikut', [1, 3, 1, 3], v => v + ' dari 3', () => { if(p.v < 3) d.v = 0; segar(); }), d = geser(k, 'Orbital d yang ikut', [0, 2, 1, 0], v => v + '', () => { if(d.v) p.v = 3; segar(); }), angka = hasil(isi, ['Hibridisasi', 'Sudut']), kata = kabar(isi); let henti = () => {};
    const KUNING = '#e9a81c', HIJAU = '#2f9e62', telur = (x, y, a, r, w, o = .8, l = 1) => `<g transform="translate(${r1(x)} ${r1(y)}) rotate(${r1(a)}) scale(1 ${r1(l * 10) / 10})"><path d="M0 0C${r1(r * .5)} ${r1(-r * .62)} ${r1(r)} ${r1(-r * .5)} ${r1(r)} 0S${r1(r * .5)} ${r1(r * .62)} 0 0Z" fill="${w}" fill-opacity="${o}" stroke="${w}" stroke-width="1.4"/></g>`;
    const orbitalP = (x, y, a, r, w, o) => telur(x, y, a, r, w, o) + telur(x, y, a + 180, r, w, o);
    function segar(){ henti(); gambarnya(0); henti = gerakkan(.6, u => gambarnya(u / .6)); const n = p.v + d.v, [nama, sudut, bentuk] = HASIL[n], sisa = 3 - p.v; angka(nama, sudut); kata(`${n + 1} orbital menjadi ${n + 1} orbital hibrid ${nama} yang sama. Arahnya ${bentuk}.${sisa ? ` Tersisa ${sisa} orbital p untuk ikatan rangkap.` : ''}`, 'ok'); lapor(isi, {n, sisa}); }
    function gambarnya(u){
      const n = p.v + d.v, X = i => 36 + i * 58; let o = `<circle cx="${X(0)}" cy="34" r="17" style="fill:${D}" fill-opacity=".8"/>` + kecil(X(0), 74, 's', 'middle', TINTA); for(let i = 0; i < 3; i++) o += orbitalP(X(i + 1), 34, [0, 90, -45][i], 25, KUNING, i < p.v ? .85 : .16) + kecil(X(i + 1), 74, 'p', 'middle', i < p.v ? TINTA : SAMAR); for(let i = 0; i < 2; i++) o += orbitalP(X(i + 4), 34, 45, 22, '#c2548f', i < d.v ? .85 : .12) + orbitalP(X(i + 4), 34, -45, 22, '#c2548f', i < d.v ? .85 : .12) + kecil(X(i + 4), 74, 'd', 'middle', i < d.v ? TINTA : SAMAR);
      o += panahTepi(180, 84, 180, 106, H, 4); const A = ARAH[n].map(v => putar3(v, [0, 0, 0, 14, 8, 34][n], [0, 0, 0, 14, 20, 22][n])).sort((a, b) => a[2] - b[2]), cy = 184;
      if(3 - p.v){ const R = p.v === 1 ? [[0, 1, 0], [.5, .28, .8]] : [[.42, .3, .85]]; o += R.map(v => orbitalP(180, cy, -Math.atan2(v[1], v[0]) / RAD, 52 * Math.hypot(v[0], v[1]) + 6, KUNING, .3 * u)).join(''); }
      o += A.filter(v => v[2] <= .02).map(v => telur(180, cy, -Math.atan2(v[1], v[0]) / RAD, (30 + 38 * Math.hypot(v[0], v[1])) * (.25 + .75 * u), HIJAU, .78, n > 3 ? .62 : 1)).join('') + `<circle cx="180" cy="${cy}" r="8" fill="var(--ink)"/>` + A.filter(v => v[2] > .02).map(v => telur(180, cy, -Math.atan2(v[1], v[0]) / RAD, (30 + 38 * Math.hypot(v[0], v[1])) * (.25 + .75 * u), HIJAU, .78, n > 3 ? .62 : 1)).join(''); s.innerHTML = o;
    }
    segar();
  });
  misi('hibrid', {tiga: k => k.n === 2, sisa: k => k.sisa === 2, enam: k => k.n === 5});

  /* ---------- 14. panah tarikan elektron dan resultannya di lima bentuk molekul ---------- */
  buat('dipol', isi => {
    const EN = {H: 2.1, Be: 1.5, B: 2, C: 2.5, N: 3, O: 3.5, F: 4}, s52 = 52.25 * RAD, M5 = [
      {inti: 'Be', X: [[-1, 0, 0], [1, 0, 0]], E: [], nama: 'linear'}, {inti: 'B', X: [90, 210, 330].map(q => [Math.cos(q * RAD), Math.sin(q * RAD), 0]), E: [], nama: 'segitiga datar'}, {inti: 'C', X: TETRA, E: [], nama: 'tetrahedron'},
      {inti: 'N', X: TETRA.slice(1), E: [[0, 1, 0]], nama: 'piramida segitiga'}, {inti: 'O', X: [-1, 1].map(a => [a * Math.sin(s52), -Math.cos(s52), 0]), E: [-1, 1].map(a => [0, .57, .82 * a]), nama: 'bengkok'}]; let n = 2, H = new Set();
    const tandai = pilihan(isi, 'Pilih molekul awal', ['BeF₂', 'BF₃', 'CF₄', 'NF₃', 'OF₂'], i => { n = i; H.clear(); segar(); }), s = bidang(isi, 238, 'Molekul dengan panah tarikan elektron di setiap ikatannya, dan resultannya di sebelah kanan'); s.style.marginTop = '10px'; const angka = hasil(isi, ['Rumus', 'Molekul']), kata = kabar(isi), kecilkan = b => b > 1 ? '₀₁₂₃₄'[b] : '';
    const rumus = (a, x) => { const h = H.size, f = x - h; return a === 'O' ? ['OF₂', 'HOF', 'H₂O'][h] : a + (h ? 'H' + kecilkan(h) : '') + (f ? 'F' + kecilkan(f) : ''); };
    function segar(){
      const {inti, X, E, nama} = M5[n], miring = E.length || n === 2 ? [16, 14] : [0, 0], cx = 134, cy = [116, 148, 142, 122, 118][n], L = 62; let R = [0, 0, 0], o = molekul3(cx, cy, [...X.map((v, i) => ({v, i, j: 'X', sim: H.has(i) ? 'H' : 'F'})), ...E.map(v => ({v, j: 'E'}))], inti, {yaw: miring[0], naik: miring[1], L, r: 21});
      X.forEach((v, i) => { const d = EN[H.has(i) ? 'H' : 'F'] - EN[inti], p = putar3(v, ...miring), m = Math.hypot(p[0], p[1]); R = R.map((q, j) => q + v[j] * d); if(Math.abs(d) < .05 || m < .2) return; const u = [p[0] / m, -p[1] / m], a = L * m + 19, b = a + 14 + 13 * Math.abs(d), [t, k] = d > 0 ? [a, b] : [b, a]; o += panahTepi(cx + u[0] * t, cy + u[1] * t, cx + u[0] * k, cy + u[1] * k, J, 4.5); });
      const besar = Math.hypot(...R), polar = besar > .05, p = putar3(R, ...miring), c = [306, 112]; o += teks(c[0], 26, 'resultan', 'style="font-size:13px"');
      if(polar){ const g = 24 + 11 * besar, m = Math.hypot(p[0], p[1]) || 1, u = [p[0] / m, -p[1] / m]; o += panahTepi(c[0] - u[0] * g / 2, c[1] - u[1] * g / 2, c[0] + u[0] * g / 2, c[1] + u[1] * g / 2, U, 8) + teks(c[0] - u[0] * (g / 2 + 17), c[1] - u[1] * (g / 2 + 17) + 6, 'δ+', `style="fill:${M};font-size:18px"`) + teks(c[0] + u[0] * (g / 2 + 17), c[1] + u[1] * (g / 2 + 17) + 6, 'δ−', `style="fill:${D};font-size:18px"`); }
      else o += `<circle cx="${c[0]}" cy="${c[1]}" r="21" fill="none" stroke="var(--line-2)" stroke-width="2" stroke-dasharray="4 5"/>` + teks(c[0], c[1] + 7, '0', 'style="font-size:20px"');
      s.innerHTML = o; s.querySelectorAll('[data-i]').forEach(g => { const i = +g.dataset.i; ketukkan(g, () => { H.has(i) ? H.delete(i) : H.add(i); segar(); }, `Atom ${H.has(i) ? 'hidrogen' : 'fluorin'}, ketuk untuk menukarnya`); });
      const sama = !H.size || H.size === X.length, f = rumus(inti, X.length); angka(f, polar ? 'polar' : 'nonpolar'); kata(!polar ? `Bentuknya ${nama} dan semua atom tepinya sama. Tarikannya <b>saling meniadakan</b>.` : sama ? `Pasangan bebas membuat bentuknya ${nama}, jadi tarikannya tidak habis.` : 'Atom tepinya berbeda, jadi tarikannya tidak seimbang.', polar ? 'ok' : ''); lapor(isi, {inti, polar, sama, f});
    }
    tandai(2); segar();
  });
  misi('dipol', {ganti: k => k.inti === 'C' && k.polar, sama: k => k.sama && k.polar, dua: k => k.f === 'CH₂F₂'});

  /* ---------- 15. awan elektron yang sesaat berat sebelah, dan menular ke tetangganya ---------- */
  buat('london', isi => {
    const G = [['He', 2, -269, 24], ['Ne', 10, -246, 31], ['Ar', 18, -186, 41], ['Kr', 36, -153, 48], ['Xe', 54, -108, 56]]; let n = 0, beku = false, fase = 0, tahan = 0;
    const tandai = pilihan(isi, 'Pilih gas mulia', G.map(g => g[0]), i => { n = i; segar(); }), s = bidang(isi, 218, 'Dua atom gas mulia dengan awan elektron yang bergoyang'); s.style.marginTop = '10px'; const [tombolBeku] = deret(isi, ['Bekukan sekejap', () => { beku = !beku; if(beku) tahan = fase; segar(); }, 1]), angka = hasil(isi, ['Elektron', 'Titik didih']), kata = kabar(isi);
    const goyang = f => Math.sin(f * 2.1) * .62 + Math.sin(f * 3.7 + 1) * .38;
    function gambarnya(f){
      if(!beku) fase = f; const [a, e, , r] = G[n], g = goyang(beku ? tahan : f), d = g * (3 + r * .22), xs = [180 - r - 26, 180 + r + 26], y = 100, kuat = Math.abs(g); let o = ''; const tarik = kuat * (4 + r * .16);
      o += `<path d="M${r1(xs[0] + r + 2)} ${y}H${r1(xs[1] - r - 2)}" stroke="${H}" stroke-width="${r1(1.5 + tarik * .3)}" stroke-dasharray="6 5" opacity="${r1(10 * Math.min(1, .25 + kuat)) / 10}"/>`;
      xs.forEach((x, i) => { o += `<ellipse cx="${r1(x + d)}" cy="${y}" rx="${r1(r + Math.abs(d) * .22)}" ry="${r1(r - Math.abs(d) * .1)}" style="fill:${D}" fill-opacity=".2"/>`; for(let j = 0; j < Math.min(e, 24); j++){ const q = (e === 2 ? Math.PI : 2.399963) * j + .8, R = Math.max(18, r * .92 * Math.sqrt((j + .6) / Math.min(e, 24))), u = R * Math.cos(q), v = R * Math.sin(q); o += `<circle cx="${r1(x + u + d * (1 + .3 * u / r))}" cy="${r1(y + v)}" r="2.6" style="fill:${D}" fill-opacity=".8"/>`; } o += bola(x, y, 13, a, a); });
      if(kuat > .45) xs.forEach(x => { const u = Math.sign(g); o += teks(x + u * (r + 4), y - r - 8, 'δ−', `style="fill:${D};font-size:17px"`) + teks(x - u * (r + 4), y - r - 8, 'δ+', `style="fill:${M};font-size:17px"`); });
      s.innerHTML = o + kecil(180, 206, beku ? 'dibekukan sesaat' : 'elektron terus bergerak'); return kuat;
    }
    function segar(){ tombolBeku.textContent = beku ? 'Gerakkan lagi' : 'Bekukan sekejap'; const g = G[n], kuat = gambarnya(beku ? tahan : fase); angka(g[1] + '', tulis(g[2]) + ' °C'); kata(beku ? kuat > .45 ? 'Kedua awan condong ke arah yang sama. Sisi δ− satu atom menarik sisi δ+ tetangganya.' : 'Saat ini elektronnya hampir merata, jadi tarikannya lemah. Coba bekukan di saat lain.' : `${NAMA[g[0]]} mendidih di ${tulis(g[2])} °C. ${n === 4 ? 'Awannya paling besar dan paling mudah bergeser.' : n ? 'Awan yang lebih besar lebih mudah bergeser.' : 'Awannya kecil, jadi tarikannya sangat lemah.'}`, beku && kuat > .45 ? 'ok' : ''); lapor(isi, {n, beku, kuat}); }
    tandai(0); segar(); hidup(s, t => { if(!beku) gambarnya(t); });
  });
  misi('london', {sesaat: k => k.beku && k.kuat > .45, xenon: k => k.n === 4});

  /* ---------- 15. empat halogen di satu suhu: padat, cair, atau gas ---------- */
  buat('didih', isi => {
    const Z = [['F₂', -220, -188, '#e6e08a'], ['Cl₂', -101, -34, '#a9c53a'], ['Br₂', -7, 59, '#a5371c'], ['I₂', 114, 184, '#5b2d82']], s = bidang(isi, 208, 'Empat tabung berisi fluorin, klorin, bromin, dan iodin'), k = kendali(isi), suhu = geser(k, 'Suhu', [-240, 240, 5, -240], v => tulis(v) + ' °C', segar), kata = kabar(isi), wujud = (z, t) => t < z[1] ? 'padat' : t < z[2] ? 'cair' : 'gas'; let fase = 0;
    function gambarnya(f){
      fase = f; const t = suhu.v; s.innerHTML = Z.map((z, i) => {
        const x = 46 + 89.5 * i, w = wujud(z, t), isiTabung = []; for(let j = 0; j < 12; j++){
          let u, v, q; if(w === 'padat'){ u = -20 + 13.3 * (j % 4); v = 132 - 13 * Math.floor(j / 4); q = (j * 37) % 90 + 2 * Math.sin(f * 9 + j); } else if(w === 'cair'){ u = -20 + 13.3 * (j % 4) + 3.4 * Math.sin(f * 2.2 + j * 1.7); v = 133 - 12 * Math.floor(j / 4) + 2.4 * Math.cos(f * 2.7 + j); q = f * 50 + j * 50; } else { const c = j + 12 * i; u = 22 * Math.sin(f * (1.1 + acak(c) * .8) + c * 2.1); v = 84 + 51 * Math.cos(f * (.9 + acak(c + 50) * .7) + c * 1.3); q = f * 120 + j * 70; }
          isiTabung.push(`<g transform="translate(${r1(x + u)} ${r1(v)}) rotate(${r1(q)})"><circle cx="-3.1" r="4.4" fill="${z[3]}"/><circle cx="3.1" r="4.4" fill="${z[3]}"/><circle cx="-3.1" r="4.4" fill="url(#ik-kilap)"/><circle cx="3.1" r="4.4" fill="url(#ik-kilap)"/></g>`); }
        return `<rect x="${x - 34}" y="22" width="68" height="124" rx="13" fill="${z[3]}" fill-opacity="${w === 'gas' ? .16 : .05}" stroke="var(--line-2)" stroke-width="2.4"/>${isiTabung.join('')}` + teks(x, 172, z[0]) + kecil(x, 192, w, 'middle', w === 'gas' ? J : w === 'cair' ? D : SAMAR); }).join('');
    }
    function segar(){ const t = suhu.v, w = Z.map(z => wujud(z, t)); gambarnya(fase); kata(t === 25 ? 'Suhu kamar: fluorin dan klorin gas, bromin cair, dan iodin padat.' : w.every(x => x === 'gas') ? 'Semuanya gas. Iodin yang terakhir, karena elektronnya paling banyak.' : w.every(x => x === 'padat') ? 'Semuanya padat. Naikkan suhunya, lalu lihat siapa yang lepas lebih dulu.' : new Set(w).size === 3 ? 'Di suhu ini ada yang gas, ada yang cair, dan ada yang padat.' : 'Makin banyak elektronnya, makin tinggi suhu yang dibutuhkan untuk mendidih.', w.every(x => x === 'gas') || new Set(w).size === 3 ? 'ok' : ''); lapor(isi, {t, w: w.join()}); }
    segar(); hidup(s, gambarnya);
  });
  misi('didih', {tiga: k => k.w === 'gas,gas,cair,padat', semua: k => k.w === 'gas,gas,gas,gas', fluorin: k => k.w.startsWith('cair')});

  /* ---------- 16. kutub bertemu kutub: molekul kanan diputar di dekat molekul HCl ---------- */
  buat('pasangan', isi => {
    let n = 0, awal = 90;
    const tandai = pilihan(isi, 'Pilih molekul kanan', ['HCl', 'O₂'], i => { n = i; awal = putar.v; segar(); }), s = bidang(isi, 226, 'Molekul HCl di kiri, dan molekul lain di kanan yang bisa diputar'); s.style.marginTop = '10px'; const k = kendali(isi), putar = geser(k, 'Putar molekul kanan', [0, 350, 10, 90], v => v + '°', segar), jauh = geser(k, 'Jarak', [0, 100, 10, 20], v => v < 34 ? 'dekat' : v < 67 ? 'sedang' : 'jauh', segar), kata = kabar(isi);
    const batang = (a, b) => `<path d="M${r1(a[0])} ${r1(a[1])}L${r1(b[0])} ${r1(b[1])}" stroke="var(--muted)" stroke-width="8"/>`;
    function segar(){
      const q = putar.v * RAD, d = 128 + jauh.v * .5, y = 96, x1 = 100, x2 = x1 + d, lemah = (128 / d) ** 4, u = [Math.cos(q), -Math.sin(q)], f = n ? .32 * (128 / d) ** 7 : Math.cos(q) * lemah; let o = '';
      o += batang([x1 - 17, y], [x1 + 19, y]) + bola(x1 - 18, y, 23, 'Cl') + bola(x1 + 20, y, 14, 'H') + teks(x1 - 18, y - 32, 'δ−', `style="fill:${D};font-size:17px"`) + teks(x1 + 22, y - 24, 'δ+', `style="fill:${M};font-size:17px"`);
      if(n){ const g = 9 * (128 / d) ** 3; o += `<g transform="translate(${r1(x2)} ${y}) rotate(${-putar.v})"><path d="M-14 0H14" stroke="var(--muted)" stroke-width="8"/></g>` + bola(x2 - 15 * u[0], y - 15 * u[1], 19, 'O') + bola(x2 + 15 * u[0], y + 15 * u[1], 19, 'O') + `<ellipse cx="${r1(x2 - g)}" cy="${y}" rx="${r1(43 + g * .4)}" ry="40" style="fill:${D};stroke:${D}" fill-opacity=".13" stroke-width="1.5" stroke-dasharray="4 4"/>` + teks(x2 - 40, y - 42, 'δ−', `style="fill:${D};font-size:${r1(11 + g * .7)}px"`) + teks(x2 + 38, y - 42, 'δ+', `style="fill:${M};font-size:${r1(11 + g * .7)}px"`); }
      else { const a = [x2 - 18 * u[0], y - 18 * u[1]], b = [x2 + 20 * u[0], y + 20 * u[1]]; o += batang(a, b) + (u[1] < 0 ? bola(...b, 14, 'H') + bola(...a, 23, 'Cl') : bola(...a, 23, 'Cl') + bola(...b, 14, 'H')); const t = (p, r, v) => [p[0] + v * u[0] * r, p[1] + v * u[1] * r + 6], p = t(a, 38, -1), w = t(b, 30, 1); o += teks(p[0], p[1], 'δ−', `style="fill:${D};font-size:17px"`) + teks(w[0], w[1], 'δ+', `style="fill:${M};font-size:17px"`); }
      const z = Math.abs(f), L = 10 + 46 * z, m = 186, w = f > 0 ? H : J; if(z > .04) o += f > 0 ? panahTepi(x1 - 4, m, x1 - 4 + L, m, w, 3 + 5 * z) + panahTepi(x2 + 4, m, x2 + 4 - L, m, w, 3 + 5 * z) : panahTepi(x1 + 20, m, x1 + 20 - L, m, w, 3 + 5 * z) + panahTepi(x2 - 20, m, x2 - 20 + L, m, w, 3 + 5 * z);
      s.innerHTML = o + kecil((x1 + x2) / 2, 216, z <= .04 ? 'hampir tidak ada gaya' : f > 0 ? 'saling menarik' : 'saling mendorong', 'middle', z <= .04 ? SAMAR : TINTA); const c = Math.cos(q), geseran = Math.abs(putar.v - awal);
      kata(n ? geseran >= 60 ? 'Tarikannya tetap sama ke mana pun diputar, karena awannya selalu condong ke hidrogen. Inilah <b>gaya dipol terimbas</b>.' : 'Hidrogen menarik awan elektron oksigen, sehingga oksigen ikut berkutub. Coba putar oksigennya.' : c > .95 ? 'Sisi δ+ satu molekul tepat menghadap sisi δ− tetangganya. Inilah <b>gaya dipol–dipol</b> yang paling kuat.' : c > .15 ? 'Sudah saling menarik, tetapi kutubnya belum tepat berhadapan.' : c >= -.15 ? 'Tarikan dan dorongannya hampir seimbang.' : 'Kutub yang sama berhadapan, jadi keduanya saling mendorong.', n ? geseran >= 60 ? 'ok' : '' : c > .95 ? 'ok' : c < -.15 ? 'no' : ''); lapor(isi, {n, c, geseran});
    }
    tandai(0); segar();
  });
  misi('pasangan', {kuat: k => !k.n && k.c > .95, tolak: k => !k.n && k.c < -.5, imbas: k => k.n === 1 && k.geseran >= 60});

  /* ---------- 16. zat larut di lapisan yang mirip dengannya: heksana di atas, air di bawah ---------- */
  buat('larut', isi => {
    const Z = [{nama: 'Iodin', atas: true, w: '#8d35b8', butir: 'color-mix(in srgb,#4a2568 56%,var(--ink))', sebab: 'nonpolar'}, {nama: 'Terusi', atas: false, w: '#1f6fd6', butir: 'color-mix(in srgb,#1a63c6 80%,var(--ink))', sebab: 'tersusun dari ion'}, {nama: 'Minyak', atas: true, w: '#e2a51c', butir: '#d18f10', sebab: 'nonpolar'}]; let n = 0, u = 0, tebakan = null, henti = () => {};
    const tandai = pilihan(isi, 'Pilih zat', Z.map(z => z.nama), i => { henti(); n = i; u = 0; tebakan = null; segar(); }), s = bidang(isi, 232, 'Tabung berisi heksana di atas dan air di bawah'); s.style.marginTop = '10px'; const T = deret(isi, ['Larut di atas', () => kocok(true)], ['Larut di bawah', () => kocok(false)]), kata = kabar(isi);
    const bentuk = 'M66 20V160a46 46 0 0 0 92 0V20', BUTIR = [[-20, -1], [-7, 4], [6, 3], [18, 0], [-13, -8], [1, -5], [13, -7]];
    function kocok(t){ if(tebakan !== null) return; tebakan = t; T.forEach(b => { b.disabled = true; b.style.opacity = .45; }); henti = gerakkan(1.5, v => { u = v / 1.5; gambarnya(); if(u >= 1) segar(); }); }
    function gambarnya(){
      const z = Z[n], goyang = u > 0 && u < .7 ? 5 * Math.sin(u * 62) : 0, baur = u > .12 && u < .75 ? 1 : 0, p = Math.max(0, (u - .45) / .55), o1 = 'fill="#cfd8e6" fill-opacity=".16"', o2 = 'style="fill:#4bb3dc" fill-opacity=".2"';
      let o = `<g transform="translate(${r1(goyang)} 0)"><clipPath id="ik-tabung"><path d="${bentuk}Z"/></clipPath><g clip-path="url(#ik-tabung)"><rect x="60" y="40" width="104" height="78" ${o1}/><rect x="60" y="118" width="104" height="96" ${o2}/>`;
      if(baur) for(let i = 0; i < 34; i++) o += `<circle cx="${r1(70 + 84 * acak(i + Math.floor(u * 14)))}" cy="${r1(50 + 140 * acak(i * 3 + 9 + Math.floor(u * 14)))}" r="${r1(2 + 5 * acak(i + 60))}" fill="${i % 2 ? '#4bb3dc' : '#cfd8e6'}" fill-opacity=".5"/>`;
      if(p) o += `<rect x="60" y="${z.atas ? 40 : 118}" width="104" height="${z.atas ? 78 : 96}" fill="${z.w}" fill-opacity="${r1(p * 6) / 10}"/>`;
      const y0 = z.nama === 'Minyak' ? 116 : 196; if(u < .6) BUTIR.forEach(([x, y], i) => { const v = u ? [70 + 84 * acak(i * 7 + Math.floor(u * 12)), 60 + 120 * acak(i * 5 + Math.floor(u * 12))] : [112 + x, y0 + y]; o += z.nama === 'Minyak' ? `<ellipse cx="${r1(v[0])}" cy="${r1(v[1])}" rx="6" ry="4.4" style="fill:${z.butir}"/>` : `<rect x="${r1(v[0] - 4)}" y="${r1(v[1] - 4)}" width="8" height="7" rx="1.4" transform="rotate(${i * 27} ${r1(v[0])} ${r1(v[1])})" style="fill:${z.butir}"/>`; });
      o += baur ? '' : '<path d="M66 118H158M66 40H158" stroke="var(--muted)" stroke-width="1.6"/>'; s.innerHTML = o + `</g><path d="${bentuk}" fill="none" stroke="var(--muted)" stroke-width="3.4" stroke-linecap="round"/></g>` + teks(182, 76, 'heksana', 'style="text-anchor:start;font-size:15px"') + kecil(182, 95, 'nonpolar', 'start') + teks(182, 154, 'air', 'style="text-anchor:start;font-size:15px"') + kecil(182, 173, 'polar', 'start');
    }
    function segar(){ const z = Z[n], selesai = u >= 1, benar = tebakan === z.atas; T.forEach(b => { b.disabled = tebakan !== null; b.style.opacity = tebakan === null ? 1 : .45; }); gambarnya(); kata(!selesai ? `${z.nama} belum dikocok. Ke lapisan mana zat itu akan larut?` : `${benar ? '<b>Tebakanmu benar.</b>' : 'Bukan di situ.'} ${z.nama} ${z.sebab}, jadi larut di ${z.atas ? 'heksana yang juga nonpolar' : 'air yang polar'}.${benar ? '' : ' Pilih zat lain, lalu coba lagi.'}`, selesai ? benar ? 'ok' : 'no' : ''); lapor(isi, {n, benar: selesai && benar}); }
    tandai(0); segar();
  });
  misi('larut', {iodin: k => k.n === 0 && k.benar, terusi: k => k.n === 1 && k.benar});

  /* ---------- 17. meramalkan titik didih hidrida pertama dari pola tiga hidrida di bawahnya ---------- */
  buat('ramal', isi => {
    const G = [['IVA', ['CH₄', 'SiH₄', 'GeH₄', 'SnH₄'], [-162, -112, -88, -52]], ['VA', ['NH₃', 'PH₃', 'AsH₃', 'SbH₃'], [-33, -88, -62, -17]], ['VIA', ['H₂O', 'H₂S', 'H₂Se', 'H₂Te'], [100, -60, -41, -2]], ['VIIA', ['HF', 'HCl', 'HBr', 'HI'], [20, -85, -67, -35]]]; let n = 3, buka = false;
    const tandai = pilihan(isi, 'Pilih golongan', G.map(g => g[0]), i => { n = i; buka = false; segar(); }), s = bidang(isi, 250, 'Grafik titik didih empat hidrida dalam satu golongan'); s.style.marginTop = '10px'; const k = kendali(isi), g = geser(k, 'Ramalanmu', [-180, 120, 5, -20], v => tulis(v) + ' °C', () => { buka = false; segar(); }), [tombol] = deret(isi, ['Buka jawabannya', () => { buka = true; segar(); }, 1]), kata = kabar(isi), X = i => 84 + 82 * i, Y = t => 24 + (120 - t) / 300 * 184;
    function segar(){
      const [gol, R, T] = G[n], naik = T[0] > T[1], beda = Math.abs(T[0] - g.v); tombol.disabled = buka; tombol.style.opacity = buka ? .45 : 1; let o = ''; for(const t of [100, 50, 0, -50, -100, -150]) o += `<path d="M52 ${r1(Y(t))}H346" stroke="var(--line)" stroke-width="${t ? 1 : 2}"/>` + kecil(46, Y(t) + 4.5, tulis(t), 'end');
      o += kecil(8, 14, 'titik didih (°C)', 'start') + [2, 3, 4, 5].map((p, i) => kecil(X(i), 232, i ? p : 'periode ' + p)).join('') + `<path d="M${X(1)} ${r1(Y(T[1]))}L${X(2)} ${r1(Y(T[2]))}L${X(3)} ${r1(Y(T[3]))}" fill="none" style="stroke:${D}" stroke-width="3"/><path d="M${X(0)} ${r1(Y(g.v))}L${X(1)} ${r1(Y(T[1]))}" style="stroke:${SAMAR}" stroke-width="2.4" stroke-dasharray="5 5"/>`;
      for(let i = 1; i < 4; i++) o += `<circle cx="${X(i)}" cy="${r1(Y(T[i]))}" r="7" style="fill:${D}" stroke="var(--surface)" stroke-width="2"/>` + teks(X(i), Y(T[i]) - 14, R[i]);
      if(buka && beda > 12) o += panahTepi(X(0), Y(g.v) + (T[0] > g.v ? -10 : 10), X(0), Y(T[0]) + (T[0] > g.v ? 11 : -11), U, 5); o += `<circle cx="${X(0)}" cy="${r1(Y(g.v))}" r="8" fill="var(--surface)" style="stroke:${SAMAR}" stroke-width="3" stroke-dasharray="4 3"/>`;
      o += buka ? `<circle cx="${X(0)}" cy="${r1(Y(T[0]))}" r="8" style="fill:${naik ? M : D}" stroke="var(--surface)" stroke-width="2"/>` + teks(X(0) + 15, Y(T[0]) + 5, R[0], 'style="text-anchor:start"') : teks(X(0) + 15, Y(g.v) + 5, R[0] + '?', 'style="text-anchor:start"'); s.innerHTML = o;
      kata(!buka ? `Ikuti pola golongan ${gol}, lalu geser ramalanmu untuk ${R[0]}.` : `${R[0]} mendidih di ${tulis(T[0])} °C. ${naik ? `Polanya patah: ${n === 2 ? 'lonjakannya paling besar di antara semua golongan.' : 'jauh lebih tinggi daripada yang diharapkan.'}` : 'Golongan ini patuh: makin sedikit elektronnya, makin rendah titik didihnya.'}`, buka ? naik ? 'no' : 'ok' : ''); lapor(isi, {n, buka});
    }
    tandai(3); segar();
  });
  misi('ramal', {patuh: k => k.buka && k.n === 0, lonjak: k => k.buka && k.n === 2});

  /* ---------- 17. memasangkan tetangga di hidrogen dan pasangan bebas ---------- */
  buat('pegang', isi => {
    const Z = [{r: 'HF', x: 'F', H: [0], E: [110, 180, 250], didih: 20}, {r: 'H₂O', x: 'O', H: [218, 322], E: [130, 50], didih: 100}, {r: 'NH₃', x: 'N', H: [210, 270, 330], E: [90], didih: -33}, {r: 'CH₄', x: 'C', H: [45, 135, 225, 315], E: [], didih: -162}], cx = 180, cy = 146, D0 = 102; let n = 1, isiH = new Set(), isiE = new Set(), gagal = false, henti = () => {}, pesan = '', jenis = '';
    const tandai = pilihan(isi, 'Pilih molekul', Z.map(z => z.r), i => { henti(); n = i; ulang(); }), s = bidang(isi, 292, 'Molekul di tengah dengan hidrogen dan pasangan bebas yang bisa diketuk'); s.style.marginTop = '10px'; s.innerHTML = '<g></g><g></g>'; const [tetap, terbang] = s.children, angka = hasil(isi, ['Tetangga', 'Titik didih']), kata = kabar(isi), arahnya = q => [Math.cos(q * RAD), -Math.sin(q * RAD)];
    const batang = (a, b) => `<path d="M${r1(a[0])} ${r1(a[1])}L${r1(b[0])} ${r1(b[1])}" stroke="var(--muted)" stroke-width="6"/>`;
    // tetangga di arah q; 'H' = hidrogen molekul tengah menghadap pasangan bebasnya, 'E' = hidrogennya sendiri menghadap ke tengah
    const tetangga = (z, q, mode, jauh, pudar = 1) => { const u = arahnya(q), p = [cx + u[0] * jauh, cy + u[1] * jauh], sudut = mode === 'H' ? {F: [q + 55], O: [q - 52, q + 52], N: [q - 68, q, q + 68], C: [q + 180, q - 70, q, q + 70]}[z.x] : {F: [q + 180], O: [q + 180, q + 76], N: [q + 180, q - 70, q + 70], C: [q + 180, q - 70, q, q + 70]}[z.x]; const G = sudut.map(a => { const w = arahnya(a); return [p[0] + w[0] * 31, p[1] + w[1] * 31]; }); return `<g opacity="${r1(pudar * 10) / 10}">` + G.map(h => batang(p, h)).join('') + G.map(h => bola(h[0], h[1], 11, 'H')).join('') + bola(p[0], p[1], 18, z.x) + '</g>'; };
    const tali = (q, mode) => { const u = arahnya(q), a = mode === 'H' ? 52 : 32, b = mode === 'H' ? D0 - 20 : D0 - 44; return `<path d="M${r1(cx + u[0] * a)} ${r1(cy + u[1] * a)}L${r1(cx + u[0] * b)} ${r1(cy + u[1] * b)}" style="stroke:${H}" stroke-width="4" stroke-dasharray="5 4"/>`; };
    function ulang(){ isiH.clear(); isiE.clear(); gagal = false; terbang.innerHTML = ''; pesan = ''; segar(); }
    function coba(q, mode){
      henti(); const z = Z[n], S = mode === 'H' ? isiH : isiE, muat = Math.min(z.H.length, z.E.length); if(S.has(q)) return;
      if(muat && S.size >= muat){ pesan = mode === 'H' ? 'Pasangan bebas tetangganya sudah terpakai semua. Cobalah sisi yang lain.' : 'Hidrogen tetangganya sudah terpakai semua. Cobalah sisi yang lain.'; jenis = 'no'; return segar(); }
      if(!muat){ gagal = true; pesan = 'Tetangganya lepas lagi. Hidrogen ini terikat pada karbon, jadi hampir tidak bermuatan.'; jenis = 'no'; henti = gerakkan(1, t => { const v = t, d = v < .45 ? 150 - 100 * v : 105 + 90 * (v - .45); terbang.innerHTML = v < 1 ? tetangga(z, q, mode, d, v < .7 ? 1 : (1 - v) / .3) : ''; }); return segar(); }
      S.add(q); const penuh = isiH.size + isiE.size === 2 * muat; pesan = penuh ? {HF: 'Hanya ada satu hidrogen per molekul, jadi rata-ratanya dua tetangga.', 'H₂O': '<b>Empat tetangga!</b> Hidrogen dan pasangan bebasnya sama banyak, jadi semuanya terpakai.', 'NH₃': 'Hanya ada satu pasangan bebas per molekul, jadi rata-ratanya dua tetangga.'}[z.r] : `Menempel! ${mode === 'H' ? 'Hidrogennya menghadap pasangan bebas tetangga.' : 'Pasangan bebasnya menghadap hidrogen tetangga.'}`; jenis = 'ok'; segar(q);
      henti = gerakkan(.4, t => { const v = Math.min(1, t / .4), e = 1 - (1 - v) ** 2; terbang.innerHTML = v < 1 ? tetangga(z, q, mode, D0 + 55 * (1 - e)) : ''; if(v >= 1) segar(); });
    }
    function segar(baru){
      const z = Z[n]; let o = ''; for(const [S, m] of [[isiH, 'H'], [isiE, 'E']]) for(const q of S) if(q !== baru) o += tali(q, m) + tetangga(z, q, m, D0);
      z.H.forEach(q => { const u = arahnya(q); o += batang([cx, cy], [cx + u[0] * 38, cy + u[1] * 38]); }); z.E.forEach(q => { o += `<g data-e="${q}">${kelopak(cx, cy, 34, q, D)}${sepasang(cx, cy, 33, q, D)}</g>`; });
      z.H.forEach(q => { const u = arahnya(q); o += `<g data-h="${q}"><circle cx="${r1(cx + u[0] * 40)}" cy="${r1(cy + u[1] * 40)}" r="21" fill="transparent"/>${bola(cx + u[0] * 40, cy + u[1] * 40, 14, 'H')}</g>`; }); tetap.innerHTML = o + bola(cx, cy, 23, z.x);
      tetap.querySelectorAll('[data-h]').forEach(g => ketukkan(g, () => coba(+g.dataset.h, 'H'), 'Hidrogen, ketuk untuk memasang tetangga')); tetap.querySelectorAll('[data-e]').forEach(g => ketukkan(g, () => coba(+g.dataset.e, 'E'), 'Pasangan bebas, ketuk untuk memasang tetangga'));
      const b = isiH.size + isiE.size; angka(b + '', tulis(z.didih) + ' °C'); kata(pesan || `Ketuk atom H atau pasangan bebas di molekul ${z.r}.`, pesan ? jenis : ''); lapor(isi, {r: z.r, b, gagal});
    }
    tandai(1); segar();
  });
  misi('pegang', {empat: k => k.r === 'H₂O' && k.b === 4, gagal: k => k.r === 'CH₄' && k.gagal});
})();
