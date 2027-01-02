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
  const rapat = t => t.replace(/ ([=×+−:<>≈·→]) /g, '\u00a0$1\u00a0').replace(/(\d) (?=(?:pm|nm|kJ|J|Hz|kV|V|A|mg|K|sma|kali|elektron|proton|neutron|orbital|juta|ribu|C\/kg|tahun)(?![\p{L}\d]))/gu, '$1\u00a0');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const tombol = (isi, ...isinya) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return isinya.map(([t, fn, aria]) => { const b = el(`<button type="button" class="btn sm"${aria ? ` aria-label="${aria}"` : ''}>${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  // pilihan yang banyak: tombolnya dirapatkan supaya sebaris di HP
  const pilihan = (isi, label, nama, pilih) => { const t = segmen(isi, label, nama, pilih); isi.lastChild.querySelectorAll('button').forEach(b => { b.style.padding = `8px ${nama.length > 3 ? 6 : 9}px`; b.style.minWidth = '44px'; }); return t; };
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

  /* ---------- 2. percobaan Geiger dan Marsden. Jumlahnya dari rumus hamburan Rutherford untuk alfa 5,5 MeV dan
     1,2 × 10²² atom per m² (setebal dua lembar emas tipis), dengan banyak atom yang sama di keempat logam. ---------- */
  const LOGAM = [['Aluminium', 'Al', 13, '#aab6c4'], ['Tembaga', 'Cu', 29, '#d98a5a'], ['Perak', 'Ag', 47, '#c3ccd8'], ['Emas', 'Au', 79, '#f0c23f']];
  const cacah = m => { if(m > 60){ const z = Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(2 * Math.PI * Math.random()); return Math.max(0, Math.round(m + z * Math.sqrt(m))); } let n = 0, q = Math.random(); while(q > Math.exp(-m)){ n++; q *= Math.random(); } return n; };
  buat('tembak', isi => {
    let n = 3, juta = 0, jml = [0, 0, 0], titik = [], jejak = [], henti = null, akhir = null; const data = LOGAM.map(() => [0, 0]), CX = 176, CY = 90, R = 76;
    const pilih = pilihan(isi, 'Logam', LOGAM.map(x => x[0]), i => { tuntas(); n = i; kosong(); segar(); }), s = bidang(isi, 280, 'Partikel alfa ditembakkan dari kiri ke lembaran logam. Layar melingkar di sekelilingnya mencatat arah setiap partikel.'); s.style.marginTop = '10px';
    const [dasar, atas] = lapis(s, ''), kata = (tombol(isi, ['Tembakkan 10 juta', mulai], ['↺', () => { tuntas(); kosong(); data.forEach(x => x.fill(0)); segar(); }, 'Ulangi dari awal']), kabar(isi));
    const kosong = () => { juta = 0; jml = [0, 0, 0]; titik = []; }, tuntas = () => { if(henti){ henti(); henti = null; akhir(); } }, sudut = (a, r = R) => [CX + r * Math.cos(a), CY + r * Math.sin(a)], acak = (a, b) => a + (b - a) * Math.random();
    const pada = (P, u) => { const L = P.slice(1).map((q, i) => Math.hypot(q[0] - P[i][0], q[1] - P[i][1])); let d = u * L.reduce((a, b) => a + b); for(let i = 0; i < L.length; i++){ if(d <= L[i]) return [0, 1].map(k => P[i][k] + (P[i + 1][k] - P[i][k]) * d / L[i]); d -= L[i]; } return P[P.length - 1]; };
    function mulai(){
      tuntas(); const z = (LOGAM[n][2] / 79) ** 2, balik = cacah(162 * z), belok = cacah(21000 * z), baru = [];
      for(let i = 0; i < 26; i++){ const y = acak(CY - 34, CY + 34), a = Math.asin((y - CY) / R) + acak(-.09, .09); baru.push([[[46, y * .25 + CY * .75], [CX, y], sudut(a)], a, 0]); }
      const tepi = (banyak, a, b, jenis) => { for(let i = 0; i < banyak; i++){ const t = (Math.random() < .5 ? 1 : -1) * acak(a, b), x = CX + 22 * (Math.floor(Math.random() * 3) - 1), y = CY + 22 * Math.round(acak(-1.4, 1.4)); baru.push([[[46, CY], [x, y], sudut(t)], t, jenis]); } };
      tepi(Math.max(1, Math.round(belok / 1800)), .5, 1.45, 1); tepi(balik ? Math.max(1, Math.round(balik / 18)) : 0, 1.75, 2.75, 2); baru.forEach(x => { x.mulai = acak(0, 1.5); });
      akhir = () => { juta += 10; data[n][0] += balik; data[n][1]++; jml = [jml[0] + 1e7 - belok - balik, jml[1] + belok, jml[2] + balik]; titik = [...titik, ...baru.map(x => [x[1], x[2]])].slice(-150); jejak = []; henti = null; segar(); };
      henti = gerakkan(2.3, t => { jejak = baru.filter(x => t > x.mulai && t < x.mulai + .75).map(x => { const u = (t - x.mulai) / .75; return [pada(x[0], u), pada(x[0], Math.max(0, u - .16)), x[2]]; }); gambarkan(); }, () => { if(henti || DIAM) akhir(); });
    }
    function latar(){
      const [a, b] = [sudut(Math.PI - .3), sudut(Math.PI + .3)], W = LOGAM[n], atom = []; for(let i = -1; i < 2; i++) for(let j = -2; j < 3; j++) atom.push(`<circle cx="${CX + 22 * i}" cy="${CY + 22 * j}" r="10.6" fill="${W[3]}" fill-opacity=".38" stroke="${W[3]}" stroke-width="1.2"/><circle cx="${CX + 22 * i}" cy="${CY + 22 * j}" r="1.9" fill="#d9493a"/>`);
      dasar.innerHTML = garis(`M${r1(a[0])} ${r1(a[1])}A${R} ${R} 0 1 0 ${r1(b[0])} ${r1(b[1])}`, 'var(--line-2)', 9) + atom.join('') + `<rect x="8" y="${CY - 17}" width="38" height="34" rx="6" fill="#7f8897"/><rect x="40" y="${CY - 4}" width="8" height="8" rx="2" fill="#2b313c"/>` + kecil(32, CY + 33, 'sumber') + kecil(32, CY + 48, 'alfa');
    }
    function gambarkan(){
      const maks = 165, dicoba = data.filter(x => x[1]).length;
      atas.innerHTML = titik.map(([a, j]) => { const [x, y] = sudut(a); return `<circle cx="${r1(x)}" cy="${r1(y)}" r="2.6" ${warna(j === 2 ? BURUK : j ? J : H)}/>`; }).join('') + jejak.map(([p, q, j]) => garis(`M${r1(q[0])} ${r1(q[1])}L${r1(p[0])} ${r1(p[1])}`, BURUK, j ? 2.6 : 1.8, 'opacity=".8"') + `<circle cx="${r1(p[0])}" cy="${r1(p[1])}" r="${j ? 3.4 : 2.6}" ${warna(BURUK)}/>`).join('')
        + [[308, 82, 'hampir lurus', 0], [312, 18, 'berbelok', 1], [44, 18, 'berbalik', 2]].map(([x, y, t, j]) => kecil(x, y, t) + teks(x, y + 18, juta ? tulis(jml[j]) : '?', warna(juta ? [H, J, BURUK][j] : SAMAR))).join('')
        + kecil(180, 192, 'yang berbalik dari setiap 10 juta') + `<path d="M20 261H340" style="stroke:var(--line-2)" stroke-width="1.5"/>` + LOGAM.map((L, i) => { const x = 60 + 80 * i, v = data[i][1] ? data[i][0] / data[i][1] : 0, h = v / maks * 42; return `<rect x="${x - 17}" y="${r1(261 - h)}" width="34" height="${r1(h)}" ${warna(BURUK, `opacity:${i === n ? 1 : .55}`)}/>` + teks(x, 256 - h, data[i][1] ? tulis(v) : '?', warna(data[i][1] ? TINTA : SAMAR)) + kecil(x, 276, `${L[1]}, inti ${L[2]}+`, 'middle', i === n ? TINTA : SAMAR); }).join('');
      return dicoba;
    }
    function segar(){
      latar(); const dicoba = gambarkan();
      kata(!juta ? (data.some(x => x[1]) ? `Sekarang ${LOGAM[n][0].toLowerCase()}. Tembakkan, lalu bandingkan batangnya.` : 'Satu titik merah mewakili sekitar 18 partikel yang berbalik.') : dicoba === 4 ? 'Makin besar muatan intinya, makin banyak yang berbalik. Inti itulah yang menolak partikel alfa.' : `Dari ${juta} juta partikel, <b>${tulis(jml[2])}</b> berbalik arah. ${n === 3 ? 'Sisanya menembus emas.' : 'Bandingkan dengan logam lain.'}`, dicoba === 4 ? 'ok' : '');
      lapor(isi, {n, juta, balik: jml[2], dicoba});
    }
    pilih(3); segar();
  });
  misi('tembak', {lurus: k => k.n === 3 && k.juta > 0, balik: k => k.balik >= 300, logam: k => k.dicoba === 4});

  /* ---------- 3. mengenali sinar misterius dari berilium dengan tiga pengujian ---------- */
  buat('selidik', isi => {
    const SINAR = [['Elektron', '#2f62d9'], ['Proton', '#d9493a'], ['Sinar misterius', '#7d8798']], JAWAB = [['ke pelat +', 'tertahan', 'tertahan'], ['ke pelat −', 'tertahan', 'tertahan'], ['lurus', 'tembus', 'proton keluar']];
    let n = 0, u = 0, henti = null; const sudah = new Set(), tandaiS = pilihan(isi, 'Sinar yang diuji', ['Elektron', 'Proton', 'Misterius'], i => { n = i; jalan(); }), tandaiU = pilihan(isi, 'Benda uji', ['Pelat', 'Timbal', 'Parafin'], i => { u = i; jalan(); }), s = (isi.lastChild.style.marginTop = '8px', bidang(isi, 256, 'Sinar dari kiri melewati benda uji di tengah, lalu menuju detektor di kanan. Hasilnya dicatat di tabel.')); s.style.marginTop = '10px';
    const [dasar, atas] = lapis(s, ''), kata = kabar(isi), Y = 70, X0 = 62, X1 = 306;
    // lintasan tiap sinar: daftar titik, dan apa yang keluar dari parafin
    const jalur = () => { if(u === 0){ const a = [-.0062, .0022, 0][n], P = [[X0, Y]]; for(let x = 142; x <= X1; x += 6) P.push([x, x < 218 ? Y + a * (x - 142) ** 2 : Y + a * 76 ** 2 + a * 152 * (x - 218)]); return P.filter(p => p[1] > 14 && p[1] < 128); } return n < 2 ? [[X0, Y], [156, Y]] : u === 1 ? [[X0, Y], [X1, Y]] : [[X0, Y], [180, Y]]; };
    function latar(){
      const [, w] = SINAR[n], benda = u === 0 ? `<rect x="142" y="14" width="76" height="9" rx="3" fill="#d9493a"/><rect x="142" y="118" width="76" height="9" rx="3" fill="#2f62d9"/>` + [160, 180, 200].map(x => teks(x, 38, '+', warna(BURUK)) + teks(x, 113, '−', warna(D))).join('') : u === 1 ? `<rect x="158" y="22" width="44" height="96" rx="5" fill="#7f8897"/><path d="M158 34H202M158 106H202" stroke="#626b7a" stroke-width="1.5"/>` : `<rect x="158" y="22" width="44" height="96" rx="9" fill="#f1e3c2" stroke="#d6c08e" stroke-width="1.5"/>` + [38, 56, 84, 102].map((y, i) => `<circle cx="${170 + (i % 2) * 20}" cy="${y}" r="4" fill="#d9493a" fill-opacity=".45"/>`).join('');
      dasar.innerHTML = `<rect x="10" y="${Y - 21}" width="48" height="42" rx="7" fill="#3c4656"/><rect x="50" y="${Y - 7}" width="11" height="14" rx="3" fill="${w}"/>` + kecil(34, Y + 38, 'sumber') + `<rect x="${X1}" y="18" width="16" height="104" rx="5" fill="#2b3545"/>` + kecil(330, 138, 'detektor', 'middle') + benda + (u ? kecil(180, 138, u === 1 ? 'timbal tebal' : 'lilin parafin') : kecil(180, 142, 'pelat bermuatan'));
    }
    function gambarkan(t, tuntas){
      const P = jalur(), w = SINAR[n][1], L = P.length - 1, d = p => p.map((q, i) => (i ? 'L' : 'M') + r1(q[0]) + ' ' + r1(q[1])).join(''), butir = (x, y, c, r = 4.2) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${c}" stroke="var(--surface)" stroke-width="1"/>`, titik = [];
      const kumulatif = [0]; for(let i = 1; i <= L; i++) kumulatif.push(kumulatif[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])); const total = kumulatif[L], di = v => { let i = 1; while(i < L && kumulatif[i] < v) i++; const f = Math.min(1, (v - kumulatif[i - 1]) / (kumulatif[i] - kumulatif[i - 1])); return [0, 1].map(k => P[i - 1][k] + (P[i][k] - P[i - 1][k]) * f); };
      for(let k = 0; k < 6; k++){ const v = (t - k * .28) * 260; if(v > 0 && v < total) titik.push(butir(...di(v), w)); if(n === 2 && u === 2 && v > total){ const e = v - total, a = [-.24, .16, -.05, .28, -.14, .06][k], x = 186 + e * Math.cos(a), y = Y + [-14, 12, 0, 20, -24, 8][k] * Math.min(1, e / 30) + e * Math.sin(a) * .6; if(x < X1) titik.push(butir(x, y, '#d9493a', 5)); } }
      const tembus = u === 0 || n === 2, kena = tuntas && tembus ? (u === 2 ? [Y - 24, Y + 6, Y + 26] : [P[L][1]]).map(y => P[L][0] > 290 || u === 2 ? `<circle cx="${X1 + 8}" cy="${r1(y)}" r="5" fill="#8dffb0" stroke="#1f8a48" stroke-width="2"/>` : '').join('') : '';
      atas.innerHTML = garis(d(P), w, 2, 'opacity=".45" stroke-dasharray="5 5"') + (n === 2 && u === 2 && tuntas ? [[-24, -.1], [6, .02], [26, .08]].map(([y]) => garis(`M202 ${Y + y * .7}L${X1} ${Y + y}`, '#d9493a', 2, 'opacity=".6"')).join('') : '') + titik.join('') + kena + (tuntas && !tembus ? teks(140, Y - 12, 'berhenti', warna(TINTA, 'font-size:13px')) : '') + tabel();
    }
    const tabel = () => { const K = [138, 224, 310]; return `<rect x="4" y="150" width="352" height="104" rx="10" style="fill:var(--surface-2)"/>` + ['pelat', 'timbal', 'parafin'].map((t, i) => kecil(K[i], 168, t)).join('') + SINAR.map((x, i) => { const y = 191 + i * 24; return `<path d="M12 ${y - 16}H348" style="stroke:var(--line-2)"/>` + kecil(12, y, i === 2 ? 'misterius' : x[0].toLowerCase(), 'start', TINTA) + K.map((k, j) => kecil(k, y, sudah.has(i * 3 + j) ? JAWAB[i][j] : '?', 'middle', sudah.has(i * 3 + j) ? (i === 2 ? H : TINTA) : SAMAR)).join(''); }).join(''); };
    function jalan(){ if(henti) henti(); latar(); kata('Lihat apa yang terjadi di benda uji.'); henti = gerakkan(2.5, t => gambarkan(t, false), () => { sudah.add(n * 3 + u); gambarkan(9, true); simpul(); }); }
    function simpul(){
      const pelat = [0, 3, 6].every(i => sudah.has(i)), semua = [6, 7, 8].every(i => sudah.has(i));
      kata(semua ? 'Netral, menembus timbal, dan sanggup melempar proton dari lilin. Butirannya pasti kira-kira <b>seberat proton</b>.' : n === 2 ? ['Tidak tertarik ke pelat mana pun. Sinar ini <b>netral</b>.', 'Timbal setebal ini tidak menahannya. Sinar ini menembus jauh.', 'Dari lilin keluar proton yang terlempar kencang. Ada yang menabraknya.'][u] : u === 0 ? `${SINAR[n][0]} tertarik ke pelat ${n ? 'negatif, jadi muatannya positif' : 'positif, jadi muatannya negatif'}.` : `${SINAR[n][0]} berhenti di dalam ${u === 1 ? 'timbal' : 'parafin'}.`, n === 2 ? 'ok' : '');
      lapor(isi, {pelat, timbal: sudah.has(7), parafin: sudah.has(8)});
    }
    tandaiS(0); tandaiU(0); jalan();
  });
  misi('selidik', {pelat: k => k.pelat, timbal: k => k.timbal, parafin: k => k.parafin});

  /* ---------- 4. peta nuklida: baris proton, kolom neutron ---------- */
  buat('nuklida', isi => {
    const SIM = ['', 'H', 'He', 'Li', 'Be', 'B', 'C', 'N', 'O'], ADA = {1: [0, 1, -2], 2: [1, 2], 3: [3, 4], 4: [-3, 5], 5: [5, 6], 6: [-5, 6, 7, -8], 7: [-6, 7, 8], 8: [-7, 8, 9, 10]}, X = nn => 42 + nn * 29, Y = z => 26 + (8 - z) * 26, pangkat = v => String(v).replace(/\d/g, d => '⁰¹²³⁴⁵⁶⁷⁸⁹'[d]);
    let A = null, C = null; const temu = new Set(), s = bidang(isi, 262, 'Peta nuklida. Jumlah proton makin besar ke atas, jumlah neutron makin besar ke kanan.'); s.style.touchAction = 'manipulation';
    const kata = kabar(isi), [ulang] = tombol(isi, ['Pilih pasangan lain', () => { A = C = null; segar(); }]);
    const kait = () => { if(!A || !C) return null; const [z1, n1] = A, [z2, n2] = C; return z1 === z2 ? 'isotop' : z1 + n1 === z2 + n2 ? 'isobar' : n1 === n2 ? 'isoton' : 'tidak'; };
    s.addEventListener('click', ev => { const g = ev.target.closest('[data-z]'); if(!g) return; const p = [+g.dataset.z, +g.dataset.n]; if(!A || C) { A = p; C = null; } else if(p[0] !== A[0] || p[1] !== A[1]) C = p; segar(); });
    s.addEventListener('keydown', ev => { if(ev.key === 'Enter' || ev.key === ' '){ ev.preventDefault(); ev.target.dispatchEvent(new MouseEvent('click', {bubbles: true})); } });
    function segar(){
      const r = kait(); if(r && r !== 'tidak') temu.add(r);
      const jalur = !r || r === 'tidak' ? '' : r === 'isotop' ? `<rect x="${X(-.42)}" y="${Y(A[0]) + 1}" width="${29 * 11}" height="24" rx="7" ${warna(J, 'opacity:.22')}/>` : r === 'isoton' ? `<rect x="${X(A[1]) - 13}" y="${Y(8) - 1}" width="27" height="${26 * 8 + 2}" rx="7" ${warna(H, 'opacity:.22')}/>` : (() => { const m = A[0] + A[1], z1 = Math.min(8, m), z2 = Math.max(1, m - 10); return garis(`M${X(m - z1)} ${Y(z1) + 13}L${X(m - z2)} ${Y(z2) + 13}`, U, 22, 'opacity=".22"'); })();
      let t = jalur; for(let z = 1; z < 9; z++){ t += teks(18, Y(z) + 18, z + '', warna(BURUK, 'font-size:13px')); for(const v of ADA[z]){ const nn = Math.abs(v), goyah = v < 0, a = A && A[0] === z && A[1] === nn, c = C && C[0] === z && C[1] === nn; t += `<g data-z="${z}" data-n="${nn}" tabindex="0" role="button" aria-label="${SIM[z]}-${z + nn}${goyah ? ', radioaktif' : ''}" style="cursor:pointer"><rect x="${X(nn) - 13}" y="${Y(z) + 1}" width="27" height="24" rx="5" style="fill:${a || c ? 'var(--w-d)' : goyah ? 'var(--surface)' : 'var(--surface-2)'};stroke:${a || c ? 'var(--w-d)' : goyah ? BURUK : 'var(--line-2)'}" stroke-width="1.5" ${goyah && !a && !c ? 'stroke-dasharray="3 3"' : ''}/><text x="${X(nn) + .5}" y="${Y(z) + 18}" text-anchor="middle" font-size="13" font-weight="700" style="fill:${a || c ? 'var(--surface)' : TINTA}">${pangkat(z + nn)}${SIM[z]}</text></g>`; } }
      for(let v = 0; v <= 10; v++) t += kecil(X(v), 252, v + '', 'middle', SAMAR);
      s.innerHTML = t + kecil(4, 16, 'proton', 'start', BURUK) + kecil(356, 236, 'neutron →', 'end') + kecil(356, 16, 'garis putus = radioaktif', 'end');
      const nama = p => `<b>${SIM[p[0]]}-${p[0] + p[1]}</b>`, rinci = p => `${p[0]} proton, ${p[1]} neutron`;
      kata(!A ? 'Ketuk dua kotak untuk membandingkannya.' : !C ? `${nama(A)}: ${rinci(A)}. Ketuk satu lagi.` : r === 'tidak' ? `${nama(A)} dan ${nama(C)} tidak punya jumlah yang sama. Coba yang sebaris, sekolom, atau semiring.` : `${nama(A)} dan ${nama(C)} adalah <b>${r}</b>: ${r === 'isotop' ? `sama-sama ${A[0]} proton, jadi unsurnya sama` : r === 'isobar' ? `nomor massanya sama, ${A[0] + A[1]}` : `sama-sama ${A[1]} neutron`}.`, r && r !== 'tidak' ? 'ok' : '');
      ulang.disabled = !A; lapor(isi, {r});
    }
    segar();
  });
  misi('nuklida', {isotop: k => k.r === 'isotop', isobar: k => k.r === 'isobar', isoton: k => k.r === 'isoton'});

  /* ---------- 5. tingkat energi hidrogen: E = -21,8/n² (× 10⁻¹⁹ J), panjang gelombang = 1.989/ΔE nm ---------- */
  // warna kira-kira cahaya tampak; null berarti tidak terlihat mata
  const cahaya = l => { const R = [[380, 130, 60, 190], [430, 96, 70, 255], [450, 60, 100, 255], [486, 0, 200, 225], [510, 20, 210, 90], [560, 170, 215, 0], [582, 255, 212, 0], [600, 255, 150, 0], [640, 255, 55, 35], [710, 205, 20, 20]]; if(l < 380 || l > 750) return null; let i = 0; while(i < R.length - 2 && l > R[i + 1][0]) i++; const a = R[i], b = R[i + 1], t = jepit((l - a[0]) / (b[0] - a[0]), 0, 1); return `rgb(${[1, 2, 3].map(k => Math.round(a[k] + (b[k] - a[k]) * t))})`; };
  buat('tangga', isi => {
    const Y = [0, 190, 148, 116, 88, 62, 38], NAMA_W = {3: 'merah', 4: 'biru kehijauan', 5: 'biru', 6: 'ungu'}, X = l => l - 370; let n = 1, y = Y[1], henti = null, foton = null, dari = 0; const muncul = new Map();
    const s = bidang(isi, 264, 'Enam tingkat energi atom hidrogen, dari n = 1 di bawah sampai n = 6 di atas. Ketuk sebuah tingkat untuk memindahkan elektronnya.'), kata = kabar(isi); s.style.touchAction = 'manipulation';
    const beda = (a, b) => 21.8 * Math.abs(1 / a ** 2 - 1 / b ** 2);
    s.addEventListener('click', ev => { const g = ev.target.closest('[data-n]'); if(g) pindah(+g.dataset.n); });
    s.addEventListener('keydown', ev => { if((ev.key === 'Enter' || ev.key === ' ') && ev.target.dataset.n){ ev.preventDefault(); pindah(+ev.target.dataset.n); } });
    function pindah(m){
      if(henti){ henti(); henti = null; } if(m === n){ kata('Elektronnya sudah di situ. Ketuk tingkat yang lain.'); return; }
      const a = n, E = beda(a, m), l = 1989 / E, turun = m < a, w = cahaya(l); n = m; dari = a; if(turun && m === 2) muncul.set(a, l);
      henti = gerakkan(1.2, t => { const u = jepit(turun ? t / .4 : (t - .7) / .4, 0, 1); y = Y[a] + (Y[m] - Y[a]) * u * u * (3 - 2 * u); foton = {l, w, turun, m: turun ? jepit((t - .25) / .9, 0, 1) : jepit(t / .8, 0, 1), y: (Y[a] + Y[m]) / 2, E, sebut: w ? (turun && m === 2 ? NAMA_W[a] : 'cahaya tampak') : l < 380 ? 'ultraungu' : 'inframerah'}; gambarkan(); }, () => { henti = null; y = Y[n]; gambarkan(); });
      kata(turun ? `Jatuh dari n = ${a} ke n = ${m}. Selisih energinya keluar sebagai ${w ? `cahaya <b>${NAMA_W[a]}</b>` : `<b>${l < 380 ? 'sinar ultraungu' : 'sinar inframerah'}</b>, yang tidak terlihat mata`}.` : `Naik dari n = ${a} ke n = ${m}. Untuk naik, elektron harus <b>menyerap</b> energi.${m > 2 ? ' Sekarang jatuhkan.' : ''}`, turun ? 'ok' : '');
      lapor(isi, {dari: a, ke: m, garis: muncul.size});
    }
    function gambarkan(){
      let t = ''; for(let i = 1; i <= 6; i++){ const atas = i < 6 ? (Y[i] + Y[i + 1]) / 2 : Y[6] - 14, bawah = i > 1 ? (Y[i] + Y[i - 1]) / 2 : Y[1] + 16; t += `<g data-n="${i}" tabindex="0" role="button" aria-label="Pindahkan elektron ke n = ${i}" style="cursor:pointer"><rect x="4" y="${atas}" width="196" height="${bawah - atas}" fill="transparent"/><path d="M58 ${Y[i]}H196" style="stroke:${i === n ? U : 'var(--line-2)'}" stroke-width="${i === n ? 4 : 3}" stroke-linecap="round"/></g>` + `<g style="pointer-events:none">${teks(30, Y[i] + 5, 'n = ' + i, i === n ? '' : warna(SAMAR))}</g>`; }
      if(foton){ const f = foton, p = jepit(f.l / 30, 7, 26), x1 = 214, x2 = 214 + 134 * f.m, w = f.w || SAMAR; let d = ''; for(let x = x1; x <= x2; x += 1.5) d += (d ? 'L' : 'M') + x + ' ' + r1(f.y + 9 * Math.sin((x - x1) / p * 2 * Math.PI)); if(f.m > .02) t += garis(d, w, 3, f.w ? '' : 'stroke-dasharray="4 5"'); if(f.m > .95){ t += teks(281, f.y - 18, f.sebut + (f.w ? `, ${Math.round(f.l)} nm` : ''), warna(TINTA, 'font-size:13px')) + kecil(281, f.y + 27, `${tulis(f.E, 2)} × 10⁻¹⁹ J`); } }
      t += `<circle cx="127" cy="${r1(y)}" r="8.5" fill="#2f62d9" stroke="var(--surface)" stroke-width="2" style="pointer-events:none"/><text x="127" y="${r1(y + 4.5)}" text-anchor="middle" font-size="13" font-weight="800" fill="#fff" style="pointer-events:none">−</text>`;
      t += `<rect x="20" y="222" width="320" height="22" rx="4" fill="#0b0d14"/>` + [...muncul].map(([, l]) => `<rect x="${r1(X(l) - 1.6)}" y="222" width="3.2" height="22" fill="${cahaya(l)}"/>`).join('') + [400, 500, 600, 700].map(l => kecil(X(l), 260, l + (l === 700 ? ' nm' : ''), l === 700 ? 'end' : 'middle')).join('');
      s.innerHTML = t;
    }
    kata('Elektron hidrogen ada di tingkat terendah. Ketuk tingkat yang lebih tinggi.'); gambarkan(); lapor(isi, {dari, ke: 1, garis: 0});
  });
  misi('tangga', {merah: k => k.dari === 3 && k.ke === 2, empat: k => k.garis === 4, uv: k => k.dari > 1 && k.ke === 1});

  /* sidik jari spektrum: garis terkuat tiap unsur (nm) */
  buat('sidik', isi => {
    const G = {Hidrogen: [656.3, 486.1, 434, 410.2], Helium: [667.8, 587.6, 501.6, 447.1], Natrium: [589, 589.6], Neon: [585.2, 603, 614.3, 626.6, 633.4, 640.2, 650.7, 659.9, 692.9], Raksa: [404.7, 435.8, 546.1, 577, 579.1]}, NM = Object.keys(G), SAMPEL = [['Gerhana', ['Hidrogen', 'Helium']], ['Lampu jalan', ['Natrium']], ['Reklame', ['Neon']]], X = l => 74 + (l - 395) * 278 / 305, Z = l => 74 + (l - 584) * 278 / 8;
    let k = 0; const pasang = new Set(), tuntas = new Set(), pilih = pilihan(isi, 'Cahaya yang diselidiki', SAMPEL.map(x => x[0]), i => { k = i; pasang.clear(); segar(); }), s = bidang(isi, 262, 'Spektrum cahaya yang diselidiki di atas, spektrum lima unsur di bawahnya. Ketuk unsur untuk memasangnya.'), kata = kabar(isi); s.style.marginTop = '10px'; s.style.touchAction = 'manipulation';
    const tekan = u => { pasang.has(u) ? pasang.delete(u) : pasang.add(u); segar(); }, pita = (y, h, L, x = X) => `<rect x="70" y="${y}" width="286" height="${h}" rx="4" fill="#0b0d14"/>` + L.map(l => `<rect x="${r1(x(l) - 1.3)}" y="${y}" width="2.6" height="${h}" fill="${cahaya(l)}"/>`).join('');
    s.addEventListener('click', ev => { const g = ev.target.closest('[data-u]'); if(g) tekan(g.dataset.u); }); s.addEventListener('keydown', ev => { if((ev.key === 'Enter' || ev.key === ' ') && ev.target.dataset.u){ ev.preventDefault(); const u = ev.target.dataset.u; tekan(u); s.querySelector(`[data-u="${u}"]`).focus(); } });
    function segar(){
      const isiS = SAMPEL[k][1], garisS = isiS.flatMap(u => G[u]), punya = l => [...pasang].some(u => G[u].includes(l)), salah = [...pasang].filter(u => !isiS.includes(u)), sisa = garisS.filter(l => !punya(l)).length, benar = !sisa && !salah.length, dekat = l => l > 584.2 && l < 591.8; if(benar) tuntas.add(k);
      s.innerHTML = kecil(4, 31, 'cahaya', 'start', TINTA) + kecil(4, 46, 'ini', 'start', TINTA) + pita(14, 34, garisS) + garisS.filter(punya).map(l => `<path d="M${r1(X(l))} 50l-4 7h8z" ${warna(H)}/>`).join('')
        + NM.map((u, i) => { const y = 64 + i * 27, ada = pasang.has(u); return `<g data-u="${u}" tabindex="0" role="button" aria-pressed="${ada}" aria-label="${u}" style="cursor:pointer"><rect x="0" y="${y - 3}" width="358" height="26" rx="7" style="fill:${ada ? 'var(--surface-2)' : 'transparent'}"/>${pita(y, 20, G[u])}<rect x="70" y="${y}" width="286" height="20" rx="4" fill="none" style="stroke:${ada ? (isiS.includes(u) ? H : BURUK) : 'transparent'}" stroke-width="2.4"/>${kecil(4, y + 15, u, 'start', ada ? (isiS.includes(u) ? H : BURUK) : TINTA)}</g>`; }).join('')
        + kecil(211, 214, 'bagian kuning, diperbesar') + pita(220, 18, garisS.filter(dekat), Z) + pita(240, 18, [...pasang].flatMap(u => G[u]).filter(dekat), Z) + kecil(4, 234, 'cahaya', 'start') + kecil(4, 254, 'unsur', 'start');
      kata(!pasang.size ? 'Ketuk unsur yang garisnya cocok.' : k === 0 && pasang.has('Natrium') ? 'Garis natrium ada di sebelah kanan garis misterius itu. Dekat, tetapi <b>bukan</b> yang sama.' : salah.length ? `${salah[0]} punya garis yang tidak ada di cahaya ini. Lepaskan lagi.` : benar ? `Semua garisnya sudah ada pemiliknya: <b>${isiS.join(' dan ').toLowerCase()}</b>.` : `Cocok, tetapi ${sisa} garis belum ada pemiliknya.`, benar ? 'ok' : '');
      lapor(isi, {k, kuning: k === 0 && pasang.has('Natrium'), benar, tuntas: tuntas.size, matahari: tuntas.has(0), lampu: tuntas.has(1) && tuntas.has(2)});
    }
    pilih(0); segar();
  });
  misi('sidik', {kuning: k => k.kuning, matahari: k => k.matahari, lampu: k => k.lampu});

  /* ---------- 6. elektron satu per satu lewat dua celah. Peluang jatuhnya: cos² (dua celah) kali sinc² (lebar celah) ---------- */
  buat('celah', isi => {
    const X0 = 122, W = 232, Y0 = 12, HL = 158, BIN = 58; let dua = true, n = 0, henti = null, kilat = null, hit = Array(BIN).fill(0);
    const pilih = pilihan(isi, 'Banyak celah', ['Dua celah', 'Satu celah'], i => { dua = !i; kosong(); }), s = bidang(isi, 240, 'Kiri: elektron keluar dari sumber, melewati celah, lalu mengenai layar. Kanan: layar dilihat dari depan.'); s.style.marginTop = '10px'; const [dasar, atas] = lapis(s, ''), layar = document.createElementNS('http://www.w3.org/2000/svg', 'g'); s.insertBefore(layar, atas);
    tombol(isi, ['1 elektron', () => tembak(1)], ['+100', () => tembak(100)], ['+5.000', () => tembak(5000)]); const kata = kabar(isi);
    const sinc = x => x ? Math.sin(x) / x : 1, peluang = x => sinc(3.0 * x) ** 2 * (dua ? Math.cos(Math.PI * 4.5 * x) ** 2 : 1), undi = () => { for(;;){ const x = 2 * Math.random() - 1; if(Math.random() < peluang(x)) return x; } };
    const kosong = () => { if(henti){ henti(); henti = null; } n = 0; hit = Array(BIN).fill(0); layar.innerHTML = ''; kilat = null; latar(); segar(); };
    function tambah(b){ let d = ''; for(let i = 0; i < b; i++){ const x = undi(), px = X0 + W / 2 + x * W / 2, py = Y0 + 5 + Math.random() * (HL - 10); hit[Math.min(BIN - 1, Math.floor((x + 1) / 2 * BIN))]++; if(n < 7000) d += `M${r1(px)} ${r1(py)}h.01`; n++; kilat = [px, py]; } if(d) layar.insertAdjacentHTML('beforeend', `<path d="${d}" stroke="#b9ffd0" stroke-width="${b === 1 && n < 400 ? 2.8 : 1.7}" stroke-linecap="round" fill="none"/>`); }
    function tembak(b){
      if(henti){ henti(); henti = null; } let sudah = 0; const lama = b === 1 ? .7 : b === 100 ? 1.2 : 2.2;
      henti = gerakkan(lama, t => { const harus = b === 1 ? (t >= lama ? 1 : 0) : Math.floor(b * t / lama); if(harus > sudah){ tambah(harus - sudah); sudah = harus; } gambarkan(b === 1 ? t / lama : (t * 2.2) % 1); }, () => { henti = null; gambarkan(0); segar(); });
    }
    const latar = () => { const C = dua ? [[14, 70], [82, 88], [100, 166]] : [[14, 70], [82, 166]]; dasar.innerHTML = `<rect x="${X0}" y="${Y0}" width="${W}" height="${HL}" rx="6" fill="#0b0d14"/>` + C.map(([a, b]) => `<rect x="54" y="${a}" width="7" height="${b - a}" rx="1.5" fill="#7f8897"/>`).join('') + `<rect x="4" y="80" width="24" height="24" rx="5" fill="#3c4656"/><rect x="26" y="88" width="7" height="8" rx="2" fill="#2f62d9"/><rect x="98" y="14" width="6" height="152" rx="2" fill="#2b3545"/>` + kecil(2, 122, 'sumber', 'start') + kecil(57, 184, 'celah') + kecil(100, 184, 'layar') + kecil(X0, 234, 'jumlah titik di tiap tempat', 'start'); };
    function gambarkan(t = 0){
      const maks = Math.max(8, ...hit), lb = W / BIN, y0 = 217; let a = '';
      if(t > 0){ const x = 33 + t * 65; a += x < 54 ? `<circle cx="${r1(x)}" cy="92" r="3.6" fill="#2f62d9"/>` : (dua ? [76, 94] : [76]).map(y => { const r = Math.min(38, x - 57); return garis(`M${r1(57 + r * .5)} ${r1(y - r * .87)}A${r1(r)} ${r1(r)} 0 0 1 ${r1(57 + r * .5)} ${r1(y + r * .87)}`, D, 1.8, 'opacity=".8"'); }).join(''); }
      a += hit.map((v, i) => v ? `<rect x="${r1(X0 + i * lb)}" y="${r1(y0 - 38 * v / maks)}" width="${r1(lb - .6)}" height="${r1(38 * v / maks)}" ${warna(D)}/>` : '').join('') + `<path d="M${X0} ${y0 + .5}H${X0 + W}" style="stroke:var(--line-2)"/>`; if(kilat && n < 60) a += `<circle cx="${r1(kilat[0])}" cy="${r1(kilat[1])}" r="6" fill="none" stroke="#fff" stroke-width="1.4"/>`; atas.innerHTML = a;
    }
    function segar(){
      gambarkan(); const banyak = tulis(n);
      kata(!n ? (dua ? 'Tembakkan satu elektron dulu.' : 'Satu celah sudah ditutup. Tembakkan lagi.') : n < 30 ? `${banyak} elektron. Setiap elektron tiba sebagai <b>satu titik</b>, di tempat yang tidak bisa ditebak.` : n < 3000 ? `${banyak} elektron. Titik-titiknya masih tampak acak. Tambah lagi.` : dua ? `${banyak} elektron. Muncul garis terang dan gelap, <b>pola gelombang</b>, padahal elektronnya lewat satu per satu.` : `${banyak} elektron. Garisnya hilang. Pola tadi butuh kedua celah sekaligus.`, n >= 3000 ? 'ok' : '');
      lapor(isi, {dua, n});
    }
    pilih(0); latar(); segar();
  });
  misi('celah', {satu: k => k.dua && k.n > 0 && k.n < 30, pola: k => k.dua && k.n >= 3000, tutup: k => !k.dua && k.n >= 3000});

  /* ---------- 8. alamat elektron: n lantai, l lorong, m kamar, s ranjang ---------- */
  const BLOK = {s: '#f08a3c', p: '#2f9e74', d: '#3f7fe0', f: '#9a5bd0'}, tanda = v => v > 0 ? '+' + v : v < 0 ? '−' + -v : '0';
  buat('alamat', isi => {
    const s = bidang(isi, 216, 'Asrama empat lantai. Setiap lantai punya lorong s, p, d, f, dan setiap kamar punya dua ranjang.'), k = kendali(isi), N = geser(k, 'n, lantai', [1, 4, 1, 1], v => v, segar), L = geser(k, 'l, lorong', [0, 3, 1, 0], v => `${v}, lorong ${'spdf'[v]}`, segar), M = geser(k, 'm, kamar', [-3, 3, 1, 0], tanda, segar); let atasnya = true; const pilih = pilihan(isi, 's, ranjang', ['s = +½, atas', 's = −½, bawah'], i => { atasnya = !i; segar(); }), kata = kabar(isi); isi.querySelector('.deret').style.marginTop = '12px';
    const XG = [42, 68, 126, 216], KATA = ['satu kamar', 'tiga kamar', 'lima kamar', 'tujuh kamar'];
    function segar(){
      const n = N.v, l = L.v, m = M.v, adaL = l < n, ada = adaL && Math.abs(m) <= l; let t = '';
      for(let a = 1; a <= 4; a++){ const y = 6 + (4 - a) * 53; t += `<rect x="4" y="${y}" width="352" height="49" rx="7" style="fill:var(--surface-2);stroke:${a === n ? 'var(--w-d)' : 'transparent'}" stroke-width="2"/>` + teks(22, y + 33, a + '', warna(a === n ? D : SAMAR, 'font-size:18px')); for(let b = 0; b < a; b++){ const w = BLOK['spdf'[b]], aktif = a === n && b === l; t += kecil(XG[b] + (2 * b + 1) * 8.5, y + 13, a + 'spdf'[b], 'middle', aktif ? TINTA : SAMAR); for(let i = 0; i <= 2 * b; i++){ const x = XG[b] + i * 17, ini = aktif && ada && i - b === m; t += `<rect x="${x + 1}" y="${y + 17}" width="15" height="28" rx="3" fill="${w}" fill-opacity="${aktif ? .3 : .14}" stroke="${w}" stroke-opacity="${aktif ? 1 : .55}" stroke-width="${ini ? 2.4 : 1}"/><path d="M${x + 3} ${y + 31}H${x + 14}" stroke="${w}" stroke-opacity=".6"/>` + (ini ? `<circle cx="${x + 8.5}" cy="${y + (atasnya ? 24 : 38)}" r="5" fill="#2f62d9" stroke="#fff" stroke-width="1.4"/>` : ''); } } }
      s.innerHTML = t; const nama = n + 'spdf'[l];
      kata(!adaL ? `Alamat ini tidak ada. Lantai ${n} hanya punya lorong ${['', 's', 's dan p', 's, p, dan d'][n]}, jadi nomor lorongnya paling besar ${n - 1}.` : !ada ? `Alamat ini tidak ada. Lorong ${'spdf'[l]} hanya punya ${KATA[l]}: m dari ${tanda(-l)} sampai ${tanda(l)}.` : `Alamatnya ada, di orbital <b>${nama}</b>. Lantai ${n} punya ${n * n} kamar, jadi muat ${2 * n * n} elektron.`, ada ? 'ok' : 'no');
      lapor(isi, {n, l, m, ada});
    }
    pilih(0); segar();
  });
  misi('alamat', {tengah: k => k.n === 2 && k.l === 1 && k.m === 0, mustahil: k => !k.ada, lorong: k => k.ada && k.l === 3});

  /* ---------- susunan elektron, dipakai pelajaran 9 sampai 14 ---------- */
  const URUT = '1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s 4f 5d 6p 7s 5f 6d 7p'.split(' '), MUAT = {s: 2, p: 6, d: 10, f: 14}, pangkat = n => String(n).replace(/\d/g, d => '⁰¹²³⁴⁵⁶⁷⁸⁹'[d]);
  // isi satu subkulit menurut aturan Hund: [panah atas, panah bawah] tiap orbital
  const hund = (k, banyak) => Array.from({length: banyak}, (_, i) => [i < k, i < k - banyak]);
  const panahSpin = (x, y, t, naik, w) => { const a = naik ? y - t / 2 : y + t / 2, b = naik ? y + t / 2 : y - t / 2, p = naik ? 1 : -1, s = t * .2; return garis(`M${r1(x)} ${r1(b)}V${r1(a)}M${r1(x - s)} ${r1(a + p * s)}L${r1(x)} ${r1(a)}L${r1(x + s)} ${r1(a + p * s)}`, w, r1(Math.max(1.8, t / 11))); };
  // tombol di dalam SVG: diketuk, atau ditekan dengan Enter dan spasi. Setelah digambar ulang fokusnya kembali ke tombol yang sama.
  const ketuk = (s, kunci, fn) => {
    s.style.touchAction = 'manipulation'; s.addEventListener('click', ev => { const g = ev.target.closest(`[data-${kunci}]`); if(g) fn(g.dataset[kunci]); });
    s.addEventListener('keydown', ev => { const v = ev.target.dataset[kunci]; if((ev.key === 'Enter' || ev.key === ' ') && v !== undefined){ ev.preventDefault(); fn(v); const g = s.querySelector(`[data-${kunci}="${v}"]`); g && g.focus(); } });
  };

  /* ---------- 9. mengisi subkulit dari energi terendah ---------- */
  buat('isi', isi => {
    const ATOM = [['Natrium', 11], ['Kalium', 19], ['Kobalt', 27]], LETAK = {'1s': 268, '2s': 226, '2p': 202, '3s': 166, '3p': 142, '4s': 104, '3d': 78, '4p': 44}, XA = {s: 84, p: 146, d: 246}, L = 20;
    let a = 0, isiSub = {}, salah = null; const pilih = pilihan(isi, 'Atom', ATOM.map(x => x[0]), i => { a = i; kosongkan(); }), s = bidang(isi, 296, 'Tangga energi subkulit. Yang paling bawah, 1s, energinya paling rendah. Ketuk sebuah subkulit untuk mengisinya.'); s.style.marginTop = '10px';
    const kata = (tombol(isi, ['↺ Kosongkan', () => kosongkan()]), kabar(isi)), jumlah = () => Object.values(isiSub).reduce((x, y) => x + y, 0), kosongkan = () => { isiSub = {}; salah = null; segar(); }, terbuka = () => URUT.find(u => (isiSub[u] || 0) < MUAT[u[1]]);
    ketuk(s, 'u', u => { const sisa = ATOM[a][1] - jumlah(), bawah = terbuka(); if(!sisa) return kata('Elektronnya sudah habis. Kosongkan dulu, atau pilih atom lain.'); if(u === bawah){ isiSub[u] = Math.min(sisa, MUAT[u[1]]); salah = null; } else if(isiSub[u]) salah = null; else salah = u; segar(); });
    function segar(){
      const n = ATOM[a][1], sisa = n - jumlah(), tujuan = terbuka(); let t = garis('M18 276V26M12 34L18 25L24 34', U, 2.6) + `<text x="14" y="150" font-size="13" font-weight="700" text-anchor="middle" transform="rotate(-90 14 150) translate(0 -6)" ${warna(U)}></text>` + kecil(28, 20, 'energi', 'start', U);
      for(const u in LETAK){ const y = LETAK[u], b = u[1], x = XA[b], k = isiSub[u] || 0, w = BLOK[b], N = {s: 1, p: 3, d: 5}[b], baru = u === salah;
        t += `<g data-u="${u}" tabindex="0" role="button" aria-label="Subkulit ${u}, berisi ${k} elektron" style="cursor:pointer"><rect x="${x - 34}" y="${y - 13}" width="${40 + N * L}" height="26" fill="transparent"/>` + teks(x - 17, y + 5, u, k ? '' : warna(SAMAR)) + hund(k, N).map(([p, q], i) => `<rect x="${x + i * L}" y="${y - 10}" width="${L}" height="20" rx="3" fill="${w}" fill-opacity="${k ? .3 : .1}" stroke="${w}" stroke-opacity="${k ? 1 : .6}" stroke-width="1.4"/>` + (p ? `<circle cx="${x + i * L + 6.2}" cy="${y}" r="3.5" fill="#2f62d9"/>` : '') + (q ? `<circle cx="${x + i * L + 13.8}" cy="${y}" r="3.5" fill="#2f62d9"/>` : '')).join('') + (baru ? `<rect x="${x - 3}" y="${y - 13}" width="${N * L + 6}" height="26" rx="5" fill="none" style="stroke:${BURUK}" stroke-width="2.4" stroke-dasharray="5 4"/>` : '') + '</g>'; }
      if(salah && tujuan && LETAK[tujuan]){ const p = salah[1], q = tujuan[1], x1 = XA[p] + (p === 's' ? 24 : 6), y1 = LETAK[salah] + 15, x2 = XA[q] + (q === 's' ? 26 : 30), y2 = LETAK[tujuan] - 13; if(y2 - y1 > 14) t += garis(`M${x1} ${y1}Q${x1} ${(y1 + y2) / 2} ${x2} ${y2}`, BURUK, 2, 'stroke-dasharray="4 4"'); }
      s.innerHTML = t; const susun = URUT.filter(u => isiSub[u]).map(u => u + pangkat(isiSub[u])).join(' ');
      kata(salah ? `Belum bisa. Elektronnya turun lagi, sebab <b>${tujuan}</b> masih kosong dan energinya lebih rendah.` : !sisa ? `${ATOM[a][0]} selesai:<br><b>${susun}</b>` : susun ? `Sisa ${sisa} elektron.<br><b>${susun}</b>` : `Sisa ${sisa} elektron. Ketuk subkulit yang diisi lebih dulu.`, salah ? 'no' : !sisa ? 'ok' : '');
      lapor(isi, {n, sisa, langgar: salah === '3d' && tujuan === '4s'});
    }
    pilih(0); segar();
  });
  misi('isi', {langgar: k => k.langgar, kalium: k => k.n === 19 && !k.sisa, kobalt: k => k.n === 27 && !k.sisa});

  /* ---------- 10. kotak orbital: panah ditaruh sendiri, lalu diperiksa dengan larangan Pauli dan aturan Hund ---------- */
  buat('kotak', isi => {
    const ATOM = [['Karbon', '2p', 2], ['Nitrogen', '2p', 3], ['Belerang', '3p', 4], ['Nikel', '3d', 8]]; let a = 0, pena = 1, K = [], tolak = '';
    const pilih = pilihan(isi, 'Atom', ATOM.map(x => x[0]), i => { a = i; ulang(); }), s = bidang(isi, 122, 'Kotak orbital. Ketuk sebuah kotak untuk menaruh panah.'); s.style.marginTop = '10px';
    const alatTulis = pilihan(isi, 'Arah panah', ['↑ naik', '↓ turun', 'hapus'], i => { pena = [1, -1, 0][i]; }), kata = kabar(isi), banyak = () => ATOM[a][1][1] === 'd' ? 5 : 3, ulang = () => { K = Array.from({length: banyak()}, () => []); tolak = ''; segar(); };
    ketuk(s, 'k', i => { const o = K[+i], sisa = ATOM[a][2] - K.flat().length; tolak = ''; if(!pena) o.pop(); else if(o.length > 1) tolak = 'Kotak itu sudah penuh. Satu orbital memuat paling banyak <b>dua</b> elektron.'; else if(!sisa) tolak = 'Elektronnya sudah habis. Hapus dulu kalau mau memindahkan.'; else o.push(pena); segar(); });
    function segar(){
      const [nama, sub, n] = ATOM[a], N = banyak(), L = N > 3 ? 56 : 68, x0 = 180 - N * L / 2, w = BLOK[sub[1]], taruh = K.flat().length, sisa = n - taruh, pauli = K.some(o => o.length > 1 && o[0] === o[1]), sendiri = K.filter(o => o.length === 1), kembar = sendiri.every(o => o[0] === sendiri[0][0]), perlu = n <= N ? n : 2 * N - n, benar = !sisa && !pauli && sendiri.length === perlu && kembar;
      s.innerHTML = kecil(180, 16, `${sub}${pangkat(n)}`, 'middle', TINTA) + K.map((o, i) => { const x = x0 + i * L, buruk = o.length > 1 && o[0] === o[1]; return `<g data-k="${i}" tabindex="0" role="button" aria-label="Orbital m = ${tanda(i - (N - 1) / 2)}, ${o.length} elektron" style="cursor:pointer"><rect x="${x + 2}" y="26" width="${L - 4}" height="66" rx="8" fill="${w}" fill-opacity=".16" style="stroke:${buruk ? BURUK : w}" stroke-width="${buruk ? 3.4 : 2}"/>` + o.map((p, j) => panahSpin(x + L / 2 + (o.length > 1 ? (j ? 11 : -11) : 0), 59, 38, p > 0, buruk ? BURUK : D)).join('') + '</g>' + kecil(x + L / 2, 112, 'm = ' + tanda(i - (N - 1) / 2)); }).join('');
      kata(tolak || (pauli ? 'Dua panah searah di satu kotak. Keempat bilangan kuantumnya jadi sama persis, padahal itu <b>dilarang Pauli</b>.' : sisa ? `Sisa ${sisa} elektron. Pilih arah panahnya, lalu ketuk kotaknya.` : benar ? `Benar. ${nama} punya <b>${perlu} elektron yang tidak berpasangan</b>.` : sendiri.length < perlu ? 'Pauli mengizinkan, tetapi energinya lebih tinggi. Masih ada kotak kosong, jadi elektronnya belum perlu berpasangan.' : 'Hampir. Panah yang sendirian harus <b>searah</b> semua.'), tolak || pauli || (!sisa && !benar) ? 'no' : benar ? 'ok' : '');
      lapor(isi, {a, pauli, benar});
    }
    pilih(0); alatTulis(0); ulang();
  });
  misi('kotak', {pauli: k => k.pauli, nitrogen: k => k.a === 1 && k.benar, belerang: k => k.a === 2 && k.benar});

  /* timbangan Gouy: 0,004 mol serbuk setinggi 10 cm di medan 0,5 T, timbangannya dinolkan dulu. Tarikannya dari kerentanan magnet
     molar di CRC Handbook (× 10⁻⁶ cm³/mol): ZnSO₄·7H₂O −138, CuSO₄·5H₂O 1.460, NiSO₄ 4.005, MnSO₄·4H₂O 14.600 */
  buat('magnet', isi => {
    const S = [['Seng', 'Zn²⁺', 10, -.7, '#eef1f6'], ['Tembaga', 'Cu²⁺', 9, 7.4, '#3f8fe0'], ['Nikel', 'Ni²⁺', 8, 20, '#e6d24a'], ['Mangan', 'Mn²⁺', 5, 74, '#f2b9c4']]; let a = 0, u = 0, henti = null; const ukur = new Set();
    const pilih = pilihan(isi, 'Serbuk sulfat', S.map(x => x[0]), i => { a = i; u = 0; henti && henti(); henti = null; segar(); }), s = bidang(isi, 236, 'Tabung berisi serbuk digantung pada timbangan, di antara dua kutub magnet. Di kanan: kotak 3d ionnya dan hasil timbangannya.'); s.style.marginTop = '10px';
    const [t1] = tombol(isi, ['Nyalakan magnet', () => { const mulai = u, tuju = u > .5 ? 0 : 1; henti && henti(); henti = gerakkan(.9, t => { const q = t / .9; u = mulai + (tuju - mulai) * q * q * (3 - 2 * q); gambarkan(); }, () => { henti = null; u = tuju; if(tuju) ukur.add(a); segar(); }); }]), kata = kabar(isi), sendiri = i => 10 - S[i][2];
    function gambarkan(){
      const [, ion, k, tarik, w] = S[a], g = u * tarik, y = 66 + u * (tarik < 0 ? -4 : 4 + tarik * .2), hidup = u > .02;
      s.innerHTML = `<rect x="22" y="6" width="116" height="30" rx="7" fill="#1d2536"/><text x="80" y="27" text-anchor="middle" font-size="16" font-weight="800" fill="#7ff0b0">${g > .05 ? '+' : ''}${tulis(g, 1)} mg</text><path d="M80 36V${r1(y)}" style="stroke:${SAMAR}" stroke-width="1.6"/>`
        + `<rect x="70" y="${r1(y)}" width="20" height="112" rx="9" fill="#cfe0ee" fill-opacity=".35" style="stroke:${SAMAR}" stroke-width="1.4"/><rect x="72.5" y="${r1(y + 26)}" width="15" height="83" rx="7" fill="${w}" stroke="#5d6b82" stroke-opacity=".5"/>`
        + [[8, '#d9493a', 'U'], [102, '#2f62d9', 'S']].map(([x, c, h]) => `<rect x="${x}" y="152" width="50" height="46" rx="6" fill="${c}" fill-opacity="${hidup ? 1 : .35}"/><text x="${x + 25}" y="181" text-anchor="middle" font-size="17" font-weight="800" fill="#fff">${h}</text>`).join('') + kecil(80, 222, hidup ? 'magnet hidup' : 'magnet mati')
        + teks(254, 22, ion + ', 3d' + pangkat(k)) + hund(k, 5).map(([p, q], i) => { const x = 168 + i * 35; return `<rect x="${x}" y="32" width="33" height="38" rx="5" fill="${BLOK.d}" fill-opacity=".15" stroke="${BLOK.d}" stroke-width="1.5"/>` + (p ? panahSpin(x + (q ? 11 : 16.5), 51, 25, true, q ? D : J) : '') + (q ? panahSpin(x + 22, 51, 25, false, D) : ''); }).join('')
        + kecil(168, 96, 'tarikan magnet', 'start') + S.map((x, i) => { const y0 = 106 + i * 28, ada = ukur.has(i); return kecil(168, y0 + 15, x[0], 'start', i === a ? TINTA : SAMAR) + `<rect x="232" y="${y0 + 2}" width="${r1(ada ? Math.max(2, x[3] * .95) : 0)}" height="16" rx="3" ${warna(x[3] < 0 ? BURUK : J)}/>` + kecil(ada ? 238 + Math.max(2, x[3] * .95) : 236, y0 + 15, ada ? (x[3] > 0 ? '+' : '−') + tulis(Math.abs(x[3]), x[3] > 10 ? 0 : 1) : '?', 'start', ada ? TINTA : SAMAR); }).join('');
    }
    function segar(){
      gambarkan(); const hidup = u === 1, n = sendiri(a), nama = S[a][0]; t1.textContent = u > .5 ? 'Matikan magnet' : 'Nyalakan magnet';
      kata(!hidup ? `Ion ${nama.toLowerCase()} punya ${n ? n + ' elektron yang sendirian (jingga)' : 'panah yang semuanya berpasangan'}. Tebak dulu, lalu nyalakan magnetnya.` : n ? `Ditarik, jadi tampak lebih berat ${tulis(S[a][3], S[a][3] > 10 ? 0 : 1)} mg. Zat seperti ini <b>paramagnetik</b>.` : 'Malah ditolak sedikit, jadi tampak lebih ringan. Zat seperti ini <b>diamagnetik</b>.', hidup ? 'ok' : '');
      lapor(isi, {a, hidup, semua: ukur.size === 4});
    }
    pilih(0); segar();
  });
  misi('magnet', {tolak: k => k.hidup && k.a === 0, kuat: k => k.hidup && k.a === 3, semua: k => k.semua});

  /* ---------- 11. alamat elektron terakhir ---------- */
  buat('terakhir', isi => {
    const ATOM = [['B', 'Boron', 5], ['Cl', 'Klorin', 17], ['Ca', 'Kalsium', 20], ['Ti', 'Titanium', 22], ['Co', 'Kobalt', 27]]; let a = 0, atas = true, sudah = false; const dapat = new Set();
    const pilih = pilihan(isi, 'Atom', ATOM.map(x => x[0]), i => { a = i; sudah = false; segar(); }), s = bidang(isi, 176, 'Kotak subkulit terakhir. Panah jingga adalah elektron terakhir. Di bawahnya empat angka alamatnya.'); s.style.marginTop = '10px';
    const k = kendali(isi), ubah = () => { sudah = true; segar(); }, N = geser(k, 'n', [1, 4, 1, 1], v => v, ubah), L = geser(k, 'l', [0, 3, 1, 0], v => `${v}, huruf ${'spdf'[v]}`, ubah), M = geser(k, 'm', [-3, 3, 1, 0], tanda, ubah), arah = pilihan(isi, 's', ['s = +½, ↑', 's = −½, ↓'], i => { atas = !i; ubah(); }), kata = kabar(isi); isi.querySelector('.geser + .deret').style.marginTop = '12px';
    const akhir = z => { let sisa = z; for(const u of URUT){ const m = MUAT[u[1]]; if(sisa <= m){ const b = m / 2, i = (sisa - 1) % b; return {u, k: sisa, n: +u[0], l: 'spdf'.indexOf(u[1]), m: i - (b - 1) / 2, s: sisa <= b, i, b}; } sisa -= m; } };
    function segar(){
      const [, nama, z] = ATOM[a], e = akhir(z), P = 34, x0 = 180 - e.b * P / 2, w = BLOK[e.u[1]]; let sisa = z; const susun = []; for(const u of URUT){ if(sisa <= 0) break; const q = Math.min(sisa, MUAT[u[1]]); susun.push(u + pangkat(q)); sisa -= q; }
      const cocok = [N.v === e.n, L.v === e.l, M.v === e.m, atas === e.s], benar = cocok.every(Boolean); if(benar) dapat.add(a);
      s.innerHTML = `<text x="180" y="18" text-anchor="middle" font-size="14" font-weight="600" ${warna(SAMAR)}>${susun.slice(0, -1).join(' ')} <tspan ${warna(J, 'font-weight:800')}>${susun[susun.length - 1]}</tspan></text>`
        + hund(e.k, e.b).map(([p, q], i) => { const x = x0 + i * P, ini = i === e.i; return `<rect x="${x + 1}" y="30" width="${P - 2}" height="42" rx="6" fill="${w}" fill-opacity=".16" stroke="${w}" stroke-width="1.7"/>` + (p ? panahSpin(x + P / 2 - (q ? 7 : 0), 51, 28, true, ini && e.s ? J : D) : '') + (q ? panahSpin(x + P / 2 + 7, 51, 28, false, ini ? J : D) : '') + kecil(x + P / 2, 88, tanda(i - (e.b - 1) / 2)); }).join('') + kecil(x0 - 10, 56, e.u, 'end', TINTA) + kecil(x0 - 10, 88, 'm', 'end')
        + [['n', N.v], ['l', L.v], ['m', tanda(M.v)], ['s', atas ? '+½' : '−½']].map(([h, v], i) => { const x = 22 + i * 81, ok = cocok[i], c = !sudah ? 'var(--line-2)' : ok ? H : BURUK; return `<rect x="${x}" y="108" width="73" height="58" rx="10" style="fill:var(--surface-2);stroke:${c}" stroke-width="2.4"/><text x="${x + 36.5}" y="126" text-anchor="middle" font-size="15" style="fill:${SAMAR};font-family:KaTeX_Math,Georgia,serif;font-style:italic">${h}</text>` + teks(x + 36.5, 153, v, `style="font-size:21px;stroke:none"`); }).join('');
      const KATA = ['n', 'l', 'm', 's'], kurang = KATA.filter((_, i) => !cocok[i]), PETUNJUK = [`n adalah angka di depan ${e.u}`, `l dilihat dari hurufnya: s 0, p 1, d 2`, 'm dilihat dari kotak tempat panah jingga berada', 's dilihat dari arah panah jingga'];
      kata(benar ? `Benar. Itulah alamat elektron terakhir ${nama.toLowerCase()}, di <b>${e.u}</b>.` : !sudah ? `Elektron ke-${z} milik ${nama.toLowerCase()} berwarna jingga. Isi keempat angkanya.` : `Yang belum cocok: <b>${kurang.join(', ')}</b>. ${PETUNJUK[KATA.indexOf(kurang[0])].replace(/^./, c => c)}.`, benar ? 'ok' : '');
      lapor(isi, {a, benar, dapat: dapat.size});
    }
    pilih(0); arah(0); segar();
  });
  misi('terakhir', {boron: k => k.a === 0 && k.benar, klorin: k => k.a === 1 && k.benar, d: k => k.a > 2 && k.benar});

  /* ---------- 12. memindahkan satu elektron 4s ke 3d. Selisih tingkat energi dari NIST, 1 cm⁻¹ = 0,01196 kJ/mol ---------- */
  const kotakSD = (s4, d3, y, w4 = D, w3 = D, lain = '') => { const K = (x, [p, q], w, c) => `<rect x="${x}" y="${y}" width="30" height="40" rx="5" fill="${w}" fill-opacity=".17" stroke="${w}" stroke-width="1.6"/>` + (p ? panahSpin(x + (q ? 9.5 : 15), y + 20, 26, true, c) : '') + (q ? panahSpin(x + 20.5, y + 20, 26, false, c) : ''); return K(16, hund(s4, 1)[0], BLOK.s, w4) + hund(d3, 5).map((o, i) => K(66 + i * 32, o, BLOK.d, w3)).join('') + kecil(31, y + 56, '4s' + pangkat(s4), 'middle', TINTA) + kecil(145, y + 56, '3d' + pangkat(d3), 'middle', TINTA) + lain; };
  buat('pindah', isi => {
    const ATOM = [['Ti', 'Titanium', 2, 78], ['V', 'Vanadium', 3, 25], ['Cr', 'Krom', 4, -93], ['Mn', 'Mangan', 5, 204], ['Cu', 'Tembaga', 9, -134]]; let a = 0, u = 0, henti = null; const coba = new Set();
    const pilih = pilihan(isi, 'Atom', ATOM.map(x => x[0]), i => { a = i; u = 0; henti && henti(); henti = null; segar(); }), s = bidang(isi, 172, 'Kiri: kotak 4s dan 3d. Kanan: energi atomnya sebelum dan sesudah satu elektron pindah dari 4s ke 3d.'); s.style.marginTop = '10px';
    const [t1] = tombol(isi, ['Pindahkan 1 elektron', () => { const dari = u, ke = u > .5 ? 0 : 1; henti && henti(); henti = gerakkan(.9, t => { const q = t / .9; u = dari + (ke - dari) * q * q * (3 - 2 * q); gambarkan(); }, () => { henti = null; u = ke; if(ke) coba.add(a); segar(); }); }]), kata = kabar(isi);
    function gambarkan(){
      const [, , d, E] = ATOM[a], p = u > .5, y0 = 88, y1 = y0 - E * .29, yk = y0 + (y1 - y0) * u, sel = 252, w = E < 0 ? H : BURUK;
      s.innerHTML = kotakSD(p ? 1 : 2, p ? d + 1 : d, 58) + (u > 0 && u < 1 ? `<circle cx="${r1(36 + 100 * u)}" cy="${r1(58 - 34 * Math.sin(Math.PI * u))}" r="6" ${warna(J)}/>` : '') + garis('M240 158V18M235 25L240 17L245 25', U, 2.2) + kecil(248, 20, 'energi', 'start', U)
        + garis(`M${sel} ${y0}H${sel + 44}`, 'var(--line-2)', 3) + kecil(sel + 22, y0 + 19, 'Aufbau') + (u ? garis(`M${sel + 56} ${r1(y1)}H${sel + 100}`, w, 3) + garis(`M${sel + 44} ${y0}L${sel + 56} ${r1(y1)}`, 'var(--line-2)', 1.4, 'stroke-dasharray="3 3"') : '') + `<circle cx="${r1(sel + 22 + 56 * u)}" cy="${r1(yk - 8)}" r="6.5" fill="#2f62d9"/>` + (u === 1 ? teks(sel + 78, y1 + (E < 0 ? 20 : 20), (E > 0 ? '+' : '−') + Math.abs(E), warna(w)) : '');
    }
    function segar(){
      gambarkan(); const [, nama, d, E] = ATOM[a], p = u === 1; t1.textContent = u > .5 ? 'Kembalikan' : 'Pindahkan 1 elektron';
      kata(!p ? `${nama} menurut Aufbau: 4s² 3d${pangkat(d)}. Pindahkan satu elektron 4s ke 3d.` : E > 0 ? `Energinya <b>naik</b> ${E} kJ/mol. Elektronnya kembali ke 4s, jadi ${nama.toLowerCase()} menuruti Aufbau.` : `Energinya <b>turun</b> ${-E} kJ/mol. ${nama} memilih 4s¹ 3d${pangkat(d + 1)}, dengan 3d yang <b>${d === 4 ? 'setengah penuh' : 'penuh'}</b>.`, !p ? '' : E > 0 ? 'no' : 'ok');
      lapor(isi, {E, p, sudah: coba.size});
    }
    pilih(0); segar();
  });
  misi('pindah', {naik: k => k.p && k.E > 0, krom: k => k.p && k.E === -93, tembaga: k => k.p && k.E === -134});

  /* melepas elektron: 4s lebih dulu daripada 3d */
  buat('ion', isi => {
    const ATOM = [['Ti', 2, 2], ['Co', 2, 7], ['Ni', 2, 8], ['Cu', 1, 10]]; let a = 0, s4 = 2, d3 = 2, tolak = false, pernah = false; const pilih = pilihan(isi, 'Atom', ATOM.map(x => x[0]), i => { a = i; ulang(); }), s = bidang(isi, 128, 'Kotak 4s dan 3d. Ketuk salah satunya untuk melepas satu elektron.'); s.style.marginTop = '10px';
    const kata = (tombol(isi, ['↺ Atom netral', () => ulang()]), kabar(isi)), ulang = () => { [, s4, d3] = ATOM[a]; tolak = false; segar(); }, muatan = () => ATOM[a][1] + ATOM[a][2] - s4 - d3;
    ketuk(s, 'o', o => { tolak = false; if(muatan() >= 3) return segar(); if(o === 's' && s4) s4--; else if(o === 'd' && s4){ tolak = pernah = true; } else if(o === 'd') d3--; segar(); });
    function segar(){
      const q = muatan(), nama = ATOM[a][0], sebut = nama + (q ? (q > 1 ? pangkat(q) : '') + '⁺' : '');
      s.innerHTML = `<g data-o="s" tabindex="0" role="button" aria-label="Lepas satu elektron 4s" style="cursor:pointer"><rect x="6" y="20" width="50" height="78" fill="transparent"/>${kotakSD(s4, d3, 28).split('<rect x="66"')[0]}</g><g data-o="d" tabindex="0" role="button" aria-label="Lepas satu elektron 3d" style="cursor:pointer"><rect x="60" y="20" width="172" height="78" fill="transparent"/>${kotakSD(s4, d3, 28).replace(/^.*?(?=<rect x="66")/s, '')}</g>`
        + kecil(31, 18, 'terluar') + `<rect x="250" y="24" width="98" height="74" rx="12" style="fill:var(--surface-2);stroke:${q ? H : 'var(--line-2)'}" stroke-width="2"/>` + teks(299, 58, sebut, 'style="font-size:25px;stroke:none"') + kecil(299, 84, q ? `muatan +${q}` : 'netral');
      const susun = '[Ar]' + (s4 ? ' 4s' + pangkat(s4) : '') + (d3 ? ' 3d' + pangkat(d3) : '');
      kata(tolak ? 'Bukan 3d. Kulit <b>4</b> ada di luar kulit 3, jadi elektron 4s yang lepas lebih dulu.' : !q ? `Atom netral: <b>${susun}</b>. Ketuk kotak yang elektronnya lepas lebih dulu.` : `Ion ${sebut}: <b>${susun}</b>.${q >= 3 ? ' Cukup sampai di sini.' : ''}`, tolak ? 'no' : q ? 'ok' : '');
      lapor(isi, {nama, q, tolak});
    }
    pilih(0); ulang();
  });
  misi('ion', {salah: k => k.tolak, nikel: k => k.nama === 'Ni' && k.q === 2, kobalt: k => k.nama === 'Co' && k.q === 3});

  /* ---------- 13. tiga sekawan Döbereiner, dan urutan Moseley ---------- */
  buat('triade', isi => {
    const T = [['Li', 'K', 6.94, 39.1, 'Na', 22.99, 'Natrium'], ['Cl', 'I', 35.45, 126.9, 'Br', 79.9, 'Bromin'], ['S', 'Te', 32.06, 127.6, 'Se', 78.97, 'Selenium'], ['N', 'As', 14.01, 74.92, 'P', 30.97, 'Fosfor']]; let a = 0, buka = false; const awal = () => Math.round(T[a][2] + (T[a][3] - T[a][2]) * .2);
    const pilih = pilihan(isi, 'Tiga unsur yang mirip', T.map(t => `${t[0]} ? ${t[1]}`), i => { a = i; buka = false; g.v = awal(); segar(); }), s = bidang(isi, 118, 'Garis bilangan massa atom. Dua unsur sudah dipasang, yang di tengah harus ditebak massanya.'); s.style.marginTop = '10px';
    const g = geser(kendali(isi), 'Tebakan massa yang di tengah', [7, 130, 1, awal()], v => v, () => { buka = false; segar(); }), kata = (tombol(isi, ['Periksa', () => { buka = true; segar(); }]), kabar(isi)), X = m => 20 + m * 2.42;
    function segar(){
      const [p, q, m1, m2, r, m, nama] = T[a], beda = Math.abs(g.v - m), tengah = (m1 + m2) / 2, tepat = beda <= 3, bola_ = (x, t, w) => `<circle cx="${r1(x)}" cy="42" r="17" ${warna(w)}/><text x="${r1(x)}" y="47.5" text-anchor="middle" font-size="15" font-weight="800" fill="#fff">${t}</text>`;
      s.innerHTML = garis('M20 72H346', 'var(--line-2)', 3) + [0, 50, 100].map(v => garis(`M${X(v)} 72v6`, 'var(--line-2)', 2) + (Math.abs(v - g.v) > 14 ? kecil(X(v), 92, v) : '')).join('') + (g.v < 112 ? kecil(348, 92, 'massa', 'end') : '') + garis(`M${r1(X(m1))} 60V72M${r1(X(m2))} 60V72`, D, 2) + bola_(X(m1), p, D) + bola_(X(m2), q, D)
        + (buka ? garis(`M${r1(X(m))} 60V72`, tepat ? H : BURUK, 2) + bola_(X(m), r, tepat ? H : BURUK) : '') + `<path d="M${r1(X(g.v))} 75l-7 11h14z" ${warna(J)}/><rect x="${r1(X(g.v) - 19)}" y="85" width="38" height="25" rx="8" ${warna(J)}/><text x="${r1(X(g.v))}" y="103" text-anchor="middle" font-size="15" font-weight="800" fill="#fff">${g.v}</text>`;
      kata(!buka ? `Massa ${p} ${tulis(m1, 1)} dan ${q} ${tulis(m2, 1)}. Geser tebakanmu, lalu periksa.` : a === 3 ? `Fosfor ternyata ${tulis(m, 1)}, padahal tengahnya ${tulis(tengah, 1)}. Pola tiga sekawan <b>tidak berlaku untuk semua</b>.` : tepat ? `Tepat. ${nama} bermassa <b>${tulis(m, 1)}</b>, hampir persis di tengah kedua temannya.` : `${nama} bermassa ${tulis(m, 1)}. Coba ambil rata-rata kedua temannya.`, !buka ? '' : a === 3 || !tepat ? 'no' : 'ok');
      lapor(isi, {a, buka, tepat});
    }
    pilih(0); segar();
  });
  misi('triade', {natrium: k => k.a === 0 && k.buka && k.tepat, bromin: k => k.a === 1 && k.buka && k.tepat, gagal: k => k.a === 3 && k.buka});

  // [lambang, massa, nomor atom, energi sinar-X K-alfa dalam keV]; akar frekuensinya sebanding dengan nomor atom
  buat('moseley', isi => {
    const G = [['Dekat Te', [['Sb', 121.76, 51, 26.359], ['I', 126.9, 53, 28.612], ['Te', 127.6, 52, 27.472], ['Xe', 131.29, 54, 29.779], ['Cs', 132.91, 55, 30.973]], 'telurium lebih berat daripada iodin'], ['Dekat Co', [['Mn', 54.94, 25, 5.899], ['Fe', 55.85, 26, 6.404], ['Ni', 58.69, 28, 7.478], ['Co', 58.93, 27, 6.93], ['Cu', 63.55, 29, 8.048]], 'kobalt lebih berat daripada nikel'], ['Dekat Ar', [['S', 32.06, 16, 2.307], ['Cl', 35.45, 17, 2.622], ['K', 39.1, 19, 3.314], ['Ar', 39.95, 18, 2.958], ['Ca', 40.08, 20, 3.692]], 'argon lebih berat daripada kalium']];
    let a = 0, urut = [], tanda1 = null; const pilih = pilihan(isi, 'Bagian tabel', G.map(x => x[0]), i => { a = i; mulai(); }), s = bidang(isi, 222, 'Grafik sinar-X lima unsur. Di bawahnya kartu unsur yang bisa ditukar tempatnya.'); s.style.marginTop = '10px';
    const kata = kabar(isi), mulai = () => { urut = [...G[a][1]]; tanda1 = null; segar(); }, X = i => 42 + i * 69;
    ketuk(s, 'i', i => { i = +i; if(tanda1 === null) tanda1 = i; else { if(tanda1 !== i) [urut[tanda1], urut[i]] = [urut[i], urut[tanda1]]; tanda1 = null; } segar(); });
    function segar(){
      const v = urut.map(u => Math.sqrt(u[3])), lo = Math.min(...v), hi = Math.max(...v), Y = x => 122 - (x - lo) / (hi - lo) * 88, benar = urut.every((u, i) => !i || u[2] > urut[i - 1][2]);
      s.innerHTML = garis('M14 132V18M9 26L14 18L19 26', SAMAR, 2) + kecil(24, 22, 'akar frekuensi sinar-X', 'start') + garis(`M${X(0)} 122L${X(4)} 34`, 'var(--line-2)', 2, 'stroke-dasharray="5 6"') + garis('M' + v.map((x, i) => X(i) + ' ' + r1(Y(x))).join('L'), benar ? H : BURUK, 3) + v.map((x, i) => `<circle cx="${X(i)}" cy="${r1(Y(x))}" r="6" ${warna(benar ? H : BURUK)} stroke="var(--surface)" stroke-width="2"/>`).join('')
        + urut.map((u, i) => `<g data-i="${i}" tabindex="0" role="button" aria-pressed="${tanda1 === i}" aria-label="${u[0]}, massa ${tulis(u[1], 2)}" style="cursor:pointer"><rect x="${X(i) - 31}" y="146" width="62" height="68" rx="10" style="fill:var(--surface-2);stroke:${tanda1 === i ? J : benar ? H : 'var(--line-2)'}" stroke-width="${tanda1 === i ? 3.4 : 2}"/>${teks(X(i), benar ? 184 : 179, u[0], 'style="font-size:20px;stroke:none"')}${kecil(X(i), benar ? 205 : 202, tulis(u[1], 2), 'middle', SAMAR)}${benar ? kecil(X(i), 163, u[2], 'middle', H) : ''}</g>`).join('');
      kata(benar ? `Lurus. Urutannya sekarang menurut <b>nomor atom</b>, walaupun ${G[a][2]}.` : tanda1 !== null ? `${urut[tanda1][0]} dipegang. Ketuk unsur lain untuk bertukar tempat.` : 'Unsurnya diurutkan menurut massa, dan garisnya patah. Ketuk dua kartu untuk menukarnya.', benar ? 'ok' : '');
      lapor(isi, {a, benar});
    }
    pilih(0); mulai();
  });
  misi('moseley', {te: k => k.a === 0 && k.benar, co: k => k.a === 1 && k.benar, ar: k => k.a === 2 && k.benar});

  /* ---------- 14. tabel periodik empat blok ---------- */
  const SIMBOL = 'H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og'.split(' ');
  const NAMA = 'Hidrogen,Helium,Litium,Berilium,Boron,Karbon,Nitrogen,Oksigen,Fluorin,Neon,Natrium,Magnesium,Aluminium,Silikon,Fosfor,Belerang,Klorin,Argon,Kalium,Kalsium,Skandium,Titanium,Vanadium,Krom,Mangan,Besi,Kobalt,Nikel,Tembaga,Seng,Galium,Germanium,Arsen,Selenium,Bromin,Kripton,Rubidium,Stronsium,Itrium,Zirkonium,Niobium,Molibdenum,Teknesium,Rutenium,Rodium,Paladium,Perak,Kadmium,Indium,Timah,Antimon,Telurium,Iodin,Xenon,Sesium,Barium,Lantanum,Serium,Praseodimium,Neodimium,Prometium,Samarium,Europium,Gadolinium,Terbium,Disprosium,Holmium,Erbium,Tulium,Iterbium,Lutesium,Hafnium,Tantalum,Wolfram,Renium,Osmium,Iridium,Platina,Emas,Raksa,Talium,Timbal,Bismut,Polonium,Astatin,Radon,Fransium,Radium,Aktinium,Torium,Protaktinium,Uranium,Neptunium,Plutonium,Amerisium,Kurium,Berkelium,Kalifornium,Einsteinium,Fermium,Mendelevium,Nobelium,Lawrensium,Ruterfordium,Dubnium,Seaborgium,Bohrium,Hasium,Meitnerium,Darmstadtium,Roentgenium,Kopernisium,Nihonium,Flerovium,Moskovium,Livermorium,Tenesin,Oganeson'.split(',');
  const ROMAWI = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'], MULIA = [[86, 'Rn'], [54, 'Xe'], [36, 'Kr'], [18, 'Ar'], [10, 'Ne'], [2, 'He'], [0, '']];
  // susunan yang tidak menuruti Aufbau, dari hasil pengukuran
  const KECUALI = {24: '4s1 3d5', 29: '4s1 3d10', 41: '5s1 4d4', 42: '5s1 4d5', 44: '5s1 4d7', 45: '5s1 4d8', 46: '4d10', 47: '5s1 4d10', 57: '6s2 5d1', 58: '6s2 4f1 5d1', 64: '6s2 4f7 5d1', 78: '6s1 4f14 5d9', 79: '6s1 4f14 5d10', 89: '7s2 6d1', 90: '7s2 6d2', 91: '7s2 5f2 6d1', 92: '7s2 5f3 6d1', 93: '7s2 5f4 6d1', 96: '7s2 5f7 6d1', 103: '7s2 5f14 7p1'};
  // [periode, kolom, urutan di deret f]
  const letak = z => { const p = [2, 10, 18, 36, 54, 86, 118].findIndex(a => z <= a) + 1, i = z - [0, 0, 2, 10, 18, 36, 54, 86][p]; if(p === 1) return [1, z === 1 ? 1 : 18]; if(p < 4) return [p, i <= 2 ? i : i + 10]; if(p < 6 || i <= 2) return [p, i]; return i <= 17 ? [p, 0, i - 2] : [p, i - 14]; };
  const golongan = z => { const [, c, f] = letak(z); return f ? (z < 89 ? 'lantanida' : 'aktinida') : 'golongan ' + (c <= 2 ? ROMAWI[c] + 'A' : c >= 13 ? ROMAWI[c - 10] + 'A' : [, , , 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'VIII', 'VIII', 'I', 'II'][c] + 'B'); }, blokZ = z => { const [, c, f] = letak(z); return f ? 'f' : z === 2 || c <= 2 ? 's' : c >= 13 ? 'p' : 'd'; };
  const pendek = z => { const [n, gas] = MULIA.find(x => x[0] < z); let luar = KECUALI[z] && KECUALI[z].split(' ').map(t => [t.slice(0, 2), t.slice(2)]); if(!luar){ let lewat = 0, sisa = z; luar = []; for(const u of URUT){ if(sisa <= 0) break; const k = Math.min(sisa, MUAT[u[1]]); if(lewat >= n) luar.push([u, k]); lewat += MUAT[u[1]]; sisa -= k; } } return (gas ? `[${gas}] ` : '') + luar.map(([u, k]) => u + pangkat(k)).join(' '); };
  buat('blok', isi => {
    const CARI = [28, 50, 29]; let a = 0, z = 0; const dapat = new Set(), pilih = pilihan(isi, 'Logam yang dicari', ['Logam 1', 'Logam 2', 'Logam 3'], i => { a = i; z = 0; segar(); }), s = bidang(isi, 244, 'Tabel periodik dengan empat warna blok. Ketuk sebuah kotak untuk melihat unsurnya.'); s.style.marginTop = '10px'; const kata = kabar(isi), L = 18.7, X0 = 20, Y = (p, f) => f ? 172 + (p - 6) * 21 : 6 + (p - 1) * 21;
    const SEL = SIMBOL.map((_, i) => { const n = i + 1, [p, c, f] = letak(n); return [n, X0 + (f ? f + 1.5 : c - 1) * L, Y(p, f)]; });
    s.style.touchAction = 'manipulation'; s.addEventListener('click', ev => { const g = ev.target.closest('[data-z]'); if(g){ z = +g.dataset.z; segar(); } });
    // dengan papan ketik: panah kiri dan kanan pindah satu nomor atom
    s.tabIndex = 0; s.addEventListener('keydown', ev => { const d = {ArrowRight: 1, ArrowLeft: -1}[ev.key]; if(d){ ev.preventDefault(); z = jepit(z + d, 1, 118); segar(); } });
    function segar(){
      const t = CARI[a], benar = z === t, [p, c] = letak(t), P = z ? letak(z) : []; if(benar) dapat.add(a);
      s.innerHTML = [1, 2, 3, 4, 5, 6, 7].map(i => kecil(9, Y(i) + 15, i)).join('') + SEL.map(([n, x, y]) => { const w = BLOK[blokZ(n)], ini = n === z; return `<rect data-z="${n}" x="${r1(x + .8)}" y="${y}" width="${L - 1.6}" height="19" rx="3.4" fill="${w}" fill-opacity="${z && !ini ? .5 : .85}" ${ini ? `style="stroke:var(--ink);cursor:pointer" stroke-width="3"` : 'style="cursor:pointer"'}/>`; }).join('')
        + [['s', 38.7, 163], ['d', 151, 105], ['p', 300, 105], ['f', 190, 209]].map(([b, x, y]) => `<text x="${x}" y="${y}" text-anchor="middle" font-size="17" font-weight="800" fill="#fff" stroke="${BLOK[b]}" stroke-width="3.5" paint-order="stroke" style="pointer-events:none">${b}</text>`).join('')
        + (z ? teks(62, 44, SIMBOL[z - 1], 'style="font-size:30px;stroke:none;text-anchor:start"') + kecil(112, 22, NAMA[z - 1] + ', ' + z, 'start', TINTA) + kecil(112, 39, pendek(z), 'start', D) + kecil(112, 56, (P[2] ? '' : golongan(z).replace('golongan ', '') + ', ') + 'periode ' + P[0] + (P[2] ? ', ' + golongan(z) : ''), 'start') : kecil(62, 34, 'nomor di kiri = periode', 'start'))
        + `<rect x="20" y="219" width="337" height="24" rx="7" style="fill:var(--surface-2)"/>` + teks(188, 236, 'cari: ' + pendek(t), 'style="stroke:none"');
      kata(!z ? 'Lihat susunan yang dicari, lalu ketuk kotaknya.' : benar ? `Ketemu. Itu <b>${NAMA[t - 1].toLowerCase()}</b>, ${golongan(t)}, periode ${p}.` : P[0] !== p ? `Barisnya belum cocok. Kulit terbesar yang dicari adalah ${p}, jadi carilah di periode ${p}.` : blokZ(z) !== blokZ(t) ? `Periodenya sudah benar. Susunannya berakhir di ${blokZ(t)}, jadi carilah di blok ${blokZ(t)}.` : `Hampir. Geser ke ${z < t ? 'kanan' : 'kiri'} ${Math.abs(P[1] - c)} kotak.`, benar ? 'ok' : '');
      lapor(isi, {a, benar});
    }
    pilih(0); segar();
  });
  misi('blok', {satu: k => k.a === 0 && k.benar, dua: k => k.a === 1 && k.benar, tiga: k => k.a === 2 && k.benar});

  /* ---------- 15. jari-jari kovalen (Cordero 2008) dan jari-jari ion bilangan koordinasi 6 (Shannon 1976), dalam pm ---------- */
  buat('jari', isi => {
    const T = [[2, 'Li 128 76 + Be 96 45 2+ B 84 27 3+ C 76 N 71 O 66 140 2− F 57 133 − Ne 58', 3], [3, 'Na 166 102 + Mg 141 72 2+ Al 121 53.5 3+ Si 111 P 107 S 105 184 2− Cl 102 181 − Ar 106', 11], [4, 'K 203 138 + Ca 176 100 2+ Ga 122 62 3+ Ge 120 As 119 Se 120 198 2− Br 120 196 − Kr 116', 19], [5, 'Rb 220 152 + Sr 195 118 2+ In 142 80 3+ Sn 139 Sb 139 Te 138 221 2− I 139 220 − Xe 140', 37], [6, 'Cs 244 167 + Ba 215 135 2+ Tl 145 88.5 3+ Pb 146 Bi 148 Po 140 At 150 Rn 150', 55]];
    const A = T.flatMap(([p, d]) => d.match(/[A-Z][a-z]?(?: [\d.]+(?![\d.+−]))+(?: \d?[+−])?/g).map((t, i) => { const b = t.split(' '); return {n: b[0], r: +b[1], ion: b[3] ? +b[2] : null, q: b[3] ? b[3].replace(/\d/, d => pangkat(d)).replace('+', '⁺').replace('−', '⁻') : '', p, i, z: SIMBOL.indexOf(b[0]) + 1}; }));
    let ion = false, a = A[8], lama = null; const pilih = pilihan(isi, 'Yang ditampilkan', ['Atom', 'Ion'], i => { ion = !!i; lama = null; if(ion && !a.ion) a = A[8]; segar(); }), s = bidang(isi, 322, 'Atas: atom yang dipilih, digambar sebanding dengan ukurannya. Bawah: ukuran atom golongan utama dari periode 2 sampai 6.'); s.style.marginTop = '10px'; const kata = kabar(isi);
    ketuk(s, 'a', n => { const b = A.find(x => x.n === n); if(ion && !b.ion) return; if(b !== a){ lama = a; a = b; } segar(); });
    const ROM = ['IA', 'IIA', 'IIIA', 'IVA', 'VA', 'VIA', 'VIIA', 'VIIIA'], K = .078, B = .185;
    function segar(){
      const kulit = ion ? (a.q.includes('⁻') ? a.p : a.p - 1) : a.p, R = (ion ? a.ion : a.r) * B, besar = ion && a.ion > a.r, xc = 78, yc = 54; let t = `<circle cx="${xc}" cy="${yc}" r="${r1(R)}" fill="${BLOK[a.i < 2 ? 's' : 'p']}" fill-opacity=".2"/>`; for(let k = 1; k <= kulit; k++) t += `<circle cx="${xc}" cy="${yc}" r="${r1(R * k / kulit)}" fill="none" style="stroke:${k === kulit ? D : 'var(--line-2)'}" stroke-width="${k === kulit ? 2.6 : 1.4}"/>`;
      if(ion) t += `<circle cx="${xc}" cy="${yc}" r="${r1(a.r * B)}" fill="none" style="stroke:${J}" stroke-width="2" stroke-dasharray="4 4"/>`; t += `<circle cx="${xc}" cy="${yc}" r="3.4" fill="#d9493a"/>`;
      t += teks(150, 26, NAMA[a.z - 1] + (ion ? ', ' + a.n + a.q : ''), 'style="text-anchor:start;font-size:16px;stroke:none"') + kecil(150, 47, `${a.z} proton, ${kulit} kulit`, 'start') + teks(150, 70, `${tulis(ion ? a.ion : a.r, ion && a.ion % 1 ? 1 : 0)} pm`, `style="text-anchor:start;font-size:18px;stroke:none;fill:${D}"`) + (ion ? kecil(150, 90, `atomnya ${a.r} pm (jingga)`, 'start', J) : '');
      t += ROM.map((r, i) => kecil(28 + i * 43.5, 121, r)).join('') + A.map(x => { const r = ion ? x.ion : x.r, cx = 28 + x.i * 43.5, cy = 145 + (x.p - 2) * 39, ini = x === a, w = BLOK[x.i < 2 ? 's' : 'p']; return `<g data-a="${x.n}" tabindex="0" role="button" aria-label="${NAMA[x.z - 1]}" style="cursor:pointer"><rect x="${r1(cx - 21)}" y="${cy - 19}" width="42" height="38" rx="8" style="fill:${ini ? 'var(--surface-2)' : 'transparent'};stroke:${ini ? 'var(--w-d)' : 'transparent'}" stroke-width="2"/>${r ? `<circle cx="${r1(cx)}" cy="${cy - 2}" r="${r1(r * K)}" fill="${w}" fill-opacity="${ini ? .95 : .6}"/>` : ''}${ion && r ? `<circle cx="${r1(cx)}" cy="${cy - 2}" r="${r1(x.r * K)}" fill="none" style="stroke:${J}" stroke-width="1.2" stroke-dasharray="3 3"/>` : ''}${kecil(cx, cy + 17, x.n, 'middle', r ? TINTA : SAMAR)}</g>`; }).join('');
      s.innerHTML = t; let b = '', jenis = '', kasus = ''; const L = lama;
      if(ion){ b = besar ? `Elektron bertambah, sehingga saling menolak lebih kuat. Ionnya <b>lebih besar</b> daripada atomnya.` : `Kulit terluarnya hilang bersama elektron valensinya. Ionnya <b>lebih kecil</b> daripada atomnya.`; jenis = 'ok'; }
      else if(L && L.p === a.p){ const kn = a.i > L.i; kasus = 'periode'; b = `Seperiode dengan ${L.n}: kulitnya tetap ${a.p}, protonnya ${kn ? 'bertambah' : 'berkurang'} ${Math.abs(a.z - L.z)}. Tarikan intinya ${kn ? 'lebih kuat' : 'lebih lemah'}, jadi atomnya <b>${a.r < L.r ? 'mengecil' : a.r > L.r ? 'membesar' : 'hampir sama'}</b>.`; }
      else if(L && L.i === a.i){ const bw = a.p > L.p; kasus = 'golongan'; b = `Segolongan dengan ${L.n}: kulitnya ${bw ? 'bertambah' : 'berkurang'} ${Math.abs(a.p - L.p)}, jadi atomnya <b>${a.r > L.r ? 'membesar' : a.r < L.r ? 'mengecil' : 'hampir sama'}</b>.`; }
      else b = `Ketuk unsur lain yang sebaris atau sekolom dengan ${a.n} untuk membandingkannya.`;
      kata(b, jenis); lapor(isi, {n: a.n, lama: L && L.n, ion, besar, kasus});
    }
    pilih(0); segar();
  });
  misi('jari', {terbesar: k => !k.ion && k.n === 'Cs', periode: k => !k.ion && k.lama === 'Na' && k.n === 'Cl', ion: k => k.ion && k.besar});

  /* ---------- 16. energi ionisasi pertama Z = 1 sampai 37 (NIST), kJ/mol ---------- */
  buat('ionisasi', isi => {
    const E = [1312, 2372, 520, 900, 801, 1086, 1402, 1314, 1681, 2081, 496, 738, 578, 787, 1012, 1000, 1251, 1521, 419, 590, 633, 659, 651, 653, 717, 762, 760, 737, 745, 906, 579, 762, 944, 941, 1140, 1351, 403], X = z => 34 + (z - 1) * 8.75, Y = e => 172 - e * .0655;
    const s = bidang(isi, 262, 'Grafik energi ionisasi pertama untuk nomor atom 1 sampai 37. Di bawahnya kotak elektron terluar unsur yang dipilih.'), g = geser(kendali(isi), 'Nomor atom', [1, 37, 1, 6], z => `${z}, ${NAMA[z - 1].toLowerCase()}`, segar), kata = kabar(isi);
    function segar(){
      const z = g.v, e = E[z - 1], kiri = z > 1 ? E[z - 2] : 0, gas = [2, 10, 18, 36].includes(z), alkali = [3, 11, 19, 37].includes(z), luar = pendek(z).replace(/^\[\w+\] /, '').split(' ').map(t => [t.slice(0, 2), +t.slice(2).replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹]/g, c => '⁰¹²³⁴⁵⁶⁷⁸⁹'.indexOf(c))]).filter(([u]) => !(u[1] === 'd' && z > 30)), lebar = luar.reduce((t, [u]) => t + MUAT[u[1]] / 2 * 25 + 16, -16); let x = 180 - lebar / 2;
      let t = [0, 1000, 2000].map(v => garis(`M30 ${Y(v)}H354`, 'var(--line-2)', 1.2) + kecil(2, Y(v) + (v ? 5 : 0), v ? tulis(v) : '0', 'start')).join('') + kecil(354, 14, 'kJ/mol', 'end') + garis('M' + E.map((v, i) => r1(X(i + 1)) + ' ' + r1(Y(v))).join('L'), D, 2.2) + E.map((v, i) => `<circle cx="${r1(X(i + 1))}" cy="${r1(Y(v))}" r="${[2, 10, 18, 36].includes(i + 1) || [3, 11, 19, 37].includes(i + 1) ? 3.4 : 2.2}" ${warna([2, 10, 18, 36].includes(i + 1) ? U : [3, 11, 19, 37].includes(i + 1) ? J : D)}/>`).join('');
      for(const n of [2, 3, 10, 11, 18, 19, 36, 37]) if(n !== z && !([11, 37].includes(n) && z === n - 1)) t += kecil(X(n) + (n === 2 ? 12 : 0), n < 4 || gas ? Y(E[n - 1]) + ([2, 10, 18, 36].includes(n) ? (n === 2 ? 4 : -9) : 18) : Y(E[n - 1]) + ([10, 18, 36].includes(n) ? -9 : 18), SIMBOL[n - 1], n === 2 ? 'start' : 'middle');
      t += garis(`M${r1(X(z))} ${r1(Y(e) + 9)}V172`, J, 1.6, 'stroke-dasharray="3 4"') + `<circle cx="${r1(X(z))}" cy="${r1(Y(e))}" r="7" fill="none" style="stroke:${J}" stroke-width="3"/>`;
      t += luar.map(([u, k]) => { const n = MUAT[u[1]] / 2, w = BLOK[u[1]], x0 = x; x += n * 25 + 16; return hund(k, n).map(([p, q], i) => `<rect x="${r1(x0 + i * 25)}" y="200" width="23" height="32" rx="4" fill="${w}" fill-opacity=".17" stroke="${w}" stroke-width="1.5"/>` + (p ? panahSpin(x0 + i * 25 + (q ? 7 : 11.5), 216, 21, true, D) : '') + (q ? panahSpin(x0 + i * 25 + 16, 216, 21, false, D) : '')).join('') + kecil(x0 + n * 12.5 - 1, 250, u + pangkat(k), 'middle', TINTA); }).join('');
      s.innerHTML = t; const nama = NAMA[z - 1];
      kata(`${nama}: <b>${tulis(e)} kJ/mol</b>. ` + (gas ? 'Puncak. Kulit terluarnya penuh, jadi elektronnya sulit dilepas.' : alkali ? 'Lembah. Elektron terluarnya sendirian di kulit baru, jauh dari inti.' : z === 5 || z === 13 ? `Turun sedikit, sebab elektron ${luar[1][0]} energinya lebih tinggi daripada ${luar[0][0]}.` : z === 8 || z === 16 ? 'Turun sedikit. Dua elektron berbagi satu kotak dan saling menolak.' : z === 1 ? 'Satu elektron, langsung ditarik satu proton.' : e > kiri ? 'Lebih besar daripada tetangga kirinya.' : 'Lebih kecil daripada tetangga kirinya.'), gas || alkali || [5, 8, 13, 16].includes(z) ? 'ok' : '');
      lapor(isi, {z});
    }
    segar();
  });
  const singgah = new Set(), pernah = (z, ...semua) => { if(semua.includes(z)) singgah.add(z); return semua.every(x => singgah.has(x)); };
  misi('ionisasi', {puncak: k => k.z === 2, lembah: k => pernah(k.z, 3, 11, 19), turun: k => pernah(k.z, 5, 8)});

  /* ---------- 17. melepas elektron satu per satu. Energi ionisasi berturut-turut dari NIST, kJ/mol ---------- */
  buat('kupas', isi => {
    const ATOM = [['Na', 'natrium', 11, [2, 8, 1], [496, 4562, 6910, 9546]], ['Al', 'aluminium', 13, [2, 8, 3], [578, 1817, 2745, 11577, 14842]], ['X', 'atom X', 6, [2, 4], [1086, 2353, 4621, 6223, 37831]]]; let a = 0, k = 0, u = 1, gol = -1, henti = null;
    const pilih = pilihan(isi, 'Atom', ['Natrium', 'Aluminium', 'Atom X'], i => { a = i; k = 0; u = 1; gol = -1; stop(); gambarkan(); segar(); }), s = bidang(isi, 208, 'Kiri: atom dan elektronnya. Kanan: energi untuk melepas setiap elektron, digambar sebagai batang.'); s.style.marginTop = '10px';
    const stop = () => { henti && henti(); henti = null; }, [b1] = tombol(isi, ['Lepas satu elektron', () => { if(henti || k >= ATOM[a][4].length) return; k++; u = 0; henti = gerakkan(.55, t => { u = t / .55; gambarkan(); }, () => { henti = null; u = 1; gambarkan(); segar(); }); }], ['↺', () => { stop(); k = 0; u = 1; gol = -1; gambarkan(); segar(); }, 'Kembalikan elektronnya']);
    const kotakGol = el('<div style="margin-top:10px"></div>'); isi.appendChild(kotakGol); const pilihGol = pilihan(kotakGol, 'Golongan atom X', ['IA', 'IIA', 'IIIA', 'IVA', 'VA'], i => { gol = i; segar(); }), kata = kabar(isi);
    function gambarkan(){
      const [n, , z, K, E] = ATOM[a], X = a === 2, lebar = 104 / Math.max(...E), sisa = [...K]; let t = '', terbang = null; for(let i = 0; i < k; i++){ let q = sisa.length - 1; while(!sisa[q]) q--; sisa[q]--; if(i === k - 1) terbang = [q, sisa[q]]; }
      const R = i => 28 + i * 21, titik = (q, j, jauh = 1, pekat = 1) => { const m = K[q], v = -Math.PI / 2 + 2 * Math.PI * j / m + q * .5, r = R(q) * jauh; return `<circle cx="${r1(78 + r * Math.cos(v))}" cy="${r1(84 + r * Math.sin(v))}" r="5" ${warna(q === K.length - 1 ? J : D)} opacity="${r1(pekat)}"/>`; };
      if(X) t += `<circle cx="78" cy="84" r="62" style="fill:var(--surface-2);stroke:${SAMAR}" stroke-width="2" stroke-dasharray="6 5"/>` + teks(78, 97, '?', 'style="font-size:38px;stroke:none"') + (terbang && u < 1 ? `<circle cx="${r1(78 + (62 + 34 * u) * .7)}" cy="${r1(84 - (62 + 34 * u) * .7)}" r="5" ${warna(J)} opacity="${r1(1 - u)}"/>` : '');
      else t += K.map((m, q) => `<circle cx="78" cy="84" r="${R(q)}" fill="none" style="stroke:${sisa[q] ? SAMAR : 'var(--line-2)'}" stroke-width="1.6" ${sisa[q] ? '' : 'stroke-dasharray="3 5"'}/>`).join('') + `<circle cx="78" cy="84" r="15" fill="#d9493a"/><text x="78" y="89" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">${z}+</text>` + sisa.map((m, q) => Array.from({length: m}, (_, j) => titik(q, j)).join('')).join('') + (terbang && u < 1 ? titik(terbang[0], terbang[1], 1 + .7 * u, 1 - u) : '');
      t += teks(78, 184, n + (k ? (k > 1 ? pangkat(k) : '') + '⁺' : ''), 'style="font-size:19px"') + kecil(172, 14, 'energi (kJ/mol)', 'start');
      t += E.map((e, i) => { const y = 24 + i * 35, ada = i < k, v = i === k - 1 ? u : 1, dalam = i >= K[K.length - 1], w = X && gol !== 3 ? U : dalam ? D : J; return kecil(184, y + 18, i + 1, 'end') + (ada ? `<rect x="192" y="${y + 1}" width="${r1(Math.max(3, e * lebar * v))}" height="24" rx="4" ${warna(w)}/>` + kecil(198 + Math.max(3, e * lebar * v), y + 18, tulis(e), 'start', TINTA) : garis(`M192 ${y + 13}h16`, 'var(--line-2)', 3)); }).join(''); s.innerHTML = t;
    }
    function segar(){
      const [, nama, , K, E] = ATOM[a], v = K[K.length - 1], X = a === 2, kali = k > 1 ? E[k - 1] / E[k - 2] : 0, lompat = k > v; kotakGol.style.display = X ? '' : 'none'; if(X) pilihGol(gol); b1.disabled = k >= E.length; const benar = X && gol === 3 && k > v;
      kata(X ? gol >= 0 ? k <= v ? 'Terlalu cepat menebak. Lepas elektronnya sampai ada batang yang melompat.' : benar ? 'Benar. Ada empat elektron sebelum lompatan, jadi <b>golongan IVA</b>. Atom X itu karbon.' : 'Belum. Hitung banyak batang sebelum lompatan yang besar.' : !k ? 'Isi atom ini disembunyikan. Lepas elektronnya, lalu tentukan golongannya.' : lompat ? `Lompat! ${tulis(kali, 0)} kali elektron sebelumnya. Jadi, golongan berapa?` : `Elektron ke-${k} butuh ${tulis(E[k - 1])} kJ/mol. Teruskan.`
        : !k ? `Elektron terluar ${nama} berwarna jingga, ada ${v}. Lepas satu per satu.` : k === v + 1 ? `<b>Lompat!</b> Elektron ke-${k} butuh ${tulis(kali, 0)} kali energi elektron sebelumnya, sebab kulit terluarnya sudah habis.` : lompat ? `Tetap mahal, sebab elektron ke-${k} juga dari kulit dalam.` : k === v ? `Elektron terluarnya habis. Coba lepas satu lagi.` : `Baru ${k} dari ${v} elektron terluar. Teruskan.`, X && gol >= 0 && !benar ? 'no' : benar || (!X && lompat) ? 'ok' : '');
      lapor(isi, {a, k, lompat, benar});
    }
    pilih(0); gambarkan(); segar();
  });
  misi('kupas', {natrium: k => k.a === 0 && k.lompat, aluminium: k => k.a === 1 && k.lompat, x: k => k.benar});

  /* ---------- 18. peta afinitas elektron (kJ/mol yang dilepas; 0 = tidak melepas) dan keelektronegatifan (skala di buku, hlm. 24) ---------- */
  buat('peta', isi => {
    const T = 'H 73 2.1|He 0 0|Li 60 1.0|Be 0 1.5|B 27 2.0|C 122 2.5|N 0 3.0|O 141 3.5|F 328 4.0|Ne 0 0|Na 53 0.9|Mg 0 1.2|Al 42 1.5|Si 134 1.8|P 72 2.1|S 200 2.5|Cl 349 3.0|Ar 0 0|K 48 0.8|Ca 2 1.0|Ga 42 1.6|Ge 119 1.8|As 78 2.0|Se 195 2.4|Br 325 2.8|Kr 0 3.0|Rb 47 0.8|Sr 5 1.0|In 29 1.7|Sn 107 1.8|Sb 101 1.9|Te 190 2.1|I 295 2.5|Xe 0 2.6'.split('|').map(t => { const [n, e, x] = t.split(' '), z = SIMBOL.indexOf(n) + 1, [p, c] = letak(z); return {n, z, e: +e, x: +x, p, i: c > 2 ? c - 11 : c - 1}; });
    let en = false, a = null; const pilih = pilihan(isi, 'Yang dipetakan', ['Afinitas elektron', 'Keelektronegatifan'], i => { en = !!i; a = null; segar(); }), s = bidang(isi, 292, 'Atas: atom yang dipilih menarik elektron. Bawah: unsur golongan utama periode 1 sampai 5, makin pekat berarti makin besar.'); s.style.marginTop = '10px'; const kata = kabar(isi);
    ketuk(s, 'a', n => { a = T.find(x => x.n === n); segar(); });
    function segar(){
      const nilai = x => en ? x.x : x.e, maks = en ? 4 : 349, f = v => en ? tulis(v, 1) : tulis(v); let t = '';
      if(!en){ const e = a ? a.e : -1; t += `<circle cx="150" cy="32" r="25" style="fill:${a && !e ? 'var(--surface-2)' : U};stroke:${U}" fill-opacity="${a && e ? .25 + .75 * e / maks : .25}" stroke-width="2"/>` + teks(150, 38, a ? a.n : '?', 'style="font-size:18px"') + (a && !e ? `<circle cx="84" cy="32" r="6" ${warna(D)}/>` + garis('M98 32H70M78 25l-8 7l8 7', D, 2.6) + kecil(84, 60, 'pergi lagi') : `<circle cx="72" cy="32" r="6" ${warna(D)}/>` + garis('M84 32H117M109 25l8 7l-8 7', D, 2.6) + kecil(76, 60, 'elektron')) + (a && e ? garis('M184 32q6 -10 12 0t12 0t12 0M214 25l7 7l-7 7', J, 2.8) + teks(290, 38, tulis(e) + ' kJ/mol', warna(J)) : a ? kecil(258, 37, 'tidak melepas energi') : kecil(258, 37, 'energi yang dilepas')); }
      else { const x = a ? a.x : 0, g = a && x ? jepit((x - 2.1) * 17, -34, 34) : 0; t += `<circle cx="108" cy="32" r="22" style="fill:${U};stroke:${U}" fill-opacity=".45" stroke-width="2"/><circle cx="252" cy="32" r="22" style="fill:${a && !x ? 'var(--surface-2)' : U};stroke:${U}" fill-opacity="${a && x ? .15 + .8 * x / 4 : .15}" stroke-width="2"/>` + teks(108, 38, 'H', 'style="font-size:17px"') + teks(252, 38, a ? a.n : '?', 'style="font-size:17px"') + kecil(78, 37, '2,1', 'end') + kecil(282, 37, a ? (x ? f(x) : 'tidak ada') : '', 'start') + garis('M133 32H227', 'var(--line-2)', 3) + (a && !x ? '' : `<circle cx="${r1(174 + g)}" cy="32" r="5.5" ${warna(D)}/><circle cx="${r1(187 + g)}" cy="32" r="5.5" ${warna(D)}/>`) + kecil(180, 60, a && !x ? 'tidak ikut berikatan' : 'elektron ikatan'); }
      t += ['IA', 'IIA', 'IIIA', 'IVA', 'VA', 'VIA', 'VIIA', 'VIIIA'].map((r, i) => kecil(26 + i * 44, 84, r)).join('') + T.map(x => { const v = nilai(x), X = 5 + x.i * 44, Y = 92 + (x.p - 1) * 40, ini = x === a, q = v / maks; return `<g data-a="${x.n}" tabindex="0" role="button" aria-label="${NAMA[x.z - 1]}" style="cursor:pointer"><rect x="${X}" y="${Y}" width="42" height="37" rx="7" style="fill:var(--surface-2);stroke:${ini ? 'var(--ink)' : 'var(--line-2)'}" stroke-width="${ini ? 3 : 1.2}"/><rect x="${X}" y="${Y}" width="42" height="37" rx="7" style="fill:${U};pointer-events:none" fill-opacity="${r1(v ? .08 + .87 * q ** 1.25 : 0)}"/><text x="${X + 21}" y="${Y + 24}" text-anchor="middle" font-size="15.5" font-weight="700" style="fill:${q > .62 ? '#fff' : 'var(--ink)'};pointer-events:none">${x.n}</text></g>`; }).join('');
      s.innerHTML = t; const v = a && nilai(a), N = a && NAMA[a.z - 1], puncak = a && v === maks;
      kata(!a ? en ? 'Ketuk sebuah unsur untuk mengikatkannya dengan hidrogen.' : 'Ketuk sebuah unsur untuk memberinya satu elektron.' : en ? !v ? `${N} hampir tidak pernah berikatan, jadi di peta ini tidak punya angka.` : puncak ? `Fluorin: <b>4,0</b>. Tidak ada yang menarik elektron ikatan sekuat ini.` : `${N}: <b>${f(v)}</b>. ${v > 2.1 ? 'Elektron ikatannya bergeser ke ' + N.toLowerCase() + '.' : v < 2.1 ? 'Hidrogen menarik lebih kuat, jadi elektronnya bergeser ke hidrogen.' : 'Sama dengan hidrogen, jadi elektronnya di tengah.'}`
        : !v ? `${N} menolak elektron tambahan. ${a.i === 7 ? 'Kulitnya sudah penuh.' : a.i === 1 ? 'Subkulit s-nya sudah penuh.' : 'Subkulit p-nya sudah setengah penuh.'}` : puncak ? 'Klorin: <b>349 kJ/mol</b>. Tidak ada atom yang melepas energi sebesar ini.' : `${N} melepas <b>${f(v)} kJ/mol</b> saat menangkap satu elektron.`, puncak || (a && !en && !v) ? 'ok' : '');
      lapor(isi, {en, n: a && a.n, tolak: !!a && !en && !v});
    }
    pilih(0); segar();
  });
  misi('peta', {klorin: k => !k.en && k.n === 'Cl', tolak: k => k.tolak, fluorin: k => k.en && k.n === 'F'});

  /* ---------- 19. logam alkali di air, dilihat dari atas. Lintasan dan lamanya ilustrasi; urutan, warna api, dan akibatnya dari Chemguide ---------- */
  buat('alkali', isi => {
    const L = [['Li', 'litium', 2, 520, 128, 5.5], ['Na', 'natrium', 3, 496, 166, 4.2], ['K', 'kalium', 4, 419, 203, 2.8], ['Rb', 'rubidium', 5, 403, 220, 1.3], ['Cs', 'sesium', 6, 376, 244, 1.1]], CX = 103, CY = 104, MERAH = '#e0529c'; let a = 0, u = 0, henti = null; const coba = new Set();
    const stop = () => { henti && henti(); henti = null; }, pilih = pilihan(isi, 'Logam', L.map(x => x[0]), i => { a = i; u = 0; stop(); gambarkan(); segar(); }), s = bidang(isi, 222, 'Kiri: wadah berisi air dilihat dari atas. Kanan: kulit elektron logamnya dan energi ionisasinya.'); s.style.marginTop = '10px';
    const [, atas] = lapis(s, gambar('cawan-air', 0, 1, 206, 206)), [b1] = tombol(isi, ['Jatuhkan ke air', () => { stop(); u = 0; henti = gerakkan(L[a][5], t => { u = t / L[a][5]; gambarkan(); }, () => { henti = null; u = 1; coba.add(a); gambarkan(); segar(); }); kata('Perhatikan jejak merah mudanya …'); }]), kata = kabar(isi);
    const acak = n => { const v = Math.sin(n * 127.1 + 11.7) * 43758.5453; return v - Math.floor(v); }, jalan = q => a === 0 ? [CX - 20 + 34 * Math.sin(q * 2.6), CY + 18 - 30 * q] : a < 3 ? [CX + 62 * Math.sin(q * (a === 1 ? 8.2 : 11) + .5), CY + 58 * Math.cos(q * (a === 1 ? 5.6 : 8.4))] : [CX, CY];
    function gambarkan(){
      const [n, , kulit, , pm] = L[a], ledak = a > 2; let t = '';
      if(u > 0){
        t += `<circle cx="${CX}" cy="${CY}" r="84" fill="${MERAH}" fill-opacity="${r1(ledak ? .42 * u : .3 * u * u)}"/>`;
        if(!ledak) for(let j = 0; j <= 34; j++){ const q = j / 34; if(q > u) break; const [x, y] = jalan(q), r = Math.min(9 + 34 * (u - q), 84 - Math.hypot(x - CX, y - CY)); if(r > 1) t += `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r)}" fill="${MERAH}" fill-opacity=".1"/>`; }
        if(u < 1){
          const [x, y] = jalan(u), f = Math.floor(u * 60);
          if(ledak){ const w = a === 4 ? '#b99bff' : '#e58ab0', R = 20 + 74 * u; t += `<circle cx="${CX}" cy="${CY}" r="${r1(R)}" fill="${w}" fill-opacity="${r1(.75 * (1 - u))}"/><circle cx="${CX}" cy="${CY}" r="${r1(R * .5)}" fill="#fff" fill-opacity="${r1(.95 * (1 - u))}"/>`; for(let j = 0; j < 26; j++){ const v = j * 2.4, d = (30 + 88 * acak(j)) * Math.sqrt(u); t += `<circle cx="${r1(CX + d * Math.cos(v))}" cy="${r1(CY + d * Math.sin(v))}" r="${r1(2 + 3 * acak(j + 40))}" fill="${j % 3 ? '#8fc4ee' : w}" fill-opacity="${r1(1 - u * .7)}"/>`; } }
          else { const r = 10.5 * Math.cbrt(1 - u) + 1.5, api = a === 2 || (a === 1 && u > .5 && u < .85), w = a === 2 ? '#a77bff' : '#ff9d2e'; for(let j = 0; j < 9; j++){ const v = acak(f * 9 + j) * 6.3, d = r + 2 + 8 * acak(f * 5 + j); t += `<circle cx="${r1(x + d * Math.cos(v))}" cy="${r1(y + d * Math.sin(v))}" r="${r1(1.4 + 2 * acak(j + f))}" fill="#fff" stroke="#7d9cc0" stroke-width=".7"/>`; } if(api) t += `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r + 9 + 3 * acak(f))}" fill="${w}" fill-opacity=".45"/><circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r + 4)}" fill="${w}" fill-opacity=".7"/>`; t += `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(r)}" fill="#cfd6e0" stroke="#6d7686" stroke-width="1.2"/><circle cx="${r1(x - r * .3)}" cy="${r1(y - r * .3)}" r="${r1(r * .3)}" fill="#fff"/>`; }
        }
        else if(a === 4) t += garis(`M${CX + 6} ${CY - 4}L${CX + 34} ${CY - 26}L${CX + 41} ${CY - 50}L${CX + 74} ${CY - 66}M${CX + 6} ${CY - 4}L${CX - 22} ${CY + 24}L${CX - 34} ${CY + 60}L${CX - 58} ${CY + 76}M${CX - 22} ${CY + 24}L${CX - 60} ${CY + 6}L${CX - 96} ${CY + 12}`, '#24304f', 2.6);
      } else t += `<circle cx="${CX}" cy="${CY}" r="12" fill="#cfd6e0" stroke="#6d7686" stroke-width="1.4"/><circle cx="${CX - 4}" cy="${CY - 4}" r="3.6" fill="#fff"/>` + kecil(CX, CY + 32, 'siap dijatuhkan', 'middle', TINTA);
      const R = pm * .165; for(let k = 1; k <= kulit; k++) t += `<circle cx="284" cy="48" r="${r1(R * k / kulit)}" fill="none" style="stroke:${k === kulit ? J : 'var(--line-2)'}" stroke-width="${k === kulit ? 2 : 1.3}"/>`;
      t += `<circle cx="284" cy="48" r="3.4" fill="#d9493a"/><circle cx="${r1(284 + R * .77)}" cy="${r1(48 - R * .64)}" r="5.4" ${warna(J)} stroke="var(--surface)" stroke-width="1.4"/>` + kecil(284, 107, `${n}, ${kulit} kulit`, 'middle', TINTA) + kecil(214, 130, 'energi ionisasi', 'start');
      t += L.map((x, i) => { const y = 136 + i * 17, ada = coba.has(i); return kecil(214, y + 13, x[0], 'start', i === a ? TINTA : SAMAR) + (ada ? `<rect x="238" y="${y + 3}" width="${r1(x[3] * .155)}" height="11" rx="3" ${warna(i === a ? J : U)}/>` + kecil(243 + x[3] * .155, y + 13, x[3], 'start', TINTA) : garis(`M238 ${y + 8.5}h10`, 'var(--line-2)', 3)); }).join(''); atas.innerHTML = t;
    }
    function segar(){
      const AKIBAT = ['Litium mengapung dan <b>mendesis pelan</b> sampai habis.', 'Natrium meleleh menjadi bola dan <b>meluncur</b> di atas air. Kadang gasnya terbakar jingga.', 'Lebih cepat lagi. Gas hidrogennya langsung terbakar, dan apinya <b>ungu muda</b>.', 'Rubidium tenggelam dan <b>langsung memercik</b> ke mana-mana.', 'Sesium <b>meledak</b> begitu menyentuh air. Wadahnya bisa pecah.'];
      kata(u === 1 ? AKIBAT[a] + (a ? '' : ' Airnya merah muda karena sekarang ada basa.') : 'Airnya diberi fenolftalein, yang menjadi merah muda kalau terkena basa. Tebak dulu apa yang terjadi.', u === 1 ? 'ok' : ''); b1.textContent = u === 1 ? 'Jatuhkan lagi' : 'Jatuhkan ke air';
      lapor(isi, {a, selesai: u === 1});
    }
    pilih(0); gambarkan(); segar();
  });
  misi('alkali', {pelan: k => k.selesai && k.a === 0, ungu: k => k.selesai && k.a === 2, pecah: k => k.selesai && k.a === 4});

  /* ---------- 20. halogen saling berebut elektron. Warna larutan dari Chemguide ---------- */
  buat('rebut', isi => {
    const X = [['Klorin', 'Cl', '#dcefb4'], ['Bromin', 'Br', '#f39a3c'], ['Iodin', 'I', '#8f4a1c']]; let a = 0, u = 0, henti = null; const coba = new Set();
    const stop = () => { henti && henti(); henti = null; }, pilih = pilihan(isi, 'Halogen yang diteteskan', X.map(x => x[0]), i => { a = i; u = 0; stop(); gambarkan(); segar(); }), s = bidang(isi, 214, 'Tiga tabung berisi larutan kalium klorida, kalium bromida, dan kalium iodida. Di atasnya pipet berisi halogen.'); s.style.marginTop = '10px';
    const [b1] = tombol(isi, ['Teteskan', () => { stop(); u = 0; henti = gerakkan(1.7, t => { u = t / 1.7; gambarkan(); }, () => { henti = null; u = 1; coba.add(a); gambarkan(); segar(); }); }]), menang = hasil(isi, X.map(x => x[0] + ' menang')), kata = kabar(isi);
    const campur = (p, q, t) => '#' + [1, 3, 5].map(i => Math.round(parseInt(p.slice(i, i + 2), 16) * (1 - t) + parseInt(q.slice(i, i + 2), 16) * t).toString(16).padStart(2, '0')).join('');
    function gambarkan(){
      s.innerHTML = X.map(([, ion], i) => {
        const x = 62 + i * 118, reaksi = a < i, akhir = reaksi ? X[i][2] : X[a][2], q = jepit((u - .25) / .7, 0, 1), y0 = 92 - 6 * q, cair = campur('#e6f1fa', akhir, q), tetes = [0, .16, .32].map(d => { const v = (u - d) / .3; return v > 0 && v < 1 ? `<circle cx="${x}" cy="${r1(46 + (y0 - 48) * v * v)}" r="4" fill="${X[a][2]}" stroke="#6b5a3a" stroke-opacity=".45"/>` : ''; }).join('');
        return `<rect x="${x - 9}" y="0" width="18" height="15" rx="6" fill="#c8463c"/><path d="M${x - 5.5} 15h11v17l-3.5 10h-4l-3.5 -10z" fill="${X[a][2]}" style="stroke:${SAMAR}" stroke-width="1.6"/>` + tetes
          + `<path d="M${x - 20.5} ${r1(y0)}h41V148a20.5 20.5 0 0 1 -41 0z" fill="${cair}"/><path d="M${x - 23} 58V148a23 23 0 0 0 46 0V58" fill="none" style="stroke:${SAMAR}" stroke-width="2.4"/><path d="M${x - 27} 58h54" style="stroke:${SAMAR}" stroke-width="3.4" stroke-linecap="round"/><path d="M${x - 14} 70V146" stroke="#fff" stroke-opacity=".55" stroke-width="4" stroke-linecap="round"/>`
          + teks(x, 188, 'K' + ion, 'style="font-size:16px"') + (u === 1 ? kecil(x, 207, reaksi ? ion + '₂ terbentuk' : 'tidak bereaksi', 'middle', reaksi ? H : SAMAR) : kecil(x, 207, u ? '…' : 'bening'));
      }).join('');
    }
    function segar(){
      menang(...X.map((_, i) => coba.has(i) ? ['2 kali', '1 kali', 'tidak pernah'][i] : '?')); b1.textContent = u === 1 ? 'Teteskan lagi' : 'Teteskan';
      kata(u < 1 ? `Pipetnya berisi air ${X[a][0].toLowerCase()}. Di tabung mana warnanya akan berubah menjadi warna halogen lain?` : ['Klorin merebut elektron dari bromida dan iodida. <b>Bromin</b> (jingga) dan <b>iodin</b> (cokelat) terbebas.', 'Bromin hanya menang dari iodida. Jingga di dua tabung lain hanya warna bromin yang kamu teteskan.', 'Iodin tidak merebut apa pun. Cokelat di semua tabung hanya warna iodin yang kamu teteskan.'][a], u === 1 ? 'ok' : '');
      lapor(isi, {a, selesai: u === 1});
    }
    pilih(0); gambarkan(); segar();
  });
  misi('rebut', {bebas: k => k.selesai && k.a === 0, iodida: k => k.selesai && k.a === 1, kalah: k => k.selesai && k.a === 2});
})();
