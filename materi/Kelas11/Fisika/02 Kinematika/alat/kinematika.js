/* Alat bab Kinematika. Bendanya render Blender, adegannya di contoh/blender/adegan_f11_kinematika.py.
   Pelajaran 1: acuan.
   Warna: biru lintasan, jingga perpindahan, hijau kecepatan, merah bata percepatan, ungu posisi dan resultan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, goyang, lapis, panah, panahTepi} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', A = 'var(--w-h)', R = 'var(--w-r)', SAMAR = 'var(--muted)', SALAH = 'var(--bad)', GELAP = '#0a0f2c';
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, bulat = (x, y, w, r = 6) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  const garis = (d, w, tebal = 2, a = '') => `<path d="${d}" fill="none" stroke="${w}" stroke-width="${tebal}" ${a}/>`;
  // "Δr = −300î + 400ĵ" dan "30 km/jam" pindah baris bersama-sama, tidak patah di tengahnya
  const rapat = t => t.replace(/ ([=≈+−×:]) /g, '\u00a0$1\u00a0').replace(/(\d) (m|km|cm|s|jam|menit|detik|petak)\b/g, '$1\u00a0$2');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el(`<div class="deret">${T.map(([t]) => `<button type="button" class="btn sm">${t}</button>`).join('')}</div>`); isi.appendChild(d); T.forEach(([, fn], i) => { d.children[i].onclick = fn; }); return [...d.children]; };
  // vektor dalam komponen: "−300î + 400ĵ"
  const vek = (a, b, maks = 1) => `${desimal(a, maks)}î ${b < 0 ? '−' : '+'} ${desimal(Math.abs(b), maks)}ĵ`;

  /* ---------- 1. posisi dari tiga titik acuan, satu petak 100 m ---------- */
  buat('acuan', isi => {
    const T = [['Masjid', 1, 2, 36, 214], ['Sekolah', 8, 3, 324, 178], ['Pasar', 4, 5, 183, 33]], X = a => 18 + 36 * a, Y = b => 234 - 36 * b, bersih = () => { jalur = [[6, 1]]; arah = 0; lihat = new Set([n]); };
    let n = 0, jalur, arah, lihat; bersih();
    const pilih = segmen(isi, 'Titik acuan', T.map(t => t[0]), i => { n = i; lihat.add(i); segar(); }), s = bidang(isi, 252, 'Peta kota berpetak dengan masjid, sekolah, dan pasar. Panah ungu menunjukkan posisi awal dan akhir ojek dari titik acuan, dan panah jingga perpindahannya'); s.style.marginTop = '12px';
    const [, atas] = lapis(s, gambar('peta', 0, 0, 360, 252)), jalan = (dx, dy, sudut) => () => { const [x, y] = jalur[jalur.length - 1], a = x + dx, b = y + dy; if(a < 0 || a > 9 || b < 0 || b > 6) return goyang(s); jalur.push([a, b]); arah = sudut; lihat = new Set([n]); segar(); };
    deret(isi, ['← Barat', jalan(-1, 0, 180)], ['Timur →', jalan(1, 0, 0)], ['↑ Utara', jalan(0, 1, -90)], ['↓ Selatan', jalan(0, -1, 90)], ['Ulang', () => { bersih(); segar(); }]);
    const t = el('<table class="tabel"><thead><tr><th scope="col">Dalam meter</th><th scope="col">timur (î)</th><th scope="col">utara (ĵ)</th></tr></thead><tbody></tbody></table>'); isi.appendChild(t);
    const angka = hasil(isi, ['Jarak', 'Besar Δr']), kata = kabar(isi), m = v => rapat(tulis(v * 100) + ' m');
    // nama vektor di samping tengah panahnya, di sisi yang menjauhi titik hindar
    const nama = ([x0, y0], [x1, y1], [hx, hy], h, w) => { const L = Math.hypot(x1 - x0, y1 - y0); if(!L) return ''; const mx = (x0 + x1) / 2, my = (y0 + y1) / 2, u = -(y1 - y0) / L, v = (x1 - x0) / L, sisi = u * (hx - mx) + v * (hy - my) > 0 ? -14 : 14; return teks(mx + u * sisi, my + v * sisi + 5, h, warna(w, 'font-size:16px')); };
    function segar(){
      const [, ox, oy] = T[n], [ax, ay] = jalur[0], [bx, by] = jalur[jalur.length - 1], dx = bx - ax, dy = by - ay, jarak = jalur.length - 1, O = [X(ox), Y(oy)], P = [X(ax), Y(ay)], Q = [X(bx), Y(by)], pindah = dx || dy;
      let o = garis(`M12 ${O[1]}H352M${O[0]} 240V10`, GELAP, 1.4, 'opacity=".55" stroke-dasharray="2 4"') + (jarak ? garis('M' + jalur.map(([a, b]) => X(a) + ' ' + Y(b)).join('L'), D, 5, 'stroke-linecap="round" stroke-linejoin="round"') : '') + T.map(([h, , , x, y], i) => teks(x, y, h, warna(i === n ? 'var(--ink)' : SAMAR, 'font-size:13.5px'))).join('');
      o += panahTepi(...O, ...P, R, 3.4) + (pindah ? panahTepi(...O, ...Q, R, 3.4) + panahTepi(...P, ...Q, J, 4.6) : '') + `<g transform="translate(${Q}) rotate(${arah})">${gambar('ojek-atas', -26, -26, 52, 52)}</g>` + (pindah ? bulat(...P, GELAP, 4.5) : '');
      o += nama(O, P, pindah ? Q : [180, 0], 'r₁', R) + (pindah ? nama(O, Q, P, 'r₂', R) + nama(P, Q, O, 'Δr', J) : '') + `<circle cx="${O[0]}" cy="${O[1]}" r="8" fill="none" stroke="${GELAP}" stroke-width="3"/>` + bulat(...O, '#fff', 4);
      atas.innerHTML = o; t.tBodies[0].innerHTML = [['r₂ (akhir)', bx - ox, by - oy, R], ['r₁ (awal)', ax - ox, ay - oy, R], ['Δr = r₂ − r₁', dx, dy, J]].map(([h, a, b, w]) => `<tr><td style="font-weight:700;color:${w}">${rapat(h)}</td><td>${tulis(a * 100)}</td><td>${tulis(b * 100)}</td></tr>`).join('');
      angka(m(jarak), m(Math.round(Math.hypot(dx, dy) * 100) / 100)); const v = `Δr = ${vek(dx * 100, dy * 100)}`;
      kata(!jarak ? 'Jalankan ojeknya dengan tombol arah.' : lihat.size > 1 ? `Dari ${T[n][0].toLowerCase()}, kedua posisinya berubah. Perpindahannya tetap ${v}.` : pindah ? `${v} meter. Sekarang ganti titik acuannya.` : 'Ojeknya kembali ke tempat semula. Jaraknya tetap dihitung, perpindahannya nol.'); lapor(isi, {jarak, dx, dy, lihat: lihat.size});
    }
    pilih(0); segar();
  });
  misi('acuan', {ganti: k => k.jarak >= 2 && (k.dx || k.dy) && k.lihat === 3, lima: k => k.dx === -3 && k.dy === 4, pulang: k => k.jarak >= 8 && !k.dx && !k.dy});
})();
