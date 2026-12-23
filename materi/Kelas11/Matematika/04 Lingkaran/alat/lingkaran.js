/* Alat bab Lingkaran. Bendanya render Blender, adegannya di contoh/blender/adegan_m11_lingkaran.py.
   Pelajaran 1-5: panggung, pusat-meja, karang, juring, putar-garis, cakrawala, satelit.
   Pelajaran 6-10: bingkai, sabuk, dua-lingkaran, pecahan, kincir-air, taplak, tiga-tiang, ptolemeus.
   Pelajaran 11-14: menara, bentuk-umum, rumah, jalan, martil.
   Arti warna di seluruh bab: biru jari-jari dan sudut pusat, jingga sudut keliling dan tali busur, hijau garis singgung, ungu busur yang dihadap. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', INK = 'var(--ink)';
  const r1 = v => +v.toFixed(1), rad = d => d * Math.PI / 180, der = r => r * 180 / Math.PI, sama = (a, b, t = 1e-6) => Math.abs(a - b) < t, desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const teks = (x, y, t, w = INK, jangkar = 'middle', ukuran = 14, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="${ukuran}" font-weight="700" text-anchor="${jangkar}" style="fill:${w}" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const garis = (P, Q, w, t = 4, a = '') => `<path d="M${r1(P[0])} ${r1(P[1])}L${r1(Q[0])} ${r1(Q[1])}" fill="none" stroke="${w}" stroke-width="${t}" stroke-linecap="round" ${a}/>`;
  // garis dengan tepi sewarna kartu, supaya terbaca di atas gambar
  const garisTepi = (P, Q, w, t = 3.4, a = '') => garis(P, Q, 'var(--surface)', t + 3) + garis(P, Q, w, t, a);
  const bulat = (P, w, r = 6) => `<circle cx="${r1(P[0])}" cy="${r1(P[1])}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  const cincin = (O, r, w, t = 2.4, a = '') => `<circle cx="${r1(O[0])}" cy="${r1(O[1])}" r="${r1(r)}" fill="none" stroke="${w}" stroke-width="${t}" ${a}/>`;
  // titik di lingkaran berpusat O pada arah q derajat (berlawanan jarum jam), dan arah dari P ke Q
  const titik = (O, r, q) => [O[0] + r * Math.cos(rad(q)), O[1] - r * Math.sin(rad(q))], arah = (P, Q) => der(Math.atan2(P[1] - Q[1], Q[0] - P[0])), jarak = (P, Q) => Math.hypot(P[0] - Q[0], P[1] - Q[1]), tengah = (P, Q) => [(P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2];
  const besar = (A, P, B) => { const d = Math.abs(arah(P, A) - arah(P, B)) % 360; return d > 180 ? 360 - d : d; };
  // potongan lingkaran dari arah a ke arah b
  const lengkung = (O, r, a, b, w, t = 6, x = '') => `<path d="M${titik(O, r, a).map(r1)}A${r1(r)} ${r1(r)} 0 ${b - a > 180 ? 1 : 0} 0 ${titik(O, r, b).map(r1)}" fill="none" stroke="${w}" stroke-width="${t}" stroke-linecap="round" ${x}/>`;
  // sudut APB dan tulisannya di dalam garis baginya
  const sudut = (A, P, B, w, r = 28, t = '', jauh = 16, ukuran = 14) => { let a = arah(P, A), b = arah(P, B); if((b - a + 360) % 360 > 180) [a, b] = [b, a]; const d = (b - a + 360) % 360, m = titik(P, r + jauh, a + d / 2); return `<path d="M${P.map(r1)}L${titik(P, r, a).map(r1)}A${r} ${r} 0 0 0 ${titik(P, r, a + d).map(r1)}Z" fill="${w}" fill-opacity=".26" stroke="${w}" stroke-width="2.2"/>` + (t ? teks(m[0], m[1] + 5, t, w, 'middle', ukuran) : ''); };
  // tanda siku-siku di P ke arah A dan B
  const siku = (P, A, B, s = 12, w = INK) => { const u = titik(P, s, arah(P, A)), v = titik(P, s, arah(P, B)); return `<path d="M${u.map(r1)}L${r1(u[0] + v[0] - P[0])} ${r1(u[1] + v[1] - P[1])}L${v.map(r1)}" fill="none" stroke="${w}" stroke-width="1.8"/>`; };
  // nama titik P, ditaruh menjauhi O
  const huruf = (P, O, t, w = INK, j = 16) => { const l = jarak(P, O) || 1; return teks(P[0] + (P[0] - O[0]) / l * j, P[1] + (P[1] - O[1]) / l * j + 5, t, w, 'middle', 15); };
  // A, B, C, dan D berurutan pada arah [a, b, c, d]: tarikan D terjauh (kelipatan 5) sebelum segi empatnya melekuk ke dalam
  const batasTarik = (R, [a, , c, d]) => Math.max(0, Math.floor((R - R * Math.cos(rad((a - c) / 2)) / Math.cos(rad(d - (a + c) / 2)) - 12) / 5) * 5);
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, daftar, rata) => { const d = el(`<div class="deret"${rata ? ' style="justify-content:center"' : ''}></div>`); isi.appendChild(d); return daftar.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };

  /* ---------- 1. sudut dari kursi teater; A dan B ujung panggung, kursinya di lingkaran yang sama ---------- */
  buat('panggung', isi => {
    const O = [180, 154], R = 112, s = bidang(isi, 300, 'Denah teater dari atas. Panggung AB dan kursi baris depan terletak pada satu lingkaran.'), [, atas] = lapis(s, gambar('teater-atas', 0, 0, 360, 300)), k = kendali(isi), p = geser(k, 'Pindah kursi', [-100, 100, 5, 40], v => v ? `${Math.abs(v)}° ke ${v < 0 ? 'kiri' : 'kanan'}` : 'tepat di tengah', segar), w = geser(k, 'Lebar panggung (busur AB)', [60, 180, 10, 80], v => tulis(v) + '°', segar), angka = hasil(isi, ['Sudut di kursi (∠ACB)', 'Sudut di pusat (∠AOB)']), lihat = {};
    const kursi = (q, a) => { const P = titik(O, R, q); return `<g transform="translate(${P.map(r1)}) rotate(${r1(90 - q)})" ${a}>${gambar('kursi', -15, -15, 30, 30)}</g>`; };
    function segar(){
      const b = w.v, maks = 170 - b / 2; if(Math.abs(p.v) > maks) p.v = Math.sign(p.v) * maks;
      const q = 270 + p.v, A = titik(O, R, 90 + b / 2), B = titik(O, R, 90 - b / 2), C = titik(O, R, q), letak = p.v <= -30 ? 'kiri' : p.v >= 30 ? 'kanan' : Math.abs(p.v) <= 15 ? 'tengah' : ''; (lihat[b] = lihat[b] || new Set()).add(letak); let o = '';
      for(let v = 0; v <= maks; v += 20) for(const t of v ? [v, -v] : [0]) if(Math.abs(t - p.v) > 12) o += kursi(270 + t, 'opacity=".45"');
      atas.innerHTML = o + cincin(O, R, SAMAR, 1.6, 'stroke-dasharray="4 6"') + `<path d="M${A.map(r1)}H${r1(B[0])}v-22H${r1(A[0])}Z" fill="#c98d55" stroke="#6f4527" stroke-width="2"/>` + teks(180, A[1] - (b < 70 ? 28 : b > 90 ? 9 : 5), 'panggung', INK, 'middle', 13) + lengkung(O, R, 90 - b / 2, 90 + b / 2, U) + garisTepi(O, A, D, 3) + garisTepi(O, B, D, 3) + garisTepi(C, A, J) + garisTepi(C, B, J) + kursi(q, '')
        + (b === 180 ? '' : sudut(A, O, B, D, 22, b + '°', 17)) + sudut(A, C, B, J, 34, desimal(b / 2) + '°', 18) + bulat(O, D, 5) + bulat(A, U) + bulat(B, U) + huruf(A, O, 'A') + huruf(B, O, 'B') + huruf(C, O, 'C', INK, 26) + teks(O[0], O[1] + 21, 'O', D, 'middle', 15);
      angka(desimal(b / 2) + '°', b + '°'); lapor(isi, {b, banyak: ['kiri', 'tengah', 'kanan'].filter(t => lihat[b].has(t)).length});
    }
    segar();
  });
  misi('panggung', {tiga: k => k.banyak === 3, tigalima: k => k.b === 70, siku: k => k.b === 180});

  /* ---------- 2. mencari pusat meja dengan penggaris siku ---------- */
  buat('pusat-meja', isi => {
    const O = [180, 150], R = 120, s = bidang(isi, 300, 'Meja bundar dari atas. Sudut penggaris siku menempel di tepi meja, dan kedua lengannya memotong tepi itu di dua titik.'), [, atas] = lapis(s, gambar('meja-atas', 0, 0, 360, 300)), k = kendali(isi), p = geser(k, 'Pindahkan sudutnya di tepi meja', [0, 345, 15, 225], () => '', segar), q = geser(k, 'Putar penggarisnya', [-30, 30, 5, 10], v => tulis(v) + '°', segar), G = [];
    const kini = () => { const C = titik(O, R, p.v), f = p.v + 180, a = f - 45 + q.v, b = f + 45 + q.v; return {C, a, A: titik(C, 2 * R * Math.cos(rad(f - a)), a), B: titik(C, 2 * R * Math.cos(rad(b - f)), b)}; };
    const beda = (u, v) => { const d = Math.abs(u - v) % 180; return Math.min(d, 180 - d); }; let ulang = false;
    const [, hapus] = deret(isi, [['Tarik garis penghubung', () => { const {A, B} = kini(), m = arah(A, B); ulang = G.some(g => beda(g.m, m) < 5); if(!ulang){ G.push({A, B, m}); if(G.length > 4) G.shift(); } segar(); }], ['Hapus garis', () => { G.length = 0; ulang = false; segar(); }]]), kata = kabar(isi);
    function segar(){
      const {C, a, A, B} = kini(), jadi = G.length > 1; let o = `<g transform="translate(${C.map(r1)}) rotate(${r1(-a)})">${gambar('siku-atas', -10, -250, 260, 260)}</g>`;
      G.forEach(g => { o += garisTepi(g.A, g.B, D, 3); }); o += bulat(A, J, 7) + bulat(B, J, 7) + (jadi ? bulat(O, D, 7) + teks(O[0] + 13, O[1] - 10, 'pusat', D, 'start', 15) : ''); atas.innerHTML = o; hapus.disabled = !G.length;
      kata(ulang ? 'Garisnya berimpit dengan yang tadi. Putar atau pindahkan penggarisnya dulu.' : jadi ? 'Semua garis berpotongan di satu titik, yaitu <b>pusat mejanya</b>.' : G.length ? 'Satu garis sudah jadi. Putar atau pindahkan penggarisnya, lalu tarik garis kedua.' : 'Lengannya memotong tepi meja di dua titik jingga. Hubungkan keduanya.', !ulang && jadi ? 'ok' : ''); lapor(isi, {n: G.length});
    }
    p.r.addEventListener('input', () => { ulang = false; segar(); }); q.r.addEventListener('input', () => { ulang = false; segar(); }); segar();
  });
  misi('pusat-meja', {garis: k => k.n > 0, pusat: k => k.n > 1});

  /* ---------- 2b. dua mercusuar di ujung garis tengah daerah karang; 1 km = 95 satuan ---------- */
  buat('karang', isi => {
    const O = [180, 160], R = 95, P = [85, 160], Q = [275, 160], s = bidang(isi, 276, 'Laut dari atas. Mercusuar P dan Q ada di ujung garis tengah daerah karang, dan kapal C bergerak di sekitarnya.'), [, atas] = lapis(s, gambar('laut-atas', 0, 0, 360, 320)), k = kendali(isi), a = geser(k, 'Bawa kapal ke kiri', [15, 165, 5, 40], v => tulis(v) + '°', segar), j = geser(k, 'Jarak kapal dari tengah karang', [.6, 1.5, .05, 1.35], v => desimal(v) + ' km', segar), angka = hasil(isi, ['Sudut PCQ', 'Letak kapal']); let mulai = false, aman = false;
    function segar(){
      const C = titik(O, R * j.v, a.v), v = besar(P, C, Q), tepi = sama(j.v, 1), luar = j.v > 1 && !tepi; if(!luar) mulai = false; else if(a.v <= 25) mulai = true; if(mulai && a.v >= 155) aman = true;
      atas.innerHTML = `<circle cx="180" cy="160" r="95" fill="#d9493a" fill-opacity=".13" stroke="#d9493a" stroke-width="2.4" stroke-dasharray="7 6"/>` + garisTepi(P, Q, SAMAR, 2, 'stroke-dasharray="5 6"') + garisTepi(C, P, J) + garisTepi(C, Q, J) + sudut(P, C, Q, J, 26, '', 0) + `<g transform="translate(${C.map(r1)}) rotate(${r1(-a.v - 90)})">${gambar('kapal-atas', -24, -12, 48, 24)}</g>` + teks(C[0], C[1] - 19, desimal(v, 0) + '°', J, 'middle', 17) + [P, Q].map(t => bulat(t, '#fff7d6', 9) + bulat(t, '#d9493a', 5)).join('') + teks(P[0] - 14, P[1] + 23, 'P', INK, 'middle', 15) + teks(Q[0] + 14, Q[1] + 23, 'Q', INK, 'middle', 15);
      angka(desimal(v, 0) + '°', tepi ? 'tepat di lingkaran' : luar ? 'di luar, aman' : 'di dalam, bahaya'); lapor(isi, {tepi, dalam: !luar && !tepi, aman});
    }
    segar();
  });
  misi('karang', {siku: k => k.tepi, tumpul: k => k.dalam, aman: k => k.aman});

  /* ---------- 3. sepotong pizza; 1 cm = 6 satuan ---------- */
  buat('juring', isi => {
    const O = [180, 132], s = bidang(isi, 264, 'Pizza bundar dari atas dengan satu potongan yang ditonjolkan'), k = kendali(isi), a = geser(k, 'Sudut pusat potongan', [10, 350, 1, 75], v => tulis(v) + '°', segar), j = geser(k, 'Jari-jari pizza', [8, 20, 1, 14], v => v + ' cm', segar), angka = hasil(isi, ['Bagian dari lingkaran', 'Panjang busur', 'Luas juring']), lihat = {};
    function segar(){
      const q = a.v, r = j.v, R = 6 * r, w = 260 * R / 120, A = titik(O, R, 0), B = titik(O, R, q), bagian = q / 360, busur = bagian * 2 * Math.PI * r, m = q < 30 ? titik(O, Math.max(R * .55, 42), q + 24) : titik(O, R * .55, q / 2), pizza = x => gambar('pizza-atas', O[0] - w / 2, O[1] - w / 2, w, w, x); (lihat[q] = lihat[q] || new Set()).add(r);
      s.innerHTML = `<clipPath id="potongan"><path d="M${O}L${A.map(r1)}A${R} ${R} 0 ${q > 180 ? 1 : 0} 0 ${B.map(r1)}Z"/></clipPath>` + pizza('opacity=".3"') + pizza('clip-path="url(#potongan)"') + garisTepi(O, A, D) + garisTepi(O, B, D) + lengkung(O, R, 0, q, 'var(--surface)', 8) + lengkung(O, R, 0, q, U, 5) + `<path d="M${titik(O, 20, 0).map(r1)}A20 20 0 ${q > 180 ? 1 : 0} 0 ${titik(O, 20, q).map(r1)}" fill="none" stroke="${D}" stroke-width="2.4"/>` + teks(m[0], m[1] + 5, q + '°', D, 'middle', 16) + teks(O[0] + R / 2, O[1] + 19, r + ' cm', D);
      angka(`${q}/360`, desimal(busur, 1) + ' cm', desimal(bagian * Math.PI * r * r, 0) + ' cm²'); lapor(isi, {q, rasio: busur / r, empat: [...lihat[q]].some(v => lihat[q].has(2 * v))});
    }
    segar();
  });
  misi('juring', {sepuluh: k => k.q === 36, sejari: k => k.q === 57, empat: k => k.empat});

  /* ---------- 4. memutar garis di satu titik pada roda; jari-jarinya 10 cm = 92 satuan ---------- */
  buat('putar-garis', isi => {
    const O = [180, 112], R = 92, T = [180, 204], s = bidang(isi, 258, 'Roda dan garis yang diputar di titik T pada tepinya'), k = kendali(isi), a = geser(k, 'Sudut antara garis dan jari-jari OT', [30, 150, 1, 48], v => tulis(v) + '°', segar), angka = hasil(isi, ['Titik temu', 'Jarak kedua titiknya']), kata = kabar(isi), w = 100 * R / 45; lapis(s, gambar('roda', O[0] - w / 2, O[1] - w / 2, w, w));
    function segar(){
      const q = a.v, d = 90 + q, tali = 2 * R * Math.cos(rad(q)), B = titik(T, tali, d), kena = q === 90; let o = garisTepi(titik(T, 330, d), titik(T, -330, d), kena ? H : J, 4) + garisTepi(O, T, D) + sudut(O, T, titik(T, 50, d), kena ? H : J, 24, '', 0) + bulat(O, D) + bulat(T, INK, 7) + (kena ? '' : bulat(B, J, 7) + huruf(B, O, 'B')) + teks(O[0] + 12, O[1] - 8, 'O', D, 'start', 15) + teks(T[0] + (q > 90 ? 16 : -16), T[1] + 24, 'T', INK, 'middle', 15);
      s.lastChild.innerHTML = o; angka(kena ? '1 titik' : '2 titik', desimal(Math.abs(20 * Math.cos(rad(q))), 1) + ' cm'); kata(kena ? 'Garisnya hanya menyentuh di T, dan sudutnya tepat <b>90°</b>. Ini <b>garis singgung</b>.' : 'Garisnya memotong roda di dua titik. Bagian di dalam roda adalah tali busur.', kena ? 'ok' : ''); lapor(isi, {q});
    }
    segar();
  });
  misi('putar-garis', {satu: k => k.q === 90, sepuluh: k => k.q === 60 || k.q === 120});

  /* ---------- 4b. jarak ke cakrawala; lengkung Bumi dan tinggi menaranya dibesar-besarkan ---------- */
  buat('cakrawala', isi => {
    const R = 6371, O = [96, 452], r = 300, s = bidang(isi, 250, 'Mercusuar di permukaan Bumi yang melengkung. Garis pandangnya menyinggung permukaan laut di cakrawala.'), k = kendali(isi), h = geser(k, 'Tinggi mata di atas laut', [2, 120, 1, 50], v => v + ' m', segar), angka = hasil(isi, ['Jarak ke cakrawala', 'Tinggi mata']);
    function segar(){
      const t = h.v / 1000, d = Math.sqrt(2 * R * t + t * t), x = 24 + 62 * Math.sqrt(h.v / 120), P = [O[0], O[1] - r - x], q = 90 - der(Math.acos(r / (r + x))), T = titik(O, r, q), u = arah(P, T);
      s.innerHTML = `<rect width="360" height="250" fill="${D}" fill-opacity=".07"/><circle cx="${O[0]}" cy="${O[1]}" r="${r}" fill="#3a8fc0" fill-opacity=".9"/>` + gambar('suar', P[0] - x * .29, P[1] - x * .06, x * .58, x * 1.16) + garisTepi(P, titik(T, 90, u), H, 2.4, 'stroke-dasharray="3 7"') + garisTepi(P, T, H) + garisTepi(T, titik(O, r - 72, q), D, 3) + siku(T, P, O, 12, '#ffffff') + bulat(P, INK, 5) + bulat(T, H, 7) + teks(...[(P[0] + T[0]) / 2 + 12, (P[1] + T[1]) / 2 - 10], desimal(d, 1) + ' km', H, 'start', 17) + teks(T[0] + 12, T[1] - 8, 'T', INK, 'start', 15) + teks(P[0] - 14, P[1] + 2, 'P', INK, 'end', 15) + teks(346, 24, 'Lengkung dan tingginya dibesar-besarkan', INK, 'end', 13);
      angka(desimal(d, 1) + ' km', h.v + ' m'); lapor(isi, {h: h.v});
    }
    segar();
  });
  misi('cakrawala', {sepuluh: k => k.h === 8, duapuluh: k => k.h === 31 || k.h === 32});

  /* ---------- 5. Bumi dilihat dari satelit; jaraknya dalam jari-jari Bumi ---------- */
  buat('satelit', isi => {
    const s = bidang(isi, 240, 'Bumi dan satelit. Dua garis singgung dari satelit membatasi bagian Bumi yang terlihat.'), k = kendali(isi), g = geser(k, 'Jarak satelit dari pusat Bumi', [1.1, 7, .1, 1.4], v => desimal(v) + ' × jari-jari', segar), angka = hasil(isi, ['Sudut di satelit (∠APB)', 'Sudut di pusat (∠AOB)', 'Jumlah keduanya']); let bintang = ''; for(let i = 0; i < 46; i++) bintang += `<circle cx="${(i * 97) % 360}" cy="${(i * 53 + 17) % 240}" r="${i % 5 ? .8 : 1.4}" fill="#fff" fill-opacity="${i % 3 ? .5 : .85}"/>`;
    function segar(){
      const d = g.v, r = Math.min(66, 262 / d), O = [18 + r, 120], P = [O[0] + d * r, 120], q = der(Math.acos(1 / d)), A = titik(O, r, q), B = titik(O, r, -q), w = 160 * r / 70, f = 2 * q, t = [180 - f, f];
      s.innerHTML = `<rect width="360" height="240" rx="10" fill="#0b1024"/>${bintang}` + gambar('bumi', O[0] - w / 2, O[1] - w / 2, w, w) + lengkung(O, r + 3, -q, q, '#c58bff', 6) + garis(O, A, '#7fb0ff', 3) + garis(O, B, '#7fb0ff', 3) + garis(P, A, '#58d68d', 3) + garis(P, B, '#58d68d', 3) + siku(A, O, P, 9, '#fff') + siku(B, O, P, 9, '#fff') + gambar('satelit-kecil', P[0] - 17, P[1] - 17, 34, 34) + [[A, 'A', -10], [B, 'B', 20]].map(([p, n, y]) => `<circle cx="${r1(p[0])}" cy="${r1(p[1])}" r="5" fill="#fff"/><text x="${r1(p[0])}" y="${r1(p[1] + y)}" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">${n}</text>`).join('') + `<circle cx="${r1(O[0])}" cy="120" r="4.5" fill="#fff"/><text x="${r1(O[0] - 12)}" y="125" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">O</text><text x="${r1(P[0])}" y="${r1(P[1] + 32)}" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">P</text><text x="348" y="228" text-anchor="end" font-size="13" fill="#d5dcf2">Busur ungu terlihat dari satelit</text>`;
      angka(desimal(t[0], 1) + '°', desimal(t[1], 1) + '°', '180°'); lapor(isi, {d: +d.toFixed(1)});
    }
    segar();
  });
  misi('satelit', {enampuluh: k => k.d === 2, geostasioner: k => k.d === 6.6, terjauh: k => k.d === 7});

  /* ---------- 6. jam di dalam bingkai; tiap sisi bingkai menyentuh jam. Jari-jari jamnya 10 cm = 62 satuan ---------- */
  buat('bingkai', isi => {
    const O = [180, 158], R = 62, W = [D, J, H, U], s = bidang(isi, 256, 'Jam bundar di dalam bingkai segi empat ABCD. Keempat sisi bingkainya menyinggung jam.'), k = kendali(isi), a = geser(k, 'Miringkan sisi atas', [-20, 20, 2, -8], v => tulis(v) + '°', segar), b = geser(k, 'Miringkan sisi kanan', [-24, 24, 2, 14], v => tulis(v) + '°', segar), c = geser(k, 'Miringkan sisi kiri', [-24, 24, 2, -10], v => tulis(v) + '°', segar), w = 200 * R / 90, tutup = el('<div></div>'), kata = kabar(isi); isi.insertBefore(tutup, isi.lastChild);
    lapis(s, gambar('jam', O[0] - w / 2, O[1] - w / 2, w, w));
    function segar(){
      // arah titik singgung: bawah, kanan, atas, kiri; sudut bingkai ada di antara dua titik singgung
      const S = [270, 360 + b.v, 450 + a.v, 540 + c.v, 630], T = S.map(q => titik(O, R, q)), V = [0, 1, 2, 3].map(i => titik(O, R / Math.cos(rad((S[i + 1] - S[i]) / 2)), (S[i] + S[i + 1]) / 2)), t = [0, 1, 2, 3].map(i => 10 * Math.tan(rad((S[i + 1] - S[i]) / 2)));
      // V: B (kanan bawah), C (kanan atas), D (kiri atas), A (kiri bawah)
      const AB = t[3] + t[0], BC = t[0] + t[1], CD = t[1] + t[2], DA = t[2] + t[3], N = ['B', 'C', 'D', 'A'];
      s.lastChild.innerHTML = V.map((v, i) => garisTepi(v, T[i], W[i], 6) + garisTepi(v, T[i + 1], W[i], 6)).join('') + T.slice(0, 4).map(p => bulat(p, INK, 5)).join('') + V.map((v, i) => huruf(v, O, N[i], INK, 15)).join('');
      const batang = (nama, bagian, jumlah) => `<div style="display:flex;align-items:center;gap:10px;margin:8px 0 0"><span style="flex:0 0 84px;font-weight:700;font-size:15px">${nama}</span><span style="flex:1;display:flex;height:22px;border-radius:6px;overflow:hidden;background:var(--surface-2)">${bagian.map(i => `<span style="width:${(t[i] / 50 * 100).toFixed(2)}%;background:${W[i]};box-shadow:inset -1px 0 var(--surface)"></span>`).join('')}</span><b style="flex:0 0 66px;text-align:right;font-variant-numeric:tabular-nums">${desimal(jumlah, 1)} cm</b></div>`;
      tutup.innerHTML = batang('AB + CD', [3, 0, 1, 2], AB + CD) + batang('BC + DA', [0, 1, 2, 3], BC + DA);
      kata(`${[['AB', AB], ['BC', BC], ['CD', CD], ['DA', DA]].map(([n, v]) => `<b>${n}</b>&nbsp;${desimal(v, 1)}`).join(' · ')} cm. Warna yang sama berarti panjangnya sama.`); const L = [AB, BC, CD, DA]; lapor(isi, {rata: Math.max(...L) - Math.min(...L) < .05, dobel: Math.max(AB / CD, CD / AB, BC / DA, DA / BC) > 2});
    }
    segar();
  });
  misi('bingkai', {rata: k => k.rata, timpang: k => k.dobel});

  /* ---------- 7. sabuk di dua rol; 1 cm = 9 satuan ---------- */
  buat('sabuk', isi => {
    let silang = false, bantu = false; const M = 9, pilih = segmen(isi, 'Pilih cara memasang sabuk', ['Lurus', 'Menyilang'], i => { silang = !!i; segar(); }), s = bidang(isi, 196, 'Dua rol yang dihubungkan sabuk'), k = kendali(isi), a = geser(k, 'Jari-jari rol besar R', [2, 8, 1, 7], v => v + ' cm', segar), b = geser(k, 'Jari-jari rol kecil r', [1, 8, 1, 3], v => v + ' cm', segar), c = geser(k, 'Jarak kedua poros d', [6, 20, 1, 16], v => v + ' cm', segar), [tb] = deret(isi, [['Tampilkan segitiga bantu', () => { bantu = !bantu; segar(); }]]), angka = hasil(isi, ['Bagian lurus sabuk', 'Jarak poros d', 'Selisih R − r']); s.style.marginTop = '12px';
    function segar(){
      if(b.v > a.v) b.v = a.v; if(c.v < a.v + b.v) c.v = a.v + b.v;
      const R = a.v, r = b.v, d = c.v, u = silang ? R + r : R - r, l = Math.sqrt(d * d - u * u), f = der(Math.acos(u / d)), e = Math.max(f, .5), x = 180 - (R + d + r) * M / 2 + R * M, P = [x, 92], Q = [x + d * M, 92], g = silang ? 180 : 0, A = titik(P, R * M, f), B = titik(Q, r * M, f + g), A2 = titik(P, R * M, -f), B2 = titik(Q, r * M, -f - g), T = titik(P, u * M, f), rol = (O, t) => gambar('rol', O[0] - t * M / .9, O[1] - t * M / .9, 2 * t * M / .9, 2 * t * M / .9);
      s.innerHTML = rol(P, R) + rol(Q, r) + lengkung(P, R * M, e, 360 - e, '#2b3040', 7) + lengkung(Q, r * M, silang ? 180 + e : -f, silang ? 540 - e : f, '#2b3040', 7) + garis(A2, B2, '#2b3040', 7) + garis(A, B, '#2b3040', 7) + garis(A, B, H, 3.4) + garisTepi(P, Q, INK, 2.4, 'stroke-dasharray="6 6"')
        + (bantu ? (u ? `<path d="M${P.map(r1)}L${T.map(r1)}L${Q.map(r1)}Z" fill="${D}" fill-opacity=".2"/>` + garisTepi(P, T, D, 4) + garisTepi(T, Q, H, 4) + siku(T, P, Q, 10) : '') + garisTepi(Q, B, D, 2.4, 'stroke-dasharray="3 5"') : '') + bulat(P, INK, 5) + bulat(Q, INK, 5) + teks(silang ? P[0] + R * M * .55 : (P[0] + R * M + Q[0] - r * M) / 2, P[1] + 20, 'd = ' + d, INK, 'middle', 15);
      angka(desimal(l, 1) + ' cm', d + ' cm', u + ' cm'); isi.querySelector('.angka').lastElementChild.firstChild.textContent = silang ? 'Jumlah R + r' : 'Selisih R − r'; tb.textContent = bantu ? 'Sembunyikan segitiga bantu' : 'Tampilkan segitiga bantu'; lapor(isi, {silang, l, d, u});
    }
    pilih(0); segar();
  });
  misi('sabuk', {sama: k => !k.silang && k.u === 0, duabelas: k => k.silang && sama(k.l, 12), habis: k => k.silang && k.l === 0});

  /* ---------- 7b. kedudukan dua lingkaran dan garis singgung persekutuannya; R = 5, r = 3, 1 cm = 14 satuan ---------- */
  buat('dua-lingkaran', isi => {
    const M = 14, R = 5, r = 3, s = bidang(isi, 200, 'Dua lingkaran berjari-jari 5 dan 3 beserta semua garis singgung persekutuannya'), k = kendali(isi), g = geser(k, 'Jarak kedua pusat d', [0, 11, .5, 5.5], v => desimal(v) + ' cm', segar), angka = hasil(isi, ['Jarak pusat d', 'Garis singgung persekutuan']), kata = kabar(isi);
    function segar(){
      const d = g.v, P = [180 - (d * M + (r - R) * M) / 2, 100], Q = [P[0] + d * M, 100]; let o = '', n = 0;
      const tarik = (A, B, w) => { const q = arah(A, B); n++; o += garis(titik(A, -46, q), titik(B, 46, q), w, 3); };
      if(d > R - r) for(const t of [1, -1]){ const f = t * der(Math.acos((R - r) / d)); tarik(titik(P, R * M, f), titik(Q, r * M, f), H); }
      if(d > R + r) for(const t of [1, -1]){ const f = t * der(Math.acos((R + r) / d)); tarik(titik(P, R * M, f), titik(Q, r * M, f + 180), J); }
      if(sama(d, R + r) || sama(d, R - r)){ const X = P[0] + R * M; n++; o += garis([X, 12], [X, 188], sama(d, R + r) ? J : H, 3); }
      s.innerHTML = `<circle cx="${r1(P[0])}" cy="100" r="${R * M}" fill="${D}" fill-opacity=".14" stroke="${D}" stroke-width="3"/><circle cx="${r1(Q[0])}" cy="100" r="${r * M}" fill="${U}" fill-opacity=".16" stroke="${U}" stroke-width="3"/>` + o + (d ? garisTepi(P, Q, INK, 2, 'stroke-dasharray="5 5"') : '') + bulat(P, D, 5) + bulat(Q, U, 5);
      angka(desimal(d) + ' cm', n + ' garis'); kata(d > 8 ? '<b>Saling lepas.</b> d lebih dari R + r = 8 cm.' : d === 8 ? '<b>Bersinggungan di luar.</b> d sama dengan R + r = 8 cm.' : d > 2 ? '<b>Berpotongan.</b> d di antara R − r = 2 cm dan R + r = 8 cm.' : d === 2 ? '<b>Bersinggungan di dalam.</b> d sama dengan R − r = 2 cm.' : d ? '<b>Satu di dalam yang lain.</b> d kurang dari R − r = 2 cm.' : '<b>Sepusat.</b> d = 0, jadi kedua pusatnya berimpit.'); lapor(isi, {n});
    }
    segar();
  });
  misi('dua-lingkaran', {empat: k => k.n === 4, tiga: k => k.n === 3, satu: k => k.n === 1, nol: k => k.n === 0});

  /* ---------- 8. mencari pusat dan jari-jari piring dari pecahannya; 1 mm = 1 satuan ---------- */
  buat('pecahan', isi => {
    const O = [180, 140], R = 125, s = bidang(isi, 300, 'Pecahan piring dari atas dengan tiga titik A, B, dan C di tepi aslinya'), [, atas] = lapis(s, gambar('piring-atas', 0, 0, 360, 300)), k = kendali(isi); let sumbu = false; const a = geser(k, 'Geser titik A', [205, 240, 5, 210], () => '', segar), c = geser(k, 'Geser titik C', [280, 335, 5, 300], () => '', segar), j = geser(k, 'Bukaan jangka', [80, 150, 1, 96], v => desimal(v / 10) + ' cm', segar), [tb] = deret(isi, [['Tarik kedua garis sumbu', () => { sumbu = !sumbu; segar(); }]]), kata = kabar(isi);
    function segar(){
      const A = titik(O, R, a.v), B = titik(O, R, 260), C = titik(O, R, c.v), utuh = sumbu && Math.abs(j.v - R) <= 1, ruas = (P, Q) => { const T = tengah(P, Q), q = arah(T, O); return garisTepi(titik(T, -34, q), titik(O, 46, q), D, 2.6, 'stroke-dasharray="8 6"') + siku(T, Q, O, 10) + bulat(T, INK, 3.5); };
      atas.innerHTML = (utuh ? `<circle cx="180" cy="140" r="125" fill="#f2ecdf" fill-opacity=".45"/>` : '') + (sumbu ? cincin(O, j.v, utuh ? H : U, 3, utuh ? '' : 'stroke-dasharray="6 6"') : '') + garisTepi(A, B, J) + garisTepi(B, C, J) + (sumbu ? ruas(A, B) + ruas(B, C) + bulat(O, D, 7) + teks(O[0] + 12, O[1] - 9, 'O', D, 'start', 16) : '') + [[A, 'A'], [B, 'B'], [C, 'C']].map(([P, n]) => bulat(P, J, 6) + huruf(P, O, n)).join('');
      tb.textContent = sumbu ? 'Hapus garis sumbu' : 'Tarik kedua garis sumbu'; kata(!sumbu ? 'Tali busur AB dan BC sudah ditarik. Garis sumbu memotong tali busur tepat di tengah dan tegak lurus.' : utuh ? 'Lingkarannya melewati A, B, dan C. Jari-jari piringnya <b>12,5 cm</b>.' : 'Kedua garis sumbu bertemu di O. Sekarang atur jangkanya sampai lingkarannya menempel di tepi pecahan.', utuh ? 'ok' : ''); lapor(isi, {sumbu, utuh, pindah: sumbu && (a.v !== 210 || c.v !== 300)});
    }
    segar();
  });
  misi('pecahan', {pusat: k => k.sumbu, tetap: k => k.pindah, utuh: k => k.utuh});

  /* ---------- 8b. kincir air berjari-jari 2,5 m; 1 m = 36 satuan, permukaan airnya di y = 190 ---------- */
  buat('kincir-air', isi => {
    const M = 36, s = bidang(isi, 260, 'Kincir air dari samping. Permukaan air memotong lingkaran kincir di titik A dan B.'), [, atas] = lapis(s, gambar('sungai-samping', 0, 0, 360, 260)), k = kendali(isi), g = geser(k, 'Bagian kincir yang terendam', [.1, 2.5, .1, .2], v => desimal(v) + ' m', segar), angka = hasil(isi, ['Apotema d', 'Tali busur AB']);
    function segar(){
      const h = g.v, d = 2.5 - h, t = 2 * Math.sqrt(6.25 - d * d), O = [180, 190 - d * M], T = [180, 190], A = [180 - t * M / 2, 190], B = [180 + t * M / 2, 190], w = 220 * 2.5 * M / 100;
      atas.innerHTML = gambar('roda-air', O[0] - w / 2, O[1] - w / 2, w, w) + `<rect y="190" width="360" height="70" fill="#2f86b5" fill-opacity=".5"/>` + cincin(O, 2.5 * M, D, 2.4) + garisTepi(A, B, J, 4.4) + (d > .05 ? garisTepi(O, T, INK, 2.6, 'stroke-dasharray="6 5"') + siku(T, O, B, 9) : '') + garisTepi(O, B, D) + bulat(O, D) + bulat(A, J) + bulat(B, J) + teks(A[0] - 9, 208, 'A', INK, 'end', 15) + teks(B[0] + 9, 208, 'B', INK, 'start', 15) + (d > .35 ? teks(172, (O[1] + 190) / 2 + 5, desimal(d) + ' m', INK, 'end') : '') + (d < .6 ? teks((O[0] + B[0]) / 2, (O[1] + 190) / 2 - 8 - 44 * d / t, '2,5 m', D) : teks((O[0] + B[0]) / 2 + 12, (O[1] + 190) / 2 - 8, '2,5 m', D, 'start')) + teks(180, 214, desimal(t) + ' m', J, 'middle', 16);
      angka(desimal(d) + ' m', desimal(t) + ' m'); lapor(isi, {t: +t.toFixed(3)});
    }
    segar();
  });
  misi('kincir-air', {tiga: k => k.t === 3, empat: k => k.t === 4, lima: k => k.t === 5});

  /* ---------- 9. taplak segi empat di meja bundar ---------- */
  buat('taplak', isi => {
    const O = [180, 150], R = 120, N = ['A', 'B', 'C', 'D'], DASAR = [210, 320, 40, 130], G = [0, 0, 0, 0]; let i = 3, tarik = 0; const s = bidang(isi, 300, 'Meja bundar dari atas dengan taplak segi empat ABCD yang ujungnya di tepi meja'), [, atas] = lapis(s, gambar('meja-atas', 0, 0, 360, 300)), pilih = segmen(isi, 'Pilih ujung taplak', N, n => { i = n; g.v = G[i]; t.v = tarik; segar(); }), k = kendali(isi), g = geser(k, 'Geser ujung itu di tepi meja', [-30, 30, 10, 0], v => tulis(v) + '°', () => { G[i] = g.v; segar(); }), t = geser(k, 'Tarik ujung D ke dalam meja', [0, 60, 5, 0], v => v ? tulis(v / 2) + ' cm' : 'tepat di tepi', () => { tarik = t.v; segar(); }), angka = hasil(isi, ['∠A + ∠C', '∠B + ∠D']), kata = kabar(isi); isi.children[1].style.marginTop = '12px';
    function segar(){
      const Q = DASAR.map((q, n) => q + G[n]); if(tarik > batasTarik(R, Q)) t.v = tarik = batasTarik(R, Q);
      const P = Q.map((q, n) => titik(O, n === 3 ? R - tarik : R, q)), q = P.map((p, n) => besar(P[(n + 3) % 4], p, P[(n + 1) % 4])), W = [J, U, J, U];
      atas.innerHTML = `<path d="M${P.map(p => p.map(r1)).join('L')}Z" fill="#eaf2f8" fill-opacity=".86" stroke="#2f7fc0" stroke-width="5" stroke-linejoin="round"/>` + cincin(O, R, D, 2) + P.map((p, n) => sudut(P[(n + 3) % 4], p, P[(n + 1) % 4], W[n], 24, desimal(q[n], 0) + '°', 19, 15)).join('') + P.map((p, n) => bulat(p, n === i ? INK : W[n], n === i ? 8 : 6) + huruf(p, O, N[n], INK, 17)).join('');
      const lepas = tarik > 0; angka(desimal(q[0] + q[2], 0) + '°', desimal(q[1] + q[3], 0) + '°'); kata(lepas ? 'Ujung D lepas dari lingkaran, dan jumlahnya tidak 180° lagi.' : 'Keempat ujungnya di lingkaran. Sudut yang berhadapan selalu berjumlah <b>180°</b>.', lepas ? 'no' : 'ok'); lapor(isi, {siku: !lepas && q.every(v => sama(v, 90, .01)), enampuluh: !lepas && q.some(v => sama(v, 60, .01)), lepas});
    }
    pilih(3); segar();
  });
  misi('taplak', {enampuluh: k => k.enampuluh, siku: k => k.siku, lepas: k => k.lepas});

  /* ---------- 10. tiga tiang di tepi kolam; jari-jarinya 10 m = 110 satuan ---------- */
  buat('tiga-tiang', isi => {
    const O = [180, 150], R = 110, S = [90, 210, 330], N = ['A', 'B', 'C'], W = [H, J, D], s = bidang(isi, 300, 'Kolam bundar dari atas. Tiga tiang A, B, dan C membentuk segitiga sama sisi, dan P berjalan di tepinya.'), [, atas] = lapis(s, gambar('kolam-atas', 0, 0, 360, 300)), k = kendali(isi), g = geser(k, 'Pindah tempat berdiri', [0, 355, 5, 290], () => '', segar), wadah = el('<div></div>'); isi.appendChild(wadah);
    function segar(){
      // nama P digeser sedikit kalau P dekat dengan tiang, supaya tidak menimpa nama tiangnya
      const dekat = S.find(q => Math.abs(q - g.v) < 15), namaP = titik(O, R + 24, dekat === undefined ? g.v : dekat + (g.v < dekat ? -15 : 15)), P = titik(O, R, g.v), T = S.map(q => titik(O, R, q)), L = T.map(t => jarak(P, t) / 11), m = L.indexOf(Math.max(...L)), lain = [0, 1, 2].filter(i => i !== m), batang = (nama, isi_, n) => `<div style="display:flex;align-items:center;gap:10px;margin:8px 0 0"><span style="flex:0 0 74px;font-weight:700;font-size:15px">${nama}</span><span style="flex:1;display:flex;height:22px;border-radius:6px;overflow:hidden;background:var(--surface-2)">${isi_.map(i => `<span style="width:${(L[i] / 21 * 100).toFixed(2)}%;background:${W[i]};box-shadow:inset -1px 0 var(--surface)"></span>`).join('')}</span><b style="flex:0 0 58px;text-align:right;font-variant-numeric:tabular-nums">${tulis(n, 1)} m</b></div>`;
      atas.innerHTML = `<path d="M${T.map(t => t.map(r1)).join('L')}Z" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="2" stroke-dasharray="5 6"/>` + T.map((t, i) => garisTepi(P, t, W[i], 4)).join('') + T.map((t, i) => huruf(t, O, N[i], W[i], 24)).join('') + bulat(P, INK, 9) + teks(namaP[0], namaP[1] + 5, 'P', INK, 'middle', 15);
      wadah.innerHTML = batang('P' + N[m], [m], L[m]) + batang('P' + N[lain[0]] + ' + P' + N[lain[1]], lain, L[lain[0]] + L[lain[1]]); lapor(isi, {kembar: sama(L[lain[0]], L[lain[1]], .01), lain: m !== 0});
    }
    segar();
  });
  misi('tiga-tiang', {kembar: k => k.kembar, lain: k => k.lain});

  /* ---------- 10b. hasil kali sisi dan diagonal; 1 cm = 12 satuan ---------- */
  buat('ptolemeus', isi => {
    const O = [180, 146], R = 112, N = ['A', 'B', 'C', 'D'], DASAR = [200, 310, 20, 120], G = [0, 0, 0, 0]; let i = 1, tarik = 0; const s = bidang(isi, 292, 'Segi empat ABCD dengan keempat titiknya di lingkaran, dan kedua diagonalnya'), pilih = segmen(isi, 'Pilih titik', N, n => { i = n; g.v = G[i]; segar(); }), k = kendali(isi), g = geser(k, 'Geser titik itu di lingkaran', [-30, 30, 10, 0], v => tulis(v) + '°', () => { G[i] = g.v; segar(); }), t = geser(k, 'Tarik titik D ke dalam', [0, 50, 5, 0], v => v ? tulis(v / 12, 1) + ' cm' : 'di lingkaran', () => { tarik = t.v; segar(); }), wadah = el('<div></div>'), kata = kabar(isi); isi.insertBefore(wadah, isi.lastChild); isi.children[1].style.marginTop = '12px';
    function segar(){
      const Q = DASAR.map((q, n) => q + G[n]); if(tarik > batasTarik(R, Q)) t.v = tarik = batasTarik(R, Q);
      const P = Q.map((q, n) => titik(O, n === 3 ? R - tarik : R, q)), l = (a, b) => jarak(P[a], P[b]) / 12, x = l(0, 1) * l(2, 3), y = l(1, 2) * l(3, 0), z = l(0, 2) * l(1, 3), persegi = !tarik && sama(P[0][0] + P[2][0], 360, .01) && sama(P[1][0] + P[3][0], 360, .01) && sama(P[0][1] + P[2][1], 292, .01) && sama(P[1][1] + P[3][1], 292, .01);
      s.innerHTML = cincin(O, R, D, 2.6) + garis(P[0], P[2], H, 4) + garis(P[1], P[3], H, 4) + garis(P[0], P[1], J, 5) + garis(P[2], P[3], J, 5) + garis(P[1], P[2], U, 5) + garis(P[3], P[0], U, 5) + P.map((p, n) => bulat(p, INK, n === i ? 8 : 6) + huruf(p, O, N[n], INK, 18)).join('');
      const batang = (nama, isi_, n) => `<div style="display:flex;align-items:center;gap:10px;margin:8px 0 0"><span style="flex:0 0 116px;font-weight:700;font-size:15px">${nama}</span><span style="flex:1;display:flex;height:22px;border-radius:6px;overflow:hidden;background:var(--surface-2)">${isi_.map(([v, w]) => `<span style="width:${(v / 360 * 100).toFixed(2)}%;background:${w};box-shadow:inset -1px 0 var(--surface)"></span>`).join('')}</span><b style="flex:0 0 46px;text-align:right;font-variant-numeric:tabular-nums">${tulis(n, 1)}</b></div>`;
      wadah.innerHTML = batang('AB·CD + BC·DA', [[x, J], [y, U]], x + y) + batang('AC·BD', [[z, H]], z);
      kata(tarik ? 'D tidak di lingkaran, dan hasil kali diagonalnya lebih kecil daripada jumlah itu.' : persegi ? 'Ini persegi panjang. Kedua diagonalnya sama, jadi rumusnya menjadi <b>AB² + BC² = AC²</b>.' : 'Kedua batangnya sama panjang.', tarik ? 'no' : 'ok'); lapor(isi, {persegi, lepas: tarik > 0});
    }
    pilih(1); segar();
  });
  misi('ptolemeus', {persegi: k => k.persegi, lepas: k => k.lepas});

  /* ---------- 11-14. bidang koordinat di atas gambar; 1 satuan = 20 satuan gambar, titik asalnya (180, 160) ---------- */
  const K = (x, y) => [180 + 20 * x, 160 - 20 * y];
  const petak = (() => { let o = ''; for(let i = -8; i <= 8; i++) if(i) o += `M${180 + 20 * i} 4V316`; for(let i = -7; i <= 7; i++) if(i) o += `M4 ${160 + 20 * i}H356`; let t = ''; for(const v of [-8, -6, -4, -2, 2, 4, 6, 8]) t += teks(180 + 20 * v, 175, tulis(v), INK, 'middle', 13); for(const v of [-6, -4, -2, 2, 4, 6]) t += teks(172, 165 - 20 * v, tulis(v), INK, 'end', 13); return `<path d="${o}" stroke="#223" stroke-opacity=".16" stroke-width="1"/><path d="M4 160H356M180 4V316" stroke="${INK}" stroke-width="1.8"/>` + t; })();
  const tanda = v => (v < 0 ? '− ' : '+ ') + desimal(Math.abs(v)), kurung = (x, a) => a ? `(${x} ${tanda(-a)})²` : `${x}²`, tulisan = isi => { const p = el('<p style="font:800 21px var(--display);text-align:center;margin:12px 0 0" aria-live="polite"></p>'); isi.appendChild(p); return t => { p.innerHTML = t; }; };

  /* ---------- 11. menara sinyal dan tiga kampung ---------- */
  buat('menara', isi => {
    const KAMPUNG = [[-3, 4], [5, 2], [1, -4]], s = bidang(isi, 320, 'Peta berpetak dengan tiga kampung. Menara sinyal berpusat di (a, b) dan menjangkau sejauh r.'), [, atas] = lapis(s, gambar('peta-atas', 0, 0, 360, 320)), rumus = tulisan(isi), k = kendali(isi), a = geser(k, 'Letak menara a', [-6, 6, 1, -2], v => tulis(v), segar), b = geser(k, 'Letak menara b', [-5, 5, 1, -2], v => tulis(v), segar), j = geser(k, 'Jangkauan r', [1, 7, 1, 4], v => v + ' km', segar), kata = kabar(isi);
    function segar(){
      const P = K(a.v, b.v), r = j.v, dapat = KAMPUNG.map(([x, y]) => (x - a.v) ** 2 + (y - b.v) ** 2 <= r * r), n = dapat.filter(Boolean).length;
      atas.innerHTML = petak + `<circle cx="${P[0]}" cy="${P[1]}" r="${20 * r}" fill="${D}" fill-opacity=".2" stroke="${D}" stroke-width="3.4"/>` + garisTepi(P, titik(P, 20 * r, 35), D, 3) + KAMPUNG.map(([x, y], i) => bulat(K(x, y), dapat[i] ? H : '#d9493a', 8) + teks(K(x, y)[0], K(x, y)[1] - 14, `(${tulis(x)}, ${tulis(y)})`, INK, 'middle', 13)).join('') + bulat(P, D, 8) + teks(...((p) => [p[0], p[1] - 7])(titik(P, 10 * r, 35)), 'r', D, 'middle', 16);
      rumus(`${kurung('x', a.v)} + ${kurung('y', b.v)} = ${r * r}`); kata(n === 3 ? 'Ketiga kampung mendapat sinyal.' : n ? `${['', 'Satu', 'Dua'][n]} kampung mendapat sinyal.` : 'Belum ada kampung yang mendapat sinyal.', n === 3 ? 'ok' : ''); lapor(isi, {a: a.v, b: b.v, r, n});
    }
    segar();
  });
  misi('menara', {asal: k => !k.a && !k.b && k.r === 3, target: k => k.a === -2 && k.b === 1 && k.r === 3, semua: k => k.n === 3 && k.r === 5});

  /* ---------- 12. x² + y² + Ax + By + C = 0 ---------- */
  buat('bentuk-umum', isi => {
    const s = bidang(isi, 320, 'Pelat logam berpetak dengan lubang yang diminta dan lingkaran dari persamaannya'), [, atas] = lapis(s, gambar('pelat-atas', 0, 0, 360, 320)), rumus = tulisan(isi), k = kendali(isi), a = geser(k, 'A', [-10, 10, 2, 0], v => tulis(v), segar), b = geser(k, 'B', [-10, 10, 2, 0], v => tulis(v), segar), c = geser(k, 'C', [-20, 40, 1, -16], v => tulis(v), segar), angka = hasil(isi, ['Pusat', 'Jari-jari kuadrat']), kata = kabar(isi);
    function segar(){
      const p = -a.v / 2 || 0, q = -b.v / 2 || 0, r2 = p * p + q * q - c.v, P = K(p, q), pas = p === 3 && q === 2 && r2 === 4, suku = (v, x) => v ? ` ${tanda(v)}${x}` : '';
      atas.innerHTML = petak + `<circle cx="${K(3, 2)[0]}" cy="${K(3, 2)[1]}" r="40" fill="${J}" fill-opacity=".22" stroke="${J}" stroke-width="2.6" stroke-dasharray="6 5"/>` + (r2 > 0 ? `<circle cx="${P[0]}" cy="${P[1]}" r="${r1(20 * Math.sqrt(r2))}" fill="${D}" fill-opacity=".16" stroke="${D}" stroke-width="3.4"/>` : '') + (r2 >= 0 ? bulat(P, D, 7) : '');
      rumus(`x² + y²${suku(a.v, 'x')}${suku(b.v, 'y')}${suku(c.v, '')} = 0`); angka(`(${tulis(p)}, ${tulis(q)})`, tulis(r2)); kata(r2 > 0 ? pas ? 'Tepat. Bornya masuk ke lubang yang diminta.' : `Jari-jarinya ${Number.isInteger(Math.sqrt(r2)) ? Math.sqrt(r2) : '√' + r2}.` : r2 ? 'Kuadrat jari-jarinya negatif, jadi tidak ada lingkarannya.' : 'Jari-jarinya nol, jadi yang tersisa hanya satu titik.', pas ? 'ok' : r2 < 0 ? 'no' : ''); lapor(isi, {pas, r2});
    }
    segar();
  });
  misi('bentuk-umum', {cocok: k => k.pas, titik: k => k.r2 === 0, hilang: k => k.r2 < 0});

  /* ---------- 13. rumah di dalam, pada, atau di luar jangkauan (x − 2)² + (y + 1)² = 25 ---------- */
  buat('rumah', isi => {
    const S = [[5, 3], [6, 1], [-2, -5], [0, 3], [7, 1], [-3, -1]], N = ['di dalam', 'tepat pada lingkaran', 'di luar'], kunci = ([x, y]) => { const v = (x - 2) ** 2 + (y + 1) ** 2; return v < 25 ? 0 : v > 25 ? 2 : 1; }; let i = 0, salah = 0, jadi = false;
    const soal = tulisan(isi), T = deret(isi, ['Di dalam', 'Pada lingkaran', 'Di luar'].map((t, n) => [t, () => jawab(n)]), true), kata = kabar(isi), wadah = el('<div style="margin-top:12px"></div>'); isi.appendChild(wadah); const s = bidang(wadah, 320, 'Peta jangkauan menara berpusat (2, −1) dan letak rumah yang ditanyakan'), [lagi] = deret(isi, [['Berikutnya', () => { if(i === S.length - 1){ i = salah = 0; }else i++; jadi = false; segar(); }]]);
    function jawab(n){ if(jadi) return; const [x, y] = S[i], b = kunci(S[i]), v = (x - 2) ** 2 + (y + 1) ** 2;
      if(n === b){ jadi = true; kata(`Benar. (${tulis(x)} − 2)² + (${tulis(y)} + 1)² = ${v}, dan ${v} ${v < 25 ? '<' : v > 25 ? '>' : '='} 25, jadi rumahnya ${N[b]}.`, 'ok'); lagi.textContent = i === S.length - 1 ? 'Ulangi dari awal' : 'Berikutnya'; Alat.tampil(lagi.parentNode, true); Alat.tampil(wadah, true); }else{ salah++; kata('Belum tepat. Hitung ruas kirinya, lalu bandingkan dengan 25.', 'no'); } lapor(isi, {habis: jadi && i === S.length - 1, salah}); }
    function segar(){
      const [x, y] = S[i], P = K(x, y), O = K(2, -1); soal(`Rumah ${i + 1} dari ${S.length}: (${tulis(x)}, ${tulis(y)})`); s.innerHTML = gambar('peta-atas', 0, 0, 360, 320) + petak + `<circle cx="${O[0]}" cy="${O[1]}" r="100" fill="${D}" fill-opacity=".2" stroke="${D}" stroke-width="3.4"/>` + garisTepi(O, P, INK, 2.4, 'stroke-dasharray="6 5"') + bulat(O, D, 7) + bulat(P, J, 9);
      kata('Jangkauan menaranya <span style="white-space:nowrap">(x − 2)² + (y + 1)² = 25</span>. Masukkan koordinat rumahnya, lalu pilih.'); Alat.tampil(lagi.parentNode, false); Alat.tampil(wadah, false);
    }
    segar();
  });
  misi('rumah', {habis: k => k.habis, bersih: k => k.habis && !k.salah});

  /* ---------- 13b. jalan 3x + 4y = k dan jangkauan x² + y² = 36 ---------- */
  buat('jalan', isi => {
    const s = bidang(isi, 320, 'Peta dengan menara di titik asal dan jalan lurus yang bisa digeser'), [, atas] = lapis(s, gambar('peta-atas', 0, 0, 360, 320)), rumus = tulisan(isi), k = kendali(isi), g = geser(k, 'Geser jalannya (k)', [-45, 45, 5, 10], v => tulis(v), segar), angka = hasil(isi, ['Jarak menara ke jalan', 'Jari-jari', 'Titik temu']);
    function segar(){
      const v = g.v, d = Math.abs(v) / 5, F = [v * 3 / 25, v * 4 / 25], n = d < 6 ? 2 : d > 6 ? 0 : 1, t = Math.sqrt(Math.max(0, 36 - d * d)), ujung = u => K(F[0] - .8 * u, F[1] + .6 * u), O = K(0, 0), w = n === 1 ? H : J;
      atas.innerHTML = petak + `<circle cx="180" cy="160" r="120" fill="${D}" fill-opacity=".18" stroke="${D}" stroke-width="3.4"/>` + garis(ujung(-14), ujung(14), '#59606e', 13) + garis(ujung(-14), ujung(14), '#ffffff', 1.6, 'stroke-dasharray="9 9"') + (n === 2 ? garis(ujung(-t), ujung(t), J, 7) : '') + (v ? garisTepi(O, K(...F), INK, 3) + siku(K(...F), O, ujung(6), 11) : '') + (n === 2 ? bulat(ujung(-t), J, 7) + bulat(ujung(t), J, 7) : n ? bulat(K(...F), H, 8) : '') + bulat(O, D, 8);
      rumus(`3x + 4y = ${tulis(v)}`); angka(desimal(d) + ' km', '6 km', n ? n + ' titik' : 'tidak ada'); lapor(isi, {n, v, w});
    }
    segar();
  });
  misi('jalan', {satu: k => k.n === 1, nol: k => k.n === 0, pusat: k => k.v === 0});

  /* ---------- 14. lontar martil: lintasannya garis singgung di titik lepas; x² + y² = 25 ---------- */
  buat('martil', isi => {
    const S = [[5, 0], [4, 3], [3, 4], [0, 5], [-3, 4], [-4, 3], [-5, 0], [-4, -3], [-3, -4], [0, -5], [3, -4], [4, -3]], s = bidang(isi, 320, 'Lapangan dari atas. Martil berputar berlawanan arah jarum jam, dan benderanya di (7, 1).'), [, atas] = lapis(s, gambar('lapangan-atas', 0, 0, 360, 320)), rumus = tulisan(isi), k = kendali(isi), g = geser(k, 'Titik lepas', [0, 11, 1, 1], v => `(${S[v].map(x => tulis(x)).join(', ')})`, () => { henti(); t = 0; segar(); }), [lepas] = deret(isi, [['Lepaskan', () => { henti(); henti = Alat.gerakkan(1.1, x => { t = x / 1.1 * 13; segar(); }, () => { selesai = true; segar(); }); }]]), kata = kabar(isi); let t = 0, selesai = false, henti = () => {};
    function segar(){
      if(!t) selesai = false; const [x, y] = S[g.v], P = K(x, y), O = K(0, 0), u = q => K(x - y / 5 * q, y + x / 5 * q), kena = x === 4 && y === -3, X = kena && t > 5 ? 5 : t, B = u(X), suku = [x ? (Math.abs(x) === 1 ? (x < 0 ? '−' : '') : tulis(x)) + 'x' : '', y ? (x ? ` ${tanda(y)}y` : tulis(y) + 'y') : ''].join('');
      atas.innerHTML = petak + cincin(O, 100, D, 3) + (selesai ? garisTepi(u(-13), u(13), H, 2.4, 'stroke-dasharray="7 6"') : '') + (t ? garisTepi(P, B, H, 4) : garisTepi(O, P, '#59606e', 2.4) + Alat.panahTepi(...P, ...u(2.2), H, 4)) + (selesai ? garisTepi(O, P, D, 3) + siku(P, O, u(3), 11) : '') + `<path d="M${K(7, 1)}v-30l22 8l-22 8" fill="#d9493a" stroke="#7a1f16" stroke-width="2" stroke-linejoin="round"/>` + bulat(K(7, 1), INK, 4) + bulat(O, D, 6) + `<circle cx="${r1(B[0])}" cy="${r1(B[1])}" r="9" fill="#39435a" stroke="#fff" stroke-width="2"/>`;
      rumus(selesai ? `Lintasannya: ${suku} = 25` : 'x² + y² = 25'); kata(!selesai ? 'Martilnya berputar berlawanan arah jarum jam. Pilih titik lepasnya, lalu lepaskan.' : kena ? 'Kena! Lintasannya tegak lurus dengan talinya.' : 'Meleset. Lintasannya selalu tegak lurus dengan talinya.', selesai ? kena ? 'ok' : 'no' : ''); lepas.disabled = t > 0 && !selesai; lapor(isi, {kena: selesai && kena, datar: selesai && x === 0});
    }
    segar();
  });
  misi('martil', {datar: k => k.datar, kena: k => k.kena});
})();
