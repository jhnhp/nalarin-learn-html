/* Alat bab Teorema Pythagoras: putar, tali, sudut, belah, layar, kotak. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)" ${a}>${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const P = a => a.map(p => p.map(n => n.toFixed(1)).join(',')).join(' ');
  const akar = n => { const r = Math.sqrt(n); return Number.isInteger(r) ? `${r}` : `√${tulis(n, 0)} ≈ ${tulis(r, 1)}`; };
  // sudut siku-siku di titik O, diapit arah ke A dan ke B
  const siku = (O, A, B, u = 13) => { const s = T => { const L = Math.hypot(T[0] - O[0], T[1] - O[1]) || 1; return [(T[0] - O[0]) / L * u, (T[1] - O[1]) / L * u]; }, a = s(A), b = s(B); return `<polyline points="${P([[O[0] + a[0], O[1] + a[1]], [O[0] + a[0] + b[0], O[1] + a[1] + b[1]], [O[0] + b[0], O[1] + b[1]]])}" fill="none" stroke="var(--ink)" stroke-width="2"/>`; };
  // label di sisi luar ruas p–q, menjauhi titik t
  const luar = (p, q, t, u = 18) => { const m = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], L = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1, n = [(q[1] - p[1]) / L, (p[0] - q[0]) / L], k = (t[0] - m[0]) * n[0] + (t[1] - m[1]) * n[1] > 0 ? -1 : 1; return [m[0] + n[0] * u * k, m[1] + n[1] * u * k + 5]; };

  /* ---------- 2. mana sisi miringnya? segitiganya bisa diputar ---------- */
  buat('putar', isi => {
    const SOAL = [[150, 92, 20, ['p', 'q', 'r']], [96, 140, 205, ['r', 'p', 'q']], [165, 70, 118, ['q', 'r', 'p']]]; let i = 0, pilih = -1, benar = 0;
    const s = bidang(isi, 236, 'Segitiga siku-siku. Tekan sisi yang menurutmu sisi miring.'), k = kendali(isi), g = geser(k, 'Putar segitiga', [0, 360, 5, 20], v => v + '°', () => segar()), kata = kabar(isi), der = el('<div class="deret"><button type="button" class="btn primary sm">Segitiga berikutnya</button></div>'); isi.appendChild(der); const tbl = der.firstChild;
    const segar = fokus => { const [a, b, , n] = SOAL[i], r = g.v * Math.PI / 180, titik = [[0, 0], [a, 0], [0, -b]].map(([x, y]) => { x -= a / 3; y += b / 3; return [180 + x * Math.cos(r) - y * Math.sin(r), 118 + x * Math.sin(r) + y * Math.cos(r)]; }), [O, A, B] = titik, sisi = [[O, A, B], [O, B, A], [A, B, O]];
      s.innerHTML = `<polygon points="${P(titik)}" fill="var(--w-d)" fill-opacity=".12"/>` + siku(O, A, B) + sisi.map(([p, q, t], j) => { const w = pilih === j ? (j === 2 ? 'var(--ok)' : 'var(--bad)') : 'var(--ink)', l = luar(p, q, t); return `<g data-t="${j}" role="button" tabindex="0" aria-label="Sisi ${n[j]}" style="cursor:pointer"><path d="M${p}L${q}" stroke="transparent" stroke-width="34"/><path d="M${p}L${q}" stroke="${w}" stroke-width="${pilih === j ? 6 : 3.4}" stroke-linecap="round"/>${teks(l[0], l[1], n[j], `style="fill:${w};font-size:18px"`)}</g>`; }).join('');
      s.querySelectorAll('[data-t]').forEach(e => { const tekan = f => { if(pilih === 2) return; pilih = +e.dataset.t; if(pilih === 2) benar++; segar(f && e.dataset.t); }; e.onclick = () => tekan(); e.onkeydown = v => { if(v.key === 'Enter' || v.key === ' '){ v.preventDefault(); tekan(true); } }; });
      if(fokus) s.querySelector(`[data-t="${fokus}"]`).focus(); tbl.disabled = pilih !== 2;
      kata(pilih < 0 ? 'Tekan sisi yang menurutmu sisi miring.' : pilih === 2 ? `<b>Benar, sisi ${n[2]}.</b> Letaknya di depan sudut siku-siku. Putar segitiganya, sisi miringnya tetap ${n[2]}.` : `Sisi ${n[pilih]} menempel di sudut siku-siku. Cari sisi yang tidak menyentuh tanda siku.`, pilih < 0 ? '' : pilih === 2 ? 'ok' : 'no'); lapor(isi, {benar}); };
    tbl.onclick = () => { i = (i + 1) % 3; pilih = -1; g.v = SOAL[i][2]; segar(); }; segar();
  });
  misi('putar', {tiga: k => k.benar >= 3});

  /* ---------- 3. tali bersimpul 12 ---------- */
  buat('tali', isi => {
    const s = bidang(isi, 232, 'Tali lingkar dengan 12 ruas yang direntangkan menjadi segitiga'), k = kendali(isi), ga = geser(k, 'Sisi mendatar', [1, 10, 1, 5], v => v + ' ruas', () => segar()), gb = geser(k, 'Sisi kiri', [1, 10, 1, 5], v => v + ' ruas', () => segar()), kata = kabar(isi);
    const segar = () => { const a = ga.v, b = gb.v, c = 12 - a - b, jadi = c > 0 && a + b > c && a + c > b && b + c > a; let o = `<rect width="360" height="232" rx="14" fill="var(--w-s)" fill-opacity=".13"/>`;
      if(!jadi) o += teks(180, 112, c <= 0 ? 'Talinya habis' : 'Ujungnya tidak bertemu', 'style="font-size:18px"') + teks(180, 138, c <= 0 ? `${a} + ${b} sudah ${a + b === 12 ? '12' : 'lebih dari 12'} ruas` : `${a}, ${b}, ${c}`, 'style="fill:var(--muted)"');
      else { const x = (a * a + b * b - c * c) / (2 * a), y = Math.sqrt(b * b - x * x), kiri = Math.min(0, x), lebar = Math.max(a, x) - kiri, u = Math.min(44, 280 / lebar, 160 / y), X = 180 - (kiri + lebar / 2) * u, Y = 116 + y * u / 2, O = [X, Y], A = [X + a * u, Y], B = [X + x * u, Y - y * u], w = {a: 'var(--w-d)', b: 'var(--w-s)', c: 'var(--w-j)'};
        o += (c * c === a * a + b * b ? siku(O, A, B, 16) : '') + [[O, A, B, a, w.a], [B, O, A, b, w.b], [A, B, O, c, w.c]].map(([p, q, t, n, v]) => { const l = luar(p, q, t, 22); return `<path d="M${p}L${q}" stroke="${v}" stroke-width="5" stroke-linecap="round"/>` + Array.from({length: n}, (_, i) => `<circle cx="${p[0] + (q[0] - p[0]) * i / n}" cy="${p[1] + (q[1] - p[1]) * i / n}" r="6" fill="var(--surface)" stroke="var(--ink)" stroke-width="2.4"/>`).join('') + teks(l[0], l[1], n, `style="fill:${v};font-size:18px"`); }).join(''); }
      s.innerHTML = o; const u = [a, b, c].sort((p, q) => p - q), besar = u[2] * u[2], kecil = u[0] * u[0] + u[1] * u[1], pas = jadi && besar === kecil;
      kata(!jadi ? 'Dengan panjang ini, talinya tidak bisa menjadi segitiga.' : `${u[0]}² + ${u[1]}² = ${kecil} dan ${u[2]}² = ${besar}. ${pas ? '<b>Sama, jadi ada sudut siku-siku.</b>' : 'Tidak sama, jadi tidak ada sudut siku-siku.'}`, pas ? 'ok' : ''); lapor(isi, {pas, sama: jadi && a === b && b === c}); };
    segar();
  });
  misi('tali', {siku: k => k.pas, sama: k => k.sama});

  /* ---------- 4. sisi ketiga dipanjangkan, sudutnya ikut membuka ---------- */
  buat('sudut', isi => {
    const a = 12, b = 9, s = bidang(isi, 238, 'Segitiga dengan dua sisi tetap 9 dan 12. Sisi ketiganya bisa diubah.'), k = kendali(isi), g = geser(k, 'Panjang sisi c', [4, 20, 1, 9], v => v, () => segar()), kata = kabar(isi);
    const segar = () => { const c = g.v, q = (a * a + b * b - c * c) / (2 * a * b), r = Math.acos(q), u = 12.4, O = [130, 160], A = [O[0] + a * u, O[1]], B = [O[0] + b * u * Math.cos(r), O[1] - b * u * Math.sin(r)], w = c * c === 225 ? 'var(--w-s)' : 'var(--w-j)', d = Math.round(r * 180 / Math.PI), l = luar(A, B, O, 20), k9 = d > 90 ? luar(O, B, [O[0], O[1] - 200], 15) : luar(O, B, A, 15);
      s.innerHTML = `<polygon points="${P([O, A, B])}" fill="var(--w-d)" fill-opacity=".12"/><path d="M${B}L${O}L${A}" fill="none" stroke="var(--ink)" stroke-width="3.4" stroke-linejoin="round"/><path d="M${A}L${B}" stroke="${w}" stroke-width="4.4" stroke-linecap="round"/>` + (c === 15 ? siku(O, A, B, 15) : `<path d="M${O[0] + 24} ${O[1]}A24 24 0 0 0 ${O[0] + 24 * Math.cos(r)} ${O[1] - 24 * Math.sin(r)}" fill="none" stroke="var(--ink)" stroke-width="2"/>`) + teks(O[0] - 4, O[1] + 20, d + '°') + teks((O[0] + A[0]) / 2 + 14, O[1] + 20, '12') + teks(k9[0], k9[1], '9') + teks(l[0], l[1], c, `style="fill:${w};font-size:18px"`)
        + `<rect x="100" y="196" width="${225 * .56}" height="13" rx="4" fill="var(--w-d)"/><rect x="100" y="216" width="${c * c * .56}" height="13" rx="4" fill="${w}"/>` + teks(92, 208, '9² + 12²', 'style="font-size:13px;text-anchor:end"') + teks(92, 228, 'c²', 'style="font-size:13px;text-anchor:end"');
      kata(`c² = ${c * c}, sedangkan 9² + 12² = 225. ${c === 15 ? '<b>Sama. Sudutnya tepat 90°.</b>' : c < 15 ? 'Sisi c terlalu pendek, sudutnya kurang dari 90°.' : 'Sisi c terlalu panjang, sudutnya lebih dari 90°.'}`, c === 15 ? 'ok' : ''); lapor(isi, {c}); };
    segar();
  });
  misi('sudut', {siku: k => k.c === 15, tumpul: k => k.c >= 18, lancip: k => k.c <= 6});

  /* ---------- 6. segitiga sama sisi dibelah dua ---------- */
  buat('belah', isi => {
    const s = bidang(isi, 236, 'Segitiga sama sisi yang dibelah menjadi dua segitiga siku-siku'), k = kendali(isi), gs = geser(k, 'Panjang sisi', [4, 20, 2, 10], v => v + ' cm', () => segar()), gb = geser(k, 'Geser belahan kanan', [0, 100, 1, 0], v => v + '%', () => segar()), kata = kabar(isi);
    const segar = () => { const n = gs.v, t = gb.v / 100, L = 130 + n * 4.4, h = L * Math.sqrt(3) / 2, x = 168 - 32 * t, y = 210, dx = 64 * t, C = [x, y], K = [x - L / 2, y], T = [x, y - h], ada = t > .3;
      s.innerHTML = `<polygon points="${P([C, K, T])}" fill="var(--w-d)" fill-opacity=".2" stroke="var(--ink)" stroke-width="3" stroke-linejoin="round"/><g opacity="${1 - .55 * t}" transform="translate(${dx} 0)"><polygon points="${P([C, [x + L / 2, y], T])}" fill="var(--w-j)" fill-opacity=".2" stroke="var(--ink)" stroke-width="3" stroke-linejoin="round"/></g>` + teks(x - L / 4 - 14, y - h / 2 - 4, n, 'style="text-anchor:end"')
        + (ada ? siku(C, K, T) + teks(x - L / 4 + 4, y + 21, n / 2, 'style="fill:var(--w-s);font-size:17px"') + teks(x + 10, y - h / 2 + 5, '?', 'style="fill:var(--w-r);font-size:18px;text-anchor:start"') + teks(x - L / 2 + 26, y - 9, '60°', 'style="font-size:13px"') + teks(x - 15, y - h + 62, '30°', 'style="font-size:13px"') : teks(x, y + 21, n) + teks(x - L / 2 + 26, y - 9, '60°', 'style="font-size:13px"'));
      const e = n * n - n * n / 4, m = n / 2; kata(!ada ? 'Segitiga sama sisi. Semua sudutnya 60°. Geser belahan kanannya.' : `Alasnya tinggal separuh: ${m} cm. Tingginya ${n}² − ${m}² = ${e}, lalu diakarkan: <b>${m}√3 ≈ ${tulis(Math.sqrt(e), 1)} cm</b>.`, t >= .95 ? 'ok' : ''); lapor(isi, {n, buka: t >= .95}); };
    segar();
  });
  misi('belah', {buka: k => k.buka, tujuh: k => k.buka && k.n === 14});

  /* ---------- 8. ukuran layar dalam inci adalah diagonalnya ---------- */
  buat('layar', isi => {
    const s = bidang(isi, 226, 'Layar televisi yang lebar dan tingginya bisa diubah, dengan diagonalnya'), k = kendali(isi), gl = geser(k, 'Lebar', [40, 160, 1, 80], v => v + ' cm', () => segar()), gt = geser(k, 'Tinggi', [30, 100, 1, 60], v => v + ' cm', () => segar()), kata = kabar(isi);
    const segar = () => { const l = gl.v, t = gt.v, d = Math.hypot(l, t), inci = d / 2.54, u = 1.86, w = l * u, h = t * u, x = 172 - w / 2, y = 8 + (186 - h) / 2;
      s.innerHTML = `<rect x="${x - 5}" y="${y - 5}" width="${w + 10}" height="${h + 10}" rx="6" fill="#20242e"/><image href="${GAMBAR}buka-seluncur.webp" x="${x}" y="${y}" width="${w}" height="${h}" preserveAspectRatio="xMidYMid slice"/><path d="M${x} ${y + h}L${x + w} ${y}" stroke="#fff" stroke-width="6"/><path d="M${x} ${y + h}L${x + w} ${y}" stroke="var(--w-j)" stroke-width="3.4" stroke-dasharray="8 6"/>` + teks(172, y + h + 24, l + ' cm') + teks(x + w + 10, y + h / 2 + 5, t, 'style="text-anchor:start"');
      kata(`Diagonal² = ${tulis(l * l, 0)} + ${tulis(t * t, 0)} = ${tulis(l * l + t * t, 0)}. Diagonalnya ${tulis(d, 1)} cm, atau ${tulis(d, 1)} : 2,54 ≈ <b>${tulis(inci, 1)} inci</b>. Luas layarnya ${tulis(l * t, 0)} cm².`, Math.abs(inci - 50) < .3 ? 'ok' : ''); lapor(isi, {pas: Math.abs(inci - 50) < .3, r: l / t}); };
    segar();
  });
  misi('layar', {lebar: k => k.pas && k.r > 1.72 && k.r < 1.84, persegi: k => k.pas && k.r > .95 && k.r < 1.05});

  /* ---------- 9. diagonal ruang balok ---------- */
  buat('kotak', isi => {
    const s = bidang(isi, 250, 'Balok tembus pandang dengan diagonal alas dan diagonal ruang'), k = kendali(isi), G = [['Panjang', 5], ['Lebar', 4], ['Tinggi', 3]].map(([n, v]) => geser(k, n, [1, 12, 1, v], x => x + ' dm', () => segar())), gp = geser(k, 'Putar kotak', [-80, 80, 1, -32], v => v + '°', () => segar()), kata = kabar(isi);
    const segar = () => { const [p, l, t] = G.map(g => g.v), r = gp.v * Math.PI / 180, e = 26 * Math.PI / 180, D = Math.hypot(p, l, t), u = 176 / Math.max(D, 6), pr = (x, y, z) => { x -= p / 2; y -= l / 2; z -= t / 2; const a = x * Math.cos(r) - y * Math.sin(r), b = x * Math.sin(r) + y * Math.cos(r); return [180 + a * u, 122 - (z * Math.cos(e) + b * Math.sin(e)) * u]; };
      const T = [[0, 0, 0], [p, 0, 0], [p, l, 0], [0, l, 0], [0, 0, t], [p, 0, t], [p, l, t], [0, l, t]], V = T.map(v => pr(...v)), rusuk = [[0, 1], [1, 2], [2, 3], [3, 0], [4, 5], [5, 6], [6, 7], [7, 4], [0, 4], [1, 5], [2, 6], [3, 7]], garis = (a, b, w, z, x = '') => `<path d="M${V[a]}L${V[b]}" stroke="${w}" stroke-width="${z}" stroke-linecap="round" ${x}/>`;
      // sudut alas yang paling jauh dari mata: tiga rusuk di sana tertutup
      const dalam = i => T[i][0] * Math.sin(r) + T[i][1] * Math.cos(r), jauh = [0, 1, 2, 3].reduce((a, b) => dalam(b) > dalam(a) ? b : a), pusat = [180, 122], label = (a, b, n) => { const q = luar(V[a], V[b], pusat, 17); return teks(q[0], q[1], n, 'style="paint-order:stroke;stroke:var(--surface);stroke-width:4px"'); }, dekat = (jauh + 2) % 4, sm = dekat % 2 ? dekat : (dekat + 3) % 4;
      s.innerHTML = `<polygon points="${P([V[0], V[1], V[2]])}" fill="var(--w-j)" fill-opacity=".16"/><polygon points="${P([V[0], V[2], V[6]])}" fill="var(--w-d)" fill-opacity=".16"/>` + rusuk.map(([a, b]) => garis(a, b, 'var(--ink)', 2.2, a === jauh || b === jauh ? 'stroke-dasharray="3 6" opacity=".55"' : '')).join('') + garis(0, 2, 'var(--w-j)', 3.6) + garis(2, 6, 'var(--w-s)', 4) + garis(0, 6, 'var(--w-d)', 4.6)
        + label(...(dekat < 2 ? [0, 1] : [2, 3]), p) + label(...(dekat === 0 || dekat === 3 ? [0, 3] : [1, 2]), l) + label(sm, sm + 4, t);
      const a = p * p + l * l, d = a + t * t; kata(`Diagonal alas (jingga): ${p}² + ${l}² = ${a}. Diagonal ruang (biru): ${a} + ${t}² = ${d}, jadi panjangnya <b>${akar(d)} dm</b>.`, Number.isInteger(Math.sqrt(d)) ? 'ok' : ''); lapor(isi, {d, bulat: Number.isInteger(Math.sqrt(d))}); };
    segar();
  });
  misi('kotak', {bulat: k => k.bulat, sebelas: k => k.d === 121});
})();
