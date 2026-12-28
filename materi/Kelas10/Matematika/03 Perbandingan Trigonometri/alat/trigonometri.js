/* Alat bab Perbandingan Trigonometri. Bendanya render Blender, adegannya di contoh/blender/adegan_trigonometri.py.
   Pelajaran 1-5: pindah-sudut, nama-sisi, bayangan, segitiga, papan, belah, istimewa, terbang, tangga.
   Pelajaran 6-10: tebing, sungai, dua-titik, klinometer, kincir, identitas.
   Arti warna tetap di seluruh bab: biru sisi miring, jingga sisi depan, hijau sisi samping, ungu sudutnya. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', INK = 'var(--ink)';
  const r1 = v => +v.toFixed(1), rad = d => d * Math.PI / 180, der = r => r * 180 / Math.PI, desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const teks = (x, y, t, w = INK, jangkar = 'middle', ukuran = 14, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="${ukuran}" font-weight="700" text-anchor="${jangkar}" style="fill:${w}" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const garis = (x1, y1, x2, y2, w, t = 4, a = '') => `<path d="M${r1(x1)} ${r1(y1)}L${r1(x2)} ${r1(y2)}" fill="none" stroke="${w}" stroke-width="${t}" stroke-linecap="round" ${a}/>`;
  // garis dengan tepi sewarna kartu, supaya terbaca di atas gambar
  const garisTepi = (x1, y1, x2, y2, w, t = 3.4, a = '') => garis(x1, y1, x2, y2, 'var(--surface)', t + 3.2) + garis(x1, y1, x2, y2, w, t, a);
  const bulat = (x, y, w, r = 6) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  // busur sudut di (x, y) dari arah a ke arah b (derajat, berlawanan jarum jam) dan tulisannya
  const busur = (x, y, r, a, b, t = '', jarak = 14, ukuran = 14) => { const p = (q, s) => `${r1(x + s * Math.cos(rad(q)))} ${r1(y - s * Math.sin(rad(q)))}`, m = (a + b) / 2, l = r + jarak; return `<path d="M${r1(x)} ${r1(y)}L${p(a, r)}A${r} ${r} 0 ${Math.abs(b - a) > 180 ? 1 : 0} ${b > a ? 0 : 1} ${p(b, r)}Z" fill="${U}" fill-opacity=".24" stroke="${U}" stroke-width="2.2"/>` + (t ? teks(x + l * Math.cos(rad(m)), y - l * Math.sin(rad(m)) + 5, t, U, 'middle', ukuran) : ''); };
  // tanda siku-siku di (x, y) ke arah satuan (ux, uy) dan (vx, vy)
  const siku = (x, y, ux, uy, vx, vy, s = 12) => `<path d="M${r1(x + ux * s)} ${r1(y + uy * s)}l${r1(vx * s)} ${r1(vy * s)}L${r1(x + vx * s)} ${r1(y + vy * s)}" fill="none" stroke="${INK}" stroke-width="1.8"/>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, daftar, tengah) => { const d = el(`<div class="deret"${tengah ? ' style="justify-content:center"' : ''}></div>`); isi.appendChild(d); return daftar.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  const sama = (a, b, t = 1e-6) => Math.abs(a - b) < t;

  /* ---------- 1. pindah sudut, pindah nama ---------- */
  buat('pindah-sudut', isi => {
    let n = -1; const pilih = segmen(isi, 'Pilih sudut', ['Sudut di pasir', 'Sudut di puncak'], i => { n = i; segar(); }), s = bidang(isi, 210, 'Perosotan dari samping: tangganya tegak, pasirnya mendatar, dan papan luncurnya miring'), [, atas] = lapis(s, gambar('perosotan-samping', 0, 0, 360, 210)), kata = kabar(isi); s.style.marginTop = '12px';
    const A = [96, 40], B = [96, 180], C = [312, 180], miring = der(Math.atan2(140, 216));
    function segar(){
      let o = garisTepi(...A, ...C, n < 0 ? SAMAR : D) + garisTepi(...A, ...B, n < 0 ? SAMAR : n ? H : J) + garisTepi(...B, ...C, n < 0 ? SAMAR : n ? J : H) + siku(...B, 1, 0, 0, -1);
      if(n === 0) o += busur(...C, 40, 180, 180 - miring, 'θ'); if(n === 1) o += busur(...A, 36, -90, -miring, 'θ');
      if(n >= 0) o += teks(218, 92, 'miring', D, 'start', 16) + teks(86, 116, n ? 'samping' : 'depan', n ? H : J, 'end', 16) + teks(204, 201, n ? 'depan' : 'samping', n ? J : H, 'middle', 16);
      atas.innerHTML = o; kata(n < 0 ? 'Pilih satu sudut dulu.' : n ? 'Dilihat dari puncak, pasirnya di <b>depan</b> dan tangganya di <b>samping</b>.' : 'Dilihat dari pasir, tangganya di <b>depan</b> dan pasirnya di <b>samping</b>.'); lapor(isi, {n});
    }
    segar();
  });
  misi('pindah-sudut', {depan: k => k.n === 0, samping: k => k.n === 1});

  /* ---------- 1b. menamai sisi pada segitiga yang diputar ---------- */
  buat('nama-sisi', isi => {
    // [putaran, alas, tegak, sudut di ujung alas (0) atau di ujung sisi tegak (1), sisi yang ditanya: 0 alas, 1 tegak, 2 miring]
    const S = [[0, 150, 100, 0, 1], [0, 110, 130, 1, 1], [180, 150, 90, 0, 0], [118, 130, 100, 1, 0], [-32, 150, 95, 0, 2], [232, 120, 100, 0, 1]], NAMA = ['Depan', 'Samping', 'Miring'];
    let i = 0, salah = 0, jadi = false; const nomor = el('<p style="text-align:center;font-size:14px;color:var(--muted);margin:0 0 4px"></p>'); isi.appendChild(nomor); const s = bidang(isi, 210, 'Segitiga siku-siku dengan sudut theta. Satu sisinya ditebalkan.'), T = deret(isi, NAMA.map((t, k) => [t, () => jawab(k)]), true), kata = kabar(isi), [lagi] = deret(isi, [['Berikutnya', () => { if(i === S.length - 1){ i = 0; salah = 0; }else i++; jadi = false; segar(); }]]);
    const kunci = ([, , , q, t]) => t === 2 ? 2 : (t === 1) === (q === 0) ? 0 : 1;
    function jawab(k){ if(jadi) return; const b = kunci(S[i]); if(k === b){ jadi = true; kata(['Benar. Sisi itu tidak menyentuh θ.', 'Benar. Sisi itu menempel pada θ, dan bukan sisi miring.', 'Benar. Sisi itu di seberang sudut siku-siku.'][b], 'ok'); Alat.tampil(lagi.parentNode, true); lagi.textContent = i === S.length - 1 ? 'Ulangi dari awal' : 'Berikutnya'; }else{ salah++; kata('Belum tepat. Cari dulu sisi miringnya, lalu lihat apakah sisi tebal itu menyentuh θ.', 'no'); } lapor(isi, {habis: jadi && i === S.length - 1, salah}); }
    function segar(){
      const [q, a, t, di, tanya] = S[i], c = Math.cos(rad(q)), z = Math.sin(rad(q)), p = (x, y) => { const u = x - a / 3, v = y - t / 3; return [180 + u * c - v * z, 105 - (u * z + v * c)]; }, P = p(0, 0), A = p(a, 0), T_ = p(0, t), sisi = [[P, A], [P, T_], [A, T_]], m = der(Math.atan2(t, a));
      let o = `<path d="M${P.map(r1)}L${A.map(r1)}L${T_.map(r1)}Z" fill="${D}" fill-opacity=".08"/>`; sisi.forEach(([u, v], k) => { if(k !== tanya) o += garis(...u, ...v, SAMAR, 3); }); o += siku(...P, c, -z, -z, -c) + (di ? busur(...T_, 30, q - 90, q - 90 + 90 - m, 'θ') : busur(...A, 30, q + 180 - m, q + 180, 'θ')) + garis(...sisi[tanya][0], ...sisi[tanya][1], INK, 7);
      s.innerHTML = o; nomor.textContent = `Segitiga ${i + 1} dari ${S.length}`; kata('Apa nama sisi yang tebal, dilihat dari θ?'); Alat.tampil(lagi.parentNode, false);
    }
    segar();
  });
  misi('nama-sisi', {habis: k => k.habis, bersih: k => k.habis && !k.salah});

  /* ---------- 2. pohon dan bayangannya; 1 m = 28 satuan, tanahnya di y = 204 ---------- */
  buat('bayangan', isi => {
    const TINGGI = [1.5, 3, 4.5], lihat = {}; let n = 1; const pilih = segmen(isi, 'Pilih tinggi pohon', TINGGI.map(t => desimal(t) + ' m'), i => { n = i; segar(); }), s = bidang(isi, 240, 'Pohon di lapangan dan bayangannya. Panjang bayangan bergantung pada sudut sinar Matahari.'), [, atas] = lapis(s, gambar('lapangan', 0, 0, 360, 240)); s.style.marginTop = '12px'; const k = kendali(isi), g = geser(k, 'Sudut sinar Matahari (θ)', [30, 65, 1, 35], v => v + '°', segar), angka = hasil(isi, ['Tinggi pohon', 'Panjang bayangan', 'Tinggi : bayangan']);
    function segar(){
      const t = TINGGI[n], q = g.v, b = t / Math.tan(rad(q)), M = 28, x = 74, y = 204, X = x + b * M, Y = y - t * M, w = 120 * t * M / 130, h = 140 * t * M / 130; (lihat[q] = lihat[q] || new Set()).add(n);
      atas.innerHTML = `<ellipse cx="${r1((x + X) / 2)}" cy="${y + 3}" rx="${r1((X - x) / 2)}" ry="4.5" fill="#23421c" fill-opacity=".55"/>` + gambar('pohon', x - w / 2, y - h * 136 / 140, w, h) + garisTepi(X, y, x, Y, '#f0a500', 3, 'stroke-dasharray="7 6"') + garisTepi(x, y, x, Y, J) + garisTepi(x, y, X, y, H) + busur(X, y, Math.min(28, b * M * .6), 180 - q, 180, b * M > 50 ? 'θ' : '', 13) + teks(x - 8, (y + Y) / 2 + 5, desimal(t) + ' m', J, 'end') + teks((x + X) / 2, y + 25, desimal(b) + ' m', H);
      angka(desimal(t) + ' m', desimal(b) + ' m', desimal(t / b, 3)); lapor(isi, {q, n, banyak: lihat[q].size});
    }
    pilih(1); segar();
  });
  misi('bayangan', {tiga: k => k.banyak === 3, satu: k => k.q === 45});

  /* ---------- 2b. sin, cos, dan tan dari satu segitiga; satu satuan panjang = 21 satuan gambar ---------- */
  buat('segitiga', isi => {
    const s = bidang(isi, 250, 'Segitiga siku-siku yang sudut dan ukurannya bisa diubah'), k = kendali(isi), a = geser(k, 'Sudut θ', [10, 80, 1, 40], v => v + '°', segar), b = geser(k, 'Panjang sisi miring', [4, 10, 1, 8], v => v, segar), angka = hasil(isi, ['sin θ = depan : miring', 'cos θ = samping : miring', 'tan θ = depan : samping']), lihat = {};
    function segar(){
      const q = a.v, m = b.v, d = m * Math.sin(rad(q)), p = m * Math.cos(rad(q)), M = 21, x = 60 + (10 - m) * 4, y = 224, X = x + p * M, Y = y - d * M; (lihat[q] = lihat[q] || new Set()).add(m);
      s.innerHTML = `<path d="M${r1(x)} ${y}H${r1(X)}V${r1(Y)}Z" fill="${D}" fill-opacity=".09"/>` + garis(x, y, X, Y, D, 5) + garis(X, y, X, Y, J, 5) + garis(x, y, X, y, H, 5) + siku(X, y, -1, 0, 0, -1) + busur(x, y, Math.min(34, p * M * .7), 0, q, q < 20 ? '' : 'θ', 13, 16) + teks((x + X) / 2 - 10, (y + Y) / 2 - 8, 'miring ' + m, D, 'end') + teks(X + 9, (y + Y) / 2 + 5, 'depan ' + desimal(d), J, 'start') + teks((x + X) / 2, y + 20, 'samping ' + desimal(p), H);
      angka(desimal(d / m, 3), desimal(p / m, 3), desimal(d / p, 3)); lapor(isi, {q, banyak: lihat[q].size});
    }
    segar();
  });
  misi('segitiga', {tetap: k => k.banyak >= 3, setengah: k => k.q === 30, kembar: k => k.q === 45});

  /* ---------- 3. papan ke bak truk setinggi 1 m; 1 m = 60 satuan, tepi baknya di (262, 120) ---------- */
  buat('papan', isi => {
    const s = bidang(isi, 210, 'Papan kayu dari tanah ke bak truk yang tingginya satu meter'), [, atas] = lapis(s, gambar('truk-samping', 0, 0, 360, 210)), k = kendali(isi), g = geser(k, 'Sudut papan (θ)', [15, 75, 1, 25], v => v + '°', segar), angka = hasil(isi, ['Panjang papan (csc θ)', 'Jarak mendatar (cot θ)', 'sin θ']);
    function segar(){
      const q = g.v, L = 1 / Math.sin(rad(q)), c = 1 / Math.tan(rad(q)), x = 262, X = x - 60 * c;
      atas.innerHTML = `<g transform="translate(${r1(X)} 180) rotate(${-q})"><svg y="-3" width="${r1(L * 60)}" height="9" viewBox="0 0 ${r1(L * 60)} 9">${gambar('papan', 0, -1.5, 360, 12)}</svg></g>` + garisTepi(x, 180, x, 120, J) + garisTepi(X, 180, x, 180, H) + garis(X, 180, x, 120, D, 3, 'stroke-dasharray="1 7"') + busur(X, 180, q > 50 ? 22 : 34, 0, q, 'θ', 12) + teks(x + 4, 160, '1 m', J, 'start') + teks((X + x) / 2 - 8, 140 - (q > 50 ? 0 : 6), desimal(L) + ' m', D, 'end', 15) + teks((X + x) / 2, 202, desimal(c) + ' m', H);
      angka(desimal(L) + ' m', desimal(c) + ' m', desimal(1 / L, 3)); lapor(isi, {q, L});
    }
    segar();
  });
  misi('papan', {dua: k => sama(k.L, 2), landai: k => k.L > 3.5, sama: k => k.q === 45});

  /* ---------- 4. membelah persegi dan segitiga sama sisi ---------- */
  buat('belah', isi => {
    let n = 0, belah = false, sudut = 0; const pilih = segmen(isi, 'Pilih bangun', ['Persegi', 'Segitiga sama sisi'], i => { n = i; belah = false; segar(); }), s = bidang(isi, 220, 'Bangun yang dibelah menjadi dua segitiga siku-siku'); s.style.marginTop = '12px'; const [b] = deret(isi, [['Belah dua', () => { belah = !belah; segar(); }]]), kotak = el('<div></div>'), kata = kabar(isi); isi.insertBefore(kotak, isi.lastChild);
    const isian = 'fill-opacity=".12" stroke-linejoin="round"';
    function segar(){
      let o = '';
      if(n === 0){ const x = 110, y = 184, a = 140, g = belah ? 26 : 0; o = `<path d="M${x - g} ${y + g / 3}h${a}L${x - g} ${y - a + g / 3}Z" fill="${D}" ${isian} stroke="${INK}" stroke-width="2.4"/><path d="M${x + a + g} ${y - a - g / 3}h${-a}L${x + a + g} ${y - g / 3}Z" fill="${SAMAR}" ${isian} stroke="${SAMAR}" stroke-width="1.6"/>`;
        const X = x - g, Y = y + g / 3; if(!belah) o += teks(x + a / 2, y + 20, '1', INK, 'middle', 16) + teks(x - 12, y - a / 2 + 5, '1', INK, 'end', 16);
        else o += garis(X, Y - a, X + a, Y, D, 5) + garis(X, Y, X, Y - a, J, 5) + garis(X, Y, X + a, Y, H, 5) + siku(X, Y, 1, 0, 0, -1) + busur(X + a, Y, 32, 135, 180, '45°', 18) + teks(X + a / 2 - 6, Y - a / 2 - 12 + 34, '√2', D, 'end', 17) + teks(X - 10, Y - a / 2 + 5, '1', J, 'end', 17) + teks(X + a / 2, Y + 21, '1', H, 'middle', 17); }
      else{ const a = 180, h = a * Math.sqrt(3) / 2, x = 180, y = 190, g = belah ? 24 : 0; o = `<path d="M${x - a / 2 - g} ${y}H${x - g}V${r1(y - h)}Z" fill="${D}" ${isian} stroke="${INK}" stroke-width="2.4"/><path d="M${x + a / 2 + g} ${y}H${x + g}V${r1(y - h)}Z" fill="${SAMAR}" ${isian} stroke="${SAMAR}" stroke-width="1.6"/>`;
        const X = x - g; if(!belah) o += teks(x - a / 4 - 10, y - h / 2, '2', INK, 'end', 16) + teks(x + a / 4 + 10, y - h / 2, '2', INK, 'start', 16) + teks(x, y + 20, '2', INK, 'middle', 16);
        else o += garis(X - a / 2, y, X, y - h, D, 5) + garis(X, y, X, y - h, J, 5) + garis(X - a / 2, y, X, y, H, 5) + siku(X, y, -1, 0, 0, -1) + busur(X - a / 2, y, 28, 0, 60, '60°', 18) + busur(X, y - h, 38, 240, 270, '30°', 17) + teks(X - a / 4 - 12, y - h / 2 - 2, '2', D, 'end', 17) + teks(X + 10, y - h / 2 + 12, '√3', J, 'start', 17) + teks(X - a / 4, y + 21, '1', H, 'middle', 17); }
      s.innerHTML = o; b.textContent = belah ? 'Satukan lagi' : 'Belah dua';
      const baris = n ? [['30°', '1/2', '√3/2', '1/√3'], ['60°', '√3/2', '1/2', '√3']] : [['45°', '1/√2', '1/√2', '1']];
      kotak.innerHTML = belah ? `<div class="angka">${baris.map(q => `<div>Sudut ${q[0]}<b>sin ${q[1]}</b><b>cos ${q[2]}</b><b>tan ${q[3]}</b></div>`).join('')}</div>` : '';
      kata(!belah ? 'Belah bangunnya, lalu cari panjang sisi yang baru dengan Pythagoras.' : n ? 'Tingginya √(2² − 1²) = <b>√3</b>. Warna sisinya dilihat dari sudut 60°.' : 'Diagonalnya √(1² + 1²) = <b>√2</b>.'); lapor(isi, {n, belah});
    }
    pilih(0); segar();
  });
  misi('belah', {persegi: k => k.n === 0 && k.belah, segitiga: k => k.n === 1 && k.belah});

  /* ---------- 4b. mengisi tabel sudut istimewa ---------- */
  buat('istimewa', isi => {
    const P = ['½', '½√2', '½√3', '⅓√3', '1', '√3'], K = {sin: [0, 1, 2], cos: [2, 1, 0], tan: [3, 4, 5]}, Q = [30, 45, 60], URUT = [['sin', 1], ['cos', 0], ['tan', 2], ['sin', 0], ['cos', 1], ['tan', 0], ['cos', 2], ['sin', 2], ['tan', 1]];
    let i = 0, salah = 0; const isiTabel = {}, wadah = el('<div></div>'); isi.appendChild(wadah); const judul = el('<p style="font:800 24px var(--display);text-align:center;margin:12px 0 0"></p>'); isi.appendChild(judul); const tb = deret(isi, P.map((t, k) => [t, () => jawab(k)]), true), kata = kabar(isi), [ulang] = deret(isi, [['Ulangi', () => { i = salah = 0; for(const x in isiTabel) delete isiTabel[x]; segar(); kata('Isi satu per satu.'); }]]);
    function jawab(k){ if(i >= URUT.length) return; const [f, j] = URUT[i]; if(K[f][j] === k){ isiTabel[f + j] = P[k]; i++; kata(i === URUT.length ? `Tabelnya lengkap${salah ? `, dengan ${salah} kali salah` : ' tanpa salah'}.` : `Benar, ${f} ${Q[j]}° = <b>${P[k]}</b>.`, 'ok'); }else{ salah++; kata(`Belum tepat. Bayangkan segitiga ${j === 1 ? '1, 1, √2' : '1, √3, 2'}, lalu cari sisi untuk ${f} ${Q[j]}°.`, 'no'); } segar(); lapor(isi, {habis: i === URUT.length, salah}); }
    function segar(){
      const kini = URUT[i] ? URUT[i][0] + URUT[i][1] : ''; wadah.innerHTML = `<table style="width:100%;border-collapse:separate;border-spacing:6px;table-layout:fixed;text-align:center;font-weight:700;font-size:17px;margin:0"><tr><td></td>${Q.map(q => `<th scope="col" style="padding:6px 0">${q}°</th>`).join('')}</tr>${Object.keys(K).map(f => `<tr><th scope="row">${f}</th>${Q.map((q, j) => `<td style="padding:10px 0;border-radius:10px;background:var(--surface-2);${kini === f + j ? `outline:2.5px solid ${D}` : ''}">${isiTabel[f + j] || (kini === f + j ? '?' : '&nbsp;')}</td>`).join('')}</tr>`).join('')}</table>`;
      judul.textContent = URUT[i] ? `${URUT[i][0]} ${Q[URUT[i][1]]}° = ?` : 'Selesai'; tb.forEach(b => { b.disabled = !URUT[i]; }); Alat.tampil(ulang.parentNode, !URUT[i]);
    }
    segar(); kata('Isi satu per satu. Bayangkan segitiganya, jangan menebak.');
  });
  misi('istimewa', {habis: k => k.habis, bersih: k => k.habis && !k.salah});

  /* ---------- 5. layang-layang; 1 m = 3 satuan, tanahnya di y = 204 ---------- */
  buat('terbang', isi => {
    const s = bidang(isi, 240, 'Layang-layang di udara, ditahan benang dari tanah'), [, atas] = lapis(s, gambar('lapangan', 0, 0, 360, 240)), k = kendali(isi), p = geser(k, 'Panjang benang', [20, 60, 5, 45], v => v + ' m', segar), g = geser(k, 'Sudut benang', [15, 75, 1, 40], v => v + '°', segar), angka = hasil(isi, ['Tinggi = benang × sin', 'Jarak mendatar = benang × cos']);
    function segar(){
      const L = p.v, q = g.v, t = L * Math.sin(rad(q)), d = L * Math.cos(rad(q)), x = 62, y = 204, X = x + 3 * d, Y = y - 3 * t;
      atas.innerHTML = garisTepi(X, y, X, Y, J, 3, 'stroke-dasharray="6 6"') + garisTepi(x, y, X, y, H) + garisTepi(x, y, X, Y, D, 2.4) + gambar('layang', X - 14, Y - 17, 28, 35, `transform="rotate(${r1(25 - q / 4)} ${r1(X)} ${r1(Y)})"`) + busur(x, y, 26, 0, q, q + '°', 17) + teks(X + 9, (y + Y) / 2 + 8, desimal(t, 1) + ' m', J, 'start') + teks((x + X) / 2, y + 24, desimal(d, 1) + ' m', H) + teks((x + X) / 2 - 12, (y + Y) / 2 - 6, L + ' m', D, 'end');
      angka(desimal(t, 1) + ' m', desimal(d, 1) + ' m'); lapor(isi, {t, d});
    }
    segar();
  });
  misi('terbang', {tinggi: k => k.t > 55, dekat: k => sama(k.d, 20, .05), rendah: k => sama(k.t, 20, .05)});

  /* ---------- 5b. tangga 5 m; 1 m = 36 satuan, dindingnya di x = 250, tanahnya di y = 228 ---------- */
  buat('tangga', isi => {
    const s = bidang(isi, 250, 'Tangga lima meter bersandar di dinding rumah'), [, atas] = lapis(s, gambar('dinding', 0, 0, 360, 250)), k = kendali(isi), g = geser(k, 'Jarak kaki tangga ke dinding', [.5, 4.5, .1, 3.6], v => tulis(v, 1) + ' m', segar), angka = hasil(isi, ['Tinggi yang dicapai', 'cos θ = jarak : 5', 'Sudut θ']), kata = kabar(isi);
    function segar(){
      const d = g.v, t = Math.sqrt(25 - d * d), q = der(Math.acos(d / 5)), x = 250 - 36 * d, y = 228, Y = y - 36 * t, bulatkan = Math.round(q);
      atas.innerHTML = `<g transform="translate(${r1(x)} ${y}) rotate(${r1(-q)})">${gambar('tangga', -10, -12, 200, 24)}</g>` + garisTepi(250, y, 250, Y, J) + garisTepi(x, y, 250, y, H) + busur(x, y, 32, 0, q, bulatkan + '°', 18) + teks(x + 36 * d / 2 - 22, (y + Y) / 2 - 14, '5 m', D, 'end', 15) + teks(260, (y + Y) / 2 + 5, desimal(t, 1) + ' m', J, 'start') + teks((x + 250) / 2, y + 19, tulis(d, 1) + ' m', H);
      kata(bulatkan === 75 ? 'Sudutnya <b>75°</b>, kemiringan yang dianjurkan.' : q > 75 ? 'Terlalu tegak. Tangganya mudah terjungkal ke belakang.' : 'Terlalu landai. Kakinya mudah tergelincir.', bulatkan === 75 ? 'ok' : ''); angka(desimal(t, 1) + ' m', desimal(d / 5, 2), bulatkan + '°'); lapor(isi, {d, q: bulatkan, t});
    }
    segar();
  });
  misi('tangga', {aman: k => k.q === 75, empat: k => sama(k.t, 4, .02)});

  /* ---------- 6. tebing 60 m dan perahu; 1 m = 2 satuan, puncaknya (52, 72), lautnya di y = 192 ---------- */
  buat('tebing', isi => {
    const s = bidang(isi, 240, 'Pengamat di puncak tebing 60 meter memandang perahu di laut'), [, atas] = lapis(s, gambar('tebing-samping', 0, 0, 360, 240)), k = kendali(isi), g = geser(k, 'Jarak perahu dari kaki tebing', [15, 140, 1, 80], v => v + ' m', segar), angka = hasil(isi, ['Sudut depresi', 'Sudut elevasi', 'tan = 60 : jarak']);
    function segar(){
      const d = g.v, q = der(Math.atan(60 / d)), x = 52, y = 72, X = x + 2 * d, Y = 192;
      atas.innerHTML = gambar('perahu', X - 22, Y - 31, 44, 40) + garisTepi(x, y, 350, y, INK, 2, 'stroke-dasharray="6 6"') + garisTepi(x, Y, X, Y, H, 3) + garisTepi(x, y, x, Y, J) + garisTepi(x, y, X, Y, D, 3) + busur(x, y, 40, 0, -q, tulis(q, 1) + '°', 26) + (d > 34 ? busur(X, Y, 30, 180 - q, 180, tulis(q, 1) + '°', 24) : busur(X, Y, 22, 180 - q, 180)) + teks(x - 8, 138, '60 m', J, 'end') + teks((x + X) / 2, Y + 24, d + ' m', H) + teks(342, y - 9, 'garis mendatar', INK, 'end', 13);
      angka(tulis(q, 1) + '°', tulis(q, 1) + '°', desimal(60 / d, 3)); lapor(isi, {d, q});
    }
    segar();
  });
  misi('tebing', {curam: k => k.q > 70, sama: k => k.d === 60, tigapuluh: k => k.d === 104});

  /* ---------- 7. lebar sungai 30 m; pohonnya tepat di seberang A = (52, 152) ---------- */
  buat('sungai', isi => {
    const U_ = 100 / 30, s = bidang(isi, 220, 'Sungai dari atas. Pohon di seberang tepat berhadapan dengan titik A, dan kamu berjalan menyusuri tepi ke titik C.'), [, atas] = lapis(s, gambar('sungai-atas', 0, 0, 360, 220)), k = kendali(isi), g = geser(k, 'Berjalan dari A sejauh', [15, 85, 1, 70], v => v + ' m', segar), catat = [], tabel = el('<div></div>'); deret(isi, [['Ukur dari sini', () => { const d = g.v; if(!catat.includes(d)){ catat.push(d); if(catat.length > 4) catat.shift(); } banyak.add(d); segar(); }]]); isi.appendChild(tabel); const banyak = new Set();
    function segar(){
      const d = g.v, q = der(Math.atan(30 / d)), x = 52, y = 152, X = x + d * U_, baris = v => { const a = der(Math.atan(30 / v)); return `<tr><td>${v} m</td><td>${tulis(a, 1)}°</td><td>${desimal(Math.tan(rad(+a.toFixed(1))), 3)}</td><td><b>${desimal(v * Math.tan(rad(+a.toFixed(1))), 1)} m</b></td></tr>`; };
      atas.innerHTML = garisTepi(x, y, x, 52, J, 3.4, 'stroke-dasharray="7 6"') + garisTepi(x, y, X, y, H) + garisTepi(X, y, x, 52, D, 3) + siku(x, y, 1, 0, 0, -1) + busur(X, y, Math.min(32, d * U_ * .5), 180 - q, 180, d < 22 ? '' : tulis(q, 1) + '°', 25) + bulat(x, y, INK) + bulat(X, y, INK) + bulat(x, 52, INK) + teks(x - 11, y + 18, 'A', INK, 'middle', 15) + teks(X + 4, y + 23, 'C', INK, 'middle', 15) + teks(x + 14, 46, 'B', INK, 'middle', 15) + teks(x + 10, 98, '?', J, 'start', 18) + teks((x + X) / 2, y + 23, d + ' m', H);
      tabel.innerHTML = catat.length ? `<table style="width:100%;font-size:15px;margin:14px 0 0;font-variant-numeric:tabular-nums"><thead><tr><th>Jalan</th><th>Sudut</th><th>tan</th><th>Jalan × tan</th></tr></thead><tbody>${catat.map(baris).join('')}</tbody></table>` : ''; lapor(isi, {ukur: catat[catat.length - 1], banyak: banyak.size});
    }
    segar();
  });
  misi('sungai', {empatlima: k => k.ukur === 30, tiga: k => k.banyak >= 3});

  /* ---------- 7b. tinggi tugu 52 m dari dua tempat; 1 m = 2,8 satuan, tanahnya di y = 204 ---------- */
  buat('dua-titik', isi => {
    const T = 52, M = 2.8, s = bidang(isi, 240, 'Tugu yang puncaknya dilihat dari dua tempat berbeda'), h = T * M, [, atas] = lapis(s, gambar('lapangan', 0, 0, 360, 240) + gambar('tugu', 314 - 45 * h / 200, 204 - 205 * h / 200, 90 * h / 200, 210 * h / 200)), k = kendali(isi), a = geser(k, 'Titik jauh (P) ke tugu', [70, 104, 1, 100], v => v + ' m', segar), b = geser(k, 'Titik dekat (Q) ke tugu', [20, 56, 1, 46], v => v + ' m', segar), angka = hasil(isi, ['Sudut di P', 'Sudut di Q', 'Jarak P ke Q']), kata = kabar(isi);
    function segar(){
      const p = a.v, q = b.v, u = der(Math.atan(T / p)), v = der(Math.atan(T / q)), x = 314, y = 204, P = x - p * M, Q = x - q * M, Y = y - h;
      atas.innerHTML = garisTepi(P, y, x, Y, D, 2.8) + garisTepi(Q, y, x, Y, D, 2.8) + garisTepi(P, y, Q, y, H) + busur(P, y, 26, 0, u, tulis(u, 0) + '°', 18) + busur(Q, y, 24, 0, v, tulis(v, 0) + '°', 17) + bulat(P, y, INK) + bulat(Q, y, INK) + teks(P, y + 23, 'P', INK, 'middle', 15) + teks(Q, y + 23, 'Q', INK, 'middle', 15) + teks((P + Q) / 2, y + 23, p - q + ' m', H);
      angka(tulis(u, 0) + '°', tulis(v, 0) + '°', p - q + ' m'); const istimewa = p === 90 && (q === 30 || q === 52);
      kata(p === 90 && q === 30 ? 'Sudutnya 30° dan 60°. Segitiga di antara P, Q, dan puncak sama kaki, jadi jarak Q ke puncak juga 60 m.' : p === 90 && q === 52 ? 'Sudutnya 30° dan 45°. Di Q, jarak ke tugu sama dengan tingginya.' : 'Makin dekat, sudutnya makin besar. Tinggi tugunya tetap.', istimewa ? 'ok' : ''); lapor(isi, {p, q});
    }
    segar();
  });
  misi('dua-titik', {enampuluh: k => k.p === 90 && k.q === 30, empatlima: k => k.p === 90 && k.q === 52});

  /* ---------- 8. klinometer: mata setinggi 1,5 m di (62, …), tanahnya di y = 204 ---------- */
  buat('klinometer', isi => {
    const S = [['Pohon', 12, 40, 15, 'pohon', 60, 136, 6, 120, 140], ['Tugu', 20, 55, 6, 'tugu', 45, 205, 5, 90, 210], ['Gedung', 25, 35, 8.6, 'gedung', 55, 165, 5, 110, 170]]; let n = 0;
    const pilih = segmen(isi, 'Pilih benda', S.map(q => q[0]), i => { n = i; g.v = 10; segar(); }), s = bidang(isi, 240, 'Kamu membidik puncak benda lewat sedotan klinometer'), [, atas] = lapis(s, gambar('lapangan', 0, 0, 360, 240)); s.style.marginTop = '12px'; const s2 = bidang(isi, 196, 'Klinometer yang dimiringkan. Benangnya tetap tegak dan menunjuk satu angka di busur.'), k = kendali(isi), g = geser(k, 'Miringkan klinometer', [0, 70, 1, 10], v => v + '°', segar), kata = kabar(isi); s2.style.marginTop = '10px';
    function segar(){
      const [nama, d, e, M, berkas, px, py, puncak, W, T] = S[n], q = g.v, t = 1.5 + d * Math.tan(rad(e)), x = 62, y = 204, my = y - 1.5 * M, X = x + d * M, z = t * M / (py - puncak), pas = q === e, R = Math.min((348 - x) / Math.cos(rad(q)), (my - 8) / Math.sin(rad(q) + 1e-9)), a = 1.5 * M / 51;
      atas.innerHTML = gambar(berkas, X - px * z, y - py * z, W * z, T * z) + gambar('anak', x - 26 * a, y - 59 * a, 40 * a, 60 * a) + garisTepi(x, my, X, my, H, 2.6, 'stroke-dasharray="6 6"') + garisTepi(x, my, x + R * Math.cos(rad(q)), my - R * Math.sin(rad(q)), pas ? D : SAMAR, 2.8) + busur(x, my, 34, 0, q, q > 8 ? q + '°' : '', 18) + teks((x + X) / 2, y + 25, d + ' m', H) + (pas ? bulat(X, y - t * M, D, 6) : '');
      const putar = [30, 60, 90, 120, 150].map(v => { const u = rad(180 - v), w = 38; return `<text transform="translate(${r1(140 + w * Math.cos(u))} ${r1(82 + w * Math.sin(u))}) rotate(${q})" text-anchor="middle" y="4.5" font-size="13" font-weight="700" fill="#2b3550">${v}</text>`; }).join('');
      s2.innerHTML = `<g transform="rotate(${-q} 140 82)">${gambar('klinometer-alat', 140 - 85, 82 - 85, 170, 170)}${putar}</g>` + garis(140, 82, 140, 172, '#ffffff', 4) + garis(140, 82, 140, 172, '#7a2cc4', 2.2) + `<circle cx="140" cy="178" r="7" fill="#d8b04a" stroke="#8d6f22" stroke-width="1.6"/>` + teks(300, 88, 'Benang di', SAMAR, 'middle', 13) + teks(300, 110, 90 - q + '°', U, 'middle', 20);
      kata(pas ? `Tepat di puncak. Benangnya di ${90 - q}°, jadi sudut elevasinya 90° − ${90 - q}° = <b>${q}°</b>.<br>Tinggi = ${d} × tan ${q}° + 1,5 ≈ <b>${desimal(t, 1)} m</b>` : `Sedotannya mengarah ke ${q < e ? 'bawah' : 'atas'} puncak. ${q < e ? 'Naikkan' : 'Turunkan'} lagi.`, pas ? 'ok' : ''); lapor(isi, {n, pas});
    }
    pilih(0); segar();
  });
  misi('klinometer', {pohon: k => k.n === 0 && k.pas, tugu: k => k.n === 1 && k.pas, gedung: k => k.n === 2 && k.pas});

  /* ---------- 9. kincir berjari-jari 1 satuan; pusatnya (112, 122), jari-jari 90 ---------- */
  buat('kincir', isi => {
    const X0 = 112, Y0 = 122, R = 90, s = bidang(isi, 252, 'Kincir ria di bidang koordinat, dan grafik ketinggian kabinnya'), k = kendali(isi), g = geser(k, 'Sudut putar (θ)', [0, 360, 15, 45], v => v + '°', segar), angka = hasil(isi, ['cos θ (mendatar)', 'sin θ (tegak)', 'tan θ']), kata = kabar(isi);
    const kabin = (x, y, i, z = .62) => `<svg x="${r1(x - 18 * z)}" y="${r1(y - 4 * z)}" width="${r1(36 * z)}" height="${r1(36 * z)}" viewBox="${i * 36} 0 36 36"><image href="${GAMBAR}kabin.webp" width="72" height="36"/></svg>`, GX = v => 236 + v / 360 * 112;
    s.innerHTML = `<g class="roda">${gambar('roda', X0 - 100, Y0 - 100, 200, 200)}</g><g></g>`; const [roda, atas] = s.children;
    function segar(){
      const t = g.v, c = Math.cos(rad(t)), n = Math.sin(rad(t)), x = X0 + R * c, y = Y0 - R * n, nol = v => Math.abs(v) < 1e-9 ? 0 : v; roda.setAttribute('transform', `rotate(${-t} ${X0} ${Y0})`); let o = '';
      for(let i = 1; i < 12; i++) o += kabin(X0 + R * Math.cos(rad(t + 30 * i)), Y0 - R * Math.sin(rad(t + 30 * i)), 1);
      o += `<path d="M6 ${Y0}H218M${X0} 14V240" stroke="${INK}" stroke-width="1.6"/>` + (t ? busur(X0, Y0, 24, 0, Math.min(t, 359.9), '') : '') + garisTepi(X0, Y0, x, Y0, H) + garisTepi(x, Y0, x, y, J) + garisTepi(X0, Y0, x, y, D, 3) + kabin(x, y, 0, .8);
      let d = ''; for(let v = 0; v <= t; v += 5) d += (v ? 'L' : 'M') + r1(GX(v)) + ' ' + r1(Y0 - R * Math.sin(rad(v)));
      let u = ''; for(let v = 0; v <= 360; v += 5) u += (v ? 'L' : 'M') + r1(GX(v)) + ' ' + r1(Y0 - R * Math.sin(rad(v)));
      o += `<path d="M232 ${Y0}H352M236 28V218" stroke="${INK}" stroke-width="1.6"/><path d="M236 ${Y0 - R}H350M236 ${Y0 + R}H350" stroke="var(--line-2)" stroke-dasharray="4 4"/><path d="${u}" fill="none" stroke="${SAMAR}" stroke-opacity=".45" stroke-width="2" stroke-dasharray="3 5"/><path d="${d}" fill="none" stroke="${J}" stroke-width="3.4" stroke-linecap="round"/>` + garis(x, y, GX(t), y, J, 1.4, 'stroke-dasharray="3 5" stroke-opacity=".7"') + bulat(GX(t), y, J, 6.5) + teks(232, Y0 - R + 5, '1', SAMAR, 'end', 13) + teks(232, Y0 + R + 5, '−1', SAMAR, 'end', 13) + teks(GX(180), Y0 + 17, '180°', SAMAR, 'middle', 13) + teks(357, Y0 + 17, '360°', SAMAR, 'end', 13) + teks(292, 246, 'tinggi = sin θ', J, 'middle', 13);
      atas.innerHTML = o; const kw = t % 90 ? Math.floor(t / 90) + 1 : 0; angka(desimal(nol(c), 3), desimal(nol(n), 3), nol(c) === 0 ? 'tidak ada' : desimal(nol(n) / c, 3)); kata(kw ? `Kuadran ${['I', 'II', 'III', 'IV'][kw - 1]}: cos ${c > 0 ? 'positif' : 'negatif'}, sin ${n > 0 ? 'positif' : 'negatif'}.` : `Tepat di sumbu ${t % 180 ? 'y' : 'x'}: titiknya (${tulis(Math.round(c))}, ${tulis(Math.round(n))}).`); lapor(isi, {t});
    }
    segar();
  });
  { const S = new Set(); misi('kincir', {puncak: k => k.t === 90, kembar: k => { S.add(k.t); return S.has(30) && S.has(150); }, negatif: k => k.t > 180 && k.t < 270}); }

  /* ---------- 10. sin² + cos² = 1 ---------- */
  buat('identitas', isi => {
    const s = bidang(isi, 226, 'Segitiga di lingkaran satuan, dan batang yang menunjukkan jumlah sin kuadrat dan cos kuadrat'), k = kendali(isi), g = geser(k, 'Sudut θ', [5, 85, 1, 35], v => v + '°', segar), angka = hasil(isi, ['sin² θ', 'cos² θ', 'Jumlahnya']), x = 100, y = 166, R = 146;
    function segar(){
      const q = g.v, a = Math.sin(rad(q)), b = Math.cos(rad(q)), X = x + R * b, Y = y - R * a, w = 300, x0 = 30, l = w * a * a;
      s.innerHTML = `<path d="M${x + R} ${y}A${R} ${R} 0 0 0 ${x} ${y - R}" fill="none" stroke="var(--line-2)" stroke-width="2.4"/><path d="M${x - 10} ${y}H${x + R + 14}M${x} ${y + 8}V${y - R - 10}" stroke="${SAMAR}" stroke-width="1.4"/>` + garis(x, y, X, y, H, 5) + garis(X, y, X, Y, J, 5) + garis(x, y, X, Y, D, 5) + siku(X, y, -1, 0, 0, -1, 10) + busur(x, y, 28, 0, q, 'θ', 12) + teks((x + X) / 2 - 8, (y + Y) / 2 - 8, '1', D, 'end', 16) + teks(X + 9, (y + Y) / 2 + 5, 'sin θ', J, 'start') + teks((x + X) / 2, y + 18, 'cos θ', H)
        + `<rect x="${x0}" y="194" width="${r1(l)}" height="26" fill="${J}"/><rect x="${r1(x0 + l)}" y="194" width="${r1(w - l)}" height="26" fill="${H}"/><rect x="${x0}" y="194" width="${w}" height="26" rx="2" fill="none" stroke="${INK}" stroke-width="2"/>` + (l > 44 ? teks(x0 + l / 2, 212, 'sin² θ') : '') + (w - l > 44 ? teks(x0 + l + (w - l) / 2, 212, 'cos² θ') : '');
      angka(tulis(a * a, 3), tulis(b * b, 3), tulis(a * a + b * b, 3)); lapor(isi, {q});
    }
    segar();
  });
  misi('identitas', {seperempat: k => k.q === 30, sembilan: k => k.q >= 72});
})();
