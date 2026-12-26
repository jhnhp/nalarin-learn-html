/* Alat bab Struktur Atom dan Sistem Periodik Unsur. Bendanya render Blender, adegannya di contoh/blender/adegan_k11_atom.py.
   Warna: elektron biru, proton merah, neutron abu-abu, elektron valensi jingga, energi ungu. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', BURUK = 'var(--bad)', TINTA = 'var(--ink)';
  const r1 = v => +v.toFixed(1), jepit = (v, a, b) => Math.max(a, Math.min(b, v)), DIAM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`;
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const kecil = (x, y, t, a = 'middle', w = SAMAR) => teks(x, y, t, warna(w, `font-size:13px;font-weight:600;text-anchor:${a}`));
  // angka dan satuannya tidak boleh terpisah baris di HP
  const rapat = t => t.replace(/ ([=×+−:<>≈·→]) /g, '\u00a0$1\u00a0').replace(/(\d) (?=(?:pm|nm|kJ|J|Hz|kV|V|A|kali|elektron|proton|neutron|orbital|juta|ribu|C\/kg|tahun)(?![\p{L}\d]))/gu, '$1\u00a0');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn, aria]) => { const b = el(`<button type="button" class="btn sm"${aria ? ` aria-label="${aria}"` : ''}>${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  const gambar = (n, x, y, w, h, lain = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${lain}/>`;
  const garis = (d, w, t = 2, a = '') => `<path d="${d}" fill="none" style="stroke:${w}" stroke-width="${t}" stroke-linecap="round" stroke-linejoin="round" ${a}/>`;

  /* ---------- 1. percobaan Thomson: medan listrik menarik ke atas, medan magnet mendorong ke bawah.
     Laju elektronnya berbeda di tiap tabung, jadi arus yang meluruskannya juga berbeda. ---------- */
  const TABUNG = [['Aluminium', 20, 'Al'], ['Besi', 50 / 3, 'Fe'], ['Platina', 25, 'Pt']];   // volt yang diimbangi tiap 1 A
  buat('sinar', isi => {
    let n = 0; const temu = new Set(), pilih = segmen(isi, 'Logam katode', TABUNG.map(x => x[0]), i => { n = i; segar(); }), s = bidang(isi, 192, 'Tabung sinar katode dari samping. Sinar melewati dua pelat dan kumparan, lalu mengenai layar di kanan.'); s.style.marginTop = '10px';
    const [, atas] = lapis(s, gambar('tabung-sinar', 0, 4, 360, 160)), k = kendali(isi), V = geser(k, 'Tegangan pelat', [0, 150, 50, 0], v => v ? v + ' V' : 'tidak ada', segar), I = geser(k, 'Arus kumparan', [0, 9, .5, 0], v => v ? tulis(v, 1) + ' A' : 'tidak ada', segar), kata = kabar(isi);
    function segar(){
      const lawan = I.v * TABUNG[n][1], beda = V.v - lawan, lurus = Math.abs(beda) < .5, y0 = 84, xa = 135, xb = 205, xc = 321, a = beda * .25 / (35 * 70 + 70 * (xc - xb)), y = x => x < xa ? 0 : x < xb ? a * (x - xa) ** 2 / 2 : a * 2450 + a * 70 * (x - xb);
      let d = `M50 ${y0}`; for(let x = xa; x < xb; x += 7) d += `L${x} ${r1(y0 - y(x))}`; d += `L${xb} ${r1(y0 - y(xb))}L${xc} ${r1(y0 - y(xc))}`;
      if(lurus && V.v) temu.add(n);
      const medan = V.v ? [146, 160, 190, 204].map(x => teks(x, 58, '+', warna(BURUK)) + teks(x, 121, '−', warna(D))).join('') : '', kumparan = I.v ? `<circle cx="175" cy="84" r="40" fill="none" style="stroke:${J}" stroke-width="${r1(5 + I.v / 2)}" opacity="${r1(.3 + I.v / 18)}"/>` : '';
      atas.innerHTML = kumparan + garis(d, '#0f7a3f', 6.4, 'opacity=".28"') + garis(d, '#35c46a', 3.2) + `<circle cx="${xc}" cy="${r1(y0 - y(xc))}" r="6" fill="#8dffb0" stroke="#1f8a48" stroke-width="2"/>` + medan + kecil(42, 134, 'katode') + kecil(348, 166, 'layar', 'end')
        + TABUNG.map((t, i) => { const x = 62 + i * 92, ada = temu.has(i); return `<circle cx="${x}" cy="181" r="4.5" ${warna(ada ? H : 'var(--line-2)')}/>` + kecil(x + 9, 186, t[2] + ' ' + (ada ? '1,76' : '?'), 'start', ada ? TINTA : SAMAR); }).join('');
      kata(temu.size === 3 && lurus ? 'Ketiga logam memberi angka yang sama: <b>1,76 × 10¹¹ C/kg</b>. Butirannya selalu sama.' : lurus && V.v ? 'Lurus lagi. Tarikan listrik dan dorongan magnetnya imbang, jadi muatan per massanya bisa dihitung: <b>1,76 × 10¹¹ C/kg</b>.' : !V.v && !I.v ? 'Belum ada medan, jadi sinarnya lurus. Nyalakan tegangan pelatnya.' : V.v && !I.v ? 'Sinarnya tertarik ke pelat positif. Sekarang luruskan lagi dengan magnet.' : beda > 0 ? 'Tarikan listriknya masih menang. Tambah arus kumparannya.' : V.v ? 'Dorongan magnetnya terlalu kuat. Kurangi arusnya.' : 'Magnet dari kumparan juga membelokkan sinarnya, ke arah sebaliknya.', lurus && V.v ? 'ok' : '');
      lapor(isi, {n, V: V.v, I: I.v, beda, lurus: lurus && V.v > 0, temu: temu.size});
    }
    pilih(0); segar();
  });
  misi('sinar', {tertarik: k => k.V > 0 && k.I === 0, lurus: k => k.lurus, tiga: k => k.temu === 3});
})();
