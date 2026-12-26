/* Alat bab Termokimia. Bendanya render Blender, adegannya di contoh/blender/adegan_k11_termokimia.py.
   Warna: jingga kalor yang keluar dari sistem, biru kalor yang masuk, ungu energi sistem, hijau kerja. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, panahTepi} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', AIR = '#4fa6d8';
  const r1 = v => +v.toFixed(1), batas = (v, a, b) => Math.max(a, Math.min(b, v)), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const tanda = (v, maks = 1) => (v > 0 ? '+' : '') + desimal(v, maks), kurung = (v, maks = 1) => v < 0 ? `(${desimal(v, maks)})` : desimal(v, maks);
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle', w = SAMAR) => teks(x, y, t, warna(w, `font-size:13px;font-weight:600;text-anchor:${a}`));
  // angka dan satuannya, juga hitungan pendek, pindah baris bersama-sama
  const rapat = t => t.replace(/ ([=≈+−×:→]) /g, '\u00a0$1\u00a0').replace(/(\d) (°C|J|kJ|MJ|kg|g|mg|mL|L|mol|M|menit|kali)(?![\wÀ-ÿ])/g, '$1\u00a0$2').replace(/ΔH ([=≈])/g, 'ΔH\u00a0$1');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  // di laptop, empat penggeser disusun dua-dua supaya pasangannya sebaris
  const kendali = (isi, berpasangan) => { const k = el('<div class="geser"></div>'); if(berpasangan) k.style.gridTemplateColumns = 'repeat(auto-fit,minmax(min(100%,250px),1fr))'; isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el(`<div class="deret">${T.map(([t, , utama]) => `<button type="button" class="btn sm${utama ? ' primary' : ''}">${t}</button>`).join('')}</div>`); isi.appendChild(d); T.forEach(([, fn], i) => { d.children[i].onclick = fn; }); return [...d.children]; };
  const gambar = (n, x, y, w, h, a = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  // grafik kecil: garis bantu, angka sumbu, dan fungsi X, Y untuk menaruh titiknya. tx dan ty = [awal, akhir, jarak angka atau daftar angkanya]
  const angkaSumbu = ([a, b, j]) => Array.isArray(j) ? j : [...Array(Math.floor((b - a) / j + 1e-9) + 1)].map((_, i) => a + i * j);
  const grafik = (x, y, w, h, tx, ty, nx, ny, kiri = x - 40) => {
    const X = v => r1(x + (v - tx[0]) / (tx[1] - tx[0]) * w), Y = v => r1(y + h - (v - ty[0]) / (ty[1] - ty[0]) * h); let o = '';
    for(const v of angkaSumbu(ty)) o += `<path d="M${x} ${Y(v)}h${w}" stroke="var(--line)"/>` + kecil(x - 7, Y(v) + 4.5, desimal(v), 'end');
    for(const v of angkaSumbu(tx)) o += kecil(X(v), y + h + 17, desimal(v));
    return {X, Y, o: o + `<path d="M${x} ${y}V${y + h}H${x + w}" fill="none" stroke="var(--ink)" stroke-width="1.6"/>` + kecil(kiri, y - 11, ny, 'start') + kecil(x + w, y + h + 33, nx, 'end')};
  };
  const jalur = (g, P, w, a = '') => P.length > 1 ? `<path d="M${P.map(([p, q]) => g.X(p) + ' ' + g.Y(q)).join('L')}" fill="none" stroke="${w}" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round" ${a}/>` : '';
  const bulat = (x, y, w, r = 5) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  // angka acak yang selalu sama untuk nomor yang sama, supaya letak gelembung tidak melompat
  const acak = i => { const v = Math.sin(i * 127.1 + 11.7) * 43758.5; return v - Math.floor(v); };

  /* ---------- 1. soda kue dan cuka di empat wadah ---------- */
  buat('botol', isi => {
    // 2,1 g soda kue (0,025 mol) dan 50 g cuka: 1,1 g CO₂ terbentuk, dan 0,78 kJ yang diserap menurunkan suhu 52 g isinya 3,6 °C
    const LAMA = 20, T0 = 28, TURUN = 3.6, M0 = 52.1, GAS = 1.1, X0 = 20, Y0 = 34; let tutup = 0, termos = 0, t = -1, henti = () => {}, jejak = [];
    const tandaTutup = segmen(isi, 'Mulut wadah', ['Mulut terbuka', 'Ditutup rapat'], i => { tutup = i; ulang(); }), tandaDinding = segmen(isi, 'Dinding wadah', ['Dinding kaca', 'Termos ideal'], i => { termos = i; ulang(); }); isi.lastElementChild.style.marginTop = '8px';
    const s = bidang(isi, 214, 'Wadah berisi cuka di atas timbangan, dan grafik suhunya terhadap waktu. Angkanya ada di bawah gambar.'), g = grafik(214, 40, 134, 118, [0, 20, 10], [23, 30, [24, 26, 28]], 'waktu (menit)', 'suhu (°C)', 182); s.style.marginTop = '12px';
    deret(isi, ['Masukkan soda kue', mulai, 1], ['Ulangi', ulang]); const angka = hasil(isi, ['Massa isi', 'Suhu', 'Jenis sistem']), kata = kabar(isi);
    const habis = x => 1 - Math.exp(-x / .45), TAU = () => termos ? tutup ? Infinity : 14 : 4, suhu = (x, tau = TAU()) => T0 - TURUN * (habis(x) - (1 - Math.exp(-x / tau)));
    const jenis = () => tutup ? termos ? 'terisolasi' : 'tertutup' : 'terbuka', massa = x => M0 - (tutup ? 0 : GAS * habis(x));
    function segar(){
      const x = Math.max(0, t), r = habis(x), T = suhu(x), m = massa(x), cair = termos ? [[31, 98], [31, 126], [79, 126], [79, 98]] : [[28, 98], [14, 130], [96, 130], [82, 98]]; let o = g.o;
      o += jejak.map(tau => jalur(g, titik(LAMA, tau), 'var(--line-2)')).join('') + (t > 0 ? jalur(g, titik(x), D) + bulat(g.X(x), g.Y(T), D) : '');
      o += `<path d="M${cair.map(([p, q]) => `${X0 + p} ${Y0 + q}`).join('L')}Z" fill="${AIR}" fill-opacity=".5"/>`;
      if(t >= 0){   // soda kue yang tersisa, buih, lalu gas yang terkurung atau keluar
        if(r < .97) o += `<path d="M${X0 + 40 + 8 * r} ${Y0 + 129}Q${X0 + 55} ${Y0 + 118 + 10 * r} ${X0 + 70 - 8 * r} ${Y0 + 129}Z" fill="#fff" stroke="var(--line-2)"/>`;
        for(let i = 0; i < Math.round(26 * (1 - r)); i++){ const f = (acak(i) + 5 * x) % 1; o += `<circle cx="${r1(X0 + 38 + 34 * acak(i + 40))}" cy="${r1(Y0 + 127 - 29 * f)}" r="${r1(1.5 + 2 * acak(i + 80))}" fill="#fff" fill-opacity=".85" stroke="${AIR}" stroke-width=".7"/>`; }
        if(tutup) for(let i = 0; i < Math.round(12 * r); i++) o += `<circle cx="${r1(X0 + 48 + 14 * acak(i + 7) + 2 * Math.sin(3 * x + i))}" cy="${r1(Y0 + 30 + 56 * acak(i + 17) + 2 * Math.cos(2 * x + i))}" r="2.6" fill="${SAMAR}"/>`;
      }
      o += gambar(termos ? 'labu-termos' : 'labu', X0, Y0, 110, 140) + (tutup ? gambar('sumbat', X0 + 35, Y0 - 11, 40, 40) : '') + gambar('timbangan', 0, 164, 150, 45) + teks(75, 197, tulis(m, 1) + ' g', 'style="fill:#1d2a1d;stroke:none;font-size:15px"');
      if(t >= 0){
        if(!tutup && r < .97) o += panahTepi(75, Y0 + 2, 75, Y0 - 28, 'var(--ink)', 5) + teks(100, Y0 - 12, 'CO₂');
        const beda = T0 - T; if(beda > .35 && r > .8){ if(!termos) o += [[2, 32], [148, 118]].map(([a, b]) => panahTepi(a, Y0 + 114, b, Y0 + 114, D, 3.5 + beda)).join('') + teks(18, Y0 + 98, 'kalor', warna(D)); else if(!tutup) o += panahTepi(75, Y0 - 30, 75, Y0 + 12, D, 3 + beda) + teks(102, Y0 - 14, 'kalor', warna(D)); }
      }
      s.innerHTML = o; const usai = t >= LAMA; angka(tulis(m, 1) + ' g', tulis(T, 1) + ' °C', usai ? jenis() : '?');
      if(t < 0) kata('Isinya 50 g cuka dan 2,1 g soda kue, jadi 52,1 g. Wadah dan sumbatnya tidak ikut dihitung.'); else if(!usai) kata(r < .97 ? 'Soda kue bereaksi dan gas karbon dioksida terbentuk …' : 'Reaksinya selesai. Sekarang perhatikan suhunya …');
      else kata(tutup ? termos ? 'Zat dan energi sama-sama tertahan. Ini <b>sistem terisolasi</b>.' : 'Gasnya terkurung, jadi massanya tetap. Kalor tetap masuk lewat dinding kaca. Ini <b>sistem tertutup</b>.' : termos ? 'Gas keluar lewat mulutnya, dan kalor masuk dari sana juga. Ini tetap <b>sistem terbuka</b>.' : 'Gasnya keluar sebanyak 1,1 g, dan kalor masuk lewat dinding dan mulutnya. Ini <b>sistem terbuka</b>.', 'ok');
    }
    const titik = (akhir, tau) => [...Array(61)].map((_, i) => { const x = akhir * (i / 60) ** 2; return [x, suhu(x, tau)]; });
    function mulai(){ henti(); t = 0; henti = gerakkan(6.4, q => { t = q < 2.2 ? q / 2.2 * 1.5 : 1.5 + (q - 2.2) / 4.2 * (LAMA - 1.5); segar(); }, () => { t = LAMA; segar(); lapor(isi, {tutup, termos}); }); }
    function ulang(){ henti(); if(t >= LAMA && !jejak.includes(TAUlama)) jejak.push(TAUlama); t = -1; TAUlama = TAU(); segar(); }
    let TAUlama = TAU(); tandaTutup(0); tandaDinding(0); segar();
  });
  misi('botol', {ringan: k => !k.tutup, hangat: k => k.tutup && !k.termos, diam: k => k.tutup && k.termos});
})();
