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
      s.innerHTML = g; hapus.disabled = !(m.a.length > 1 && T[pilih] && T[pilih].length === 1); ubah(m, pilih);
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
})();
