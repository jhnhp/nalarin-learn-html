/* Alat bab Hidrokarbon. Molekulnya digambar di sini; gambar bendanya dirender dari contoh/blender/adegan_k11_hidrokarbon.py. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', TINTA = 'var(--ink)', SAMAR = 'var(--muted)';
  const r1 = v => +v.toFixed(1), jepit = (v, a, b) => Math.max(a, Math.min(b, v));
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...nama) => { const d = el(`<div class="deret">${nama.map(t => `<button type="button" class="btn sm">${t}</button>`).join('')}</div>`); isi.appendChild(d); return [...d.children]; };
  // tulisan di atas gambar, bertepi warna kartu; t boleh berisi tspan
  const teks = (x, y, t, w = TINTA, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" style="fill:${w}" ${a}>${t}</text>`;
  const kecil = t => String(t).replace(/\d/g, d => '₀₁₂₃₄₅₆₇₈₉'[d]), turun = n => n > 1 ? `<tspan dy="4" font-size=".74em">${n}</tspan><tspan dy="-4">\u200b</tspan>` : '';
  // benda di gambar yang bisa ditekan dengan jari, tetikus, atau papan ketik; s.onclick mendapat elemen [data-k]-nya
  const ketuk = (s, fn) => { const jalan = e => { const t = e.target.closest('[data-k]'); if(t && s.contains(t)){ const k = t.dataset.k; fn(k); if(e.type === 'keydown'){ e.preventDefault(); const baru = s.querySelector(`[data-k="${k}"]`); if(baru) baru.focus(); } } }; s.addEventListener('click', jalan); s.addEventListener('keydown', e => { if(e.key === 'Enter' || e.key === ' ') jalan(e); }); s.removeAttribute('role'); };
  const tekan = (k, label, isi) => `<g data-k="${k}" role="button" tabindex="0" aria-label="${label}" style="cursor:pointer">${isi}</g>`;

  /* ---------- rangka karbon: dipakai hampir semua alat ----------
     Satu molekul: {a: [[x, y, lambang?], …], b: [[i, j, ikatan], …]}. Atom tanpa lambang adalah C; atom H dihitung dari sisa ikatannya. */
  const VAL = {C: 4, O: 2, Br: 1, Cl: 1};
  const tetangga = m => { const T = m.a.map(() => []); m.b.forEach(([i, j, o = 1]) => { T[i].push([j, o]); T[j].push([i, o]); }); return T; };
  const sisaH = (m, T = tetangga(m)) => m.a.map((p, i) => (VAL[p[2] || 'C']) - T[i].reduce((t, [, o]) => t + o, 0));
  const hitung = m => { const o = {C: 0, H: sisaH(m).reduce((t, h) => t + h, 0)}; m.a.forEach(p => { const l = p[2] || 'C'; o[l] = (o[l] || 0) + 1; }); return o; };
  const rumusDari = o => ['C', 'H', 'Br', 'Cl', 'O'].filter(l => o[l]).map(l => l + (o[l] > 1 ? `<sub>${o[l]}</sub>` : '')).join('');
  const rumusMol = m => rumusDari(hitung(m));
  // tanda pengenal: dua gambar yang susunannya sama mendapat tanda yang sama, bagaimanapun dibelokkan
  const sandi = m => { const T = tetangga(m), cincang = s => { let h = 5381; for(const c of s) h = (h * 33 ^ c.charCodeAt(0)) >>> 0; return h.toString(36); }; let L = m.a.map((p, i) => (p[2] || 'C') + T[i].length); for(let k = 0; k < m.a.length; k++) L = L.map((l, i) => cincang(l + '|' + T[i].map(([j, o]) => o + L[j]).sort().join())); return [...L].sort().join(); };

  /* ---------- nama IUPAC ---------- */
  const AWAL = ['', 'met', 'et', 'prop', 'but', 'pent', 'heks', 'hept', 'okt', 'non', 'dek'], KALI = ['', '', 'di', 'tri', 'tetra', 'penta'];
  const banding = (p, q) => { for(let i = 0; i < Math.min(p.length, q.length); i++) if(p[i] !== q[i]) return p[i] < q[i] ? -1 : 1; return p.length - q.length; };
  // nama cabang yang dimulai di atom i, dilihat dari atom "dari" di rantai utama
  function namaCabang(T, i, dari){
    const ukur = (k, d) => 1 + T[k].filter(([j]) => j !== d).reduce((t, [j]) => t + ukur(j, k), 0), anak = T[i].filter(([j]) => j !== dari).map(([j]) => j), n = ukur(i, dari), lurus = (k, d) => { const s = T[k].filter(([j]) => j !== d); return s.length === 0 || s.length === 1 && lurus(s[0][0], k); };
    if(lurus(i, dari)) return AWAL[n] + 'il';
    if(n === 3) return 'isopropil';
    if(n === 4) return anak.length === 3 ? 'tert-butil' : anak.length === 2 ? 'sek-butil' : 'isobutil';
    return null;
  }
  const abjad = s => s.replace(/^(sek|tert)-/, '');
  // semua cara membaca rantai dari ujung p ke ujung q; hasil null kalau rantainya tidak memuat ikatan rangkapnya
  function baca(m, jalur, T = tetangga(m)){
    const di = new Map(jalur.map((a, k) => [a, k + 1])), rangkap = m.b.filter(([, , o = 1]) => o > 1), dalam = rangkap.filter(([i, j]) => di.has(i) && di.has(j)), letak = dalam.map(([i, j, o]) => [Math.min(di.get(i), di.get(j)), o]).sort((a, b) => a[0] - b[0]);
    const cabang = jalur.flatMap((a, k) => T[a].filter(([j]) => !di.has(j)).map(([j]) => ({no: k + 1, atom: j, nama: namaCabang(T, j, a)}))), urut = [...new Set(cabang.map(c => c.nama))].sort((a, b) => abjad(a || '') < abjad(b || '') ? -1 : 1);
    const depan = urut.map(n => { const c = cabang.filter(x => x.nama === n).map(x => x.no); return `${c.join(',')}-${KALI[c.length]}${n}`; }).join('-'), n = jalur.length, akhir = !letak.length ? 'ana' : letak[0][1] === 2 ? 'ena' : 'una';
    return {jalur, n, memuat: dalam.length === rangkap.length, letak: letak.map(l => l[0]), nomor: cabang.map(c => c.no), cabang, urutAbjad: urut.flatMap(u => cabang.filter(c => c.nama === u).map(c => c.no)),
      nama: (depan ? depan + (letak.length && n > 3 ? '-' : '') : '') + (letak.length && n > 3 ? letak[0][0] + '-' : '') + AWAL[n] + akhir, sah: cabang.every(c => c.nama)};
  }
  const jalurAntara = (T, p, q) => { const asal = {[p]: -1}, antre = [p]; while(antre.length){ const i = antre.shift(); if(i === q) break; T[i].forEach(([j]) => { if(!(j in asal)){ asal[j] = i; antre.push(j); } }); } const o = []; for(let i = q; i !== -1; i = asal[i]) o.unshift(i); return o; };
  // rantai utama menurut aturan: memuat ikatan rangkap, terpanjang, cabang terbanyak, lalu nomor terkecil
  function bacaan(m){
    const T = tetangga(m), S = []; m.a.forEach((_, i) => m.a.forEach((_, j) => { if(i !== j || m.a.length === 1) S.push(baca(m, i === j ? [i] : jalurAntara(T, i, j), T)); }));
    return S.sort((a, b) => b.memuat - a.memuat || b.n - a.n || b.cabang.length - a.cabang.length || banding(a.letak, b.letak) || banding(a.nomor, b.nomor) || banding(a.urutAbjad, b.urutAbjad));
  }
  const namaMol = m => bacaan(m)[0].nama;

  /* ---------- menggambar atom dan ikatan ---------- */
  const WA = {C: ['#3a3f4a', '#7b8496', '#fff'], H: ['#eef1f7', '#8a93a8', '#2b303b'], O: ['#d9302c', '#8f1d1a', '#fff'], Cl: ['#2f9e44', '#1b6b2c', '#fff'], Br: ['#a5512c', '#6a2f15', '#fff']};
  const atom = (x, y, l, r = 15, huruf = l) => { const [w, t, h] = WA[l]; return `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="${t}" stroke-width="1.4"/><ellipse cx="${r1(x - r * .3)}" cy="${r1(y - r * .42)}" rx="${r1(r * .34)}" ry="${r1(r * .2)}" fill="#fff" fill-opacity="${l === 'H' ? .95 : .32}"/>` + (huruf ? `<text x="${r1(x)}" y="${r1(y + r * .36)}" text-anchor="middle" font-size="${r1(Math.max(13, r))}" font-weight="700" fill="${h}">${huruf}</text>` : ''); };
  function ikatan(x1, y1, x2, y2, o = 1, w = TINTA, tebal = 2.6, renggang = 6){
    const L = Math.hypot(x2 - x1, y2 - y1), nx = -(y2 - y1) / L, ny = (x2 - x1) / L; let g = '';
    for(let k = 0; k < o; k++){ const d = (k - (o - 1) / 2) * renggang; g += `<path d="M${r1(x1 + nx * d)} ${r1(y1 + ny * d)}L${r1(x2 + nx * d)} ${r1(y2 + ny * d)}" stroke="${w}" stroke-width="${tebal}" stroke-linecap="round"/>`; } return g;
  }
  // gugus "CH₃" sebagai tulisan SVG
  const gugus = h => 'C' + (h ? 'H' + turun(h) : '');
  // garis tebal tembus pandang di belakang rantai
  const pita = (P, w) => `<path d="M${P.map(p => p.map(r1).join(' ')).join('L')}" fill="none" stroke="${w}" stroke-opacity=".22" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"/>`;

  /* ---------- papan rakit: ketuk atom, lalu ketuk + di sebelahnya ----------
     o: {label, baris, awal, warna(i, T), bawah(m, X, Y), ganda: ikatannya boleh diubah}. ubah(m, pilih) dipanggil setiap kali berubah. */
  function papan(isi, o, ubah){
    const baris = o.baris || 5, X = c => 30 + 50 * c, Y = r => 27 + 48 * r, s = bidang(isi, 48 * baris + 6, o.label), [hapus, ulang] = deret(isi, 'Hapus atom terpilih', 'Mulai lagi');
    let m, pilih, maks = o.maks || 10;
    const ada = (c, r) => m.a.some(p => p[0] === c && p[1] === r), salin = q => ({a: q.a.map(p => [...p]), b: q.b.map(p => [...p])});
    function segar(){
      const T = tetangga(m), h = sisaH(m, T); let g = o.bawah ? o.bawah(m, X, Y) : '';
      m.b.forEach(([i, j, k = 1], n) => { const [a, b] = [m.a[i], m.a[j]], garis = ikatan(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), k); g += o.ganda ? tekan('i' + n, 'Ubah ikatan ini', `<path d="M${X(a[0])} ${Y(a[1])}L${X(b[0])} ${Y(b[1])}" stroke="transparent" stroke-width="28"/>` + garis) : garis; });
      m.a.forEach((p, i) => { const w = o.warna ? o.warna(i, T) : 'var(--line-2)'; g += tekan('a' + i, `Atom C yang mengikat ${T[i].length} atom C lain`, (i === pilih ? `<circle cx="${X(p[0])}" cy="${Y(p[1])}" r="22.5" fill="none" stroke="${TINTA}" stroke-width="1.6" stroke-dasharray="4 3"/>` : '') + `<circle cx="${X(p[0])}" cy="${Y(p[1])}" r="18.5" fill="var(--surface)" stroke="${w}" stroke-width="${o.warna ? 4 : 2}"/><text x="${X(p[0])}" y="${Y(p[1]) + 4.5}" text-anchor="middle" font-size="13" font-weight="700" fill="${TINTA}">${gugus(h[i])}</text>`); });
      if(pilih != null && h[pilih] > 0 && m.a.length < maks) [[1, 0], [-1, 0], [0, -1], [0, 1]].forEach(([dx, dy]) => { const c = m.a[pilih][0] + dx, r = m.a[pilih][1] + dy; if(c < 0 || c > 6 || r < 0 || r >= baris || ada(c, r)) return; g += tekan(`t${c},${r}`, 'Tambah atom C di sini', `<circle cx="${X(c)}" cy="${Y(r)}" r="14" fill="var(--surface)" stroke="${D}" stroke-width="1.8" stroke-dasharray="4 3"/><path d="M${X(c) - 6} ${Y(r)}h12M${X(c)} ${Y(r) - 6}v12" stroke="${D}" stroke-width="2.4" stroke-linecap="round"/>`); });
      s.innerHTML = g + (o.atas ? o.atas(m, X, Y) : ''); hapus.disabled = !(m.a.length > 1 && T[pilih] && T[pilih].length === 1); ubah(m, pilih);
    }
    ketuk(s, k => {
      if(k[0] === 'a') pilih = +k.slice(1);
      else if(k[0] === 't'){ m.a.push(k.slice(1).split(',').map(Number)); m.b.push([pilih, m.a.length - 1, 1]); pilih = m.a.length - 1; }
      else{ const e = m.b[+k.slice(1)], h = sisaH(m), lanjut = e[2] % 3 + 1; e[2] = lanjut > 1 && Math.min(h[e[0]], h[e[1]]) < 1 ? 1 : lanjut; }
      segar();
    });
    hapus.onclick = () => { const n = pilih, lalu = m.b.find(e => e[0] === n || e[1] === n), t = lalu[0] === n ? lalu[1] : lalu[0], geserNo = i => i > n ? i - 1 : i; m.a.splice(n, 1); m.b = m.b.filter(e => e !== lalu).map(([i, j, k]) => [geserNo(i), geserNo(j), k]); pilih = geserNo(t); segar(); };
    const atur = q => { m = salin(q); pilih = m.a.length - 1; segar(); }; ulang.onclick = () => atur(o.awal);
    return {atur, set maks(v){ maks = v; }, get m(){ return m; }};
  }

  /* ---------- 1. merakit molekul dari satu atom karbon ---------- */
  buat('tangan', isi => {
    const X = c => 48 + 66 * c, Y = r => 38 + 66 * r, KENAL = {C1H4: 'Ini <b>metana</b>, isi utama gas alam.', C2H6: 'Ini <b>etana</b>.', C2H4: 'Ini <b>etena</b>, bahan dasar plastik.', C2H2: 'Ini <b>etuna</b>, bahan bakar las.', C3H8: 'Ini <b>propana</b>, setengah isi tabung elpiji.'};
    const s = bidang(isi, 208, 'Atom karbon dan hidrogen yang berikatan'), [urung, ulang] = deret(isi, 'Urungkan', 'Mulai lagi'), angka = hasil(isi, ['Rumus molekul', 'Ikatan tiap C']), kata = kabar(isi); let m, lalu, pesan;
    const simpan = () => lalu.push(JSON.stringify(m)), mulai = () => { m = {a: [[2, 1]], b: []}; lalu = []; pesan = ''; segar(); };
    function segar(){
      const T = tetangga(m), h = sisaH(m, T), arah = [[0, -1], [0, 1], [-1, 0], [1, 0]]; let garis = '', bola = '';
      m.b.forEach(([i, j, o], n) => { const [a, b] = [m.a[i], m.a[j]]; garis += tekan('i' + n, 'Ubah jenis ikatan ini', `<path d="M${X(a[0])} ${Y(a[1])}L${X(b[0])} ${Y(b[1])}" stroke="transparent" stroke-width="30"/>` + ikatan(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), o, D, 3.4, 8)); });
      m.a.forEach((p, i) => {
        const isiArah = T[i].map(([j]) => [m.a[j][0] - p[0], m.a[j][1] - p[1]]), kosong = arah.filter(([x, y]) => !isiArah.some(q => q[0] === x && q[1] === y)), tiga = T[i].find(([, o]) => o === 3), urut = tiga && h[i] === 1 ? kosong.sort((a, b) => (a[0] * (m.a[tiga[0]][0] - p[0]) + a[1] * (m.a[tiga[0]][1] - p[1])) - (b[0] * (m.a[tiga[0]][0] - p[0]) + b[1] * (m.a[tiga[0]][1] - p[1]))) : kosong;
        urut.slice(0, h[i]).forEach(([dx, dy]) => { const x = X(p[0]) + dx * 32, y = Y(p[1]) + dy * 32; garis += ikatan(X(p[0]), Y(p[1]), x, y, 1, TINTA, 2.4); bola += tekan(`h${i},${dx},${dy}`, 'Ganti H ini dengan C', `<circle cx="${x}" cy="${y}" r="16" fill="transparent"/>` + atom(x, y, 'H', 10.5)); });
        bola += atom(X(p[0]), Y(p[1]), 'C', 16);
      });
      s.innerHTML = garis + bola; const {C, H: nH} = hitung(m), f = `C${C}H${nH}`; angka(`C${C > 1 ? kecil(C) : ''}H${kecil(nH)}`, 'selalu 4'); urung.disabled = !lalu.length;
      kata(pesan || KENAL[f] || 'Setiap C tetap punya empat ikatan, dan sisanya diisi H.', pesan ? 'no' : ''); pesan = ''; lapor(isi, {f, cabang: T.some(t => t.length > 2), tiga: m.b.some(e => e[2] === 3)});
    }
    ketuk(s, k => {
      if(k[0] === 'h'){ const [i, dx, dy] = k.slice(1).split(',').map(Number), c = m.a[i][0] + dx, r = m.a[i][1] + dy; if(c < 0 || c > 4 || r < 0 || r > 2) pesan = 'Tempatnya habis di sisi itu. Pilih H yang lain.'; else if(m.a.some((p, j) => j !== i && Math.abs(p[0] - c) + Math.abs(p[1] - r) < 2)) pesan = 'Terlalu dekat dengan atom C lain. Pilih H yang lain.'; else{ simpan(); m.a.push([c, r]); m.b.push([i, m.a.length - 1, 1]); } }
      else{ const e = m.b[+k.slice(1)], h = sisaH(m), lanjut = e[2] % 3 + 1; if(lanjut === 1 || Math.min(h[e[0]], h[e[1]]) > 0){ simpan(); e[2] = lanjut; } else if(e[2] > 1){ simpan(); e[2] = 1; } else pesan = 'Tidak bisa. Salah satu C sudah tidak punya H untuk dilepas.'; }
      segar();
    });
    urung.onclick = () => { m = JSON.parse(lalu.pop()); segar(); }; ulang.onclick = mulai; mulai();
  });
  misi('tangan', {cabang: k => k.cabang, tiga: k => k.tiga, sasaran: k => k.f === 'C3H6'});

  /* ---------- 2. membaca struktur garis ---------- */
  buat('garis', isi => {
    const Z = [
      {n: 'Rantai', a: [[40, 112], [94, 80], [148, 112], [202, 80], [256, 112], [310, 80], [148, 170]], b: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [2, 6]]},
      {n: 'Rangkap', a: [[54, 80], [116, 114], [178, 80], [240, 114], [302, 80], [240, 170]], b: [[0, 1], [1, 2, 2], [2, 3], [3, 4], [3, 5]]},
      {n: 'Limonena', a: [[112, 104], [140, 55], [196, 55], [224, 104], [196, 153], [140, 153], [56, 104], [280, 104], [308, 55], [308, 153]], b: [[0, 1, 2], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0], [0, 6], [3, 7], [7, 8, 2], [7, 9]]}];
    let n = 0, buka; const pilih = segmen(isi, 'Pilih molekul', Z.map(z => z.n), i => { n = i; buka = new Set(); g[0].v = 1; g[1].v = 0; segar('Hitung ujung dan beloknya dulu, baru H-nya.'); }), s = bidang(isi, 208, 'Struktur garis sebuah molekul'); s.style.marginTop = '8px';
    const k = kendali(isi), g = [geser(k, 'Atom karbon', [1, 12, 1, 1], v => 'C' + kecil(v), () => segar()), geser(k, 'Atom hidrogen', [0, 24, 1, 0], v => 'H' + kecil(v), () => segar())], [periksa] = deret(isi, 'Periksa'), kata = kabar(isi);
    function segar(t = 'Geser sampai cocok, lalu tekan Periksa.', jenis = ''){
      const z = Z[n], h = sisaH(z); s.innerHTML = z.b.map(([i, j, o = 1]) => ikatan(...z.a[i], ...z.a[j], o, TINTA, 3, 8)).join('') + z.a.map((p, i) => tekan('a' + i, 'Intip atom di titik ini', `<circle cx="${p[0]}" cy="${p[1]}" r="21" fill="transparent"/>` + (buka.has(i) ? `<circle cx="${p[0]}" cy="${p[1]}" r="19" fill="var(--surface)" stroke="${D}" stroke-width="2.4"/><text x="${p[0]}" y="${p[1] + 5}" text-anchor="middle" font-size="13.5" font-weight="700" fill="${TINTA}">${gugus(h[i])}</text>` : `<circle cx="${p[0]}" cy="${p[1]}" r="5.5" fill="${D}"/>`))).join('');
      kata(t, jenis); lapor(isi, {n, benar: jenis === 'ok'});
    }
    ketuk(s, q => { const i = +q.slice(1); buka.has(i) ? buka.delete(i) : buka.add(i); segar(); });
    periksa.onclick = () => { const q = hitung(Z[n]), c = g[0].v, h = g[1].v; segar(c !== q.C ? `Atom C-nya belum tepat. Setiap <b>ujung</b> dan <b>belokan</b> adalah satu atom C.` : h !== q.H ? `C-nya sudah ${q.C}. Untuk H, lengkapi setiap C sampai punya empat ikatan. Ketuk titik yang membingungkan.` : `Benar, <b>${rumusMol(Z[n])}</b>.` + (n === 2 ? ' Itulah minyak kulit jeruk.' : ''), c === q.C && h === q.H ? 'ok' : 'no'); };
    buka = new Set(); pilih(0); segar('Hitung ujung dan beloknya dulu, baru H-nya.');
  });
  misi('garis', {rantai: k => k.n === 0 && k.benar, rangkap: k => k.n === 1 && k.benar, limonena: k => k.n === 2 && k.benar});

  /* ---------- 3. atom C primer, sekunder, tersier, kuartener ---------- */
  const JENIS = ['metana', 'primer', 'sekunder', 'tersier', 'kuartener'], WJ = ['var(--line-2)', D, H, J, U];
  buat('derajat', isi => {
    const kotak = el('<div></div>'), angka = hasil(isi, ['Primer', 'Sekunder', 'Tersier', 'Kuartener']), kata = kabar(isi); isi.prepend(kotak);
    [...isi.querySelectorAll('.angka > div')].forEach((d, i) => { d.style.borderLeft = `5px solid ${WJ[i + 1]}`; });
    const awal = {a: [[2, 2], [3, 2], [4, 2]], b: [[0, 1, 1], [1, 2, 1]]};
    papan(kotak, {label: 'Papan rakit rantai karbon', awal, warna: (i, T) => WJ[T[i].length]}, (m, p) => {
      const T = tetangga(m), n = [1, 2, 3, 4].map(d => T.filter(t => t.length === d).length); angka(...n);
      kata(p == null ? '' : `Atom terpilih mengikat <b>${T[p].length} atom C</b> lain, jadi termasuk <b>${JENIS[T[p].length]}</b>.`); lapor(isi, {n: n.join()});
    }).atur(awal);
  });
  misi('derajat', {empat: k => k.n.split(',')[3] === '1', kembar: k => k.n === '4,0,2,0', target: k => k.n === '3,2,1,0'});

  /* ---------- 4. membakar zat, lalu membaca kertas kobalt dan air kapur ---------- */
  buat('uji-bakar', isi => {
    const Z = [{n: 'Zat A', c: 1, h: 1, ini: 'lilin'}, {n: 'Zat B', c: 1, h: 0, ini: 'arang'}, {n: 'Zat C', c: 0, h: 1, ini: 'gas hidrogen'}], KUNCI = ['keduanya', 'karbon', 'hidrogen'], tahu = {}, jadi = [0, 0, 0]; let n = 0, henti;
    const pilih = segmen(isi, 'Pilih zat', Z.map(z => z.n), i => { if(henti) henti(); n = i; tombol(); gambarkan(jadi[i]); kata(jadi[i] ? amati() : 'Tekan Bakar, lalu amati kertas kobalt dan air kapurnya.'); });
    const s = bidang(isi, 226, 'Zat dibakar di dalam tabung kaca. Gas hasilnya melewati kertas kobalt, lalu masuk ke air kapur'), [bakar] = deret(isi, 'Bakar'), jawab = deret(isi, 'Karbon saja', 'Hidrogen saja', 'Keduanya'), kata = kabar(isi), URUT = ['karbon', 'hidrogen', 'keduanya'];
    const campurW = (a, b, t) => 'rgb(' + a.map((v, i) => Math.round(v + (b[i] - v) * t)).join() + ')', kaca = 'fill="var(--surface-2)" fill-opacity=".55" stroke="var(--muted)" stroke-width="2"', LINTAS = [[96, 88], [274, 88], [300, 92], [300, 176]];
    const di = u => { const L = LINTAS.slice(1).map((p, i) => Math.hypot(p[0] - LINTAS[i][0], p[1] - LINTAS[i][1])); let d = u * L.reduce((x, y) => x + y); for(let i = 0; i < L.length; i++){ if(d <= L[i]) return LINTAS[i].map((v, k) => v + (LINTAS[i + 1][k] - v) * d / L[i]); d -= L[i]; } return LINTAS[3]; };
    const amati = () => `Kertas kobalt ${Z[n].h ? 'berubah menjadi <b>merah muda</b>' : 'tetap <b>biru</b>'}, dan air kapurnya ${Z[n].c ? 'menjadi <b>keruh</b>' : 'tetap <b>bening</b>'}. Apa isi ${Z[n].n.replace('Z', 'z')}?`;
    const tombol = () => { bakar.disabled = false; bakar.textContent = jadi[n] ? 'Bakar lagi' : 'Bakar'; jawab.forEach(b => { b.disabled = !jadi[n]; }); };
    function gambarkan(t, nyala = 0){
      const z = Z[n], air = z.h * jepit((t - .3) / .4, 0, 1), keruh = z.c * jepit((t - .5) / .5, 0, 1); let g = `<path d="M150 81H176V95H150Z" ${kaca}/><path d="M250 81H292Q307 81 307 96V178H293V99Q293 95 289 95H250Z" ${kaca}/><rect x="14" y="66" width="138" height="44" rx="12" ${kaca}/><rect x="174" y="66" width="78" height="44" rx="10" ${kaca}/><rect x="186" y="79" width="54" height="18" rx="2" fill="${campurW([63, 111, 216], [244, 143, 177], air)}"/>`;
      g += `<path d="M273 136V196Q273 220 300 220T327 196V136" ${kaca}/><path d="M275 150V196Q275 218 300 218T325 196V150Z" fill="${campurW([176, 214, 236], [222, 227, 237], keruh)}" fill-opacity="${r1(.45 + .53 * keruh)}"/>` + (keruh ? `<path d="M281 206Q300 ${r1(212 - 8 * keruh)} 319 206Q314 217 300 217T281 206Z" fill="#fff" stroke="#b9c2d4" stroke-width="1"/>` : '');
      g += `<path d="M56 96H104L98 105H62Z" fill="#e9e3d6" stroke="#8a93a8" stroke-width="1.4"/><path d="M62 96Q70 86 80 86T98 96Z" fill="${nyala ? '#ff9d2e' : '#6f7788'}"/>` + (nyala ? `<circle cx="80" cy="90" r="17" fill="#ffb12e" fill-opacity=".28"/>` : '');
      g += `<path d="M74 151H86V188H110V195H50V188H74Z" fill="#8a93a8"/>` + (nyala ? `<path d="M80 ${r1(113 - 2 * Math.sin(t * 60))}Q93 128 88 141Q86 150 80 150T72 141Q67 128 80 ${r1(113 - 2 * Math.sin(t * 60))}Z" fill="#4f8dff" fill-opacity=".75"/><path d="M80 127Q86 136 83 144T77 144Q74 136 80 127Z" fill="#d9ecff"/>` : '');
      if(nyala) for(let k = 0; k < 14; k++){ const u = t * 1.9 - k * .075, untukH = k % 2; if(u <= 0 || (untukH ? !z.h : !z.c) || u >= (untukH ? .42 : 1)) continue; const [x, y] = di(u); g += `<circle cx="${r1(x)}" cy="${r1(y + 4 * Math.sin(k * 2.1 + t * 20))}" r="4" fill="${untukH ? D : '#8a93a8'}"/>`; }
      if(nyala && z.c) for(let k = 0; k < 4; k++) g += `<circle cx="${298 + 5 * Math.sin(k * 3 + t * 30)}" cy="${r1(178 - ((t * 90 + k * 8) % 28))}" r="${2 + k % 2}" fill="none" stroke="#fff" stroke-width="1.4"/>`;
      s.innerHTML = g + teks(80, 54, z.n) + teks(213, 54, 'kertas kobalt') + teks(222, 192, 'air kapur') + `<path d="M252 188H270" stroke="${SAMAR}" stroke-width="1.6"/>`;
    }
    bakar.onclick = () => { if(henti) henti(); bakar.disabled = true; jawab.forEach(b => { b.disabled = true; }); kata('Gasnya mengalir melewati kertas kobalt, lalu masuk ke air kapur …'); henti = gerakkan(3.2, d => gambarkan(d / 3.2, 1), () => { henti = null; jadi[n] = 1; gambarkan(1); tombol(); kata(amati()); }); };
    jawab.forEach((b, i) => { b.onclick = () => { const z = Z[n], ok = URUT[i] === KUNCI[n]; if(ok) tahu[KUNCI[n]] = true; kata(ok ? `Benar. ${[z.h && 'Air menandakan hidrogen', z.c && 'air kapur keruh menandakan karbon'].filter(Boolean).join(', dan ').replace(/^a/, 'A')}. ${z.n} adalah <b>${z.ini}</b>.` : z.c && i === 1 ? 'Belum tepat. Air kapurnya keruh, jadi ada karbon.' : z.h && i === 0 ? 'Belum tepat. Kertas kobaltnya berubah warna, jadi ada hidrogen.' : `Belum tepat. ${z.c ? 'Kertas kobaltnya tetap biru, jadi tidak ada air.' : 'Air kapurnya tetap bening, jadi tidak ada gas CO<sub>2</sub>.'}`, ok ? 'ok' : 'no'); lapor(isi, {...tahu}); }; });
    pilih(0); tombol(); gambarkan(0); kata('Tekan Bakar, lalu amati kertas kobalt dan air kapurnya.'); lapor(isi, {});
  });
  misi('uji-bakar', {karbon: k => k.karbon, hidrogen: k => k.hidrogen, keduanya: k => k.keduanya});

  /* ---------- 5. enam atom karbon: rantai atau cincin, tunggal atau rangkap ---------- */
  // molekul yang digambar sebagai lingkaran bergugus. o: {warna(i), nomor: Map atom ke angka, tekan}
  function rangka(m, X, Y, o = {}){
    const T = tetangga(m), h = sisaH(m, T); let g = m.b.map(([i, j, k = 1]) => ikatan(X(m.a[i][0]), Y(m.a[i][1]), X(m.a[j][0]), Y(m.a[j][1]), k)).join('');
    m.a.forEach((p, i) => { const x = X(p[0]), y = Y(p[1]), l = p[2] || 'C', w = o.warna ? o.warna(i) : 'var(--line-2)', isi = `<circle cx="${r1(x)}" cy="${r1(y)}" r="18.5" fill="var(--surface)" stroke="${w}" stroke-width="${o.warna ? 3.6 : 2}"/><text x="${r1(x)}" y="${r1(y + 4.5)}" text-anchor="middle" font-size="13" font-weight="700" fill="${TINTA}">${l === 'C' ? gugus(h[i]) : l + (h[i] ? 'H' + turun(h[i]) : '')}</text>`; g += o.tekan ? tekan('a' + i, `Atom ${l} ke-${i + 1} di gambar`, isi) : isi; });
    return g + lencana(m, X, Y, o.nomor);
  }
  const lencana = (m, X, Y, nomor) => nomor ? [...nomor].map(([i, n]) => { const x = X(m.a[i][0]) + 16, y = Y(m.a[i][1]) - 16; return `<g pointer-events="none"><circle cx="${r1(x)}" cy="${r1(y)}" r="9.5" fill="${D}" stroke="var(--surface)" stroke-width="2"/><text x="${r1(x)}" y="${r1(y + 4.4)}" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">${n}</text></g>`; }).join('') : '';
  const lurus = v => v;
  buat('enam-karbon', isi => {
    const RANTAI = [[42, 116], [97, 76], [152, 116], [207, 76], [262, 116], [317, 76]], CINCIN = [0, 1, 2, 3, 4, 5].map(k => [180 + 72 * Math.sin(k * Math.PI / 3), 96 - 72 * Math.cos(k * Math.PI / 3)]);
    const NAMA = [['heksana', '1-heksena', '1,3-heksadiena', '1,3,5-heksatriena'], ['sikloheksana', 'sikloheksena', '1,3-sikloheksadiena', 'benzena']]; let c = 0;
    const pilih = segmen(isi, 'Bentuk rantai', ['Rantai terbuka', 'Cincin'], i => { c = i; segar(); }), s = bidang(isi, 192, 'Enam atom karbon yang berikatan'), k = kendali(isi), g = geser(k, 'Ikatan rangkap dua', [0, 3, 1, 0], v => String(v), () => segar()), angka = hasil(isi, ['Rumus', 'Ikatannya', 'Golongan']), kata = kabar(isi);
    function segar(){
      const d = g.v, m = {a: c ? CINCIN : RANTAI, b: [0, 1, 2, 3, 4].concat(c ? 5 : []).map(i => [i, (i + 1) % 6, i % 2 === 0 && i / 2 < d ? 2 : 1])}, benzena = c && d === 3, h = hitung(m).H;
      s.innerHTML = (benzena ? `<circle cx="180" cy="96" r="72" fill="${U}" fill-opacity=".12"/>` : '') + rangka(m, lurus, lurus, {warna: benzena ? () => U : null}) + (benzena ? teks(180, 101, 'benzena', U) : '');
      angka('C₆H' + kecil(h), d ? 'tak jenuh' : 'jenuh', benzena ? 'aromatik' : 'alifatik');
      kata(`Namanya <b>${NAMA[c][d]}</b>. ` + (benzena ? 'Tiga ikatan rangkapnya berselang-seling di cincin segi enam.' : d ? `Setiap ikatan rangkap dua mengurangi 2 atom H.` : c ? 'Cincinnya hanya berisi ikatan tunggal. Bandingkan jumlah H-nya dengan rantai terbuka.' : 'Semua ikatannya tunggal, jadi atom H-nya paling banyak.')); lapor(isi, {c, d});
    }
    pilih(0); segar();
  });
  misi('enam-karbon', {cincin: k => k.c === 1 && k.d === 0, tak: k => k.c === 0 && k.d > 0, aromatik: k => k.c === 1 && k.d === 3});

  /* ---------- 6. deret homolog alkana ---------- */
  const DIDIH = [0, -162, -89, -42, -.5, 36, 69, 98, 126, 151, 174], derajat = v => tulis(v, v % 1 ? 1 : 0).replace('-', '−') + ' °C';
  buat('deret', isi => {
    const s = bidang(isi, 210, 'Rantai alkana di atas garis suhu yang menunjukkan titik didihnya'), k = kendali(isi), g = geser(k, 'Atom karbon', [1, 10, 1, 1], v => String(v), () => segar()), angka = hasil(isi, ['Nama', 'Rumus', 'Massa relatif', 'Titik didih']), kata = kabar(isi), X = v => 26 + (v + 175) / 365 * 308;
    function segar(){
      const n = g.v, a = 33, x0 = 180 - a * (n - 1) / 2, P = Array.from({length: n}, (_, i) => [x0 + i * a, 58 + (n === 1 ? 0 : i % 2 ? -9 : 9)]); let garis = '', bola = '';
      P.forEach(([x, y], i) => { if(i) garis += ikatan(...P[i - 1], x, y, 1, TINTA, 3); const v = i % 2 ? -1 : 1, tambah = (dx, dy, w) => { garis += ikatan(x, y, x + dx, y + dy, 1, SAMAR, 2); bola += w ? `<circle cx="${r1(x + dx)}" cy="${r1(y + dy)}" r="7.5" fill="${J}"/>` : `<circle cx="${r1(x + dx)}" cy="${r1(y + dy)}" r="6" fill="#eef1f7" stroke="#8a93a8" stroke-width="1.4"/>`; };
        if(n === 1){ tambah(0, -26); tambah(0, 26); } else { tambah(-8, 24 * v); tambah(8, 24 * v); } if(i === 0) tambah(-25, n === 1 ? 0 : 8 * v, 1); if(i === n - 1) tambah(25, n === 1 ? 0 : 8 * v, 1); bola += `<circle cx="${r1(x)}" cy="${r1(y)}" r="10.5" fill="#3a3f4a" stroke="#7b8496" stroke-width="1.4"/>`; });
      const td = DIDIH[n], cair = td > 25, t = X(td); let sumbu = `<rect x="26" y="146" width="${r1(X(25) - 26)}" height="16" rx="3" fill="${J}" fill-opacity=".2"/><rect x="${r1(X(25))}" y="146" width="${r1(334 - X(25))}" height="16" rx="3" fill="${D}" fill-opacity=".2"/>`;
      [-150, -100, -50, 0, 50, 100, 150].forEach(v => { sumbu += `<path d="M${r1(X(v))} 162v6" stroke="${SAMAR}" stroke-width="1.6"/><text x="${r1(X(v))}" y="183" text-anchor="middle" font-size="13" fill="${SAMAR}">${String(v).replace('-', '−')}</text>`; });
      sumbu += `<path d="M${r1(X(25))} 138V168" stroke="${TINTA}" stroke-width="2"/>` + `<text x="${r1(X(25))}" y="203" text-anchor="middle" font-size="13" font-weight="600" fill="${TINTA}">suhu ruang 25 °C</text>` + `<path d="M${r1(t)} 146l-7 -12h14Z" fill="${cair ? D : J}"/><circle cx="${r1(t)}" cy="154" r="6" fill="${cair ? D : J}" stroke="var(--surface)" stroke-width="2"/>` + teks(jepit(t, 68, 292), 126, `mendidih di ${derajat(td)}`, cair ? D : J);
      s.innerHTML = garis + bola + sumbu; angka(AWAL[n] + 'ana', (n > 1 ? 'C' + kecil(n) : 'C') + 'H' + kecil(2 * n + 2), String(14 * n + 2), derajat(td));
      kata(`Atom H: 2 × ${n} dari badan rantai, ditambah 2 di ujung (jingga). Di suhu ruang, ${AWAL[n]}ana berwujud <b>${cair ? 'cair' : 'gas'}</b>.`); lapor(isi, {n});
    }
    segar();
  });
  misi('deret', {delapan: k => k.n === 8, gas: k => k.n === 4, massa: k => k.n === 10});

  /* ---------- 7. memilih rantai utama dan arah nomornya ---------- */
  const rekat = nama => nama.replace(/-/g, '-\u2060');   // nama senyawa tidak terpenggal di tanda hubungnya
  const petaNomor = jalur => new Map(jalur.map((a, i) => [a, i + 1]));
  function alamat(isi, M, label, hintLain){
    const X = c => 30 + 50 * c; let n = 0, p = null, q = null; const beres = M.map(() => false);
    const pilih = segmen(isi, 'Pilih molekul', M.map((_, i) => 'Molekul ' + (i + 1)), i => { n = i; p = q = null; segar(); }), s = bidang(isi, M[0].tinggi || 210, label), angka = hasil(isi, ['Rantai utama', 'Nama jadi']), kata = kabar(isi);
    function segar(){
      const m = M[n], Y = r => 30 + 50 * r, T = tetangga(m); let jalur = [], r;
      if(q != null){ jalur = jalurAntara(T, p, q); r = baca(m, jalur, T); } else if(p != null) jalur = [p];
      s.innerHTML = (jalur.length > 1 ? pita(jalur.map(i => [X(m.a[i][0]), Y(m.a[i][1])]), D) : '') + rangka(m, X, Y, {tekan: true, warna: i => jalur.includes(i) ? D : r ? J : 'var(--line-2)', nomor: petaNomor(jalur)});
      if(!r){ angka('…', '…'); kata(p == null ? 'Ketuk atom C yang menjadi <b>nomor 1</b>.' : 'Sekarang ketuk <b>ujung satunya</b>.'); lapor(isi, {beres: beres.slice()}); return; }
      const best = bacaan(m)[0], akhir = !r.letak.length ? 'ana' : r.nama.slice(-3), salah = hintLain && hintLain(r, best) || (r.n < best.n ? `Rantai ini hanya ${r.n} atom C. Ada yang lebih panjang, dan rantai utama boleh berbelok.` : banding(r.letak, best.letak) > 0 ? 'Ikatan rangkapnya bisa mendapat nomor lebih kecil. Coba mulai dari ujung lain.' : banding(r.nomor, best.nomor) > 0 ? 'Rantainya sudah terpanjang, tetapi nomor cabangnya bisa lebih kecil. Coba mulai dari ujung lain.' : '');
      angka(`${r.n} atom C`, r.nama); if(!salah) beres[n] = true; kata(salah ? salah + ' Ketuk atom C untuk mengulang.' : `Benar, namanya <b>${rekat(r.nama)}</b>.`, salah ? 'no' : 'ok'); lapor(isi, {beres: beres.slice()});
    }
    ketuk(s, k => { const i = +k.slice(1); if(p == null || q != null){ p = i; q = null; } else if(i !== p) q = i; segar(); }); pilih(0); segar();
  }
  buat('alamat', isi => alamat(isi, [
    {a: [[0, 2], [1, 2], [2, 2], [3, 2], [4, 2], [5, 2], [4, 1]], b: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [4, 6]]},
    {a: [[1, 1], [2, 1], [3, 1], [4, 1], [5, 1], [4, 2], [4, 3]], b: [[0, 1], [1, 2], [2, 3], [3, 4], [3, 5], [5, 6]]},
    {a: [[0, 0], [0, 1], [1, 1], [2, 1], [3, 1], [4, 1], [4, 2], [5, 2], [2, 2], [2, 3]], b: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [3, 8], [8, 9]]}], 'Rantai karbon bercabang. Ketuk kedua ujung rantai utamanya'));
  misi('alamat', {arah: k => k.beres[0], belok: k => k.beres[1], etil: k => k.beres[2]});

  /* ---------- 8. merakit alkana dari namanya ---------- */
  buat('perakit', isi => {
    const kotak = el('<div></div>'), angka = hasil(isi, ['Nama IUPAC']), kata = kabar(isi); isi.prepend(kotak); let utama = {jalur: [], cabang: []};
    const awal = {a: [[1, 2], [2, 2], [3, 2]], b: [[0, 1, 1], [1, 2, 1]]};
    papan(kotak, {label: 'Papan rakit alkana', awal, maks: 10, warna: i => utama.jalur.includes(i) ? D : J, bawah: (m, X, Y) => { utama = bacaan(m)[0]; return utama.jalur.length > 1 ? pita(utama.jalur.map(i => [X(m.a[i][0]), Y(m.a[i][1])]), D) : ''; }, atas: (m, X, Y) => lencana(m, X, Y, petaNomor(utama.jalur))}, () => {
      angka(utama.sah ? utama.nama : '…'); kata(!utama.sah ? 'Cabangnya sendiri bercabang rumit. Sederhanakan dulu.' : `Rantai utama <b>${utama.n} atom C</b> (biru)` + (utama.cabang.length ? `, cabangnya ${utama.cabang.map(c => `<b>${c.nama}</b> di nomor ${c.no}`).join(', ')}.` : ', tanpa cabang.')); lapor(isi, {nama: utama.nama});
    }).atur(awal);
  });
  misi('perakit', {kembar: k => k.nama === '2,4-dimetilpentana', campur: k => k.nama === '3-etil-2-metilpentana', sulit: k => k.nama === '3-etil-3-metilheksana'});

  /* ---------- 9. melepas atom H supaya ikatannya menjadi rangkap ---------- */
  const NAMARANTAI = (n, o) => (o > 1 && n > 3 ? '1-' : '') + AWAL[n] + ['', 'ana', 'ena', 'una'][o];
  buat('lepas-h', isi => {
    let o = 1; const pilih = segmen(isi, 'Ikatan pertama', ['Tunggal', 'Rangkap dua', 'Rangkap tiga'], i => { o = i + 1; segar(); }); isi.querySelectorAll('.segmen button').forEach(b => { b.style.padding = '8px 9px'; });
    const s = bidang(isi, 128, 'Rantai karbon. Ikatan pertamanya bisa tunggal, rangkap dua, atau rangkap tiga'), k = kendali(isi), g = geser(k, 'Atom karbon', [2, 7, 1, 2], v => String(v), () => segar()), angka = hasil(isi, ['Rumus', 'Golongan']), kata = kabar(isi);
    function segar(){
      const n = g.v, a = 42, x0 = 180 - a * (n - 1) / 2, P = Array.from({length: n}, (_, i) => [x0 + i * a, 64 + (i % 2 ? -10 : 10)]); let garis = '', bola = '';
      P.forEach(([x, y], i) => { if(i) garis += ikatan(...P[i - 1], x, y, i === 1 ? o : 1, i === 1 && o > 1 ? D : TINTA, 3, 7); const v = i % 2 ? -1 : 1, lepas = i < 2 ? o - 1 : 0, H1 = (dx, dy, hantu) => { if(!hantu) garis += ikatan(x, y, x + dx, y + dy, 1, SAMAR, 2); bola += hantu ? `<circle cx="${r1(x + dx)}" cy="${r1(y + dy)}" r="7" fill="none" stroke="${J}" stroke-width="1.8" stroke-dasharray="3 3"/>` : `<circle cx="${r1(x + dx)}" cy="${r1(y + dy)}" r="7" fill="#eef1f7" stroke="#8a93a8" stroke-width="1.4"/>`; };
        H1(i ? 9 : -9, 27 * v, lepas > 0); H1(i ? -9 : 9, 27 * v, lepas > 1); if(i === 0) H1(-28, 0); if(i === n - 1) H1(28, 0); bola += `<circle cx="${r1(x)}" cy="${r1(y)}" r="12.5" fill="#3a3f4a" stroke="#7b8496" stroke-width="1.4"/>`; });
      const h = 2 * n + 4 - 2 * o; s.innerHTML = garis + bola; angka('C' + kecil(n) + 'H' + kecil(h), ['', 'alkana', 'alkena', 'alkuna'][o]);
      kata(`Namanya <b>${rekat(NAMARANTAI(n, o))}</b>. ` + (o === 1 ? 'Semua tempat H masih terisi.' : `Untuk membuat rangkap ${o === 2 ? 'dua' : 'tiga'}, ${2 * o - 2} atom H (jingga) harus lepas.`)); lapor(isi, {n, o});
    }
    pilih(0); segar();
  });
  misi('lepas-h', {etena: k => k.n === 2 && k.o === 2, alkuna: k => k.n === 5 && k.o === 3, alkena: k => k.n === 6 && k.o === 2});

  /* ---------- 10. rantai utama alkena dan alkuna ---------- */
  buat('alamat-rangkap', isi => alamat(isi, [
    {a: [[1, 2], [2, 2], [3, 2], [4, 2], [5, 2], [2, 1]], b: [[0, 1], [1, 2], [2, 3, 2], [3, 4], [1, 5]]},
    {a: [[1, 2], [2, 2], [3, 2], [4, 2], [2, 1]], b: [[0, 1], [1, 2], [2, 3, 3], [1, 4]]},
    {a: [[0, 1], [1, 1], [2, 1], [3, 1], [4, 1], [5, 1], [2, 2], [2, 3]], b: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [2, 6], [6, 7, 2]]}],
    'Rantai karbon yang punya ikatan rangkap. Ketuk kedua ujung rantai utamanya', r => r.memuat ? '' : 'Rantai utama harus memuat ikatan rangkapnya.'));
  misi('alamat-rangkap', {alkena: k => k.beres[0], alkuna: k => k.beres[1], memuat: k => k.beres[2]});

  /* ---------- 11. mencocokkan cincin dengan bercak sinar X ---------- */
  buat('cincin', isi => {
    const s = bidang(isi, 232, 'Enam bercak pada foto sinar X benzena, dan cincin enam atom karbon yang ukurannya bisa diubah'), k = kendali(isi), seg = [geser(k, 'Sisi ganjil', [130, 156, 1, 154], v => v + ' pm', () => segar()), geser(k, 'Sisi genap', [130, 156, 1, 134], v => v + ' pm', () => segar())], angka = hasil(isi, ['Melenceng', 'Ikatannya']), kata = kabar(isi), SK = .62;
    // segi enam bersudut 120° dengan sisi berselang-seling a dan b, berpusat di titik beratnya
    const titik = (a, b) => { const P = [[0, 0]]; for(let i = 0; i < 5; i++){ const q = i * Math.PI / 3, l = i % 2 ? b : a; P.push([P[i][0] + l * Math.cos(q), P[i][1] + l * Math.sin(q)]); } const c = [0, 1].map(j => P.reduce((t, p) => t + p[j], 0) / 6); return P.map(p => [180 + (p[0] - c[0]) * SK, 114 + (p[1] - c[1]) * SK]); }, SASARAN = titik(139, 139);
    function segar(){
      const [a, b] = seg.map(x => x.v), P = titik(a, b), d = Math.max(...P.map((p, i) => Math.hypot(p[0] - SASARAN[i][0], p[1] - SASARAN[i][1]) / SK)), jenis = v => v >= 150 ? 'tunggal' : v <= 135 ? 'rangkap dua' : '', cocok = d < 1.5;
      s.innerHTML = `<defs><radialGradient id="bercak-k11h"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".45" stop-color="#bcd7ff" stop-opacity=".7"/><stop offset="1" stop-color="#7fa8e8" stop-opacity="0"/></radialGradient></defs><rect x="40" y="4" width="280" height="222" rx="12" fill="#131a2c"/>` + SASARAN.map(([x, y]) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="25" fill="url(#bercak-k11h)"/>`).join('') + P.map((p, i) => { const q = P[(i + 1) % 6], w = i % 2 ? '#ffb347' : '#6f8dff'; return `<path d="M${r1(p[0])} ${r1(p[1])}L${r1(q[0])} ${r1(q[1])}" stroke="${w}" stroke-width="5" stroke-linecap="round"/>`; }).join('') + P.map(p => `<circle cx="${r1(p[0])}" cy="${r1(p[1])}" r="8" fill="${cocok ? '#3ecf8e' : '#e9edf7'}" stroke="#131a2c" stroke-width="2"/>`).join('');
      angka(tulis(d, 0) + ' pm', a === b ? (jenis(a) || 'di antaranya') : 'berselang-seling'); kata(cocok ? `Cocok. Keenam sisinya <b>sama panjang</b>, kira-kira 139 pm.` : a === b ? `Cincinnya terlalu ${a > 139 ? 'besar' : 'kecil'}.` : 'Sisi panjang dan pendek berselang-seling membuat atomnya meleset dari bercak.', cocok ? 'ok' : ''); lapor(isi, {a, b, cocok});
    }
    segar();
  });
  misi('cincin', {tunggal: k => k.a >= 153 && k.b >= 153, rangkap: k => k.a <= 135 && k.b <= 135, cocok: k => k.cocok});

  /* ---------- 12. mencari semua isomer rangka ---------- */
  buat('cari-isomer', isi => {
    const SOAL = [{n: 4, banyak: 2, r: 'C₄H₁₀'}, {n: 5, banyak: 3, r: 'C₅H₁₂'}], pilih = segmen(isi, 'Pilih rumus molekul', SOAL.map(z => z.r), i => { q = i; kerja.maks = SOAL[i].n; kerja.atur(awal); tunjuk(); }), kotak = el('<div></div>'); isi.appendChild(kotak); let q = 0, kembar = false; const dapat = [new Map(), new Map()], awal = {a: [[2, 2], [3, 2], [4, 2]], b: [[0, 1, 1], [1, 2, 1]]};
    const kerja = papan(kotak, {label: 'Papan rakit isomer', awal, maks: 4}, m => { if(simpan) simpan.disabled = m.a.length < SOAL[q].n; if(kata) kata(m.a.length < SOAL[q].n ? `Baru ${m.a.length} atom C. Lengkapi sampai ${SOAL[q].n}.` : 'Sudah lengkap. Simpan susunannya.'); });
    const [simpan] = deret(isi, 'Simpan susunan'), angka = hasil(isi, ['Susunan yang ditemukan']), daftar = el('<p style="margin:8px 0 0;font-size:14px;color:var(--muted)" aria-live="polite"></p>'); isi.appendChild(daftar); const kata = kabar(isi); simpan.classList.add('primary');
    const tunjuk = () => { const d = dapat[q]; angka(`${d.size} dari ${SOAL[q].banyak}`); daftar.textContent = d.size ? 'Tersimpan: ' + [...d.values()].map(rekat).join(', ') : 'Belum ada yang tersimpan.'; lapor(isi, {empat: dapat[0].size === 2, lima: dapat[1].size === 3, kembar}); };
    simpan.onclick = () => { const m = kerja.m, t = sandi(m), nama = namaMol(m), d = dapat[q], rumus = rumusMol(m); if(d.has(t)){ kembar = true; kata(`Ini <b>${rekat(nama)}</b> lagi. Rantainya hanya dibelokkan, jadi molekulnya tetap sama.`, 'no'); } else{ d.set(t, nama); kata(d.size === SOAL[q].banyak ? `Lengkap. ${rumus} hanya punya ${SOAL[q].banyak} susunan.` : `Dapat <b>${rekat(nama)}</b>, rumusnya ${rumus}. Masih ada susunan lain.`, 'ok'); } tunjuk(); };
    pilih(0); kerja.atur(awal); tunjuk();
  });
  misi('cari-isomer', {empat: k => k.empat, kembar: k => k.kembar, lima: k => k.lima});

  /* ---------- 13. hubungan dua struktur ---------- */
  buat('hubungan', isi => {
    const lurus4 = [[0, 0], [1, 0], [2, 0], [3, 0]], PAS = [
      {j: 1, m: [{a: [...lurus4, [4, 0]], b: [[0, 1, 2], [1, 2], [2, 3], [3, 4]]}, {a: [...lurus4, [4, 0]], b: [[0, 1], [1, 2, 2], [2, 3], [3, 4]]}], k: 'Rantainya sama, hanya letak ikatan rangkapnya yang berpindah.'},
      {j: 0, m: [{a: lurus4, b: [[0, 1, 2], [1, 2], [2, 3]]}, {a: [[0, 0], [1, 0], [2, 0], [1, 1]], b: [[0, 1, 2], [1, 2], [1, 3]]}], k: 'Rantai utamanya memendek dari 4 menjadi 3 atom C.'},
      {j: 2, m: [{a: [[0, 0], [1, 0], [2, 0, 'O']], b: [[0, 1], [1, 2]]}, {a: [[0, 0], [1, 0, 'O'], [2, 0]], b: [[0, 1], [1, 2]]}], k: 'Yang satu punya gugus OH, yang satu lagi atom O di tengah.'},
      {j: 3, m: [{a: [...lurus4, [4, 0]], b: [[0, 1], [1, 2], [2, 3], [3, 4]]}, {a: [[0, 0], [1, 0], [2, 0], [2, 1], [3, 1]], b: [[0, 1], [1, 2], [2, 3], [3, 4]]}], k: 'Rantainya sama-sama 5 atom C tanpa cabang, yang satu hanya dibelokkan.'},
      {j: 1, m: [{a: [[0, 0], [1, 0], [2, 0], [3, 0, 'O']], b: [[0, 1], [1, 2], [2, 3]]}, {a: [[0, 0], [1, 0], [2, 0], [1, 1, 'O']], b: [[0, 1], [1, 2], [1, 3]]}], k: 'Gugus OH-nya berpindah dari ujung ke tengah.'},
      {j: 4, m: [{a: lurus4, b: [[0, 1], [1, 2], [2, 3]]}, {a: lurus4, b: [[0, 1], [1, 2, 2], [2, 3]]}], k: 'Jumlah atom H-nya berbeda, jadi rumus molekulnya tidak sama.'},
      {j: 2, m: [{a: lurus4, b: [[0, 1, 3], [1, 2], [2, 3]]}, {a: lurus4, b: [[0, 1, 2], [1, 2], [2, 3, 2]]}], k: 'Yang satu punya ikatan rangkap tiga, yang satu lagi dua ikatan rangkap dua.'}], JAWAB = ['Rangka', 'Posisi', 'Gugus fungsi', 'Molekul sama', 'Bukan isomer'];
    const s = bidang(isi, 210, 'Dua struktur yang dibandingkan'), T = deret(isi, ...JAWAB), kata = kabar(isi), [lanjut] = deret(isi, 'Pasangan berikutnya'); let n = 0, sudah = false; const benar = [0, 0, 0, 0, 0];
    function segar(){ const X = c => 38 + 53 * c, z = PAS[n], g = (m, y0) => { const t = m.a.some(p => p[1]) ? 0 : 23; return rangka(m, X, r => y0 + t + 47 * r) + `<text x="348" y="${y0 + 28}" text-anchor="end" font-size="15" font-weight="700" fill="${SAMAR}">${rumusMol(m).replace(/<sub>(\d+)<\/sub>/g, (_, d) => turun(+d))}</text>`; }; s.innerHTML = g(z.m[0], 26) + `<path d="M20 104H340" stroke="var(--line)" stroke-width="1.6"/>` + g(z.m[1], 134); lanjut.disabled = !sudah; }
    T.forEach((b, i) => { b.onclick = () => { const z = PAS[n], ok = i === z.j; if(ok){ sudah = true; benar[i] = 1; } kata(ok ? `Benar, <b>${JAWAB[i].toLowerCase()}</b>. ${z.k}` : i === 4 ? 'Hitung lagi. Rumus molekulnya sama.' : z.j === 4 ? 'Hitung dulu atom H-nya. Rumusnya sudah berbeda.' : z.j === 3 ? 'Telusuri rantainya dari ujung ke ujung. Apakah benar-benar berbeda?' : 'Belum tepat. Bandingkan rantai utamanya, lalu gugusnya.', ok ? 'ok' : 'no'); segar(); lapor(isi, {benar: benar.join('')}); }; });
    lanjut.onclick = () => { n = (n + 1) % PAS.length; sudah = false; segar(); kata(`Pasangan ${n + 1} dari ${PAS.length}. Apa hubungan keduanya?`); }; segar(); kata(`Pasangan 1 dari ${PAS.length}. Apa hubungan keduanya?`);
  });
  misi('hubungan', {rangka: k => k.benar[0] === '1', posisi: k => k.benar[1] === '1', gugus: k => k.benar[2] === '1', sama: k => k.benar[3] === '1'});

  const catat = (x, y, t, a = 'start', w = SAMAR, u = 13) => `<text x="${r1(x)}" y="${r1(y)}" font-size="${u}" font-weight="600" text-anchor="${a}" style="fill:${w}">${t}</text>`;

  /* ---------- 14. empat gugus di sekitar ikatan rangkap ---------- */
  buat('gugus', isi => {
    const GUGUS = [['H', SAMAR, 0], ['CH' + turun(3), D, 1], ['C' + turun(2) + 'H' + turun(5), J, 2]], T = [[78, 44], [78, 164], [282, 44], [282, 164]], C = [[140, 104], [220, 104]], NAMA = ['kiri atas', 'kiri bawah', 'kanan atas', 'kanan bawah'];
    const s = bidang(isi, 208, 'Dua atom C berikatan rangkap dua dengan empat tempat gugus. Ketuk sebuah tempat untuk mengganti gugusnya'), [tukar] = deret(isi, 'Tukar gugus kanan'), angka = hasil(isi, ['Rumus', 'Isomer geometri']), kata = kabar(isi); let g = [0, 0, 0, 0];
    function segar(){
      const a = [], b = [[0, 1, 2]]; a.push([0, 0], [1, 0]); g.forEach((k, i) => { let dari = i < 2 ? 0 : 1; for(let n = 0; n < GUGUS[k][2]; n++){ a.push([0, 0]); b.push([dari, a.length - 1, 1]); dari = a.length - 1; } });
      const m = {a, b}, dasar = namaMol(m), kembar = [g[0] === g[1], g[2] === g[3]], ada = !kembar[0] && !kembar[1];
      // cis/trans kalau kedua atom C mengikat H; selain itu E/Z menurut gugus yang nomor atomnya lebih tinggi
      const duaH = ada && g.slice(0, 2).includes(0) && g.slice(2).includes(0), sama = ada && (duaH ? (g[0] === 0) === (g[2] === 0) : (g[0] > g[1]) === (g[2] > g[3])), jenis = !ada ? '' : duaH ? sama ? 'cis' : 'trans' : sama ? 'Z' : 'E', nama = !ada ? dasar : duaH ? `${jenis}-${dasar}` : `(${jenis})-${dasar}`;
      s.innerHTML = `<path d="M24 104H112M248 104H336" stroke="var(--line-2)" stroke-width="1.8" stroke-dasharray="5 5"/>` + catat(30, 92, 'sisi atas') + catat(30, 126, 'sisi bawah') + T.map((p, i) => ikatan(...C[i < 2 ? 0 : 1], ...p, 1, TINTA, 3.4)).join('') + ikatan(...C[0], ...C[1], 2, U, 3.6, 9) + C.map(p => atom(...p, 'C', 17)).join('') + T.map((p, i) => tekan(i, `Tempat ${NAMA[i]}, sekarang ${['H', 'CH3', 'C2H5'][g[i]]}`, `<circle cx="${p[0]}" cy="${p[1]}" r="28" fill="var(--surface)" stroke="${GUGUS[g[i]][1]}" stroke-width="3.4"/><text x="${p[0]}" y="${p[1] + 6}" text-anchor="middle" font-size="16" font-weight="700" style="fill:var(--ink)">${GUGUS[g[i]][0]}</text>`)).join('');
      const h = hitung(m); angka('C' + kecil(h.C) + 'H' + kecil(h.H), jenis || 'tidak ada'); tukar.disabled = false;
      kata(`Ini <b>${rekat(nama)}</b>. ` + (ada ? duaH ? `Kedua atom H ada di sisi yang ${sama ? 'sama' : 'berseberangan'}.` : `Kedua gugus utamanya ada di sisi yang ${sama ? 'sama' : 'berseberangan'}.` : `Atom C ${kembar[0] && kembar[1] ? 'kiri dan kanan masing-masing' : kembar[0] ? 'kiri' : 'kanan'} mengikat dua gugus yang sama, jadi menukarnya tidak mengubah apa pun.`), ada ? 'ok' : ''); lapor(isi, {nama, rumus: h.C, ada});
    }
    ketuk(s, k => { g[k] = (g[k] + 1) % 3; segar(); }); tukar.onclick = () => { [g[2], g[3]] = [g[3], g[2]]; segar(); }; segar();
  });
  misi('gugus', {trans: k => k.nama === 'trans-2-butena', cis: k => k.nama === 'cis-3-heksena', tanpa: k => k.rumus === 6 && !k.ada});

  /* ---------- 15. enam tabung dan satu pengatur suhu ---------- */
  buat('didih', isi => {
    // titik leleh dan titik didih pada 1 atm, °C
    const Z = [['metana', '', -182.5, -161.5], ['propana', '', -187.7, -42.1], ['2-metil', 'propana', -159.4, -11.7], ['butana', '', -138.3, -.5], ['heksana', '', -95.3, 68.7], ['dekana', '', -29.7, 174.1]], NAMA = Z.map(z => z[1] ? '2-metilpropana' : z[0]);
    const s = bidang(isi, 214, 'Enam tabung tertutup berisi hidrokarbon yang berbeda. Isinya padat, cair, atau gas menurut suhunya'), k = kendali(isi), g = geser(k, 'Suhu', [-190, 190, 1, 25], v => derajat(v), () => segar()), kata = kabar(isi);
    const TITIK = Array.from({length: 13}, (_, i) => [(.5 + i * .7549) % 1, (.5 + i * .5698) % 1]);
    function segar(){
      const t = g.v, W = Z.map(z => t < z[2] ? 'padat' : t < z[3] ? 'cair' : 'gas'); let o = '';
      Z.forEach((z, i) => { const x = 8 + i * 58, y = 14, w = 46, h = 122, w0 = W[i], n = `k11h-tabung-${i}`;
        o += `<clipPath id="${n}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="21"/></clipPath><g clip-path="url(#${n})"><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="var(--surface-2)"/>`;
        if(w0 === 'cair') o += `<path d="M${x} ${y + 62}q${w / 4} -5 ${w / 2} 0t${w / 2} 0V${y + h}H${x}Z" fill="#7db4ea" fill-opacity=".85"/><path d="M${x} ${y + 62}q${w / 4} -5 ${w / 2} 0t${w / 2} 0" fill="none" stroke="#3f7fc4" stroke-width="2"/>`;
        else if(w0 === 'padat') o += `<path d="M${x} ${y + h}V${y + 74}l9 -8 8 6 11 -9 10 8 8 -5V${y + h}Z" fill="#dcecfb" stroke="#7aa3cf" stroke-width="1.6"/><path d="M${x + 6} ${y + 92}l12 -12M${x + 20} ${y + 104}l14 -16M${x + 34} ${y + 84}l8 9" stroke="#9dbfe2" stroke-width="1.8" stroke-linecap="round"/>`;
        else o += TITIK.map(([a, b]) => `<circle cx="${r1(x + 7 + a * (w - 14))}" cy="${r1(y + 10 + b * (h - 20))}" r="3.1" fill="#5f9bdc"/>`).join('');
        o += `</g><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="21" fill="none" stroke="var(--line-2)" stroke-width="2.4"/><path d="M${x + 9} ${y + 24}V${y + 56}" stroke="#fff" stroke-opacity=".7" stroke-width="4" stroke-linecap="round"/>`;
        const X = x + w / 2; o += `<text x="${X}" y="160" text-anchor="middle" font-size="13.5" font-weight="700" style="fill:${w0 === 'cair' ? D : w0 === 'padat' ? SAMAR : J}">${w0}</text>` + catat(X, 182, z[0], 'middle', TINTA) + (z[1] ? catat(X, 198, z[1], 'middle', TINTA) : ''); });
      s.innerHTML = o; const cair = NAMA.filter((_, i) => W[i] === 'cair'), sebut = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + (a.length > 2 ? ',' : '') + ' dan ' + a[a.length - 1];
      kata(cair.length ? `Pada ${derajat(t)}, yang cair: <b>${rekat(sebut(cair))}</b>.` : `Pada ${derajat(t)}, tidak ada yang cair.`, ''); lapor(isi, {t, W: W.join(',')});
    }
    segar();
  });
  misi('didih', {titan: k => Math.abs(k.t + 179) <= 2.5, pisah: k => k.W.split(',')[3] === 'cair' && k.W.split(',')[2] === 'gas', sisa: k => k.W === 'gas,gas,gas,gas,gas,cair'});

  /* ---------- 16. kompor dengan udara yang bisa diatur ---------- */
  buat('kompor', isi => {
    // model hitungan atom: H diambil lebih dulu menjadi H2O, lalu C menjadi CO, lalu CO menjadi CO2
    const s = bidang(isi, 236, 'Kompor, panci, dan molekul hasil pembakarannya'), k = kendali(isi), g = geser(k, 'Molekul oksigen', [4, 12, 1, 12], v => String(v), () => segar()), angka = hasil(isi, ['CO₂', 'CO', 'Jelaga (atom C)', 'H₂O']), kata = kabar(isi);
    const molekul = {CO2: (x, y) => atom(x - 13, y, 'O', 7.5, '') + atom(x + 13, y, 'O', 7.5, '') + atom(x, y, 'C', 8.5, ''), CO: (x, y) => atom(x - 5, y, 'C', 8.5, '') + atom(x + 8, y, 'O', 7.5, ''), C: (x, y) => atom(x, y, 'C', 8.5, ''), H2O: (x, y) => atom(x - 7, y + 5, 'H', 5, '') + atom(x + 7, y + 5, 'H', 5, '') + atom(x, y - 1, 'O', 7.5, '')};
    function segar(){
      const n = g.v, r = 2 * n - 8, co2 = jepit(r - 6, 0, 6), co = r <= 6 ? r : Math.max(0, 12 - r), c = Math.max(0, 6 - r), sisa = Math.max(0, n - 10), q = jepit((n - 4) / 6, 0, 1), tinggi = 46 + 16 * (1 - q), api = (id, a, b) => `<linearGradient id="${id}" x1="0" y1="1" x2="0" y2="0">${q >= 1 ? `<stop offset="0" stop-color="${a}"/>` : `<stop offset="${r1(q * .8)}" stop-color="${q > 0 ? a : b}"/><stop offset="${r1(Math.min(1, q * .8 + .35))}" stop-color="${b}"/>`}</linearGradient>`; let o = `<defs>${api('k11h-api', '#3f8cff', '#ff9d2e')}${api('k11h-inti', '#c9e6ff', '#fff1b8')}</defs>`;   // udara cukup: biru; makin kurang, makin banyak bagian yang jingga
      // panci, jelaga, tungku
      o += `<path d="M112 20H248L242 78Q241 86 232 86H128Q119 86 118 78Z" fill="#aeb6c4" stroke="#7d879a" stroke-width="2"/><rect x="106" y="13" width="148" height="9" rx="4" fill="#c7cdd8" stroke="#7d879a" stroke-width="1.6"/><path d="M108 32H92V46H113M252 32H268V46H247" fill="none" stroke="#4b5364" stroke-width="6" stroke-linejoin="round"/><path d="M130 30L134 74" stroke="#fff" stroke-opacity=".6" stroke-width="6" stroke-linecap="round"/>`;
      if(c) o += `<path d="M119 ${r1(86 - 7 * c)}q12 -7 24 0t24 0 24 0 24 0 26 0L241 78Q240 86 232 86H128Q120 86 119 78Z" fill="#1c1e24" fill-opacity="${r1(.55 + c * .07)}"/>`;
      for(let i = 0; i < 7; i++){ const x = 126 + i * 18, h = tinggi * (1 - Math.abs(i - 3) * .06), w = 8 + 3 * (1 - q); o += `<path d="M${x - w} 140C${x - w * 1.3} ${r1(140 - h * .5)} ${x - 2} ${r1(140 - h * .7)} ${x} ${r1(140 - h)}C${x + 2} ${r1(140 - h * .7)} ${x + w * 1.3} ${r1(140 - h * .5)} ${x + w} 140Z" fill="url(#k11h-api)" fill-opacity=".9"/><path d="M${x - w * .5} 140C${x - w * .6} ${r1(140 - h * .3)} ${x} ${r1(140 - h * .42)} ${x} ${r1(140 - h * .5)}C${x} ${r1(140 - h * .42)} ${x + w * .6} ${r1(140 - h * .3)} ${x + w * .5} 140Z" fill="url(#k11h-inti)"/>`; }
      o += `<rect x="112" y="139" width="136" height="12" rx="4" fill="#5b6272"/><path d="M84 151H276" stroke="#3f4552" stroke-width="5" stroke-linecap="round"/><path d="M98 150V88H118M262 150V88H242" fill="none" stroke="#3f4552" stroke-width="5" stroke-linejoin="round"/>`;
      // molekul hasil: dua baris
      const A = [...Array(co2).fill('CO2'), ...Array(co).fill('CO'), ...Array(c).fill('C')]; o += A.map((m, i) => molekul[m](180 + (i - (A.length - 1) / 2) * 46, 178)).join('') + Array.from({length: 8}, (_, i) => molekul.H2O(180 + (i - 3.5) * 36, 212)).join('');
      s.innerHTML = o; angka(String(co2), String(co), String(c), '8');
      kata(n >= 10 ? `<b>Pembakaran sempurna</b>. Semua karbonnya menjadi CO<sub>2</sub>${sisa ? `, dan ${sisa} molekul O<sub>2</sub> tersisa` : ''}.` : co2 ? `Oksigennya kurang. Sebagian karbon hanya menjadi <b>CO</b>, gas beracun.` : c ? `Oksigennya sangat kurang. Karbon yang tidak terbakar menempel di panci sebagai <b>jelaga</b>.` : `Semua karbonnya menjadi <b>CO</b>. Gas ini tidak berwarna, tidak berbau, dan beracun.`, n >= 10 ? 'ok' : 'no'); lapor(isi, {n});
    }
    segar();
  });
  misi('kompor', {pas: k => k.n === 10, co: k => k.n === 7, jelaga: k => k.n === 4});

  /* ---------- 17. metana dan klorin, gelap atau terang ---------- */
  buat('cahaya', isi => {
    const NAMA = ['metana', 'klorometana', 'diklorometana', 'triklorometana', 'tetraklorometana'], RUMUS = ['CH₄', 'CH₃Cl', 'CH₂Cl₂', 'CHCl₃', 'CCl₄'], C = [190, 108], R = 52, ARAH = [[-1, 0], [0, -1], [0, 1], [1, 0]];   // urutan tempat H yang diganti
    let terang = false, n = 0, henti = null, sibuk = false; const pilih = segmen(isi, 'Cahaya', ['Gelap', 'Terang'], i => { if(henti) batal(); terang = !!i; segar(); kata(terang ? 'Lampunya menyala. Tabrakkan lagi klorinnya.' : 'Lampunya mati. Coba tabrakkan klorinnya.'); });
    const s = bidang(isi, 226, 'Satu molekul metana di dalam labu dan molekul klorin yang datang dari samping'), [tabrak, ulang] = deret(isi, 'Tabrakkan Cl₂', 'Mulai lagi'), angka = hasil(isi, ['Rumus', 'HCl terbentuk']), kata = kabar(isi); tabrak.classList.add('primary');
    const T = ARAH.map(([a, b]) => [C[0] + a * R, C[1] + b * R]);
    // t: 0 sampai 1. Klorin mendekat (0–0,4), lalu memantul di gelap, atau bertukar pasangan dengan H di terang
    function gerakanCl(t){
      if(t == null) return ''; const [a, b] = ARAH[n], P = T[n], jauh = a ? 128 : 74, d = t < .4 ? jauh + (34 - jauh) * (t / .4) : terang ? 0 : 34 + (jauh - 34) * ((t - .4) / .6), hidup = !terang || t < .4;
      if(hidup){ const x = P[0] + a * d, y = P[1] + b * d, l = a ? [0, 12] : [12, 0]; return ikatan(x - l[0], y - l[1], x + l[0], y + l[1], 1, '#7ed957', 5) + atom(x - l[0], y - l[1], 'Cl', 13) + atom(x + l[0], y + l[1], 'Cl', 13); }
      const q = (t - .4) / .6, x = P[0] + a * (20 + 96 * q), y = P[1] + b * (20 + 40 * q) + (a ? 26 * q : 0); return `<g opacity="${r1(1 - .5 * q)}">` + ikatan(x - 9, y, x + 10, y, 1, '#c9d2e3', 4) + atom(x + 10, y, 'Cl', 13) + atom(x - 10, y, 'H', 9) + '</g>';
    }
    function segar(t = null){
      const ganti = terang && t != null && t >= .4, latar = terang ? '#fff3cf' : '#1a2235', garis = terang ? '#4a5470' : '#aab6d0', tulisan = terang ? '#37415c' : '#dfe6f5'; let o = `<rect x="6" y="6" width="348" height="214" rx="14" fill="${latar}"/>` + (terang ? `<path d="M298 44L334 44L354 84L354 206Q354 220 340 220L20 220Q10 219 7 210Z" fill="#ffd866" fill-opacity=".34"/>` : '') + `<path d="M316 6V24" stroke="${garis}" stroke-width="3"/><path d="M307 24h18l11 20h-40Z" fill="${terang ? '#c96f1a' : '#54617f'}"/><path d="M307 44a9 9 0 0 0 18 0Z" fill="${terang ? '#ffe27a' : '#8d99b5'}" stroke="${terang ? '#e0a800' : '#6d7a98'}" stroke-width="1.4"/>`;
      T.forEach((p, i) => { o += ikatan(...C, ...p, 1, garis, 4); }); o += atom(...C, 'C', 19) + T.map((p, i) => i < n || ganti && i === n ? atom(...p, 'Cl', 15) : atom(...p, 'H', 12)).join('') + gerakanCl(t);
      for(let i = 0; i < n; i++) o += ikatan(28 + i * 46, 204, 44 + i * 46, 204, 1, garis, 3) + atom(26 + i * 46, 204, 'H', 7, '') + atom(42 + i * 46, 204, 'Cl', 10, '');
      if(n) o += `<text x="${26 + n * 46}" y="209" font-size="14" font-weight="700" fill="${tulisan}">HCl</text>`; s.innerHTML = o; angka(RUMUS[n], String(n)); tabrak.disabled = sibuk || n === 4;
    }
    const batal = () => { if(henti) henti(); henti = null; sibuk = false; };
    tabrak.onclick = () => { if(sibuk || n === 4) return; sibuk = true; segar(0); kata('Klorin mendekat…'); henti = gerakkan(1.1, d => segar(d / 1.1), () => { sibuk = false; henti = null; if(terang) n++; segar();
      kata(terang ? `Cahaya memutus ikatan Cl–Cl. Satu atom H diganti Cl, jadi sekarang <b>${NAMA[n]}</b>${n === 4 ? '. Tidak ada lagi H yang bisa diganti' : ''}.` : 'Klorin hanya memantul. Tanpa cahaya, ikatan Cl–Cl tidak putus.', terang ? 'ok' : ''); lapor(isi, {n, terang}); }); };
    ulang.onclick = () => { batal(); n = 0; segar(); kata('Kembali ke metana.'); lapor(isi, {n: -1, terang}); }; pilih(0); segar(); kata('Lampunya mati. Coba tabrakkan klorinnya.');
  });
  misi('cahaya', {gelap: k => k.n >= 0 && !k.terang, satu: k => k.n === 1 && k.terang, empat: k => k.n === 4});

  /* ---------- 18. menghitung tetes bromin yang hilang warnanya ---------- */
  buat('brom', isi => {
    const Z = [{muat: 3, j: 1}, {muat: 0, j: 0}, {muat: 6, j: 2}], JAWAB = ['Alkana', 'Alkena', 'Alkuna'], CERITA = ['Tidak ada ikatan rangkap, jadi bromin tidak punya tempat menempel.', 'Satu ikatan rangkap dua menerima satu Br₂ di setiap molekul.', 'Ikatan rangkap tiga bisa menerima dua Br₂, jadi tetesnya dua kali lebih banyak.'];
    let q = 0, sibuk = false, henti = null; const tetes = [0, 0, 0], kenal = [0, 0, 0], pilih = segmen(isi, 'Pilih zat', ['Zat A', 'Zat B', 'Zat C'], i => { if(henti) henti(); henti = null; sibuk = false; q = i; segar(); tanya(); });
    const s = bidang(isi, 214, 'Tabung reaksi berisi cairan bening dan pipet berisi air bromin cokelat'), [tambah, baru] = deret(isi, 'Teteskan bromin', 'Tabung baru'), angka = hasil(isi, ['Tetes', 'Warna cairan']), T = deret(isi, ...JAWAB), kata = kabar(isi); tambah.classList.add('primary');
    const warnaTetap = () => tetes[q] > Z[q].muat, tanya = () => kata(kenal[q] ? `Zat ${'ABC'[q]} adalah <b>${JAWAB[Z[q].j].toLowerCase()}</b>.` : tetes[q] ? '' : 'Teteskan bromin sampai warnanya tidak hilang lagi.');
    function segar(t = null){
      const z = Z[q], n = tetes[q], X = 128, dasar = 196, muka = 104 - 3 * n, sisa = Math.max(0, n - z.muat), dasarnya = Math.min(.9, .42 * sisa), habis = n + 1 <= z.muat, u = t == null ? 0 : jepit((t - .35) / .65, 0, 1), kuat = t == null || t < .35 ? dasarnya : habis ? .55 * Math.sin(Math.PI * u) : dasarnya + (Math.min(.9, dasarnya + .42) - dasarnya) * u, isi_ = `<path d="M${X - 27} ${muka}V${dasar - 27}a27 27 0 0 0 54 0V${muka}Z"`; let o = '';
      o += `<path d="M${X - 5} 8h10v22l-2 16h-6l-2 -16Z" fill="#a5512c" fill-opacity=".85" stroke="var(--line-2)" stroke-width="1.6"/><path d="M${X - 9} 2h18v12h-18Z" fill="#33405c"/>`;
      o += `${isi_} fill="#9ecbe6" fill-opacity="${r1(.45 * (1 - kuat))}"/>` + (kuat > .02 ? `${isi_} fill="#b8571b" fill-opacity="${Math.round(kuat * 100) / 100}"/>` : '');
      if(t != null && t < .35) o += `<path d="M${X} ${r1(48 + (muka - 52) * (t / .35) ** 2)}q6 9 0 13q-6 -4 0 -13Z" fill="#a5512c"/>`;
      o += `<path d="M${X - 30} 62V${dasar - 27}a30 30 0 0 0 60 0V62" fill="none" stroke="var(--line-2)" stroke-width="3.4"/><path d="M${X - 37} 62H${X + 37}" stroke="var(--line-2)" stroke-width="5" stroke-linecap="round"/><path d="M${X - 18} 84V160" stroke="#fff" stroke-opacity=".6" stroke-width="5" stroke-linecap="round"/>`;
      // potongan molekulnya baru terlihat setelah zatnya dikenali
      const mx = 262, C1 = [mx - 26, 116], C2 = [mx + 26, 116], br = kenal[q] ? z.j : 0, sisi = [[-1, -1], [1, -1], [-1, 1], [1, 1]].slice(0, 2 * z.j);
      if(kenal[q]){ o += catat(mx, 40, 'setelah bereaksi', 'middle') + ikatan(C1[0] - 34, 116, ...C1, 1, TINTA, 3) + ikatan(...C2, C2[0] + 34, 116, 1, TINTA, 3) + ikatan(...C1, ...C2, 1, TINTA, 3.4) + sisi.map(([a, b]) => { const p = a < 0 ? C1 : C2; return ikatan(...p, p[0] + a * 6, 116 + b * 44, 1, J, 3) + atom(p[0] + a * 6, 116 + b * 44, 'Br', 14, 'Br'); }).join('') + atom(...C1, 'C', 14) + atom(...C2, 'C', 14); if(!br) o += catat(mx, 164, 'tidak berubah', 'middle'); }
      else o += `<rect x="200" y="58" width="124" height="112" rx="14" fill="var(--surface-2)" stroke="var(--line-2)" stroke-width="1.8" stroke-dasharray="6 5"/><text x="${mx}" y="128" text-anchor="middle" font-size="40" font-weight="700" fill="${SAMAR}">?</text>`;
      s.innerHTML = o; angka(String(n), sisa ? 'cokelat' : 'bening'); tambah.disabled = sibuk || sisa >= 2; T.forEach(b => { b.disabled = sibuk; });
    }
    tambah.onclick = () => { if(sibuk) return; sibuk = true; segar(0); henti = gerakkan(1.0, d => segar(d), () => { sibuk = false; henti = null; tetes[q]++; segar(); kata(warnaTetap() ? `Warnanya bertahan sesudah <b>${Z[q].muat} tetes</b> habis bereaksi. Golongan apa zat ini?` : `Tetes ke-\u2060${tetes[q]} hilang warnanya. Bromin sudah menempel pada molekulnya.`); }); };
    baru.onclick = () => { if(henti) henti(); henti = null; sibuk = false; tetes[q] = 0; kenal[q] = 0; segar(); tanya(); };
    T.forEach((b, i) => { b.onclick = () => { if(!warnaTetap()) return kata('Belum cukup bukti. Teteskan sampai warna cokelatnya bertahan.', 'no'); const ok = i === Z[q].j; if(ok) kenal[q] = 1; segar(); kata(ok ? `Benar, <b>${JAWAB[i].toLowerCase()}</b>. ${CERITA[i]}` : 'Belum tepat. Hitung lagi tetes yang warnanya hilang, lalu bandingkan dengan zat lain.', ok ? 'ok' : 'no'); lapor(isi, {kenal: Z.map((z, k) => kenal[k] ? z.j : -1).join()}); }; });
    pilih(0); segar(); tanya();
  });
  misi('brom', {alkana: k => k.kenal.split(',').includes('0'), alkena: k => k.kenal.split(',').includes('1'), alkuna: k => k.kenal.split(',').includes('2')});

  /* ---------- 19. ke atom C mana atom H masuk ---------- */
  buat('markov', isi => {
    // utama: atom C ikatan rangkap yang lebih banyak H-nya. nama[i]: hasil kalau H masuk ke atom ke-i dari pasangan itu
    const M = [{t: '1-butena', a: [[0, 1], [1, 1], [2, 1], [3, 1]], b: [[0, 1, 2], [1, 2], [2, 3]], r: [0, 1], nama: ['2-*butana', '1-*butana']}, {t: '2-metilpropena', a: [[0, 1], [1, 1], [2, 1], [1, 2]], b: [[0, 1, 2], [1, 2], [1, 3]], r: [0, 1], nama: ['2-*-2-metilpropana', '1-*-2-metilpropana']}], HAL = {HCl: ['Cl', 'kloro'], HBr: ['Br', 'bromo']};
    let q = 0, zat = 'HCl', per = false, h = null; const sudah = new Set(), pilih = segmen(isi, 'Alkena', M.map(m => m.t), i => { q = i; h = null; segar(); }), s = bidang(isi, 206, 'Alkena yang akan menerima satu atom H dan satu atom halogen. Ketuk atom C tempat H masuk'), pz = segmen(isi, 'Pereaksi', ['HCl', 'HBr', 'HBr + peroksida'], i => { zat = i ? 'HBr' : 'HCl'; per = i === 2; h = null; segar(); }), kata = kabar(isi); isi.querySelectorAll('.segmen button').forEach(b => { b.style.padding = '8px 10px'; });
    function segar(){
      const z = M[q], kiri = 180 - 38 * Math.max(...z.a.map(p => p[0])), X = c => kiri + 76 * c, Y = r => 24 + 54 * r, T = tetangga(z), sisa = sisaH(z, T), [w, nm] = HAL[zat], lain = h == null ? null : z.r[0] === h ? z.r[1] : z.r[0]; let o = '';
      z.b.forEach(([i, j, k = 1]) => { o += ikatan(X(z.a[i][0]), Y(z.a[i][1]), X(z.a[j][0]), Y(z.a[j][1]), k === 2 && h != null ? 1 : k, k === 2 && h == null ? U : TINTA, 3, 8); });
      if(h != null) [[h, 'H'], [lain, w]].forEach(([i, l]) => { const x = X(z.a[i][0]), y = Y(z.a[i][1]); o += ikatan(x, y, x, y - 52, 1, l === 'H' ? H : J, 3.4) + atom(x, y - 54, l, l === 'H' ? 12 : 15); });
      z.a.forEach((p, i) => { const x = X(p[0]), y = Y(p[1]), r = z.r.includes(i), warna = r ? h === i ? H : h != null ? J : U : 'var(--line-2)', c = `<circle cx="${x}" cy="${y}" r="${r ? 24 : 20}" fill="var(--surface)" stroke="${warna}" stroke-width="${r ? 4 : 2.2}"/><text x="${x}" y="${y + 5}" text-anchor="middle" font-size="14.5" font-weight="700" fill="${TINTA}">${gugus(sisa[i])}</text>`; o += r ? tekan(i, `Atom C ke-${i + 1} dengan ${sisa[i]} atom H`, c) : c; });
      if(h == null) o += z.r.map(i => `<path d="M${X(z.a[i][0])} ${Y(z.a[i][1]) - 34}v-20M${X(z.a[i][0]) - 6} ${Y(z.a[i][1]) - 40}l6 7 6 -7" fill="none" stroke="${SAMAR}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>` + catat(X(z.a[i][0]), Y(z.a[i][1]) - 60, 'H?', 'middle')).join(''); s.innerHTML = o;
      if(h == null) return kata(`${zat} dipecah menjadi H dan ${w}${per ? ', kali ini dengan peroksida' : ''}. Ketuk atom C tempat <b>H</b> masuk.`);
      const benar = (h === z.r[0]) !== per, nama = z.nama[z.r.indexOf(h)].replace('*', nm); if(benar) sudah.add(`${q},${zat},${per ? 1 : 0}`);
      kata(`Terbentuk <b>${rekat(nama)}</b>. ` + (benar ? per ? 'Benar, ini hasil utamanya. Peroksida membalik arahnya: H masuk ke C yang H-\u2060nya lebih sedikit.' : 'Benar, ini hasil utamanya. H masuk ke C yang H-\u2060nya lebih banyak.' : 'Ini hanya hasil sampingan. Coba atom C yang satu lagi.'), benar ? 'ok' : 'no'); lapor(isi, {sudah: [...sudah].join(' ')});
    }
    ketuk(s, k => { h = +k; segar(); }); pilih(0); pz(0); segar();
  });
  misi('markov', {butena: k => /0,(HCl|HBr),0/.test(k.sudah), cabang: k => /1,(HCl|HBr),0/.test(k.sudah), balik: k => /,HBr,1/.test(k.sudah)});

  /* ---------- 20. mencabut dua bagian yang bersebelahan ---------- */
  buat('cabut', isi => {
    const M = [{t: '1-propanol', r: ['C₃H₈O', 'C₃H₆'], x: 'OH', kecil: 'H<sub>2</sub>O', n: 3, di: 0, nama: {1: 'propena'}}, {t: '2-bromobutana', r: ['C₄H₉Br', 'C₄H₈'], x: 'Br', kecil: 'HBr', n: 4, di: 1, nama: {0: '1-butena', 2: '2-butena'}}]; let q = 0, lepas = null, lihat = false; const beres = new Set();
    const pilih = segmen(isi, 'Pilih zat', M.map(m => m.t), i => { q = i; lepas = null; segar(); }), s = bidang(isi, 182, 'Rantai karbon dengan satu gugus yang siap lepas. Ketuk atom H yang ikut dicabut'), [ulang] = deret(isi, 'Mulai lagi'), angka = hasil(isi, ['Rumus', 'Yang lepas']), kata = kabar(isi);
    function segar(){
      const m = M[q], a = 78, x0 = 180 - a * (m.n - 1) / 2, y = 112, ok = lepas != null && Math.abs(lepas - m.di) === 1; let o = '';
      for(let i = 0; i < m.n; i++){ const x = x0 + i * a, rangkap = ok && (i === Math.min(lepas, m.di)); if(i < m.n - 1) o += ikatan(x, y, x + a, y, rangkap ? 2 : 1, rangkap ? U : TINTA, 3.4, 9); }
      for(let i = 0; i < m.n; i++){ const x = x0 + i * a, ujung = i === 0 ? -1 : i === m.n - 1 ? 1 : 0, T = [[x, y - 48], [x, y + 48], ...(ujung ? [[x + ujung * 44, y]] : [])], pakai = i === m.di ? 0 : -1;
        T.forEach(([hx, hy], k) => { const gug = i === m.di && k === 0, hilang = ok && (gug || i === lepas && k === 0); if(hilang){ o += `<circle cx="${hx}" cy="${hy}" r="${gug ? 17 : 13}" fill="none" stroke="${J}" stroke-width="2" stroke-dasharray="4 4"/>`; return; }
          o += ikatan(x, y, hx, hy, 1, gug ? J : SAMAR, 2.6); if(gug) o += m.x === 'OH' ? atom(hx, hy, 'O', 16, 'OH') : atom(hx, hy, 'Br', 16); else if(!ok && k === (i === m.di ? 1 : 0)) o += tekan(i, `Atom H pada atom C ke-${i + 1}`, `<circle cx="${hx}" cy="${hy}" r="20" fill="transparent"/>` + atom(hx, hy, 'H', 13)); else o += atom(hx, hy, 'H', 11, ''); });
        o += atom(x, y, 'C', 17); }
      if(ok) o += `<path d="M${x0 + (lepas + m.di) / 2 * a} ${y - 66}v-16" stroke="${J}" stroke-width="2.6"/><path d="M${x0 + (lepas + m.di) / 2 * a - 6} ${y - 76}l6 -8 6 8" fill="none" stroke="${J}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>` + teks(x0 + (lepas + m.di) / 2 * a, 18, m.x === 'OH' ? 'H' + turun(2) + 'O lepas' : 'HBr lepas', J);
      s.innerHTML = o; angka(m.r[+ok], ok ? m.x === 'OH' ? 'H₂O' : 'HBr' : '–');
      if(ok){ beres.add(q + ',' + lepas); kata(`Terbentuk <b>${rekat(m.nama[lepas])}</b> dan ${m.kecil}. Dua atom C yang bersebelahan sekarang berikatan rangkap.${q === 1 ? lepas === 2 ? ' Ini hasil utamanya.' : ' Hasil ini lebih sedikit daripada 2-\u2060butena.' : ''}`, 'ok'); }
      else if(lepas != null){ lihat = true; kata(lepas === m.di ? `H ini menempel di atom C yang sama dengan ${m.x}. Ikatan rangkap butuh dua atom C.` : `Atom C ini tidak bersebelahan dengan C yang mengikat ${m.x}. Ikatan rangkap tidak terbentuk.`, 'no'); }
      else kata(`Gugus <b>${m.x}</b> (jingga) akan lepas bersama satu atom H. Ketuk H yang ikut dicabut.`); lapor(isi, {beres: [...beres].join(' '), lihat});
    }
    ketuk(s, k => { lepas = +k; segar(); }); ulang.onclick = () => { lepas = null; segar(); }; pilih(0); segar();
  });
  misi('cabut', {air: k => /0,1/.test(k.beres), hbr: k => /1,2/.test(k.beres), jauh: k => k.lihat});

  /* ---------- 21. menara distilasi: baca pesanan, pilih lantainya ---------- */
  buat('menara', isi => {
    // batas suhu dibulatkan supaya tidak tumpang-tindih; c: jumlah atom C yang digambar
    const F = [{n: 'gas elpiji', t: 30, w: '#cfdcec', c: 3, k: '1–4'}, {n: 'bensin', t: 170, w: '#f2c230', c: 8, k: '5–12'}, {n: 'avtur', t: 250, w: '#7fc3ea', c: 13, k: '10–16'}, {n: 'solar', t: 350, w: '#c98a2b', c: 18, k: '8–21'}, {n: 'residu', t: 999, w: '#33333b', c: 25, k: 'lebih dari 20'}];
    const P = [{t: 'Motor', j: 1, s: '30–170'}, {t: 'Pesawat', j: 2, s: '170–250'}, {t: 'Truk', j: 3, s: '250–350'}], suhu = l => Math.round(370 - (l - 1) * 350 / 11), fraksi = T => F.findIndex(f => T <= f.t);
    let q = 0, isiTangki = 0, keluar = -1, henti = null, sibuk = false; const beres = new Set();
    const pilih = segmen(isi, 'Pesanan', P.map(p => p.t), i => { q = i; kosong(); }), s = bidang(isi, 262, 'Menara distilasi dengan dua belas lantai. Lantai bawah panas, lantai atas dingin'), k = kendali(isi), g = geser(k, 'Lantai', [1, 12, 1, 4], v => `${v}, ${suhu(v)} °C`, () => kosong()), [buka] = deret(isi, 'Buka keran'), kata = kabar(isi); buka.classList.add('primary');
    const X0 = 62, X1 = 166, DASAR = 240, T = 18.5, yl = l => DASAR - (l - .5) * T;
    const campur = u => { const A = [[228, 87, 46], [242, 177, 52], [125, 185, 232]], a = u < .5 ? A[0] : A[1], b = u < .5 ? A[1] : A[2], v = u < .5 ? u * 2 : u * 2 - 1; return `rgb(${a.map((x, i) => Math.round(x + (b[i] - x) * v)).join()})`; };
    const rantai = (x, y, n) => { let d = `M${x} ${y + 2}`; for(let i = 1; i < n; i++) d += `L${x + i * 3.6} ${y + (i % 2 ? -2 : 2)}`; return d; };
    function segar(){
      const l = g.v, y = yl(l), p = P[q], TX = 226, TY = 176, TW = 92, TH = 68; let o = `<clipPath id="k11h-menara"><path d="M${X0} ${DASAR}V${DASAR - 12 * T + 10}Q${X0} ${DASAR - 12 * T - 6} ${X0 + 24} ${DASAR - 12 * T - 6}H${X1 - 24}Q${X1} ${DASAR - 12 * T - 6} ${X1} ${DASAR - 12 * T + 10}V${DASAR}Z"/></clipPath>`;
      // pipa keluar dan tangki
      const jalur = y > TY - 14 ? `M${X1} ${r1(y)}H${TX + 4}` : `M${X1} ${r1(y)}H${TX + TW / 2}V${TY + 4}`; o += `<path d="${jalur}" fill="none" stroke="var(--line-2)" stroke-width="11" stroke-linejoin="round"/><path d="${jalur}" fill="none" stroke="${keluar >= 0 ? F[keluar].w : 'var(--surface-2)'}" stroke-width="6" stroke-linejoin="round"/>`;
      o += `<rect x="${TX}" y="${TY}" width="${TW}" height="${TH}" rx="12" fill="var(--surface-2)"/>`; if(isiTangki) o += `<clipPath id="k11h-tangki"><rect x="${TX}" y="${TY}" width="${TW}" height="${TH}" rx="12"/></clipPath><rect clip-path="url(#k11h-tangki)" x="${TX}" y="${r1(TY + TH - TH * .82 * isiTangki)}" width="${TW}" height="${TH}" fill="${F[keluar].w}"/>`;
      o += `<rect x="${TX}" y="${TY}" width="${TW}" height="${TH}" rx="12" fill="none" stroke="var(--line-2)" stroke-width="3"/>` + (isiTangki > .9 ? `<text x="${TX + TW / 2}" y="${TY + 43}" text-anchor="middle" font-size="14.5" font-weight="700" fill="${keluar === 4 ? '#fff' : '#1b2236'}">${F[keluar].n}</text>` : '');
      // isi menara: rantai pendek naik tinggi
      o += '<g clip-path="url(#k11h-menara)">'; for(let i = 1; i <= 12; i++){ const f = F[fraksi(suhu(i))], ya = DASAR - i * T, lebar = (f.c - 1) * 3.6, banyak = Math.max(1, Math.floor((X1 - X0 - 10) / (lebar + 14))), sela = (X1 - X0 - banyak * lebar) / (banyak + 1); o += `<rect x="${X0}" y="${r1(i === 12 ? ya - 8 : ya)}" width="${X1 - X0}" height="${i === 12 ? T + 9 : T + .6}" fill="${campur((i - 1) / 11)}" fill-opacity=".5"/><path d="${Array.from({length: banyak}, (_, j) => rantai(r1(X0 + sela + j * (lebar + sela)), r1(ya + T / 2), f.c)).join('')}" fill="none" stroke="${TINTA}" stroke-width="1.7" stroke-linejoin="round"/>` + (i > 1 ? `<path d="M${X0 + (i % 2 ? 0 : 22)} ${r1(ya + T)}H${X1 - (i % 2 ? 22 : 0)}" stroke="var(--line-2)" stroke-width="2"/>` : ''); } o += '</g>';
      o += `<path d="M${X0} ${DASAR}V${DASAR - 12 * T + 10}Q${X0} ${DASAR - 12 * T - 6} ${X0 + 24} ${DASAR - 12 * T - 6}H${X1 - 24}Q${X1} ${DASAR - 12 * T - 6} ${X1} ${DASAR - 12 * T + 10}V${DASAR}Z" fill="none" stroke="var(--line-2)" stroke-width="4"/><rect x="${X0 - 3}" y="${r1(DASAR - l * T - 1)}" width="${X1 - X0 + 6}" height="${T + 2}" rx="5" fill="none" stroke="${D}" stroke-width="3.2"/><circle cx="${X1 + 22}" cy="${r1(y)}" r="7" fill="${D}"/>`;
      // tungku dan pipa masuk
      o += `<path d="M0 ${DASAR - 9}H${X0 - 2}" stroke="#4a3b32" stroke-width="10"/><path d="M26 ${DASAR + 18}c-9 0 -11 -7 -6 -13 1 4 4 4 4 1 0 -5 3 -8 6 -11 0 5 7 8 7 15 0 5 -5 8 -11 8Z" fill="#f08a24"/>` + catat(4, DASAR - 24, '370 °C') + catat(4, 32, '20 °C');
      o += `<rect x="208" y="8" width="146" height="58" rx="12" fill="var(--surface-2)" stroke="var(--line)" stroke-width="1.6"/>` + catat(220, 30, 'butuh titik didih') + `<text x="220" y="53" font-size="17" font-weight="700" fill="${TINTA}">${p.s} °C</text>`; s.innerHTML = o; buka.disabled = sibuk;
    }
    const kosong = () => { if(henti) henti(); henti = null; sibuk = false; isiTangki = 0; keluar = -1; segar(); kata(`${P[q].t} butuh zat yang mendidih pada <b>${P[q].s} °C</b>. Pilih lantainya, lalu buka kerannya.`); };
    buka.onclick = () => { if(sibuk) return; const l = g.v, j = fraksi(suhu(l)), mau = P[q].j; keluar = j; sibuk = true; segar(); henti = gerakkan(.9, t => { isiTangki = t / .9; segar(); }, () => { sibuk = false; isiTangki = 1; segar(); if(j === mau) beres.add(q);
      kata(j === mau ? `Benar. Lantai ${l} bersuhu ${suhu(l)} °C, dan yang mengembun di sini <b>${F[j].n}</b>, dengan ${F[j].k} atom C.` : j > mau ? `Yang keluar <b>${F[j].n}</b>. Rantainya terlalu panjang, jadi naikkan ke lantai yang lebih dingin.` : `Yang keluar <b>${F[j].n}</b>. Rantainya terlalu pendek, jadi turunkan ke lantai yang lebih panas.`, j === mau ? 'ok' : 'no'); lapor(isi, {beres: [...beres].join()}); }); };
    pilih(0); kosong();
  });
  misi('menara', {motor: k => k.beres.includes('0'), pesawat: k => k.beres.includes('1'), truk: k => k.beres.includes('2')});

  /* ---------- 22. satu langkah mesin bensin: menekan, lalu membakar ---------- */
  buat('mesin', isi => {
    // batas kompresi sebelum menyala sendiri, dari contoh ESDM: 9,2 : 1 memakai 92 dan 11 : 1 memakai 95
    const batas = o => Math.max(2.4, 9.8 + (o - 92) * .567), TITIK = Array.from({length: 28}, (_, i) => [(.5 + i * .7549) % 1, (.5 + i * .5698) % 1, (i * 11) % 28]); let t = null, hasilnya = '', henti = null, sibuk = false;
    const s = bidang(isi, 226, 'Silinder mesin bensin. Piston menekan campuran bensin dan udara, lalu busi menyala'), k = kendali(isi), go = geser(k, 'Isooktana', [0, 100, 1, 85], v => v + '%', () => ulang()), gk = geser(k, 'Kompresi mesin', [8, 13, .5, 11], v => tulis(v, 1) + ' : 1', () => ulang()), [nyala] = deret(isi, 'Nyalakan mesin'), angka = hasil(isi, ['Bilangan oktan', 'n-\u2060heptana']), kata = kabar(isi); nyala.classList.add('primary');
    function segar(){
      const o_ = go.v, r = gk.v, L = 88, cl = L / (r - 1), X = 122, W = 116, ATAS = 40, th = t == null ? 180 : t < 1.1 ? 180 + 180 * t / 1.1 : 360 + 120 * (t - 1.1) / .7, x = L * (1 - Math.cos(th * Math.PI / 180)) / 2, kini = (L + cl) / (x + cl), ketuk_ = batas(o_) < r, mulai = ketuk_ && t != null && (t >= 1.1 || kini >= batas(o_)), api = t != null && (t >= 1.1 || mulai), yp = ATAS + cl + x, goyang = mulai ? 2.5 * Math.sin(t * 90) : 0, u = api ? jepit((t - 1.05) / .45, .12, 1) : 0; let o = `<g transform="translate(${r1(goyang)} 0)">`;
      o += `<clipPath id="k11h-ruang"><rect x="${X}" y="${ATAS}" width="${W}" height="${r1(cl + x)}"/></clipPath><rect x="${X}" y="${ATAS}" width="${W}" height="${r1(cl + x)}" fill="${api ? '#ffe3b0' : 'var(--surface-2)'}"/><g clip-path="url(#k11h-ruang)">`;
      if(api && !ketuk_) o += `<circle cx="${X + W / 2}" cy="${ATAS}" r="${r1(12 + 116 * u)}" fill="#ffb02e"/><circle cx="${X + W / 2}" cy="${ATAS}" r="${r1(7 + 80 * u)}" fill="#ffe27a"/>`;
      if(!api || u < .9) o += TITIK.map(([a, b, n]) => `<circle cx="${r1(X + 7 + a * (W - 14))}" cy="${r1(ATAS + 3 + b * Math.max(2, cl + x - 6))}" r="3.4" fill="${n < o_ / 100 * 28 ? '#2aa876' : '#e58a1f'}"/>`).join('');
      if(mulai) o += [[.18, .4], [.82, .55], [.55, .75], [.4, .25]].map(([a, b], i) => { const cx = X + a * W, cy = ATAS + b * (cl + x), R = 9 + 13 * jepit(kini / r, .5, 1) + (i % 2) * 4; return `<path d="${Array.from({length: 16}, (_, j) => { const w = j * Math.PI / 8 + i, q = j % 2 ? R * .5 : R; return (j ? 'L' : 'M') + r1(cx + q * Math.cos(w)) + ' ' + r1(cy + q * Math.sin(w)); }).join('')}Z" fill="#e23b2e"/>`; }).join('');
      o += `</g><path d="M${X + W / 2} ${r1(yp + 22)}L${r1(X + W / 2 + 24 * Math.sin(th * Math.PI / 180))} 222" stroke="#6d7a98" stroke-width="13" stroke-linecap="round"/><rect x="${X + 2}" y="${r1(yp)}" width="${W - 4}" height="34" rx="5" fill="#aeb6c4" stroke="#6d7a98" stroke-width="2"/><path d="M${X + 3} ${r1(yp + 8)}H${X + W - 3}M${X + 3} ${r1(yp + 14)}H${X + W - 3}" stroke="#6d7a98" stroke-width="2"/><circle cx="${X + W / 2}" cy="${r1(yp + 22)}" r="6" fill="#6d7a98"/>`;
      o += `<path d="M${X - 7} 196V${ATAS - 7}H${X + W + 7}V196" fill="none" stroke="#54617f" stroke-width="13" stroke-linejoin="round"/><rect x="${X + W / 2 - 7}" y="8" width="14" height="22" rx="3" fill="#f3f5fa" stroke="#6d7a98" stroke-width="1.8"/><path d="M${X + W / 2} 28V${ATAS + 2}" stroke="#2b3145" stroke-width="4"/>` + (t != null && t >= 1.06 && t < 1.3 ? `<path d="M${X + W / 2 - 9} ${ATAS + 3}l18 0M${X + W / 2} ${ATAS - 3}v13" stroke="#fff27a" stroke-width="4" stroke-linecap="round"/>` : '') + '</g>';
      o += catat(X + W / 2 + 16, 22, 'busi') + `<circle cx="266" cy="70" r="5" fill="#2aa876"/>` + catat(276, 75, 'isooktana') + `<circle cx="266" cy="94" r="5" fill="#e58a1f"/>` + catat(276, 99, 'n-\u2060heptana');
      if(hasilnya) o += `<text x="54" y="${ketuk_ ? 92 : 104}" text-anchor="middle" font-size="${ketuk_ ? 22 : 17}" font-weight="700" style="fill:${ketuk_ ? 'var(--bad)' : 'var(--ok)'}">${ketuk_ ? 'TOK!' : 'halus'}</text>` + (ketuk_ ? `<text x="62" y="120" text-anchor="middle" font-size="22" font-weight="700" style="fill:var(--bad)">TOK!</text>` : ''); s.innerHTML = o; angka(String(o_), 100 - o_ + '%'); nyala.disabled = sibuk;
    }
    const ulang = () => { if(henti) henti(); henti = null; sibuk = false; t = null; hasilnya = ''; segar(); kata('Atur campurannya, lalu nyalakan mesinnya.'); };
    nyala.onclick = () => { if(sibuk) return; hasilnya = ''; sibuk = true; t = 0; segar(); henti = gerakkan(1.8, d => { t = d; segar(); }, () => { sibuk = false; t = 1.36; hasilnya = '1'; segar(); const o = go.v, r = gk.v, tok = batas(o) < r;
      kata(tok ? `Campuran ini menyala <b>sebelum</b> busi memercik, jadi mesinnya mengetuk. ${o < 60 ? 'Oktannya terlalu rendah untuk mesin apa pun.' : 'Naikkan oktannya atau turunkan kompresinya.'}` : 'Campuran ini menunggu busi, lalu terbakar merata dan mendorong piston.', tok ? 'no' : 'ok'); lapor(isi, {o, r, tok, n: 1}); }); };
    ulang();
  });
  misi('mesin', {ketuk: k => k.n && k.tok, heptana: k => k.n && k.o === 0, pas: k => k.n && k.r === 11 && !k.tok && k.o <= 95});

  /* ---------- 23. karbon dioksida per orang untuk satu perjalanan ---------- */
  buat('perjalanan', isi => {
    // km tiap liter hanya contoh. CO2: bensin 2,35 kg tiap liter, solar 2,69 kg tiap liter (EPA)
    const M = [{t: 'Motor', maks: 2, kg: 2.35 / 45}, {t: 'Mobil', maks: 5, kg: 2.35 / 12}, {t: 'Bus', maks: 40, kg: 2.69 / 3}, {t: 'Sepeda', maks: 1, kg: 0}], orang = [1, 1, 4, 1]; let q = 1;
    const pilih = segmen(isi, 'Kendaraan', M.map(m => m.t), i => { q = i; atur(); }), s = bidang(isi, 236, 'Diagram batang karbon dioksida per orang untuk motor, mobil, bus, dan sepeda'), k = kendali(isi), gj = geser(k, 'Jarak', [1, 20, 1, 10], v => v + ' km', () => segar()), gp = geser(k, 'Penumpang', [1, 5, 1, 1], v => v + ' orang', () => { orang[q] = gp.v; segar(); }), angka = hasil(isi, ['CO₂ per orang', 'CO₂ kendaraan']), kata = kabar(isi);
    const massa = g => g >= 1000 ? tulis(g / 1000, 2) + ' kg' : tulis(g, 0) + ' g', per = i => 1000 * M[i].kg * gj.v / orang[i];
    const roda = (x, y, r) => `<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="${TINTA}" stroke-width="2.6"/>`, IKON = [(x, y) => roda(x + 9, y + 20, 7) + roda(x + 41, y + 20, 7) + `<path d="M${x + 9} ${y + 20}l8 -11h14l10 11M${x + 31} ${y + 9}l4 -7h6M${x + 12} ${y + 7}h11" fill="none" stroke="${TINTA}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>`, (x, y) => `<path d="M${x + 2} ${y + 20}v-8l8 -2 7 -9h18l8 9 7 2v8Z" fill="#5f9bdc"/><path d="M${x + 14} ${y + 10}l5 -6h6v6ZM${x + 28} ${y + 10}v-6h6l5 6Z" fill="#fff"/><circle cx="${x + 13}" cy="${y + 21}" r="5.5" fill="#2b3145"/><circle cx="${x + 39}" cy="${y + 21}" r="5.5" fill="#2b3145"/>`, (x, y) => `<rect x="${x}" y="${y - 3}" width="52" height="24" rx="4" fill="#e0a83a"/>` + [0, 1, 2, 3].map(i => `<rect x="${x + 4 + i * 11.6}" y="${y + 1}" width="9" height="8" rx="1.5" fill="#fff"/>`).join('') + `<circle cx="${x + 12}" cy="${y + 22}" r="5" fill="#2b3145"/><circle cx="${x + 40}" cy="${y + 22}" r="5" fill="#2b3145"/>`, (x, y) => roda(x + 11, y + 18, 9) + roda(x + 40, y + 18, 9) + `<path d="M${x + 11} ${y + 18}l9 -14h15l5 14M${x + 20} ${y + 4}l7 14 8 -14M${x + 27} ${y + 18}h-16M${x + 16} ${y + 1}h8M${x + 33} ${y - 1}h6" fill="none" stroke="${TINTA}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>`];
    function segar(){
      const maks = 1000 * M[1].kg * gj.v, G = M.map((_, i) => per(i)), i0 = q; s.innerHTML = M.map((m, i) => { const y = 14 + i * 57, w = 196 * Math.min(1, G[i] / maks), pas = i === i0; return `<rect x="2" y="${y - 10}" width="356" height="52" rx="12" fill="${pas ? 'var(--surface-2)' : 'none'}"/>` + IKON[i](12, y + 1) + `<rect x="76" y="${y}" width="${r1(Math.max(3, w))}" height="17" rx="5" fill="${pas ? J : 'var(--line-2)'}"/><text x="${r1(84 + Math.max(3, w))}" y="${y + 14}" font-size="14.5" font-weight="700" fill="${TINTA}">${massa(G[i])}</text>` + catat(76, y + 35, orang[i] + ' orang'); }).join('');
      angka(massa(G[q]), massa(G[q] * orang[q])); const lain = [0, 1, 2].filter(i => i !== q && G[i] > G[q]).map(i => M[i].t.toLowerCase());
      kata(q === 3 ? 'Sepeda tidak membakar hidrokarbon, jadi tidak ada CO<sub>2</sub> dari bahan bakar.' : `${M[q].t} berisi ${orang[q]} orang melepas <b>${massa(G[q])}</b> CO<sub>2</sub> per orang` + (lain.length ? `, lebih sedikit daripada ${lain.join(' dan ')}.` : ', paling banyak di antara keempatnya.'), q === 3 || lain.length === 2 ? 'ok' : ''); lapor(isi, {q, penuh: q === 1 && G[1] < 1000 * M[0].kg * gj.v, bus: q === 2 && lain.length === 2});
    }
    const atur = () => { gp.r.max = M[q].maks; gp.r.disabled = M[q].maks === 1; gp.v = orang[q]; segar(); }; pilih(1); atur();
  });
  misi('perjalanan', {mobil: k => k.penuh, bus: k => k.bus, nol: k => k.q === 3});

  /* ---------- 24. enam senyawa beratom C empat ---------- */
  buat('siapa', isi => {
    const S = Math.sin(Math.PI / 3), M = [
      {n: 'butana', a: [[0, .5], [S, 0], [2 * S, .5], [3 * S, 0]], b: [[0, 1], [1, 2], [2, 3]]}, {n: '2-metilpropana', a: [[0, .5], [S, 0], [2 * S, .5], [S, -1]], b: [[0, 1], [1, 2], [1, 3]]},
      {n: '1-butena', a: [[0, .5], [S, 0], [2 * S, .5], [3 * S, 0]], b: [[0, 1, 2], [1, 2], [2, 3]]}, {n: '2-butena', a: [[0, .5], [S, 0], [2 * S, .5], [3 * S, 0]], b: [[0, 1], [1, 2, 2], [2, 3]]},
      {n: '2-metilpropena', a: [[0, .5], [S, 0], [2 * S, .5], [S, -1]], b: [[0, 1], [1, 2], [1, 3, 2]]}, {n: '1-butuna', a: [[0, 0], [1, 0], [2, 0], [2.5, S]], b: [[0, 1, 3], [1, 2], [2, 3]]}];
    const Q = [['Aku jenuh dan punya satu atom C tersier.', 1], ['Aku menghilangkan warna bromin, dan punya bentuk cis dan trans.', 3], ['Satu mol zatku butuh 2 mol H<sub>2</sub> supaya jenuh.', 5], ['Dengan HCl, hasil utamaku 2-\u2060kloro-\u20602-\u2060metilpropana.', 4], ['Kalau satu H-\u2060ku diganti Cl, hasilnya 1-\u2060klorobutana atau 2-\u2060klorobutana.', 0], ['Aku isomer posisi dari 2-\u2060butena.', 2]], ALASAN = ['Atom C di tengahnya mengikat tiga atom C.', 'Setiap atom C ikatan rangkapnya mengikat H dan CH<sub>3</sub>.', 'Ikatan rangkap tiga bisa diadisi dua kali.', 'H masuk ke ujung, dan Cl ke atom C yang bercabang.', 'Rantainya lurus, jadi hanya ada ujung dan tengah.', 'Rantainya sama, tetapi ikatan rangkapnya pindah ke ujung.'];
    let q = 0, runtun = 0, salah = -1, terbaik = 0; const kenal = new Set(), s = bidang(isi, 214, 'Enam kartu berisi rumus garis senyawa dengan empat atom karbon'), kata = kabar(isi), [lanjut] = deret(isi, 'Petunjuk berikutnya');
    function segar(){
      const cocok = kenal.has(q); s.innerHTML = M.map((m, i) => { const x = 4 + (i % 3) * 119, y = 4 + (i > 2 ? 106 : 0), xs = m.a.map(p => p[0]), ys = m.a.map(p => p[1]), u = 25, X = p => x + 57 + (p[0] - (Math.min(...xs) + Math.max(...xs)) / 2) * u, Y = p => y + 42 + (p[1] - (Math.min(...ys) + Math.max(...ys)) / 2) * u, kunci = cocok && Q[q][1] === i, tepi = kunci ? 'var(--ok)' : salah === i ? 'var(--bad)' : 'var(--line-2)', nama = [...kenal].some(j => Q[j][1] === i);
        return tekan(i, `Kartu ${i + 1}`, `<rect x="${x}" y="${y}" width="114" height="100" rx="12" fill="var(--surface)" stroke="${tepi}" stroke-width="${kunci || salah === i ? 3.4 : 1.8}"/>` + m.b.map(([a, b, k = 1]) => ikatan(X(m.a[a]), Y(m.a[a]), X(m.a[b]), Y(m.a[b]), k, k > 1 ? U : TINTA, 3, 7)).join('') + (nama ? catat(x + 57, y + 90, m.n, 'middle', TINTA, m.n.length > 12 ? 12.5 : 13) : catat(x + 57, y + 90, '?', 'middle'))); }).join(''); lanjut.disabled = !cocok || kenal.size === 6;
    }
    const tanya = (t = '', j = '') => kata((t ? t + ' ' : `<b>Petunjuk ${q + 1} dari 6.</b> `) + (t ? '' : Q[q][0]), j);
    ketuk(s, k => { if(kenal.has(q)) return; const i = +k; if(Q[q][1] === i){ kenal.add(q); runtun++; terbaik = Math.max(terbaik, runtun); salah = -1; segar(); tanya(`Benar, <b>${rekat(M[i].n)}</b>. ${ALASAN[q]}${kenal.size === 6 ? ' Semua senyawa sudah kamu kenali.' : ''}`, 'ok'); } else { runtun = 0; salah = i; segar(); kata(`Bukan yang itu. ${Q[q][0]}`, 'no'); } lapor(isi, {n: kenal.size, runtun: terbaik}); });
    lanjut.onclick = () => { if(!kenal.has(q) || kenal.size === 6) return; q = [0, 1, 2, 3, 4, 5].find(i => !kenal.has(i)); salah = -1; segar(); tanya(); }; segar(); tanya();
  });
  misi('siapa', {tiga: k => k.n >= 3, runtun: k => k.runtun >= 3, enam: k => k.n === 6});
})();
