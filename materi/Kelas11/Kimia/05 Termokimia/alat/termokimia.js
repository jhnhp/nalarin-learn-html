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
      if(t < 0) kata('Isinya 50 g cuka dan 2,1 g soda kue, jadi 52,1 g. Wadah dan sumbatnya tidak ikut dihitung.'); else if(!usai) kata(r < .97 ? 'Soda kue bereaksi dan gas karbon dioksida terbentuk\u00a0…' : 'Reaksinya selesai. Sekarang perhatikan suhunya\u00a0…');
      else kata(tutup ? termos ? 'Zat dan energi sama-sama tertahan. Ini <b>sistem terisolasi</b>.' : 'Gasnya terkurung, jadi massanya tetap. Kalor tetap masuk lewat dinding kaca. Ini <b>sistem tertutup</b>.' : termos ? 'Gas keluar lewat mulutnya, dan kalor masuk dari sana juga. Ini tetap <b>sistem terbuka</b>.' : 'Gasnya keluar sebanyak 1,1 g, dan kalor masuk lewat dinding dan mulutnya. Ini <b>sistem terbuka</b>.', 'ok');
    }
    const titik = (akhir, tau) => [...Array(61)].map((_, i) => { const x = akhir * (i / 60) ** 2; return [x, suhu(x, tau)]; });
    function mulai(){ henti(); t = 0; henti = gerakkan(6.4, q => { t = q < 2.2 ? q / 2.2 * 1.5 : 1.5 + (q - 2.2) / 4.2 * (LAMA - 1.5); segar(); }, () => { t = LAMA; segar(); lapor(isi, {tutup, termos}); }); }
    function ulang(){ henti(); if(t >= LAMA && !jejak.includes(TAUlama)) jejak.push(TAUlama); t = -1; TAUlama = TAU(); segar(); }
    let TAUlama = TAU(); tandaTutup(0); tandaDinding(0); segar();
  });
  misi('botol', {ringan: k => !k.tutup, hangat: k => k.tutup && !k.termos, diam: k => k.tutup && k.termos});

  /* ---------- 2. lima zat yang dilarutkan ---------- */
  // sistem di dalam gelas: lingkaran ungu putus-putus berisi partikel, dan panah kalor yang keluar (jingga) atau masuk (biru)
  const lingkaran = (x, y, r) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r)}" fill="${U}" fill-opacity=".1" stroke="${U}" stroke-width="2.2" stroke-dasharray="6 5"/>`;
  const panahKalor = (x, y, r, q, arah = [150, 30, 210, 330], jauh = 25) => Math.abs(q) < .02 ? '' : arah.map(a => { const c = Math.cos(a * Math.PI / 180), s = Math.sin(a * Math.PI / 180), p = r + 3, l = r + 3 + jauh, t = batas(2.6 + 5 * Math.abs(q), 2.6, 7.5); return q > 0 ? panahTepi(x + p * c, y + p * s, x + l * c, y + l * s, J, t) : panahTepi(x + l * c, y + l * s, x + (p - 5) * c, y + (p - 5) * s, D, t); }).join('');
  const layarTermo = (x, y, T, lebar = 90) => gambar('termo', x, y, lebar, lebar * 56 / 90) + teks(x + lebar / 2, y + lebar * .315, tulis(T, 1) + ' °C', 'style="fill:#1d2a1d;stroke:none;font-size:16px"');
  // air yang memanas berubah jingga, yang mendingin berubah biru tua
  const airGelas = (x0, y0, x1, y1, T) => { const u = batas((T - 28) / 26, -1, 1), P = `<path d="M${x0} ${y0}V${y1 - 5}Q${x0} ${y1} ${x0 + 5} ${y1}H${x1 - 5}Q${x1} ${y1} ${x1} ${y1 - 5}V${y0}Z"`, k = Math.min(1, Math.abs(u) * 1.5); return `${P} fill="${AIR}" fill-opacity="${(.5 * (1 - k)).toFixed(2)}"/>` + (k ? `${P} fill="${u > 0 ? '#f08a5c' : '#3a63d6'}" fill-opacity="${(.5 * k).toFixed(2)}"/>` : ''); };
  // lima pilihan muat sebaris di HP
  const rapatkan = (isi, p = '8px 7px') => isi.lastElementChild.querySelectorAll('button').forEach(b => { b.style.padding = p; });
  buat('larut', isi => {
    // [rumus, nama, massa molar, kalor pelarutan kJ/mol, warna butirnya]; suhu dihitung dengan c = 4,2 J/g°C dan tanpa kalor yang lolos
    const ZAT = [['CaCl₂', 'kalsium klorida', 111, -81.3, '#ffffff'], ['NaOH', 'natrium hidroksida', 40, -44.5, '#f1efe6'], ['NaCl', 'garam dapur', 58.5, 3.9, '#ffffff'], ['KNO₃', 'kalium nitrat', 101, 34.9, '#f4f6ff'], ['Urea', 'urea', 60, 15, '#ffffff']], T0 = 28, SKALA = 2.35, NOL = 224;
    let zat = 0, t = -1, henti = () => {}; const catatan = {}, tanda5 = segmen(isi, 'Zat', ZAT.map(z => z[0]), i => { zat = i; ulang(); }); rapatkan(isi); const s = bidang(isi, 232, 'Gelas berisi 100 gram air dan termometer digital, dan diagram batang perubahan suhu setiap zat. Angkanya ada di bawah gambar.'); s.style.marginTop = '12px';
    const m = geser(kendali(isi), 'Massa zat', [5, 15, 5, 10], v => v + ' g', ulang); deret(isi, ['Larutkan', mulai, 1], ['Ganti air', ulang]); const kata = kabar(isi);
    const kalor = () => -ZAT[zat][3] * m.v / ZAT[zat][2], ubah = () => kalor() * 1000 / ((100 + m.v) * 4.2);
    function segar(){
      const x = Math.max(0, t), larut = batas((x - .7) / 1.6, 0, 1), maju = t < .7 ? 0 : 1 - Math.exp(-(x - .7) / .55), dT = ubah(), T = T0 + dT * (t >= 3.4 ? 1 : maju), X = 74, Y = 176, warnaButir = ZAT[zat][4]; let o = '';
      o += airGelas(24, 132, 124, 218, T) + (t >= .5 ? lingkaran(X, Y, 25) : '');
      for(let i = 0; i < 10 + m.v; i++){   // butir jatuh, lalu menyebar di dalam lingkaran sistem
        const a = acak(i) * 6.283, r = 21 * Math.sqrt(acak(i + 60)), jatuh = batas((x - .35 * acak(i + 30)) / .45, 0, 1), xb = X + (1 - larut) * 12 * (acak(i + 90) - .5) * 2 + larut * r * Math.cos(a + x * .5), yb = t < 0 ? 0 : 92 + jatuh * (Y + 14 - 92) * (1 - larut) + larut * (Y - 92 + r * Math.sin(a + x * .5));
        if(t >= 0) o += `<circle cx="${r1(xb)}" cy="${r1(yb)}" r="${r1(3.3 - 1 * larut)}" fill="${larut > .5 ? U : warnaButir}" stroke="${larut > .5 ? 'none' : '#8b93a6'}" stroke-width=".8"/>`;
      }
      o += gambar('gelas', 7, 88, 134, 146) + `<path d="M59 62C59 82 108 68 108 96" fill="none" stroke="${SAMAR}" stroke-width="2.6"/><path d="M108 94V196" stroke="#5b6374" stroke-width="5" stroke-linecap="round"/><path d="M108 96V194" stroke="#dfe4ec" stroke-width="2" stroke-linecap="round"/>` + layarTermo(14, 4, T);
      if(t >= 1) o += panahKalor(X, Y, 25, kalor() / 12 * Math.min(1, x - 1), [180, 90, 270, 0], 20);
      o += kecil(148, 20, 'perubahan suhu (°C)', 'start') + `<path d="M${NOL} 32V222" stroke="var(--ink)" stroke-width="1.6"/>`;
      ZAT.forEach(([n], i) => {
        const y = 38 + i * 38, c = catatan[i]; if(i === zat) o += `<rect x="142" y="${y - 3}" width="216" height="36" rx="8" fill="${U}" fill-opacity=".1"/>`;
        o += teks(148, y + 14, n, 'style="text-anchor:start"') + (c ? kecil(148, y + 29, c[0] + ' g', 'start') : '');
        if(!c) o += kecil(NOL + 14, y + 20, '?'); else { const w = c[1] * SKALA; o += `<rect x="${r1(Math.min(NOL, NOL + w))}" y="${y + 4}" width="${r1(Math.abs(w))}" height="22" rx="3" fill="${w > 0 ? J : D}"/>` + kecil(w > 0 ? NOL + w + 5 : NOL + 6, y + 20, tanda(c[1]), 'start', 'var(--ink)'); }
      });
      o += `<path d="M${NOL} 32V222" stroke="var(--ink)" stroke-width="1.6"/>`; s.innerHTML = o;
      const [, nama] = ZAT[zat], q = kalor();
      if(t < 0) kata(`Isinya 100 g air bersuhu 28 °C. Zat di dalam <b>lingkaran ungu</b> nanti adalah sistemnya.`); else if(t < 3.4) kata(`${m.v} g ${nama} sedang larut\u00a0…`);
      else kata(q > 0 ? `${m.v} g ${nama} <b>melepas</b> ${tulis(q, 1)} kJ kalor ke airnya. Airnya menjadi lebih panas.` : `${m.v} g ${nama} <b>menyerap</b> ${tulis(-q, 1)} kJ kalor dari airnya. ${dTkecil() ? 'Perubahannya hampir tidak terasa.' : 'Airnya menjadi lebih dingin.'}`, 'ok');
    }
    const dTkecil = () => Math.abs(ubah()) < 2.5;
    function mulai(){ henti(); t = 0; henti = gerakkan(3.4, q => { t = q; segar(); }, () => { t = 3.4; catatan[zat] = [m.v, ubah()]; segar(); lapor(isi, {dT: ubah(), dingin: Object.values(catatan).filter(c => c[1] < 0).length}); }); }
    function ulang(){ henti(); t = -1; segar(); }
    tanda5(0); segar();
  });
  misi('larut', {panas: k => k.dT > 20, dingin: k => k.dingin >= 2, beku: k => k.dT < -10});

  /* ---------- 3. rekening energi: empat kejadian, dan tandanya ditebak sendiri ---------- */
  // silinder kaca bertorak di kotak 140 x 200, gambarnya sama dengan di bab Termodinamika (Fisika). h = tinggi gasnya, 0 sampai 14 satuan
  let nomorKaca = 0;
  const tabung = (x, y, s, h, gas, pekat) => { const a = 177.4 - 9.903 * h, b = 177.6, k = 'kacak' + ++nomorKaca; return `<g transform="translate(${r1(x)} ${r1(y)}) scale(${s})"><defs><linearGradient id="${k}"><stop offset="0" stop-color="#6f93ab" stop-opacity=".55"/><stop offset=".05" stop-color="#9fc0d2" stop-opacity=".16"/><stop offset=".13" stop-color="#fff" stop-opacity=".5"/><stop offset=".19" stop-color="#fff" stop-opacity=".06"/><stop offset=".8" stop-color="#9fc0d2" stop-opacity=".05"/><stop offset=".93" stop-color="#9fc0d2" stop-opacity=".2"/><stop offset="1" stop-color="#6f93ab" stop-opacity=".55"/></linearGradient></defs>`
    + gambar('silinder', 0, 0, 140, 200) + `<path d="M15 ${r1(a)}V${b}A55 7.6 0 0 0 125 ${b}V${r1(a)}Z" fill="${gas}" fill-opacity="${pekat}"/>` + gambar('torak', 0, a - 118.5, 140, 140)
    + `<path d="M11.8 14V${b}A58.2 8 0 0 0 128.2 ${b}V14Z" fill="url(#${k})"/><svg x="0" y="13" width="140" height="14" viewBox="0 13 140 14">${gambar('silinder', 0, 0, 140, 200)}</svg><svg x="0" y="181" width="140" height="19" viewBox="0 181 140 19">${gambar('silinder', 0, 0, 140, 200)}</svg></g>`; };
  buat('rekening', isi => {
    // [tulisan tombol, besaran, nilai, kalimat sesudah dipilih]
    const K = [['Menerima 90 J kalor', 'q', 90, 'Kalor <b>masuk</b> ke sistem, jadi q positif.'], ['Melepas 50 J kalor', 'q', -50, 'Kalor <b>keluar</b> dari sistem, jadi q negatif.'], ['Mendorong torak, 40 J', 'w', -40, 'Sistem mendorong udara di luar. Energinya keluar, jadi w negatif.'], ['Ditekan torak, 60 J', 'w', 60, 'Torak menekan sistem. Energinya masuk, jadi w positif.']];
    const pakai = [0, 0, 0, 0], s = bidang(isi, 236, 'Gas di dalam silinder bertorak dengan panah kalor dan kerja, dan batang energi sistemnya. Angkanya ada di bawah gambar.'), d = el(`<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(132px,1fr));gap:8px;margin-top:10px">${K.map(k => `<button type="button" class="btn sm" aria-pressed="false" style="white-space:normal">${rapat(k[0])}</button>`).join('')}</div>`), T = [...d.children]; isi.appendChild(d);
    const angka = hasil(isi, ['Kalor q (J)', 'Kerja w (J)', 'ΔE (J)']), kata = kabar(isi), jumlah = b => K.reduce((n, k, i) => n + (pakai[i] && k[1] === b ? k[2] : 0), 0); let lihat = {h: 8, E: 0}, henti = () => {}, akhir = '';
    const NOL = 138, SKALA = .62, X = 262;
    function lukis(h, E){
      const a = 177.4 - 9.903 * h, S = .8, X0 = 24, Y0 = 70, atas = Y0 + S * a, panas = batas(.3 + E / 300, .08, .75); let o = tabung(X0, Y0, S, h, U, panas.toFixed(2));
      for(let i = 0; i < 16; i++){ const x = X0 + S * (22 + 96 * acak(i + 3)), y = atas + 8 + (Y0 + S * 168 - atas - 10) * acak(i + 33); o += `<circle cx="${r1(x)}" cy="${r1(y)}" r="3" fill="${U}"/>`; }
      if(pakai[0]) o += panahTepi(X0 - 22, 196, X0 + 26, 196, D, 9) + teks(X0 - 2, 182, '90 J', warna(D)); if(pakai[1]) o += panahTepi(X0 + 86, 196, X0 + 134, 196, J, 6.5) + teks(X0 + 124, 182, '50 J', warna(J));
      const bawah = Y0 + S * (a - 88); if(pakai[2]) o += panahTepi(X0 + 28, bawah + 22, X0 + 28, bawah - 20, H, 6) + teks(X0 + 6, bawah + 2, "40 J", warna(H)); if(pakai[3]) o += panahTepi(X0 + 86, bawah - 22, X0 + 86, bawah + 24, H, 8) + teks(X0 + 111, bawah + 4, "60 J", warna(H));
      // batang energi: garis putus-putus = energi awal
      const y = NOL - E * SKALA; o += `<rect x="${X - 32}" y="${r1(y)}" width="64" height="${r1(222 - y)}" rx="4" fill="${U}" fill-opacity=".8"/><path d="M${X - 52} ${NOL}H${X + 84}" stroke="var(--ink)" stroke-width="1.8" stroke-dasharray="6 5"/>` + kecil(X + 38, NOL + (E < 0 ? -8 : 18), 'awalnya', 'start') + teks(X, 24, 'Energi sistem', 'style="font-size:13px"');
      if(Math.abs(E) > 4) o += panahTepi(X + 46, NOL, X + 46, y, U, 5) + kecil(X + 56, (NOL + y) / 2 + (E < 0 ? 12 : -2), tanda(Math.round(E)) + ' J', 'start', 'var(--ink)'); s.innerHTML = o;
    }
    function segar(i){
      const q = jumlah('q'), w = jumlah('w'), E = q + w, tuju = {h: 8 - (pakai[3] ? 2.6 : 0) + (pakai[2] ? 2.2 : 0), E}, dari = {...lihat}; henti(); T.forEach((b, j) => { b.setAttribute('aria-pressed', !!pakai[j]); b.classList.toggle('primary', !!pakai[j]); });
      angka(tanda(q), tanda(w), tanda(E)); akhir = i == null ? 'Pilih kejadian yang dialami sistem. Boleh lebih dari satu.' : (pakai[i] ? K[i][3] + ' ' : 'Kejadian itu dibatalkan. ') + `ΔE = ${kurung(q)} + ${kurung(w)} = ${tanda(E) || '0'} J.`; kata(akhir, i != null && pakai[i] ? 'ok' : '');
      henti = gerakkan(.7, t => { const p = 1 - (1 - t / .7) ** 3; lihat = {h: dari.h + (tuju.h - dari.h) * p, E: dari.E + (tuju.E - dari.E) * p}; lukis(lihat.h, lihat.E); }); if(i != null) lapor(isi, {q, w, E, n: pakai.filter(Boolean).length});
    }
    T.forEach((b, i) => { b.onclick = () => { pakai[i] = 1 - pakai[i]; segar(i); }; }); segar();
  });
  misi('rekening', {naik: k => k.E > 0 && k.q <= 0, turun: k => k.E === -90, tetap: k => k.E === 0 && k.n > 1});

  /* ---------- 4. dua tingkat entalpi yang bisa diseret ---------- */
  buat('tingkat', isi => {
    const s = bidang(isi, 278, 'Diagram dengan dua tingkat entalpi, reaktan dan produk, dan termometer lingkungannya. Angkanya ada di bawah gambar.'), g = Alat.svg('g', {}, s), Y = h => 246 - (h - 100) * .46, XR = 44, XP = 172, L = 80;
    const k = kendali(isi, 1), a = geser(k, 'Entalpi reaktan', [100, 500, 10, 300], v => v + ' kJ', segar), b = geser(k, 'Entalpi produk', [100, 500, 10, 380], v => v + ' kJ', segar), angka = hasil(isi, ['ΔH (kJ)', 'Kalornya']), kata = kabar(isi);
    const pegang = [[a, XR], [b, XP]].map(([p, x]) => { const e = Alat.svg('rect', {x: x - 4, width: L + 8, height: 52, fill: 'transparent'}, s); Alat.seret(s, e, (_, y) => { p.v = batas(Math.round((246 - y) / 4.6) * 10 + 100, 100, 500); segar(); }); return e; });
    function segar(){
      const hr = a.v, hp = b.v, d = hp - hr, yr = Y(hr), yp = Y(hp); let o = '';
      for(let v = 100; v <= 500; v += 100) o += `<path d="M36 ${r1(Y(v))}H256" stroke="var(--line)"/>` + kecil(31, Y(v) + 4.5, v, 'end');
      o += `<path d="M36 264V34" stroke="var(--ink)" stroke-width="1.8"/><path d="M36 26L31 37H41Z" fill="var(--ink)"/>` + kecil(6, 15, 'entalpi H (kJ)', 'start');
      if(d) o += `<path d="M${XR + L} ${r1(yr)}H${XP}" stroke="${U}" stroke-width="1.8" stroke-dasharray="5 4"/>` + (Math.abs(yp - yr) > 6 ? panahTepi(139, yr, 139, yp, U, 6) : '') + teks(158, (yr + yp) / 2 + 5, 'ΔH', warna(U));
      for(const [x, y, n, h] of [[XR, yr, 'reaktan', hr], [XP, yp, 'produk', hp]]) o += `<rect x="${x}" y="${r1(y - 6)}" width="${L}" height="12" rx="4" fill="${U}"/><path d="M${x + L / 2 - 9} ${r1(y - 1.5)}h18m-18 3h18" stroke="#fff" stroke-width="1.4" stroke-opacity=".8"/>` + teks(x + L / 2, y - 13, n) + kecil(x + L / 2, y + 22, h);
      // termometer lingkungan, dan panah kalor dari atau ke sistem
      const T = 128 + d * .14; o += `<rect x="320" y="58" width="13" height="138" rx="6.5" fill="#fff" stroke="#7d8798" stroke-width="1.6"/><path d="M326.5 198V${r1(T)}" stroke="#d9372e" stroke-width="5" stroke-linecap="round"/><circle cx="326.5" cy="202" r="10" fill="#d9372e" stroke="#7d8798" stroke-width="1.6"/><path d="M316 128h-6" stroke="${SAMAR}" stroke-width="1.6"/>` + kecil(322, 232, 'lingkungan');
      if(d) o += (d < 0 ? panahTepi(262, 156, 310, 156, J, 3 + Math.abs(d) / 60) : panahTepi(310, 156, 262, 156, D, 3 + d / 60)) + teks(285, 140, 'kalor', warna(d < 0 ? J : D, 'font-size:13px'));
      g.innerHTML = o; pegang[0].setAttribute('y', r1(yr - 26)); pegang[1].setAttribute('y', r1(yp - 26)); angka(tanda(d), d ? d < 0 ? 'keluar' : 'masuk' : '–');
      kata(d < 0 ? `Entalpi sistem <b>turun</b> ${-d} kJ. Selisihnya keluar sebagai kalor. Reaksinya eksotermik.` : d ? `Entalpi sistem <b>naik</b> ${d} kJ. Selisihnya diambil dari lingkungan. Reaksinya endotermik.` : 'Kedua tingkatnya sama tinggi, jadi tidak ada kalor yang keluar atau masuk.', d ? 'ok' : ''); lapor(isi, {d, hr});
    }
    segar();
  });
  // misi ketiga membandingkan dengan tingkat reaktan yang dipakai saat −150 kJ tercapai pertama kali
  const tingkat150 = []; misi('tingkat', {ekso: k => k.d === -150 && (tingkat150.push(k.hr), true), endo: k => k.d === 100, sama: k => k.d === -150 && tingkat150.some(h => Math.abs(h - k.hr) >= 40)});

  /* ---------- 5. persamaan termokimia yang dikalikan dan dibalik ---------- */
  // atom digambar sebagai bola; warnanya sama di seluruh bab Kimia
  const ATOM = {H: '#f4f6fa', C: '#3a3f4b', N: '#3a62d8', O: '#d9302c', Cl: '#3fae5a', F: '#a9d65a', S: '#e8c22a', Fe: '#c07a3e', Ca: '#9a8fb5'}, atom = (x, y, r, j) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r)}" fill="${ATOM[j]}" stroke="${j === 'H' ? '#8b93a6' : 'rgba(10,14,30,.45)'}" stroke-width="1"/>`;
  // molekul kecil di sekitar (0, 0), daftar [atom, x, y, jari-jari]
  const MOLEKUL = {N2: [['N', -4.4, 0, 6], ['N', 4.4, 0, 6]], H2: [['H', -3.8, 0, 4.8], ['H', 3.8, 0, 4.8]], O2: [['O', -4.4, 0, 6], ['O', 4.4, 0, 6]], NH3: [['H', -7, 4.4, 4], ['H', 7, 4.4, 4], ['N', 0, 0, 6.2], ['H', 0, 6.4, 4]]};
  const molekul = (n, x, y, s = 1) => MOLEKUL[n].map(([j, a, b, r]) => atom(x + a * s, y + b * s, r * s, j)).join('');
  const pecahan = n => n % 1 ? (n > 1 ? Math.floor(n) : '') + '½' : String(n);
  buat('persamaan', isi => {
    const KALI = [.5, 1, 2, 3], UBIN = 25, tandaKali = segmen(isi, 'Kalikan persamaannya', ['× ½', '× 1', '× 2', '× 3'], i => { kali = KALI[i]; segar(); }), tandaArah = segmen(isi, 'Arah reaksi', ['Maju', 'Dibalik'], i => { balik = i; segar(); }); isi.lastElementChild.style.marginTop = '8px'; let kali = 1, balik = 0;
    const s = bidang(isi, 214, 'Ubin-ubin mol nitrogen, hidrogen, dan amonia, dan batang kalor yang keluar atau masuk. Angkanya ada di bawah gambar.'), kata = kabar(isi); s.style.marginTop = '12px';
    // satu ubin = 1 mol, setengah ubin = ½ mol
    const tumpuk = (n, banyak, x) => { const kolom = Math.min(3, banyak), kiri = x + (78 - kolom * UBIN - 1.5 * (Math.ceil(kolom) - 1)) / 2, atas = 53.5 - Math.ceil(banyak / 3) * (UBIN + 1.5) / 2; let o = ''; for(let i = 0; i < Math.ceil(banyak); i++){ const lebar = Math.min(1, banyak - i) * UBIN, a = r1(kiri + (i % 3) * (UBIN + 1.5)), b = r1(atas + Math.floor(i / 3) * (UBIN + 1.5)); o += `<svg x="${a}" y="${b}" width="${lebar}" height="${UBIN}" viewBox="0 0 ${lebar} ${UBIN}"><rect x=".8" y=".8" width="${UBIN - 1.6}" height="${UBIN - 1.6}" rx="5" fill="var(--surface-2)" stroke="var(--line-2)" stroke-width="1.4"/>${molekul(n, UBIN / 2, UBIN / 2 - (n === 'NH3' ? 2 : 0), .92)}</svg>`; } return o; };
    function segar(){
      const K = [['N2', 'N₂', 1], ['H2', 'H₂', 3], ['NH3', 'NH₃', 2]].map(([a, b, c]) => [a, b, c * kali]), X = balik ? [164, 262, 14] : [14, 112, 258], dH = (balik ? 92 : -92) * kali, w = balik ? D : J, tulisan = ([, n, c]) => (c === 1 ? '' : pecahan(c)) + n; let o = '';
      K.forEach(([a, , c], i) => { o += tumpuk(a, c, X[i]) + teks(X[i] + 38, 116, tulisan(K[i]), 'style="font-size:16px"'); });
      o += teks(balik ? 252 : 102, 58, '+', 'style="font-size:18px"') + panahTepi(balik ? 104 : 202, 53, balik ? 152 : 248, 53, 'var(--ink)', 3.5);
      const L = Math.abs(dH) * 1.1; o += kecil(14, 152, `kalor yang ${balik ? 'masuk' : 'keluar'}`, 'start') + `<rect x="14" y="160" width="330" height="24" rx="5" fill="var(--surface-2)" stroke="var(--line-2)"/><rect x="14" y="160" width="${r1(L)}" height="24" rx="5" fill="${w}"/>` + (L > 90 ? teks(14 + L / 2, 177, desimal(Math.abs(dH)) + ' kJ', 'style="fill:#fff;stroke:none"') : teks(20 + L, 177, desimal(Math.abs(dH)) + ' kJ', 'style="text-anchor:start;stroke:none"')) + [0, 100, 200, 300].map(v => kecil(14 + v * 1.1, 203, v)).join('');
      s.innerHTML = o; const kiri = balik ? tulisan(K[2]) : tulisan(K[0]) + ' + ' + tulisan(K[1]), kanan = balik ? tulisan(K[0]) + ' + ' + tulisan(K[1]) : tulisan(K[2]);
      kata(`${kiri} → ${kanan}<br><b>ΔH = ${tanda(dH)} kJ</b>`, kali !== 1 || balik ? 'ok' : ''); lapor(isi, {kali, balik});
    }
    tandaKali(1); tandaArah(0); segar();
  });
  misi('persamaan', {separuh: k => !k.balik && k.kali === .5, balik: k => k.balik && k.kali === 2, besar: k => !k.balik && k.kali === 3});

  /* ---------- 6. ke mana kalor reaksinya pergi: tiga wadah ---------- */
  // badan air yang bentuknya bebas (d = isi atribut d); warnanya mengikuti suhu seperti di alat pelarutan
  const airPanas = (d, T, awal = 28, rentang = 26) => { const u = batas((T - awal) / rentang, -1, 1), k = Math.min(1, Math.abs(u) * 1.5); return `<path d="${d}" fill="${AIR}" fill-opacity="${(.5 * (1 - k)).toFixed(2)}"/>` + (k ? `<path d="${d}" fill="${u > 0 ? '#f08a5c' : '#3a63d6'}" fill-opacity="${(.5 * k).toFixed(2)}"/>` : ''); };
  // gelas: [gambar, lebar, tinggi, letak x, letak y, tengah, setengah lebar di dasar, tambahan lebar setiap satuan tinggi, y dasar, x termometer], digambar 1,08 kali
  const GELAS = {kaca: ['gelas', 110, 120, 25, 99, 55, 41, 0, 112, 78], styro: ['styro', 110, 120, 25, 99, 55, 27.5, .087, 112, 71], ganda: ['styro-ganda', 130, 140, 14, 80, 65, 27.5, .095, 126, 84]};
  const isiGelas = (j, penuh, T, awal) => { const [, , , X, Y, c, hw, k, dasar] = GELAS[j], h = 18 + 62 * penuh, S = 1.08, q = (a, b) => `${r1(X + S * a)} ${r1(Y + S * b)}`, atas = hw + k * h; return airPanas(`M${q(c - atas, dasar - h)}L${q(c - hw, dasar - 4)}Q${q(c - hw, dasar)} ${q(c - hw + 4, dasar)}L${q(c + hw - 4, dasar)}Q${q(c + hw, dasar)} ${q(c + hw, dasar - 4)}L${q(c + atas, dasar - h)}Z`, T, awal, 13); };
  const wadahGelas = j => { const [n, w, h, X, Y] = GELAS[j]; return gambar(n, X, Y, 1.08 * w, 1.08 * h); };
  // termometer digital di atas gelas, kabel dan batangnya masuk ke larutan
  const ukurSuhu = (j, T, x = 14, y = 2) => { const a = GELAS[j][3] + 1.08 * GELAS[j][9]; return `<path d="M${x + 45} ${y + 57}C${x + 45} ${y + 76} ${r1(a)} ${y + 58} ${r1(a)} ${y + 84}" fill="none" stroke="${SAMAR}" stroke-width="2.6"/><path d="M${r1(a)} ${y + 82}V200" stroke="#5b6374" stroke-width="5" stroke-linecap="round"/><path d="M${r1(a)} ${y + 84}V198" stroke="#dfe4ec" stroke-width="2" stroke-linecap="round"/>` + layarTermo(x, y, T); };
  buat('kalorimeter', isi => {
    // reaksinya melepas 6.000 J. C wadah dan kalor yang lolos selama kira-kira 3 menit dinyatakan sebagai J/°C
    const Q = 6000, T0 = 28, W = [['kaca', 88, 50, 'gelas kaca'], ['styro', 8, 27, 'gelas styrofoam'], ['ganda', 10, 9, 'gelas ganda bertutup']]; let w = 0, t = -1, henti = () => {};
    const tandaW = segmen(isi, 'Wadah', ['Kaca', 'Styrofoam', 'Ganda + tutup'], i => { w = i; ulang(); }); rapatkan(isi, '8px 9px'); const s = bidang(isi, 240, 'Wadah berisi air dengan termometer, dan batang yang menunjukkan ke mana 6.000 joule kalor reaksi pergi. Angkanya ada di bawah gambar.'); s.style.marginTop = '12px';
    const m = geser(kendali(isi), 'Massa air', [50, 200, 25, 100], v => v + ' g', ulang); deret(isi, ['Mulai reaksi', mulai, 1], ['Ulangi', ulang]); const kata = kabar(isi);
    const hitung = () => { const [, C, G] = W[w], dT = Math.round(Q / (4.2 * m.v + C + G) * 10) / 10, air = 4.2 * m.v * dT, wadah = C * dT; return {dT, air, wadah, udara: Math.max(0, Q - air - wadah)}; };
    function segar(){
      const j = W[w][0], x = Math.max(0, t), f = t < 0 ? 0 : t >= 3 ? 1 : (1 - Math.exp(-x / .8)) / (1 - Math.exp(-3 / .8)), k = hitung(), T = T0 + k.dT * f, X = 70, Y = 197; let o = isiGelas(j, m.v / 200, T, T0) + lingkaran(X, Y, 15);
      for(let i = 0; i < 9; i++){ const a = acak(i) * 6.283 + x * 2.2, r = 10.5 * Math.sqrt(acak(i + 60)); o += `<circle cx="${r1(X + r * Math.cos(a))}" cy="${r1(Y + r * Math.sin(a))}" r="2.2" fill="${U}"/>`; }
      o += wadahGelas(j) + ukurSuhu(j, T); if(t > .3 && t < 3) o += panahKalor(X, Y, 15, .5, [180, 270, 0], 15);
      if(t > 1){ const l = batas(2 + k.udara / 100, 2.4, 8); o += panahTepi(30, 170, 5, 158, J, l) + panahTepi(139, 170, 164, 158, J, l); }
      // batang 6.000 J, dari bawah: air, wadah, udara
      const BX = 200, BY = 226, TIN = 180 / Q; o += `<rect x="${BX}" y="${BY - 180}" width="46" height="180" rx="4" fill="var(--surface-2)" stroke="${J}" stroke-width="1.6" stroke-dasharray="5 4"/>` + teks(BX + 46, 20, 'Kalor reaksi', 'style="text-anchor:end"') + teks(BX + 46, 38, '6.000 J', warna(J, 'text-anchor:end')); let y = BY, ly = BY + 12;
      for(const [n, v, c] of [['air', k.air, AIR], ['wadah', k.wadah, '#8b93a6'], ['udara', k.udara, J]]){
        const h = v * f * TIN; y -= h; o += `<rect x="${BX}" y="${r1(y)}" width="46" height="${r1(h)}" fill="${c}"/>`;
        if(t >= 3){ ly = Math.min(ly - 34, y + h / 2 + (n === 'air' ? 0 : 4)); o += `<path d="M${BX + 46} ${r1(y + h / 2)}L${BX + 56} ${r1(ly - 3)}" stroke="${SAMAR}" stroke-width="1.4"/>` + kecil(BX + 60, ly - 6, n, 'start') + teks(BX + 60, ly + 10, tulis(Math.round(v)) + ' J', 'style="text-anchor:start"'); }
      }
      s.innerHTML = o;
      if(t < 0) kata(`${m.v} g air di ${W[w][3]}. Reaksinya terjadi di dalam <b>lingkaran ungu</b>.`); else if(t < 3) kata('Kalor mengalir dari reaksi ke sekitarnya\u00a0…');
      else kata(`Dari termometer: ${m.v} × 4,2 × ${tulis(k.dT, 1)} = <b>${tulis(Math.round(k.air))} J</b>. Yang luput dari hitungan ${tulis(Math.round(Q - k.air))} J.`, 'ok');
    }
    function mulai(){ henti(); t = 0; henti = gerakkan(3, q => { t = Math.min(q, 2.99); segar(); }, () => { t = 3; segar(); const k = hitung(); lapor(isi, {dT: k.dT, air: k.air}); }); }
    function ulang(){ henti(); t = -1; segar(); }
    tandaW(0); segar();
  });
  misi('kalorimeter', {luput: k => 6000 - k.air > 1200, tepat: k => k.air > 5700, panas: k => k.dT > 20});

  /* ---------- 7. asam dan basa dicampur: kalor dibagi mol yang bereaksi ---------- */
  buat('netral', isi => {
    // HCl dan NaOH 2 M, 57 kJ per mol air yang terbentuk; massa jenis larutan 1 g/mL. Satu ubin = 0,05 mol = 25 mL
    const T0 = 28, s = bidang(isi, 240, 'Kalorimeter berisi campuran asam dan basa, dan ubin-ubin mol HCl dan NaOH yang berpasangan. Angkanya ada di bawah gambar.'), k = kendali(isi, 1), A = geser(k, 'HCl 2 M', [25, 100, 25, 50], v => v + ' mL', ulang), B = geser(k, 'NaOH 2 M', [25, 100, 25, 100], v => v + ' mL', ulang);
    deret(isi, ['Campurkan', mulai, 1], ['Ulangi', ulang]); const angka = hasil(isi, ['Kalor (kJ)', 'Mol bereaksi', 'ΔH (kJ/mol)']), kata = kabar(isi); let t = -1, henti = () => {}; const pernah = new Set();
    const hitung = () => { const a = A.v / 25, b = B.v / 25, n = Math.min(a, b) * .05, V = A.v + B.v, dT = Math.round(57000 * n / (V * 4.2) * 10) / 10, q = V * 4.2 * dT; return {a, b, n, V, dT, q, H: q / n / 1000}; };
    const ubin = (x, y, w, n, c) => `<rect x="${r1(x)}" y="${r1(y)}" width="${w}" height="30" rx="7" fill="${c}" stroke="var(--surface)" stroke-width="1.5"/>` + teks(x + w / 2, y + 20, n, 'style="fill:#fff;stroke:none"');
    function segar(){
      const h = hitung(), x = Math.max(0, t), gerak = batas(x / .9, 0, 1), f = t < 0 ? 0 : t >= 3 ? 1 : batas(1 - Math.exp(-(x - .8) / .6), 0, 1), p = Math.min(h.a, h.b), T = T0 + h.dT * f; let o = isiGelas('ganda', h.V / 200, T, T0);
      if(t > .8 && t < 3) o += panahKalor(76, 180, 8, .5, [150, 30, 270], 22); o += wadahGelas('ganda') + ukurSuhu('ganda', T) + kecil(268, 16, '1 ubin = 0,05 mol');
      for(let i = 0; i < 4; i++){
        const y = 196 - 38 * i, jadi = i < p, g = jadi ? gerak * 28 : 0;
        if(jadi && gerak >= 1) o += ubin(222, y, 92, 'H₂O', U) + (t < 3 ? panahTepi(326, y + 15, 354, y + 15, J, 5) : '');
        else { if(i < h.a) o += ubin(190 + g, y, 48, 'HCl', '#c8455a') + (t >= 3 ? kecil(244, y + 20, 'sisa', 'start') : ''); if(i < h.b) o += ubin(294 - g, y, 56, 'NaOH', '#2f8391') + (t >= 3 ? kecil(288, y + 20, 'sisa', 'end') : ''); }
      }
      s.innerHTML = o; const sisa = h.a === h.b ? '' : ` Sisa ${desimal(Math.abs(h.a - h.b) * .05)} mol ${h.a > h.b ? 'HCl' : 'NaOH'} tidak ikut bereaksi.`;
      if(t < 3) angka('?', '?', '?'); else angka(tanda(-h.q / 1000), desimal(h.n), tanda(-h.H));
      if(t < 0) kata(`HCl ${desimal(h.a * .05)} mol dan NaOH ${desimal(h.b * .05)} mol, suhunya 28 °C.`); else if(t < 3) kata('Satu HCl berpasangan dengan satu NaOH, dan kalornya keluar\u00a0…');
      else kata(`Larutan menerima ${h.V} × 4,2 × ${tulis(h.dT, 1)} = ${tulis(Math.round(h.q))} J dari ${desimal(h.n)} mol. Untuk 1 mol: <b>${tulis(h.H, 1)} kJ</b>.${sisa}`, 'ok');
    }
    function mulai(){ henti(); t = 0; henti = gerakkan(3, q => { t = Math.min(q, 2.99); segar(); }, () => { t = 3; segar(); const h = hitung(); pernah.add(h.n.toFixed(2)); lapor(isi, {dT: h.dT, a: h.a, b: h.b, macam: pernah.size}); }); }
    function ulang(){ henti(); t = -1; segar(); }
    segar();
  });
  misi('netral', {panas: k => k.dT > 13, sisa: k => k.b > k.a, sama: k => k.macam >= 2});

  /* ---------- 8. kalorimeter bom: dikalibrasi dulu, lalu dipakai mengukur makanan ---------- */
  buat('bom', isi => {
    // [nama, kJ/g, warna contoh]; kapasitas kalor bom beserta airnya 8,0 kJ/°C, dan itu harus dicari dulu dengan asam benzoat (26,4 kJ/g)
    const ZAT = [['asam benzoat', 26.4, '#f4f6fa'], ['gula', 16.5, '#ffffff'], ['kerupuk', 21, '#f2dfb0'], ['minyak', 39.5, '#e9b83a']], C = 8, T0 = 27, X0 = 2, Y0 = 30, S = 1.18; let z = 0, t = -1, tahuC = 0, henti = () => {}; const tahu = [1, 0, 0, 0];
    const tanda4 = segmen(isi, 'Contoh', ['Benzoat', 'Gula', 'Kerupuk', 'Minyak'], i => { z = i; ulang(); }); rapatkan(isi); const s = bidang(isi, 236, 'Kalorimeter bom terbelah dengan termometer, dan daftar kalor pembakaran setiap gram zat. Angkanya ada di bawah gambar.'); s.style.marginTop = '12px';
    const m = geser(kendali(isi), 'Massa contoh', [.5, 1.5, .25, 1], v => desimal(v) + ' g', ulang); deret(isi, ['Bakar', mulai, 1], ['Ganti contoh', ulang]); const kata = kabar(isi), naik = () => Math.round(ZAT[z][1] * m.v / C * 100) / 100, P = (x, y) => `${r1(X0 + S * x)} ${r1(Y0 + S * y)}`;
    const nyala = (x, y, t2, l, w) => `<path d="M${P(x, y)}C${P(x - l * 1.5, y - t2 * .25)} ${P(x - l * .5, y - t2 * .55)} ${P(x, y - t2)}C${P(x + l * .5, y - t2 * .55)} ${P(x + l * 1.5, y - t2 * .25)} ${P(x, y)}Z" fill="${w}"/>`;
    function segar(){
      const x = Math.max(0, t), f = t < 0 ? 0 : t >= 4 ? 1 : (1 - Math.exp(-Math.max(0, x - .5) / .8)) / (1 - Math.exp(-3.5 / .8)), dT = naik(), T = T0 + dT * f, api = t >= .3 && t < 2.2 ? Math.min(1, (x - .3) / .25, (2.2 - x) / .7) : 0, habis = t < 0 ? 0 : batas((x - .4) / 1.6, 0, 1); let o = airPanas(`M${P(27, 46)}V${r1(Y0 + S * 151)}H${r1(X0 + S * 143)}V${r1(Y0 + S * 46)}Z`, T, T0, 2.5);
      o += `<path d="M${P(60, 72)}V${r1(Y0 + S * 134)}H${r1(X0 + S * 110)}V${r1(Y0 + S * 72)}Z" fill="var(--surface)"/>` + (api ? `<path d="M${P(60, 72)}V${r1(Y0 + S * 134)}H${r1(X0 + S * 110)}V${r1(Y0 + S * 72)}Z" fill="${J}" fill-opacity="${(.35 * api).toFixed(2)}"/>` : '');
      for(let i = 0; i < 11; i++) if(acak(i + 5) > habis * .75){ const a = 65 + 40 * acak(i) + 1.5 * Math.sin(3 * x + i), b = 79 + 32 * acak(i + 21) + 1.5 * Math.cos(2.4 * x + i), q = acak(i + 50) * 6.28; o += [-1, 1].map(k => `<circle cx="${r1(X0 + S * (a + k * 1.5 * Math.cos(q)))}" cy="${r1(Y0 + S * (b + k * 1.5 * Math.sin(q)))}" r="2.3" fill="${ATOM.O}"/>`).join(''); }
      if(habis < .95) o += `<ellipse cx="${r1(X0 + S * 85)}" cy="${r1(Y0 + S * 121.5)}" rx="${r1(S * (4 + 4.5 * m.v / 1.5) * (1 - .5 * habis))}" ry="${r1(S * (3 + 3 * m.v / 1.5) * (1 - habis))}" fill="${habis > .3 ? '#3b2a22' : ZAT[z][2]}" stroke="#8b7a5a" stroke-width=".8"/>`;
      o += `<svg x="${X0}" y="${Y0}" width="${170 * S}" height="${170 * S}" viewBox="0 0 170 170">${gambar('bom', 0, 0, 170, 170)}</svg>`; 
      if(api) o += nyala(85, 124, 34 * api + 3 * Math.sin(19 * x), 9, '#ff7a1a') + nyala(85, 124, 23 * api + 2 * Math.sin(23 * x + 1), 6, '#ffb52e') + nyala(85, 124, 12 * api, 3.4, '#fff0a8');
      if(t > .6 && t < 4) o += [[50, 100, 34, 100], [120, 100, 136, 100], [85, 141, 85, 150]].map(([a, b, c, d]) => panahTepi(X0 + S * a, Y0 + S * b, X0 + S * c, Y0 + S * d, J, 5)).join('');
      const px = X0 + S * 127; o += `<path d="M258 68C258 92 214 84 200 48S${px} 8 ${px} 34" fill="none" stroke="${SAMAR}" stroke-width="2.6"/><path d="M${px} 32V${r1(Y0 + S * 118)}" stroke="#5b6374" stroke-width="5" stroke-linecap="round"/><path d="M${px} 34V${r1(Y0 + S * 117)}" stroke="#dfe4ec" stroke-width="2" stroke-linecap="round"/>` + gambar('termo', 206, 0, 108, 67.2) + teks(260, 34, tulis(T, 2) + ' °C', 'style="fill:#1d2a1d;stroke:none;font-size:17px"');
      o += kecil(214, 104, 'kalor tiap gram (kJ)', 'start'); ZAT.forEach(([n, q], i) => { const y = 112 + 31 * i, ada = tahu[i], w = ada ? q * 2.35 : 0; if(i === z) o += `<rect x="209" y="${y}" width="149" height="30" rx="7" fill="${J}" fill-opacity=".13"/>`; o += kecil(214, y + 12, n, 'start', 'var(--ink)') + (ada ? `<rect x="214" y="${y + 16}" width="${r1(w)}" height="10" rx="3" fill="${J}"/>` : '') + kecil(214 + w + (ada ? 5 : 0), y + 26, ada ? tulis(q, 1) : '?', 'start'); });
      s.innerHTML = o; const nama = ZAT[z][0], q = C * dT, g = desimal(m.v) + ' g';
      if(t < 0) kata(tahuC ? `Kapasitas kalor alat ini <b>8,0 kJ/°C</b>. Isi bomnya ${g} ${nama}.` : 'Kapasitas kalor alat ini belum diketahui. Asam benzoat melepas 26,4 kJ setiap gram.'); else if(t < 4) kata(x < .5 ? 'Kawat pemicunya menyala\u00a0…' : 'Kalornya berpindah ke baja dan air\u00a0…');
      else if(!z) kata(`Kalornya ${desimal(m.v)} × 26,4 = ${tulis(26.4 * m.v, 1)} kJ, dan suhunya naik ${tulis(dT, 2)} °C. Kapasitas kalornya ${tulis(26.4 * m.v, 1)} ÷ ${tulis(dT, 2)} = <b>${tulis(26.4 * m.v / dT, 1)} kJ/°C</b>.`, 'ok');
      else if(!tahuC) kata(`Suhunya naik ${tulis(dT, 2)} °C, tetapi kalornya belum bisa dihitung. Bakar asam benzoat dulu.`, 'salah');
      else kata(`Kalornya 8,0 × ${tulis(dT, 2)} = ${tulis(q, 1)} kJ dari ${g} ${nama}. Setiap gram melepas <b>${tulis(q / m.v, 1)} kJ</b>.`, 'ok');
    }
    function mulai(){ henti(); t = 0; henti = gerakkan(4, q => { t = Math.min(q, 3.99); segar(); }, () => { t = 4; if(!z) tahuC = 1; else if(tahuC) tahu[z] = 1; segar(); lapor(isi, {C: tahuC, dT: naik(), dua: tahu[1] && tahu[3]}); }); }
    function ulang(){ henti(); t = -1; segar(); }
    tanda4(0); segar();
  });
  misi('bom', {kalibrasi: k => k.C, tinggi: k => k.dT > 5, banding: k => k.dua});
})();
