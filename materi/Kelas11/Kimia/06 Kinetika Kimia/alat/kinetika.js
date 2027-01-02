/* Alat bab Kinetika Kimia. Bendanya render Blender, adegannya di contoh/blender/adegan_k11_kinetika.py.
   Pelajaran 1-15: tumbuk, pilah, lintas, ukur, suntik, kotak, silang, sesak, potong, balon, sebaran, adil, tangga, busa, jalan, enzim, konverter, kali, bentuk, banding, kunci, satuan, antre, estafet.
   Warna: biru pereaksi, jingga produk, ungu energi aktivasi, hijau katalis. Warna atom sama di semua bab Kimia 11. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, panahTepi} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)';
  const r1 = v => +v.toFixed(1), batas = (v, a, b) => Math.max(a, Math.min(b, v)), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`, kecil = (x, y, t, a = 'middle', w = SAMAR) => teks(x, y, t, warna(w, `font-size:13px;font-weight:600;text-anchor:${a}`));
  // angka dan satuannya, juga hitungan pendek, pindah baris bersama-sama
  const rapat = t => t.replace(/ ([=≈+−×:]) /g, '\u00a0$1\u00a0').replace(/(\d) (°C|K|kJ|M|mol|mL|cm²|cm|g|detik|menit|kali|molekul|tumbukan)(?![\wÀ-ÿ])/g, '$1\u00a0$2').replace(/(M|mL|cm³)\/s/g, '$1/\u2060s');
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const label = (isi, t) => isi.appendChild(el(`<div style="font-size:14px;font-weight:600;margin:12px 0 5px">${t}</div>`));
  const deret = (isi, ...T) => { const d = el(`<div class="deret">${T.map(([t, , utama]) => `<button type="button" class="btn sm${utama ? ' primary' : ''}"${t === '↺' ? ' aria-label="Ulangi"' : ''}>${t}</button>`).join('')}</div>`); isi.appendChild(d); T.forEach(([, fn], i) => { d.children[i].onclick = fn; }); return [...d.children]; };
  const gambar = (n, x, y, w, h, a = '') => `<image href="${GAMBAR}${n}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  // grafik kecil: garis bantu, angka sumbu, dan fungsi X, Y untuk menaruh titiknya. tx dan ty = [awal, akhir, jarak angka atau daftar angkanya]
  const angkaSumbu = ([a, b, j]) => Array.isArray(j) ? j : [...Array(Math.floor((b - a) / j + 1e-9) + 1)].map((_, i) => a + i * j);
  const grafik = (x, y, w, h, tx, ty, nx, ny, fx = v => desimal(v), fy = v => desimal(v)) => {
    const X = v => r1(x + (v - tx[0]) / (tx[1] - tx[0]) * w), Y = v => r1(y + h - (v - ty[0]) / (ty[1] - ty[0]) * h); let o = '';
    for(const v of angkaSumbu(ty)) o += `<path d="M${x} ${Y(v)}h${w}" stroke="var(--line)"/>` + kecil(x - 7, Y(v) + 4.5, fy(v), 'end');
    for(const v of angkaSumbu(tx)) o += kecil(X(v), y + h + 17, fx(v));
    return {X, Y, o: o + `<path d="M${x} ${y}V${y + h}H${x + w}" fill="none" stroke="var(--ink)" stroke-width="1.6"/>` + kecil(4, y - 11, ny, 'start') + kecil(x + w, y + h + 33, nx, 'end')};
  };
  const jalur = (g, P, w, a = '') => P.length > 1 ? `<path d="M${P.map(([p, q]) => g.X(p) + ' ' + g.Y(q)).join('L')}" fill="none" stroke="${w}" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round" ${a}/>` : '';
  const bulat = (x, y, w, r = 5) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  // kurva halus lewat titik-titik data, tanpa naik turun tambahan di antaranya
  const mulus = (X, Y) => { const n = X.length - 1, d = X.slice(1).map((x, i) => (Y[i + 1] - Y[i]) / (x - X[i])), m = X.map((_, i) => !i ? d[0] : i === n ? d[n - 1] : d[i - 1] * d[i] <= 0 ? 0 : 2 * d[i - 1] * d[i] / (d[i - 1] + d[i])); return x => { if(x <= X[0]) return Y[0]; if(x >= X[n]) return Y[n]; let i = 0; while(x > X[i + 1]) i++; const h = X[i + 1] - X[i], u = (x - X[i]) / h; return Y[i] * (1 + 2 * u) * (1 - u) ** 2 + h * m[i] * u * (1 - u) ** 2 + Y[i + 1] * u * u * (3 - 2 * u) + h * m[i + 1] * u * u * (u - 1); }; };
  // gerak terus-menerus selama alatnya tampak di layar; satu gambar diam kalau siswa memilih mengurangi gerak
  const hidup = (s, fn) => { let n = 0, awal; if(matchMedia('(prefers-reduced-motion: reduce)').matches) return fn(.3); const detak = kini => { awal ??= kini; fn((kini - awal) / 1000); n = requestAnimationFrame(detak); }; new IntersectionObserver(([e]) => { cancelAnimationFrame(n); if(e.isIntersecting) n = requestAnimationFrame(detak); }).observe(s); };
  // jam sukat berpusat di (x, y); jarumnya berputar sekali tiap 60 detik
  const arloji = (x, y, t) => `<circle cx="${x}" cy="${y}" r="27" fill="var(--surface)" stroke="var(--ink)" stroke-width="3"/><rect x="${x - 4.5}" y="${y - 35}" width="9" height="7" rx="2" fill="var(--ink)"/>${[...Array(12)].map((_, i) => `<path d="M${x} ${y - 23}v${i % 3 ? 3 : 6}" stroke="${SAMAR}" stroke-width="1.6" transform="rotate(${30 * i} ${x} ${y})"/>`).join('')}<path d="M${x} ${y + 6}V${y - 19}" stroke="${U}" stroke-width="3" stroke-linecap="round" transform="rotate(${r1(6 * t)} ${x} ${y})"/><circle cx="${x}" cy="${y}" r="3.4" fill="${U}"/>`;
  // labu Erlenmeyer: pusat dasarnya di (x, y), h tinggi cairannya, isi digambar di dalam cairan
  const lebarLabu = h => h < 8 ? 33 + h * .75 : Math.max(11, 39 - (h - 8) * .5);
  const labu = (x, y, h, cair, isi = '') => {
    const bentuk = (t, tutup) => { const U = [...new Set([...Array(Math.floor(t / 4) + 1)].map((_, i) => 4 * i).concat(t))]; return 'M' + [...U].reverse().map(u => r1(x - lebarLabu(u)) + ' ' + r1(y - u)).concat(U.map(u => r1(x + lebarLabu(u)) + ' ' + r1(y - u))).join('L') + tutup; };
    return (h ? `<path d="${bentuk(h, 'Z')}" fill="${cair}"/><ellipse cx="${x}" cy="${r1(y - h)}" rx="${r1(lebarLabu(h) - 1)}" ry="3.4" fill="${cair}"/>` : '') + isi + `<path d="${bentuk(90, '')}" fill="rgba(150,190,220,.1)" stroke="${SAMAR}" stroke-width="2.2" stroke-linejoin="round"/><path d="M${x - 29} ${y - 13}L${x - 11} ${y - 50}" stroke="#fff" stroke-width="3.4" stroke-linecap="round" opacity=".55"/><rect x="${x - 14}" y="${y - 93}" width="28" height="5" rx="2.5" fill="var(--surface)" stroke="${SAMAR}" stroke-width="1.8"/>`;
  };

  /* ---------- atom dan molekul: [atom, x, y] dari pusatnya ---------- */
  const ATOM = {H: [9, '#f1f1ec'], C: [13, '#565d6d'], O: [12.5, '#dc3b2b'], N: [13, '#3c6be0']};
  const kilau = id => `<defs><radialGradient id="${id}" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#fff" stop-opacity=".8"/><stop offset=".42" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="#000" stop-opacity=".32"/></radialGradient></defs>`;
  const atom = (id, a, x, y, s = 1) => { const [r, w] = ATOM[a], p = `cx="${r1(x)}" cy="${r1(y)}" r="${r1(r * s)}"`; return `<circle ${p} fill="${w}"/><circle ${p} fill="url(#${id})" stroke="rgba(20,24,40,.35)" stroke-width=".8"/>`; };
  const putar = (P, q, x = 0, y = 0) => P.map(([a, u, v]) => [a, x + u * Math.cos(q) - v * Math.sin(q), y + u * Math.sin(q) + v * Math.cos(q)]);
  const susun = (id, P, s = 1) => P.map(([a, x, y]) => atom(id, a, x, y, s)).join('');

  /* ---------- 1. satu tumbukan CO dan NO₂ yang bisa diarahkan ---------- */
  buat('tumbuk', isi => {
    const s = bidang(isi, 232, 'Satu molekul CO di kiri menuju satu molekul NO₂ di kanan. Di bawahnya batang energi tumbukan dengan garis energi minimum, dan catatan tumbukan berupa titik. Hasilnya ada di bawah gambar.'), k = kendali(isi);
    const sudut = geser(k, 'Putar CO', [0, 345, 15, 180], v => v + '°', ulang), cepat = geser(k, 'Kecepatan', [1, 10, 1, 5], v => v + ' dari 10', ulang);
    const tombol = deret(isi, ['Tumbukkan', tumbukkan, 1], ['100 tumbukan acak', acak]), angka = hasil(isi, ['Energi (kJ/mol)', 'Arah tumbukan']), kata = kabar(isi);
    const EMIN = 132, energi = v => EMIN * (v / 8) ** 2, tepat = q => Math.min(q, 360 - q) <= 30, X = e => 20 + Math.min(e, 215) / 215 * 320, KENA = 184, Y = 66; let henti = () => {}, jalan = false, catatan = [], akhir = null;
    s.innerHTML = kilau('kilau-tumbuk') + '<g></g><g></g><g></g>'; const [arena, meter, titik] = s.querySelectorAll('g');
    // letak semua atom pada detik t sejak ditembakkan
    function gambarkan(t){
      const v = cepat.v, q = sudut.v * Math.PI / 180, cukup = energi(v) >= EMIN, jadi = cukup && tepat(sudut.v), dekat = 1.7 - .11 * v, lama = jadi ? .55 : .06, p = batas(t / dekat, 0, 1), c = Math.cos(q), w = Math.sin(q);
      const xk = KENA - 9.5 - Math.max(8 * c + 13, -9 * c + 12.5), xc = 62 + (xk - 62) * p, xn = 298 + (KENA + 16 - 298) * p, pisah = Math.max(0, t - dekat - lama), rekat = batas((t - dekat) / lama, 0, 1), jauh = pisah * (34 + 9 * v); let o = '', P;
      if(jadi && t > dekat){
        const cx = xc + 8 * c - jauh, cy = Y + 8 * w, ke = (a, b) => a + (b - a) * rekat; P = [['O', cx - (17 - 8 * (1 - rekat)) * c, cy - (17 - 8 * (1 - rekat)) * w], ['C', cx, cy], ['O', ke(KENA, cx + jauh + 17 * c) - jauh, ke(Y, cy + 17 * w)], ['O', xn + jauh + 11.1, Y + 11.5], ['N', xn + jauh, Y]];
        o += susun('kilau-tumbuk', P); if(pisah) o += teks(cx, Y - 34, 'CO₂', warna(J)) + teks(xn + jauh + 6, Y - 34, 'NO', warna(J)); else o += `<circle cx="${KENA - 8}" cy="${Y}" r="${r1(26 + 22 * rekat)}" fill="none" stroke="${J}" stroke-width="3" opacity="${r1(1 - rekat * .8)}"/>`;
      }else{
        const g = pisah * 3.2; o += susun('kilau-tumbuk', putar([['O', -9, 0], ['C', 8, 0]], q + g, xc - jauh, Y)) + susun('kilau-tumbuk', putar([['O', 11.1, 11.5], ['O', -16, 0], ['N', 0, 0]], -g * .5, xn + jauh * .7, Y)); if(!pisah || pisah < .25) o += t > dekat ? `<circle cx="${KENA - 12}" cy="${Y}" r="${r1(16 + 70 * pisah)}" fill="none" stroke="${SAMAR}" stroke-width="2" opacity=".6"/>` : '';
        o += teks(batas(xc - jauh, 24, 336), Y - 34, 'CO', warna(D)) + teks(batas(xn + jauh * .7, 24, 336), Y - 34, 'NO₂', warna(D)); if(!t) o += panahTepi(92, Y, 100 + 6.4 * v, Y, D, 5);
      }
      arena.innerHTML = o;
    }
    function segar(){
      const v = cepat.v, e = energi(v), cukup = e >= EMIN, arah = tepat(sudut.v), n = catatan.filter(x => x).length; if(!jalan) gambarkan(akhir ?? 0);
      meter.innerHTML = kecil(20, 130, 'energi tumbukan', 'start') + `<rect x="20" y="138" width="320" height="14" rx="7" fill="var(--line)"/><rect x="20" y="138" width="${r1(X(e) - 20)}" height="14" rx="7" fill="${cukup ? J : D}"/><path d="M${r1(X(EMIN))} 133v24" stroke="${U}" stroke-width="3.4" stroke-linecap="round"/>` + kecil(X(EMIN), 127, 'energi minimum', 'middle', U);
      titik.innerHTML = [...Array(100)].map((_, i) => { const x = catatan[i]; return `<circle cx="${r1(24 + 13 * (i % 25))}" cy="${178 + 13 * Math.floor(i / 25)}" r="${x ? 5 : 3.6}" fill="${x === undefined ? 'var(--line)' : x ? J : SAMAR}"/>`; }).join('');
      angka(desimal(e, 0), arah ? 'tepat' : 'tidak tepat');
      if(catatan.length === 100) kata(`Dari 100 tumbukan acak, hanya <b>${n} yang bereaksi</b> (titik jingga). Sisanya memantul.`, 'ok');
      else if(akhir == null) kata('CO akan ditembakkan ke NO₂. Atur putaran dan kecepatannya, lalu tekan <b>Tumbukkan</b>.');
      else if(cukup && arah) kata('Atom C bertemu atom O, dan energinya cukup. Satu atom O <b>pindah ke CO</b>.', 'ok');
      else kata(cukup ? 'Energinya cukup, tetapi yang bertemu atom O dengan atom O. Molekulnya <b>memantul</b>.' : arah ? 'Arahnya tepat, tetapi energinya kurang. Molekulnya <b>memantul</b>.' : 'Arahnya tidak tepat dan energinya kurang. Molekulnya <b>memantul</b>.');
    }
    function tumbukkan(){ if(jalan) return; if(catatan.length > 99) catatan = []; akhir = null; jalan = true; const v = cepat.v, cukup = v >= 8, arah = tepat(sudut.v), lama = 1.7 - .11 * v + (cukup && arah ? .55 : .06) + 1; henti = gerakkan(lama, gambarkan, () => { jalan = false; akhir = lama; catatan.push(cukup && arah); segar(); lapor(isi, {jadi: cukup && arah, cukup, arah}); }); }
    function acak(){ henti(); jalan = true; akhir = null; const C = [...Array(100)].map(() => tepat(15 * Math.floor(24 * Math.random())) && 1 + Math.floor(10 * Math.random() ** 1.5) >= 8); gambarkan(0); henti = gerakkan(1.8, t => { catatan = C.slice(0, Math.min(99, Math.floor(t / 1.8 * 100))); segar(); }, () => { jalan = false; catatan = C; segar(); lapor(isi, {acak: true}); }); }
    function ulang(){ henti(); jalan = false; akhir = null; if(catatan.length > 99) catatan = []; segar(); }
    segar();
  });
  misi('tumbuk', {cepat: k => k.cukup && k.arah === false, pelan: k => k.arah && !k.cukup, jadi: k => k.jadi, acak: k => k.acak});

  /* ---------- 2. memilih tumbukan yang efektif: NO dan O₃ ---------- */
  buat('pilah', isi => {
    // [N di depan?, energi (batasnya 0,6), kena ujung O₃?]
    const K = [[1, .82, 1], [0, .92, 1], [1, .36, 1], [1, .94, 0], [1, .7, 1], [0, .3, 1]], benar = ([n, e, u]) => !!(n && u && e >= .6), sebab = ([n, e, u]) => !n || !u ? e < .6 ? 'Arah salah, energi kurang' : 'Arahnya salah' : e < .6 ? 'Energinya kurang' : 'Bereaksi';
    const kisi = el('<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(max(136px,30%),1fr));gap:10px"></div>'); isi.appendChild(kisi); let pilih = K.map(() => false), diperiksa = false;
    const B = K.map(([n, e, u], i) => { const id = 'kilau-pilah' + i, b = el(`<button type="button" style="display:block;padding:8px 8px 9px;border-radius:14px;border:2.5px solid var(--line);background:var(--surface);font-size:14px;font-weight:700;line-height:1.3;color:inherit;text-align:center" aria-label="Tumbukan ${i + 1}: ${n ? 'atom N' : 'atom O'} dari NO menuju ${u ? 'atom O di ujung' : 'atom O di tengah'} O₃, energinya ${e < .6 ? 'kurang' : 'cukup'}"><svg viewBox="0 0 150 86" style="display:block;width:100%" aria-hidden="true">${kilau(id)}${susun(id, putar(n ? [['O', -9, 0], ['N', 8, 0]] : [['N', -9, 0], ['O', 8, 0]], 0, 28, 36))}${Alat.panah(54, 36, 58 + 24 * e, 36, D, 4.5)}${susun(id, u ? [['O', 129, 50], ['O', 122, 36], ['O', 106, 36]] : [['O', 126, 22], ['O', 126, 50], ['O', 114, 36]])}<rect x="12" y="70" width="126" height="9" rx="4.5" fill="var(--line)"/><rect x="12" y="70" width="${r1(126 * e)}" height="9" rx="4.5" fill="${e < .6 ? D : J}"/><path d="M${r1(12 + 126 * .6)} 66v17" stroke="${U}" stroke-width="3" stroke-linecap="round"/></svg><span style="display:block;min-height:1.3em;margin-top:3px"></span></button>`); kisi.appendChild(b); b.onclick = () => { pilih[i] = !pilih[i]; diperiksa = false; segar(); }; return b; });
    deret(isi, ['Periksa', periksa, 1]); const kata = kabar(isi);
    function segar(){
      B.forEach((b, i) => { const p = pilih[i], salah = diperiksa && p !== benar(K[i]); b.setAttribute('aria-pressed', p); b.style.borderColor = salah ? 'var(--bad)' : p ? J : 'var(--line)'; b.lastChild.textContent = diperiksa && (salah || benar(K[i]) || pilih.every((x, j) => x === benar(K[j]))) ? sebab(K[i]) : p ? 'Kupilih' : ''; });
      const n = K.filter((x, i) => pilih[i] !== benar(x)).length; if(!diperiksa) kata('Biru: energinya kurang. Jingga: energinya melewati garis ungu. Ketuk kartu yang menurutmu akan bereaksi.');
      else if(n) kata(`Masih ada ${n} kartu yang keliru. Lihat catatan di kartu bertepi merah, lalu perbaiki.`, 'no'); else kata('Tepat. Hanya dua yang <b>energinya cukup dan arahnya tepat</b>: atom N mengenai atom O di ujung O₃.', 'ok');
    }
    function periksa(){ diperiksa = true; segar(); lapor(isi, {benar: K.every((x, i) => pilih[i] === benar(x))}); }
    segar();
  });
  misi('pilah', {semua: k => k.benar});

  /* ---------- 3. bukit energi reaksi CO + NO₂ ---------- */
  // lereng halus lewat tiga ketinggian: datar di kiri, puncak, datar di kanan
  const lereng = ([x0, a, x1, b, x2, c]) => x => { const m = (u, p, q) => p + (q - p) * (1 - Math.cos(Math.PI * u)) / 2; return x <= x0 ? a : x < x1 ? m((x - x0) / (x1 - x0), a, b) : x < x2 ? m((x - x1) / (x2 - x1), b, c) : c; };
  const kurva = (f, x0, x1, Y) => [...Array(97)].map((_, i) => { const x = x0 + (x1 - x0) * i / 96; return r1(x) + ' ' + r1(Y(f(x))); }).join('L');
  buat('lintas', isi => {
    const s = bidang(isi, 268, 'Grafik energi reaksi CO dan NO₂: pereaksi di kiri, puncak bukit di tengah, dan produk yang lebih rendah di kanan. Sebuah bola melaju menurut energi tumbukannya. Angkanya ada di bawah gambar.');
    const EA = 132, DH = -226, V = lereng([88, 0, 178, EA, 268, DH]), Y = e => 104 - e * .4, ID = 'kilau-lintas'; let maju = true, jalan = false, henti = () => {}, x = 44, hasilnya = '', tahu = {};
    const arah = segmen(isi, 'Arah reaksi', ['Reaksi maju', 'Reaksi balik'], i => { maju = !i; g.r.max = maju ? 200 : 400; g.v = maju ? 40 : 200; ulang(); }), k = kendali(isi), g = geser(k, 'Energi tumbukan', [0, 200, 2, 40], v => v + ' kJ/mol', ulang);
    deret(isi, ['Tumbukkan', tumbukkan, 1]); const angka = hasil(isi, ['Energi aktivasi maju (kJ/mol)', 'Energi aktivasi balik (kJ/mol)']), kata = kabar(isi);
    s.innerHTML = kilau(ID) + `<path d="M${kurva(V, 20, 340, Y)}L340 256L20 256Z" fill="var(--surface-2)"/><path d="M${kurva(V, 20, 340, Y)}" fill="none" stroke="${SAMAR}" stroke-width="3" stroke-linejoin="round"/>` +
      susun(ID, putar([['O', -9, 0], ['C', 8, 0]].map(([a, u, v]) => [a, u * .8, v * .8]), 0, 40, 134), .8) + susun(ID, putar([['O', 11.1, 11.5], ['O', -16, 0], ['N', 0, 0]].map(([a, u, v]) => [a, u * .8, v * .8]), 0, 88, 130), .8) + teks(62, 164, 'pereaksi', warna(D)) +
      susun(ID, putar([['O', -40, 0], ['C', -22, 0], ['O', 1, 0], ['O', 35, 12], ['N', 24, 0]].map(([a, u, v]) => [a, u * .8, v * .8]), 0, 164, 96), .8) + teks(168, 128, 'kompleks', warna(U)) + teks(168, 145, 'teraktivasi', warna(U)) +
      susun(ID, putar([['O', -17, 0], ['O', 17, 0], ['C', 0, 0]].map(([a, u, v]) => [a, u * .8, v * .8]), 0, 274, 220), .8) + susun(ID, putar([['O', 9, 0], ['N', -8, 0]].map(([a, u, v]) => [a, u * .8, v * .8]), 0, 322, 220), .8) + teks(300, 248, 'produk', warna(J)) + kecil(4, 14, 'energi', 'start') + kecil(26, 250, 'jalannya reaksi', 'start') + '<g></g>';
    const atas = s.lastChild, dasar = () => maju ? 0 : DH, butuh = () => maju ? EA : EA - DH;
    function gambarkan(){
      const e = g.v, tinggi = dasar() + e, cukup = e >= butuh(), y = Y(Math.min(tinggi, 246)); let o = '', ujung = maju ? 178 : 178; if(!cukup) for(ujung = maju ? 60 : 300; V(ujung) < tinggi && ujung !== 178; ) ujung += maju ? 1 : -1;
      if(e > 6) o += `<path d="M${maju ? 20 : 340} ${r1(y)}H${cukup ? (maju ? 340 : 20) : ujung}" stroke="${cukup ? J : D}" stroke-width="2" stroke-dasharray="6 5"/>`;
      if(maju && tahu.maju) o += `<path d="M96 ${Y(EA)}H178" stroke="${U}" stroke-width="1.6" stroke-dasharray="3 4"/>` + Alat.panah(104, Y(0) - 1, 104, Y(EA) + 1, U, 4) + teks(96, 84, '132', warna(U, 'text-anchor:end'));
      if(!maju && tahu.balik) o += `<path d="M178 ${Y(EA)}H306" stroke="${U}" stroke-width="1.6" stroke-dasharray="3 4"/>` + Alat.panah(298, Y(DH) - 1, 298, Y(EA) + 1, U, 4) + teks(306, 118, '358', warna(U, 'text-anchor:start'));
      const p = `cx="${r1(x)}" cy="${r1(Y(V(x)) - 9)}" r="8.5"`; atas.innerHTML = o + `<circle ${p} fill="${cukup ? J : D}"/><circle ${p} fill="url(#${ID})"/>`;
    }
    function segar(){
      const e = g.v, b = butuh(), ada = maju ? tahu.maju : tahu.balik; gambarkan(); angka(tahu.maju ? '132' : '?', tahu.balik ? '358' : '?');
      if(!hasilnya) kata(ada ? `Tumbukan yang lolos butuh paling sedikit <b>${b} kJ/mol</b>.` : 'Cari energi terkecil yang masih bisa melewati puncak, lalu tekan <b>Tumbukkan</b>.');
      else if(hasilnya === 'gagal') kata(`Energinya ${e} kJ/mol, belum sampai ke puncak. Molekulnya memantul lagi.`);
      else if(ada && e <= b + 8) kata(`Pas! Energi terkecilnya <b>${b} kJ/mol</b>. ${maju ? 'Inilah energi aktivasi reaksinya.' : 'Energi aktivasi reaksi balik lebih besar, karena berangkat dari tempat yang lebih rendah.'}`, 'ok'); else kata('Lolos. Bisakah dengan energi yang lebih kecil?', 'ok');
    }
    function tumbukkan(){
      if(jalan) return; hasilnya = ''; jalan = true; const e = g.v, tinggi = dasar() + e, lolos = e >= butuh(), P = []; let q = maju ? 44 : 316, d = maju ? 1 : -1;
      for(let i = 0; i < 1500; i++){ P.push(q); const sisa = tinggi - V(q); if(sisa <= .5 && !lolos && d === (maju ? 1 : -1) && V(q) > dasar() + 1 || e < 1 && i > 20) d = maju ? -1 : 1; q += d * (17 * Math.sqrt(Math.max(sisa, 0)) + 26) / 60; if(q > 330 || q < 30) break; }
      const lama = Math.min(4.5, P.length / 60); henti = gerakkan(lama, t => { x = P[Math.min(P.length - 1, Math.floor(t / lama * P.length))]; gambarkan(); }, () => { jalan = false; hasilnya = lolos ? 'lolos' : 'gagal'; const pas = lolos && e <= butuh() + 8; if(pas) tahu[maju ? 'maju' : 'balik'] = true; segar(); lapor(isi, {maju, lolos, pas}); });
    }
    function ulang(){ henti(); jalan = false; hasilnya = ''; x = maju ? 44 : 316; segar(); }
    arah(0); segar();
  });
  misi('lintas', {gagal: k => k.maju && !k.lolos, pas: k => k.maju && k.pas, balik: k => !k.maju && k.pas});

  /* ---------- 4. mengukur beda energi di grafik ---------- */
  buat('ukur', isi => {
    const R = [[60, 150, 20], [30, 140, 95]], N = ['pereaksi', 'puncak', 'produk'], X = [58, 172, 288]; let i = 0, dari = 0, ke = 0;
    const s = bidang(isi, 222, 'Grafik energi dengan tiga ketinggian: pereaksi, puncak, dan produk. Panahnya mengikuti pilihan di bawah.'), a = segmen(isi, 'Reaksi', ['Reaksi A', 'Reaksi B'], j => { i = j; segar(); });
    label(isi, 'Panah dari'); const b = segmen(isi, 'Panah dari', N, j => { dari = j; segar(); }); label(isi, 'sampai ke'); const c = segmen(isi, 'Panah sampai ke', N, j => { ke = j; segar(); }), kata = kabar(isi);
    function segar(){
      const E = R[i], V = lereng([92, E[0], 172, E[1], 252, E[2]]), Y = e => 192 - e * 1.08, d = E[ke] - E[dari]; let o = '';
      for(const v of [0, 50, 100, 150]) o += `<path d="M34 ${r1(Y(v))}H352" stroke="var(--line)"/>` + kecil(28, Y(v) + 4.5, v, 'end'); o += kecil(4, 14, 'energi (kJ)', 'start') + `<path d="M${kurva(V, 34, 352, Y)}" fill="none" stroke="var(--ink)" stroke-width="3.2" stroke-linejoin="round"/>`;
      o += N.map((n, j) => `<circle cx="${X[j]}" cy="${r1(Y(E[j]))}" r="5.5" fill="${[D, U, J][j]}" stroke="var(--surface)" stroke-width="2"/>` + teks([76, 172, 316][j], Y(E[j]) + (j === 1 ? -11 : 21), `${n} ${E[j]}`, warna([D, U, J][j]))).join('');
      if(d){ const x = dari === 2 || ke === 2 ? 268 : 112, w = dari === 0 && ke === 1 || dari === 2 && ke === 1 ? U : SAMAR, lurus = j => `<path d="M${Math.min(x, X[j])} ${r1(Y(E[j]))}H${Math.max(x, X[j])}" stroke="${w}" stroke-width="1.6" stroke-dasharray="3 4"/>`; o += lurus(dari) + lurus(ke) + panahTepi(x, Y(E[dari]), x, Y(E[ke]), w, 5) + teks(x + (x > 200 ? 9 : -9), Y((E[dari] + E[ke]) / 2) + 5, (d > 0 ? '+' : '−') + Math.abs(d), warna(w, `font-size:16px;text-anchor:${x > 200 ? 'start' : 'end'}`)); }
      s.innerHTML = o; const h = d > 0 ? `${E[ke]} − ${E[dari]} = ${d} kJ` : `${E[ke]} − ${E[dari]} = −${-d} kJ`, p = '' + dari + ke;
      if(!d) kata('Pilih awal dan akhir panahnya.'); else if(p === '01') kata(`${h}. Inilah <b>energi aktivasi</b>.`, 'ok'); else if(p === '02') kata(`${h}. Inilah <b>perubahan entalpi</b>, ΔH. ${d < 0 ? 'Negatif: reaksinya melepas kalor.' : 'Positif: reaksinya menyerap kalor.'}`, 'ok');
      else if(p === '21') kata(`${h}. Inilah <b>energi aktivasi reaksi balik</b>.`, 'ok'); else if(p === '20') kata(`${h}. Ini ΔH untuk reaksi balik.`); else kata(`${h}. Ini energi yang dilepas saat turun dari puncak, bukan energi aktivasi.`); lapor(isi, {p, i});
    }
    a(0); b(0); c(0); segar();
  });
  misi('ukur', {ea: k => k.p === '01', dh: k => k.p === '02' && k.i === 1, balik: k => k.p === '21'});

  /* ---------- 5. menampung gas hidrogen di suntikan ---------- */
  buat('suntik', isi => {
    const T = [0, 30, 60, 90, 120, 150, 180, 210], GAS = [0, 10, 19, 27, 33, 37, 37, 37], V = mulus(T, GAS), AKHIR = 210, X = v => 156 + 2 * v; let t = 0, usai = false, jalan = false, henti = () => {};
    const s = bidang(isi, 346, 'Labu berisi seng dan asam sulfat tersambung ke suntikan yang menampung gas. Di bawahnya grafik volume gas terhadap waktu. Angkanya ada di bawah gambar.'), g = grafik(42, 190, 300, 114, [0, 210, 30], [0, 40, 10], 'waktu (detik)', 'volume gas (mL)');
    const tombol = deret(isi, ['Mulai reaksi', mulai, 1], ['↺', ulang]), k = kendali(isi), a = geser(k, 'Dari detik ke-', [0, 180, 30, 0], v => v, () => { if(b.v <= a.v) b.v = a.v + 30; segar(true); }), b = geser(k, 'Sampai detik ke-', [30, 210, 30, 60], v => v, () => { if(a.v >= b.v) a.v = b.v - 30; segar(true); }), angka = hasil(isi, ['Gas bertambah (mL)', 'Laju rata-rata (mL/s)']), kata = kabar(isi);
    s.innerHTML = '<g></g><g></g><g></g>' + g.o; const [bawah, gelembung, atas] = s.querySelectorAll('g'), kurva = s.appendChild(Alat.svg('g')); let q0 = 0;
    const laju = () => (V(t + 1) - V(Math.max(0, t - 1))) / 2;
    function buih(q){ q0 = q; const r = jalan ? laju() / .34 : 0; gelembung.innerHTML = r < .02 ? '' : [...Array(Math.round(3 + 17 * r))].map((_, i) => { const u = (q * (.55 + .13 * (i % 4)) + i * .37) % 1, h = 7 + u * 35; return `<circle cx="${r1(70 + ((i * 29) % 47 - 23) * (1 - .35 * u) + 1.6 * Math.sin(9 * u + i))}" cy="${r1(152 - h)}" r="${r1(1.5 + (i % 3) * .7 + u)}" fill="#fff" fill-opacity=".6" stroke="#5b8fc4" stroke-width=".8"/>`; }).join(''); }
    function segar(oleh){
      const v = V(t), x = X(v), sisa = 1 - .45 * t / AKHIR; bawah.innerHTML = labu(70, 152, 42, 'rgba(104,166,226,.38)', [[-22, 5], [-9, 4], [4, 5.5], [17, 4.5], [27, 3.6], [-3, 11], [10, 11]].map(([u, w], i) => i > 4 && t > 90 ? '' : `<path transform="translate(${70 + u} ${152 - w - 1}) scale(${r1(sisa * 10) / 10}) rotate(${i * 47})" d="M-7 -1L-3 -5L4 -4L7 1L3 5L-4 4Z" fill="#a9b2c0" stroke="#677184" stroke-width="1"/>`).join(''));
      atas.innerHTML = `<path d="M70 60V34Q70 25 79 25H146" fill="none" stroke="${SAMAR}" stroke-width="7"/><path d="M70 60V34Q70 25 79 25H146" fill="none" stroke="var(--surface)" stroke-width="3.6"/><path d="M60 53h20l-3 15h-14z" fill="#8a4b3c" stroke="#5e3026" stroke-width="1"/>` +
        `<rect x="150" y="10" width="${r1(x - 150)}" height="30" fill="${J}" opacity=".26"/>${v > 9 ? teks((150 + x) / 2, 30, 'H₂', warna(J, 'stroke-width:3')) : ''}<rect x="${r1(x + 7)}" y="21" width="104" height="8" fill="#c3cad6" stroke="#7d8798"/><rect x="${r1(x + 108)}" y="9" width="7" height="32" rx="3" fill="#7d8798"/><rect x="${r1(x)}" y="11" width="9" height="28" rx="2.5" fill="#39424f"/>` +
        `<rect x="142" y="20" width="9" height="10" fill="none" stroke="${SAMAR}" stroke-width="1.6"/><rect x="150" y="9" width="114" height="32" rx="4" fill="none" stroke="${SAMAR}" stroke-width="2.2"/><path d="M154 14H258" stroke="#fff" stroke-width="2.6" opacity=".5" stroke-linecap="round"/>${[0, 10, 20, 30, 40, 50].map(n => `<path d="M${X(n)} 41v${n % 20 ? 5 : 8}" stroke="${SAMAR}" stroke-width="1.6"/>` + (n % 20 ? '' : kecil(X(n), 63, n))).join('')}${kecil(268, 63, 'mL')}`;
      atas.innerHTML += arloji(196, 118, t) + teks(236, 113, desimal(t, 0) + ' detik', warna('var(--ink)', 'text-anchor:start;font-size:17px')) + teks(236, 136, desimal(v, 0) + ' mL gas', warna(J, 'text-anchor:start;font-size:17px'));
      const P = [...Array(Math.max(2, Math.ceil(t / 3) + 1))].map((_, i, P) => t * i / (P.length - 1)); let o = ''; const u = a.v, w = b.v, dv = V(w) - V(u), dt = w - u;
      if(usai) o += [u, w].map(c => `<path d="M${g.X(c)} ${g.Y(V(c))}V${g.Y(0)}" stroke="${U}" stroke-width="1.6" stroke-dasharray="3 4"/>`).join('');
      if(t) o += jalur(g, P.map(p => [p, V(p)]), J); o += T.filter(c => c <= t + .01).map(c => bulat(g.X(c), g.Y(V(c)), J, 4.5)).join('');
      if(usai){ if(dv) o += `<path d="M${g.X(u)} ${g.Y(V(u))}H${g.X(w)}V${g.Y(V(w))}" fill="none" stroke="${U}" stroke-width="2"/>`; o += `<path d="M${g.X(u)} ${g.Y(V(u))}L${g.X(w)} ${g.Y(V(w))}" stroke="${U}" stroke-width="3.4" stroke-linecap="round"/>` + bulat(g.X(u), g.Y(V(u)), U, 6) + bulat(g.X(w), g.Y(V(w)), U, 6); }
      kurva.innerHTML = o; const r = dv / dt; angka(usai ? desimal(dv, 0) : '…', usai ? desimal(r) : '…'); if(!jalan) gelembung.innerHTML = '';
      if(!usai) kata(jalan ? 'Gas hidrogen mendorong batang suntikan. Perhatikan kapan geraknya mulai melambat.' : 'Seng sudah ada di dalam asam. Tekan <b>Mulai reaksi</b>, lalu lihat batang suntikannya.');
      else if(!dv) kata('Volumenya tetap 37 mL, jadi <b>lajunya nol</b>. Reaksinya sudah berhenti.', 'ok');
      else kata(`${dv} mL : ${dt} detik ${Math.abs(r - +r.toFixed(2)) < 1e-9 ? '=' : '≈'} <b>${desimal(r)} mL/s</b>. ${w > 150 ? 'Hati-hati, reaksinya sudah berhenti di detik ke-150.' : !u && dt === 30 ? 'Inilah 30 detik yang paling cepat.' : 'Makin curam garis ungunya, makin besar lajunya.'}`, !u && dt === 30 ? 'ok' : '');
      if(oleh && usai) lapor(isi, {u, w, dv});
    }
    function mulai(){ if(jalan) return; ulang(); jalan = true; henti = gerakkan(7.5, q => { t = q / 7.5 * AKHIR; segar(); }, () => { jalan = false; usai = true; t = AKHIR; segar(); lapor(isi, {jadi: true}); }); }
    function ulang(){ henti(); jalan = usai = false; t = 0; segar(); }
    segar(); hidup(s, buih);
  });
  misi('suntik', {jalan: k => k.jadi, cepat: k => k.u === 0 && k.w === 30, nol: k => k.dv === 0});

  /* ---------- 6. kotak reaksi N₂ + 3H₂ → 2NH₃ ---------- */
  // letak yang memantul bolak-balik di antara a dan b
  const pantul = (v, a, b) => { const L = b - a, m = (((v - a) % (2 * L)) + 2 * L) % (2 * L); return a + (m > L ? 2 * L - m : m); };
  const acakan = b => () => (b = b * 16807 % 2147483647) / 2147483647;
  buat('kotak', isi => {
    const N = 8, ID = 'kilau-kotak', X0 = 20, X1 = 340, Y0 = 20, Y1 = 136, z = .58, N2 = [['N', -9, 0], ['N', 9, 0]], H2 = [['H', -7, 0], ['H', 7, 0]], NH3 = [['H', 0, 15], ['H', 13, -7.5], ['H', -13, -7.5], ['N', 0, 0]]; let c = 1, t = 0, jalan = false, henti = () => {};
    const s = bidang(isi, 344, 'Kotak berisi molekul N₂ dan H₂ yang bereaksi menjadi NH₃, dan grafik jumlah molekulnya terhadap waktu. Angkanya ada di bawah gambar.'), g = grafik(40, 200, 300, 100, [0, 8, 1], [0, 24, 8], 'waktu (detik)', 'jumlah molekul'), akhir = () => N / c;
    label(isi, 'Reaksi yang terjadi tiap detik'); const pilih = segmen(isi, 'Reaksi tiap detik', ['1 reaksi', '2 reaksi'], i => { c = i + 1; ulang(); }), k = kendali(isi), w = geser(k, 'Waktu', [0, 8, .5, 0], v => desimal(v, 1) + ' detik', () => { henti(); jalan = false; if(w.v > akhir()) w.v = akhir(); t = w.v; segar(); lapor(isi, {t, c, nh3: 2 * habis()}); });
    deret(isi, ['Mulai', mulai, 1], ['↺', ulang]); const angka = hasil(isi, ['N₂ berkurang (per\u00a0detik)', 'H₂ berkurang (per\u00a0detik)', 'NH₃ bertambah (per\u00a0detik)', 'N₂ : H₂ : NH₃']), kata = kabar(isi), habis = () => Math.min(N, Math.floor(c * t + 1e-6));
    s.innerHTML = kilau(ID) + `<rect x="4" y="4" width="352" height="148" rx="12" fill="var(--surface-2)" stroke="${SAMAR}" stroke-width="1.6"/><g></g>` + g.o; const kotak = s.querySelector('g'), garis = s.appendChild(Alat.svg('g'));
    // tiap reaksi punya tempat bertemu; semua molekulnya melaju lurus dan memantul sampai tiba di sana
    const r = acakan(77), arah = () => { const q = 2 * Math.PI * r(), v = 26 + 16 * r(); return [v * Math.cos(q), v * Math.sin(q), 6.28 * r(), (r() - .5) * 2.4]; }, M = [5, 0, 7, 2, 4, 1, 6, 3].map(i => ({x: 58 + 81 * (i % 4) + 22 * (r() - .5), y: 46 + 62 * Math.floor(i / 4) + 18 * (r() - .5), a: [...Array(6)].map(arah)}));
    function gerak(q){
      let o = ''; const n = habis(); M.forEach((m, i) => { const beda = t - (i + 1) / c, sudah = i < n, isiM = sudah ? [NH3, NH3] : [N2, H2, H2, H2]; isiM.forEach((P, j) => { const [vx, vy, a, p] = m.a[sudah ? 4 + j : j], dt = beda + (sudah ? .28 : -.16); o += susun(ID, putar(P.map(([b, u, v]) => [b, u * z, v * z]), a + p * (q + t), pantul(m.x + vx * dt, X0, X1) + (jalan ? 0 : 1.4 * Math.sin(5 * q + 7 * i + j)), pantul(m.y + vy * dt, Y0, Y1) + (jalan ? 0 : 1.4 * Math.cos(4.3 * q + 5 * i + 2 * j))), z); }); if(jalan && beda >= 0 && beda < .4) o += `<circle cx="${r1(m.x)}" cy="${r1(m.y)}" r="${r1(12 + 44 * beda)}" fill="none" stroke="${J}" stroke-width="3" opacity="${r1(1 - 2.2 * beda)}"/>`; });
      kotak.innerHTML = o;
    }
    function segar(){
      const n = habis(), T = Math.min(t, akhir()), P = f => [[0, f(0)], [T, f(c * T)]], a = x => N - x, h = x => 24 - 3 * x, p = x => 2 * x; let o = '';
      if(T) o += jalur(g, P(h), D, 'stroke-dasharray="7 7"') + jalur(g, P(a), D) + jalur(g, P(p), J); for(let i = 0; i <= n; i++) o += bulat(g.X(i / c), g.Y(h(i)), D, 4) + bulat(g.X(i / c), g.Y(a(i)), D, 4) + bulat(g.X(i / c), g.Y(p(i)), J, 4);
      o += teks(g.X(0) + 34, g.Y(24) + 4, 'H₂', warna(D)) + teks(g.X(0) + 13, g.Y(8) - 10, 'N₂', warna(D)) + teks(T > 5 ? g.X(T) - 24 : g.X(T) + 26, g.Y(p(c * T)) - 3, 'NH₃', warna(J)); garis.innerHTML = o; if(!jalan) gerak(0);
      angka(...(t ? [c, 3 * c, 2 * c, '1 : 3 : 2'] : ['…', '…', '…', '…']));
      if(!t) kata('Ada 8 molekul N₂ dan 24 molekul H₂. Tekan <b>Mulai</b>, lalu perhatikan garis yang turun paling curam.');
      else if(jalan) kata('Setiap reaksi memakai 1 N₂ dan 3 H₂, lalu menghasilkan 2 NH₃.');
      else if(n === N) kata('Semua pereaksi habis bersamaan. Perbandingan lajunya tetap <b>1 : 3 : 2</b>, sama dengan koefisiennya.', 'ok');
      else kata(`Sampai saat ini N₂ berkurang ${n}, H₂ berkurang ${3 * n}, dan NH₃ bertambah ${2 * n}.`);
    }
    function mulai(){ if(jalan) return; t = 0; jalan = true; henti = gerakkan(akhir() + .5, q => { t = q; w.v = Math.min(q, akhir()); gerak(0); segar(); }, () => { jalan = false; t = akhir(); segar(); lapor(isi, {t, c, habis: true}); }); }
    function ulang(){ henti(); jalan = false; t = w.v = 0; segar(); }
    pilih(0); segar(); hidup(s, q => { if(!jalan) gerak(q); });
  });
  misi('kotak', {habis: k => k.habis, enam: k => k.c === 2 && k.t > 0, sepuluh: k => k.nh3 === 10});

  /* ---------- 7. tanda silang yang tertutup belerang ---------- */
  buat('silang', isi => {
    const s = bidang(isi, 336, 'Gelas berisi larutan tiosulfat dilihat dari atas, di atas kertas bertanda silang. Di bawahnya grafik waktu sampai tanda silang hilang untuk setiap konsentrasi.'), g = grafik(46, 206, 296, 84, [0, .325, [.05, .1, .15, .2, .25, .3]], [0, 132, 40], 'konsentrasi tiosulfat (M)', 'waktu sampai silang hilang (detik)', v => tulis(v, 2));
    const k = kendali(isi), c = geser(k, 'Tiosulfat', [1, 6, 1, 2], v => tulis(v * .05, 2) + ' M', () => { berhenti(); segar(); }), lama = n => 6 / (n * .05); let t = 0, jalan = false, henti = () => {}, D0 = {};
    deret(isi, ['Tuang asam', tuang, 1], ['↺', () => { berhenti(); D0 = {}; segar(); }]); const angka = hasil(isi, ['Waktu (detik)', 'Laju, 1 : waktu (per\u00a0detik)']), kata = kabar(isi);
    s.innerHTML = '<g></g>' + g.o + '<g></g>'; const [atas, titik] = s.querySelectorAll('g');
    function segar(){
      const T = lama(c.v), a = batas(t / T, 0, 1) ** 1.5, usai = t >= T, n = Object.keys(D0);
      atas.innerHTML = `<rect x="17" y="13" width="152" height="152" rx="3" fill="#000" opacity=".16"/><rect x="14" y="8" width="152" height="152" rx="3" fill="#fdfdfb" stroke="#c9ced8"/><path d="M62 56L118 112M118 56L62 112" stroke="#14182c" stroke-width="10" stroke-linecap="round"/><circle cx="90" cy="84" r="62" fill="#bcd6ea" fill-opacity="${r1((.2 + .05 * c.v) * 100) / 100}"/><circle cx="90" cy="84" r="62" fill="#efe6bd" fill-opacity="${Math.round(a * 1000) / 1000}"/>` +
        `<circle cx="90" cy="84" r="66" fill="none" stroke="#8da3b8" stroke-width="4"/><circle cx="90" cy="84" r="62" fill="none" stroke="#fff" stroke-width="1.6" opacity=".8"/><path d="M42 58A55 55 0 0 1 66 34" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".75"/>` + arloji(218, 62, t) + teks(256, 57, desimal(t, 0) + ' detik', warna('var(--ink)', 'text-anchor:start;font-size:17px')) + kecil(256, 77, usai ? 'silang hilang' : t ? 'makin keruh' : 'siap', 'start', usai ? J : SAMAR) + kecil(190, 128, 'gelas dilihat dari atas,', 'start') + kecil(190, 146, 'di atas kertas bersilang', 'start');
      let o = ''; if(n.length > 2){ const P = [...Array(40)].map((_, i) => .05 + .27 * i / 39); o += jalur(g, P.map(x => [x, 6 / x]), D, 'stroke-dasharray="5 7" opacity=".55"'); } for(const i of n) o += bulat(g.X(i * .05), g.Y(D0[i]), D, 6) + teks(g.X(i * .05), g.Y(D0[i]) + (D0[i] > 100 ? 5 : -11), desimal(D0[i], 0), D0[i] > 100 ? 'dx="20"' : ''); titik.innerHTML = o;
      angka(usai ? desimal(T, 0) : t ? '…' : '?', usai ? desimal(1 / T, 3) : t ? '…' : '?'); const lain = [c.v / 2, c.v * 2, c.v / 3, c.v * 3].find(x => D0[x]);
      if(!t) kata('Asam membuat larutan tiosulfat pelan-pelan keruh oleh belerang. Tekan <b>Tuang asam</b>.'); else if(!usai) kata('Belerang mulai terbentuk. Tunggu sampai tanda silangnya tidak terlihat.');
      else if(!lain) kata(`Tanda silang hilang setelah ${desimal(T, 0)} detik. Sekarang coba konsentrasi lain.`, 'ok');
      else { const q = c.v / lain, [a1, b1] = q > 1 ? [c.v, lain] : [lain, c.v], f = a1 / b1; kata(`Konsentrasi ${tulis(a1 * .05, 2)} M itu ${f} kali ${tulis(b1 * .05, 2)} M, dan waktunya ${f === 2 ? 'setengahnya' : 'sepertiganya'}. Jadi lajunya <b>${f} kali</b>.`, 'ok'); }
    }
    function berhenti(){ henti(); jalan = false; t = 0; }
    function tuang(){ if(jalan) return; berhenti(); jalan = true; const T = lama(c.v), L = T / 14; henti = gerakkan(L, q => { t = Math.max(.01, q / L * T); segar(); }, () => { jalan = false; t = T; D0[c.v] = T; segar(); lapor(isi, {n: Object.keys(D0).length, c: c.v}); }); }
    segar();
  });
  misi('silang', {tiga: k => k.n > 2, dua: k => k.c === 4, cepat: k => k.c === 6});

  /* ---------- 8. menghitung tumbukan di kotak yang makin sesak ---------- */
  buat('sesak', isi => {
    const s = bidang(isi, 334, 'Kotak berisi partikel A dan B yang bergerak dan bertumbukan. Di bawahnya grafik jumlah tumbukan A dan B terhadap jumlah partikel B.'), g = grafik(40, 208, 300, 80, [0, 44, 10], [0, 540, 100], 'jumlah partikel B', 'tumbukan A dan B dalam 8 detik'), R = 5.2, NA = 14, CEPAT = 185, LAMA = 8, ID = 'kilau-sesak', W = [11, 349, 11, 151];
    const k = kendali(isi), b = geser(k, 'Partikel B', [5, 40, 5, 10], v => v, () => { berhenti(); isiKotak(); segar(); }); deret(isi, ['Hitung 8 detik', hitung, 1], ['↺', () => { berhenti(); D0 = {}; segar(); }]); const angka = hasil(isi, ['Partikel B', 'Tumbukan A dan B']), kata = kabar(isi);
    let P = [], n = 0, jalan = false, sisa = 0, henti = () => {}, D0 = {}, kilat = [], akhir = 0, waktu = 0;
    s.innerHTML = kilau(ID) + `<rect x="4" y="4" width="352" height="154" rx="12" fill="var(--surface-2)" stroke="${SAMAR}" stroke-width="1.6"/><g></g>` + g.o + '<g></g>'; const [kotak, titik] = s.querySelectorAll('g');
    function isiKotak(){ const K = [...Array(55)].map((_, i) => [28 + 30.4 * (i % 11), 26 + 27 * Math.floor(i / 11)]); for(let i = K.length - 1; i; i--){ const j = Math.floor(Math.random() * (i + 1)); [K[i], K[j]] = [K[j], K[i]]; } P = [...Array(NA + b.v)].map((_, i) => { const q = 6.28 * Math.random(); return {x: K[i][0], y: K[i][1], u: CEPAT * Math.cos(q), v: CEPAT * Math.sin(q), a: i < NA}; }); }
    function maju(dt){
      const m = Math.max(1, Math.ceil(dt / .008)), h = dt / m;
      for(let z = 0; z < m; z++){
        for(const p of P){ p.x += p.u * h; p.y += p.v * h; if(p.x < W[0] && p.u < 0 || p.x > W[1] && p.u > 0) p.u *= -1; if(p.y < W[2] && p.v < 0 || p.y > W[3] && p.v > 0) p.v *= -1; }
        for(let i = 0; i < P.length; i++) for(let j = i + 1; j < P.length; j++){ const p = P[i], q = P[j], x = q.x - p.x, y = q.y - p.y, d = x * x + y * y; if(d > 4 * R * R || !d) continue; const e = Math.sqrt(d), ux = x / e, uy = y / e, w = (p.u - q.u) * ux + (p.v - q.v) * uy; if(w <= 0) continue; p.u -= w * ux; p.v -= w * uy; q.u += w * ux; q.v += w * uy; if(p.a !== q.a){ if(jalan) n++; kilat.push([(p.x + q.x) / 2, (p.y + q.y) / 2, waktu + z * h]); } }
      }
      waktu += dt; kilat = kilat.filter(c => waktu - c[2] < .35);
    }
    function lukis(){ kotak.innerHTML = P.map(p => `<circle cx="${r1(p.x)}" cy="${r1(p.y)}" r="${R}" fill="${p.a ? D : '#eef1fb'}" stroke="${p.a ? 'none' : D}" stroke-width="1.6"/><circle cx="${r1(p.x)}" cy="${r1(p.y)}" r="${R}" fill="url(#${ID})"/>`).join('') + kilat.map(([x, y, t0]) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(7 + 34 * (waktu - t0))}" fill="none" stroke="${J}" stroke-width="3" opacity="${r1(Math.max(0, 1 - 2.8 * (waktu - t0)))}"/>`).join(''); }
    function segar(){
      const K = Object.keys(D0).map(Number); let o = ''; if(K.length > 1){ const m = K.reduce((a, x) => a + D0[x] * x, 0) / K.reduce((a, x) => a + x * x, 0); o += jalur(g, [[0, 0], m * 44 > 540 ? [540 / m, 540] : [44, 44 * m]], J, 'stroke-dasharray="5 7" opacity=".55"'); } for(const x of K) o += bulat(g.X(x), g.Y(Math.min(540, D0[x])), J, 6); titik.innerHTML = o;
      angka(b.v, jalan || D0[b.v] == null && !n ? jalan ? n : '?' : D0[b.v] ?? '?'); const lain = K.filter(x => x !== b.v).sort((p, q) => Math.abs(p - 10) - Math.abs(q - 10))[0];
      if(jalan) kata(`Menghitung: <b>${n}</b> tumbukan. Lingkaran jingga menandai tumbukan A dan B.`); else if(D0[b.v] == null) kata('Partikel A biru, partikel B putih. Tekan <b>Hitung 8 detik</b>, lalu ubah jumlah B.');
      else if(!lain) kata(`Ada ${D0[b.v]} tumbukan. Sekarang ubah jumlah partikel B, lalu hitung lagi.`, 'ok'); else { const f = D0[b.v] / Math.max(1, D0[lain]); kata(`B ${b.v > lain ? 'bertambah' : 'berkurang'} dari ${lain} menjadi ${b.v}, dan tumbukannya menjadi sekitar <b>${desimal(f, 1)} kali</b> semula.${Math.abs(f - b.v / lain) > .12 * b.v / lain ? ' Geraknya acak, jadi angkanya tidak selalu tepat.' : ''}`, 'ok'); }
    }
    function berhenti(){ henti(); jalan = false; n = 0; }
    function hitung(){ if(jalan) return; berhenti(); jalan = true; let lalu = 0; henti = gerakkan(LAMA, t => { maju(t - lalu); lalu = t; lukis(); segar(); }, () => { jalan = false; D0[b.v] = n; segar(); lapor(isi, {ada: Object.keys(D0).map(Number)}); }); }
    isiKotak(); lukis(); segar(); hidup(s, q => { const dt = Math.min(.04, Math.max(0, q - akhir)); akhir = q; if(!jalan){ maju(dt); lukis(); } });
  });
  misi('sesak', {dua: k => k.ada.includes(10) && k.ada.includes(20), banyak: k => k.ada.includes(40)});

  /* ---------- 9. kubus yang dipotong-potong ---------- */
  buat('potong', isi => {
    const s = bidang(isi, 212, 'Kubus berusuk 4 cm yang dipotong menjadi kubus-kubus kecil. Permukaan lama biru, permukaan baru jingga. Angkanya ada di bawah gambar.'), B = [1, 2, 4, 8], K = 16.4, W = [['#7f99ff', '#4d6bec', '#334ec9'], ['#f6bd62', '#e29627', '#bd7715']]; let n = 1, longgar = 0, henti = () => {};
    label(isi, 'Tiap rusuk dibagi menjadi'); const pilih = segmen(isi, 'Tiap rusuk dibagi menjadi', ['1', '2', '4', '8'], i => { n = B[i]; henti(); henti = gerakkan(.8, t => { longgar = n > 1 ? .5 * (1 - (1 - t / .8) ** 3) : 0; lukis(); }); segar(); lapor(isi, {n}); });
    const angka = hasil(isi, ['Rusuk tiap kubus (cm)', 'Jumlah kubus', 'Volume total (cm³)', 'Luas total (cm²)']), kata = kabar(isi);
    function lukis(){
      const r = 4 / n, d = r * (1 + longgar), T = 4 + (n - 1) * r * longgar, P = (x, y, z) => r1(180 + (x - y) * .866 * K) + ' ' + r1(107 + ((x + y) / 2 - z) * K), C = [];
      for(let i = 0; i < n; i++) for(let j = 0; j < n; j++) for(let k = 0; k < n; k++) if(i === n - 1 || j === n - 1 || k === n - 1) C.push([i, j, k]);
      C.sort((a, b) => a[0] + a[1] + a[2] - b[0] - b[1] - b[2]);
      s.innerHTML = `<g stroke="#0a0f2c" stroke-opacity=".4" stroke-width="${n > 4 ? .5 : .9}" stroke-linejoin="round">` + C.map(([i, j, k]) => { const a = i * d - T / 2, b = j * d - T / 2, c = k * d - T / 2, u = a + r, v = b + r, w = c + r, q = (lama, m, ...t) => `<path d="M${t.map(x => P(...x)).join('L')}Z" fill="${W[lama ? 0 : 1][m]}"/>`; return q(k === n - 1, 0, [a, b, w], [u, b, w], [u, v, w], [a, v, w]) + q(j === n - 1, 1, [a, v, c], [u, v, c], [u, v, w], [a, v, w]) + q(i === n - 1, 2, [u, b, c], [u, v, c], [u, v, w], [u, b, w]); }).join('') + '</g>';
    }
    function segar(){ angka(desimal(4 / n), n ** 3, 64, 96 * n); kata(n === 1 ? 'Satu kubus berusuk 4 cm. Luas keenam sisinya 6 × 16 = 96 cm². Sekarang potong kubusnya.' : `Sisi jingga adalah permukaan baru. Volumenya tetap 64 cm³, tetapi luasnya menjadi <b>${n} kali</b> semula.`, n > 1 ? 'ok' : ''); }
    pilih(0); lukis(); segar();
  });
  misi('potong', {dua: k => k.n === 2, enam: k => k.n === 4, besar: k => k.n === 8});

  /* ---------- 10. batu kapur butiran dan serbuk, gasnya mengisi balon ---------- */
  buat('balon', isi => {
    const s = bidang(isi, 366, 'Dua labu berisi asam dengan balon di mulutnya. Di kiri batu kapur berbentuk butiran, di kanan serbuk. Di bawahnya grafik volume gas terhadap waktu.'), g = grafik(44, 234, 298, 90, [0, 150, 30], [0, 420, [0, 200, 400]], 'waktu (detik)', 'volume gas CO₂ (mL)'), HABIS = [140, 30], V = (i, t) => 360 * (1 - Math.max(0, 1 - t / HABIS[i]) ** 2.2); let t = 0, tuang = 0, jalan = false, henti = () => {}, usai = false;
    const k = kendali(isi), w = geser(k, 'Waktu', [0, 150, 5, 0], v => v + ' detik', () => { henti(); jalan = false; t = w.v; tuang = t ? 1 : 0; segar(); lapor(isi, {t, geser: true}); }); deret(isi, ['Tuangkan keduanya', mulai, 1], ['↺', () => { henti(); jalan = usai = false; t = tuang = w.v = 0; segar(); }]);
    const angka = hasil(isi, ['Gas dari butiran (mL)', 'Gas dari serbuk (mL)']), kata = kabar(isi); s.innerHTML = '<g></g><g></g>' + g.o + '<g></g>'; const [alat, buih, garis] = s.querySelectorAll('g'), X = [92, 268], DASAR = 182, MULUT = 108;
    const butir = [[-20, 6], [-7, 5], [6, 6.5], [19, 5.5], [-13, 15], [1, 15], [13, 15]];
    function balon(x, v){
      const r = Math.max(9, 40 * Math.cbrt(v / 360)), y = MULUT, isian = `fill="#e5604f" stroke="#a53a2d" stroke-width="1.4"`; if(tuang < 1 || v < 3) return `<g transform="rotate(${r1(128 * (1 - tuang))} ${x} ${y})"><path d="M${x - 8} ${y + 4}C${x - 10} ${y - 8} ${x - 13} ${y - 22} ${x - 11} ${y - 31}Q${x} ${y - 42} ${x + 11} ${y - 31}C${x + 13} ${y - 22} ${x + 10} ${y - 8} ${x + 8} ${y + 4}Z" ${isian}/>${tuang < .5 ? `<ellipse cx="${x}" cy="${y - 29}" rx="7" ry="6" fill="#f4f1ea" opacity=".85"/>` : ''}</g>`;
      const c = y - r * 1.06 - 6; return `<path d="M${x - 8} ${y + 4}C${x - 8} ${y - 4} ${r1(x - r)} ${r1(c + r * .62)} ${r1(x - r)} ${r1(c)}A${r1(r)} ${r1(r * 1.06)} 0 0 1 ${r1(x + r)} ${r1(c)}C${r1(x + r)} ${r1(c + r * .62)} ${x + 8} ${y - 4} ${x + 8} ${y + 4}Z" ${isian}/><ellipse cx="${r1(x - r * .38)}" cy="${r1(c - r * .4)}" rx="${r1(r * .16)}" ry="${r1(r * .28)}" fill="#fff" opacity=".5" transform="rotate(28 ${r1(x - r * .38)} ${r1(c - r * .4)})"/>`;
    }
    function buihkan(q){ if(!tuang || !t) return void (buih.innerHTML = ''); buih.innerHTML = [0, 1].map(i => { const laju = Math.max(0, 1 - t / HABIS[i]) ** 1.2 * (i ? 1.6 : .55); return laju < .02 ? '' : [...Array(Math.round(16 * laju))].map((_, j) => { const u = (q * (.7 + .15 * (j % 4)) + j * .37) % 1; return `<circle cx="${r1(X[i] + ((j * 29) % 47 - 23) * (1 - .4 * u))}" cy="${r1(DASAR - 7 - 24 * u)}" r="${r1(1.3 + (j % 3) * .6 + u)}" fill="#fff" fill-opacity=".65" stroke="#5b8fc4" stroke-width=".7"/>`; }).join(''); }).join(''); }
    function segar(){
      const A = V(0, t), S = V(1, t), sisa = i => Math.cbrt(Math.max(0, 1 - .75 * V(i, t) / 360)); let o = '';
      [0, 1].forEach(i => { const padat = tuang < .6 ? '' : i ? `<path d="M${-33 * sisa(1)} -1Q${-14} ${-15 * sisa(1)} 0 ${-13 * sisa(1)}T${33 * sisa(1)} -1Z" fill="#f4f1ea" stroke="#b9b2a2" stroke-width="1"/>` : butir.map(([u, y], j) => `<path transform="translate(${u} ${-y}) scale(${r1(10 * sisa(0)) / 10}) rotate(${j * 51})" d="M-7 -2L-3 -6L4 -5L7 1L2 6L-5 4Z" fill="#f4f1ea" stroke="#9f9788" stroke-width="1"/>`).join(''); o += `<g transform="translate(${X[i]} ${DASAR}) scale(.8)">${labu(0, 0, 34, 'rgba(104,166,226,.38)', padat)}</g>` + balon(X[i], i ? S : A) + teks(X[i], 202, i ? 'serbuk' : 'butiran'); }); alat.innerHTML = o;
      const P = i => [...Array(61)].map((_, j) => t * j / 60).map(x => [x, V(i, x)]); garis.innerHTML = t ? jalur(g, P(0), J, 'stroke-dasharray="7 7"') + jalur(g, P(1), J) + bulat(g.X(t), g.Y(A), J, 5.5) + bulat(g.X(t), g.Y(S), J, 5.5) + (t > 12 ? teks(g.X(Math.min(t, 75)) + (t < 75 ? 34 : 0), g.Y(V(0, Math.min(t, 75))) + (t < 75 ? 5 : 21), 'butiran', warna(J)) + teks(t > 75 ? g.X(75) : g.X(t) + 32, g.Y(S) + (t > 75 ? -9 : 5), 'serbuk', warna(J)) : '') : ''; if(!jalan) buihkan(.4);
      angka(t ? desimal(A, 0) : '0', t ? desimal(S, 0) : '0');
      if(!t) kata('Massa batu kapurnya sama, asamnya juga sama. Balon mana yang lebih besar di akhir? Tekan <b>Tuangkan keduanya</b>.'); else if(t >= 140) kata('Kedua balon <b>sama besar</b>. Serbuk hanya lebih cepat, karena permukaannya lebih luas.', 'ok'); else kata(`Serbuk lebih dulu menghasilkan gas. Selisih volumenya sekarang <b>${desimal(S, 0) - desimal(A, 0)} mL</b>.`);
    }
    function mulai(){ if(jalan) return; jalan = true; t = tuang = 0; henti = gerakkan(8, q => { tuang = Math.min(1, q / .8); t = Math.max(0, (q - .8) / 7.2 * 150); w.v = Math.round(t / 5) * 5; segar(); }, () => { jalan = false; usai = true; t = w.v = 150; segar(); lapor(isi, {selesai: true}); }); }
    segar(); hidup(s, q => { if(jalan || t && t < 140) buihkan(q); });
  });
  misi('balon', {selesai: k => k.selesai, selisih: k => k.geser && (k.t === 20 || k.t === 25)});

  /* ---------- 11. sebaran energi 300 molekul gas. Ea 15 kJ/mol dipilih kecil supaya molekul yang melewatinya terlihat ---------- */
  buat('sebaran', isi => {
    const s = bidang(isi, 238, 'Sebaran energi 300 molekul gas. Setiap titik satu molekul, makin ke kanan makin besar energinya. Garis ungu tegak menandai energi aktivasi. Banyaknya ada di bawah gambar.'), t = geser(kendali(isi), 'Suhu', [25, 325, 10, 25], v => v + ' °C', segar), angka = hasil(isi, ['Energi rata-rata (kali semula)', 'Melewati garis ungu (dari 300)']), kata = kabar(isi);
    const N = 300, EA = 15, MAKS = 38, KOLOM = 55, KIRI = 14, L = 332 / KOLOM, DASAR = 206, RT = c => 8.314e-3 * (c + 273.15), X = e => KIRI + Math.min(e, MAKS) / MAKS * 332;
    // energi (dalam RT) yang tidak dilampaui oleh sebagian u dari semua molekul, menurut sebaran Maxwell dan Boltzmann
    const TABEL = [[0, 0]]; for(let x = .002, u = 0; u < .99995 && x < 14; x += .004) TABEL.push([u += 2 / Math.sqrt(Math.PI) * Math.sqrt(x) * Math.exp(-x) * .004, x + .002]);
    let j = 0; const q = [...Array(N)].map((_, i) => { const u = (i + .5) / N; while(j < TABEL.length - 1 && TABEL[j][0] < u) j++; return TABEL[j][1]; });
    const lengkung = rt => 'M' + [...Array(84)].map((_, i) => { const e = MAKS * (i + .02) / 83, y = 2 / Math.sqrt(Math.PI) * rt ** -1.5 * Math.sqrt(e) * Math.exp(-e / rt) * MAKS / KOLOM * N * 4.7; return r1(X(e)) + ' ' + r1(DASAR - y); }).join('L');
    function segar(){
      const rt = RT(t.v), isiKolom = {}, awal = RT(25), n = q.filter(x => x * rt >= EA).length, n0 = q.filter(x => x * awal >= EA).length, kali = (t.v + 273.15) / 298.15;
      s.innerHTML = q.map(x => { const e = x * rt, k = Math.min(KOLOM - 1, Math.floor(e / MAKS * KOLOM)), y = isiKolom[k] = (isiKolom[k] || 0) + 1; return `<circle cx="${r1(KIRI + (k + .5) * L)}" cy="${r1(DASAR + 1 - y * 4.7)}" r="${e < EA ? 2.2 : 2.9}" fill="${e < EA ? D : J}"/>`; }).join('')
        + (t.v > 25 ? `<path d="${lengkung(awal)}" fill="none" stroke="${SAMAR}" stroke-width="1.8" stroke-dasharray="4 4"/>` + kecil(X(3.6), 34, 'tadinya 25 °C', 'start') : '')
        + `<path d="M${KIRI} ${DASAR}h332" stroke="var(--ink)" stroke-width="1.6"/><path d="M${r1(X(EA))} 74V${DASAR + 5}" stroke="${U}" stroke-width="3" stroke-linecap="round"/>` + kecil(X(EA) + 8, 84, 'energi aktivasi', 'start', U) + kecil(KIRI, DASAR + 22, 'energi rendah', 'start') + kecil(346, DASAR + 22, 'energi tinggi', 'end');
      angka(desimal(kali, 1), n);
      if(t.v === 25) kata('Setiap titik satu molekul. Titik jingga energinya <b>melewati energi aktivasi</b>. Naikkan suhunya.'); else kata(`Energi rata-ratanya hanya ${desimal(kali, 1)} kali semula, tetapi yang melewati garis ungu <b>${Math.round(n / n0)} kali semula</b>. Garisnya sendiri tidak bergeser.`, 'ok');
      lapor(isi, {n, kali: +kali.toFixed(1)});
    }
    segar();
  });
  misi('sebaran', {setengah: k => k.kali === 1.5, tiga: k => k.n >= 30});

  /* ---------- 12. memilih dua percobaan yang hanya berbeda satu hal ---------- */
  buat('adil', isi => {
    // [bentuk magnesium, konsentrasi asam, suhu, detik sampai habis]; lama habisnya angka contoh
    const P = [['pita', 1, 20, 60], ['serbuk', .5, 40, 10], ['pita', .5, 20, 120], ['serbuk', 1, 30, 10], ['pita', .5, 40, 30], ['serbuk', 1, 40, 5]], HAL = ['bentuk', 'konsentrasi', 'suhu'];
    let cari = 0, pilih = []; segmen(isi, 'Yang diselidiki', ['Suhu', 'Konsentrasi', 'Bentuk'], i => { cari = i; pilih = []; segar(); })(0);
    const kisi = el('<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(max(86px,30%),1fr));gap:8px;margin-top:10px"></div>'); const dapat = {}; isi.appendChild(kisi);
    const benih = acakan(5), butir = [...Array(26)].map(() => [30 + 44 * benih(), 61 + 7 * benih()]);
    const B = P.map(([b, k, c], i) => { const e = el(`<button type="button" style="display:block;padding:7px 5px 8px;border-radius:14px;border:2.5px solid var(--line);background:var(--surface);font-size:14px;font-weight:700;line-height:1.35;color:inherit;text-align:center" aria-label="Percobaan ${i + 1}: magnesium ${b}, asam ${desimal(k)} M, suhu ${c} °C"><svg viewBox="0 0 104 78" style="display:block;width:100%" aria-hidden="true"><path d="M25 30h54v35a5 5 0 0 1-5 5H30a5 5 0 0 1-5-5z" fill="${D}" opacity="${k === 1 ? .42 : .17}"/><path d="M23 12v53a7 7 0 0 0 7 7h44a7 7 0 0 0 7-7V12" fill="none" stroke="${SAMAR}" stroke-width="2.4" stroke-linecap="round"/>${b === 'pita' ? `<path d="M32 63q8-9 16-2t20-4" fill="none" stroke="var(--ink)" stroke-width="5" stroke-linecap="round" opacity=".75"/>` : butir.map(([x, y]) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="1.7" fill="var(--ink)" opacity=".75"/>`).join('')}<rect x="88" y="10" width="7" height="50" rx="3.5" fill="var(--surface)" stroke="${SAMAR}" stroke-width="1.6"/><circle cx="91.5" cy="63" r="6.5" fill="#d8392b"/><path d="M91.5 62V${r1(56 - .95 * c)}" stroke="#d8392b" stroke-width="3.6" stroke-linecap="round"/></svg>${[b, desimal(k) + '\u00a0M', c + '\u00a0°C'].map(t => `<span style="display:block;border-radius:7px;margin-top:2px">${t}</span>`).join('')}<small style="display:block;min-height:1.35em;font-size:13px"></small></button>`); kisi.appendChild(e); e.onclick = () => { pilih = pilih.includes(i) ? pilih.filter(x => x !== i) : [...pilih, i].slice(-2); segar(); }; return e; });
    const kata = kabar(isi);
    function segar(){
      const target = [2, 1, 0][cari], [a, b] = pilih, beda = pilih.length < 2 ? [] : [0, 1, 2].filter(h => P[a][h] !== P[b][h]), adil = beda.length === 1 && beda[0] === target;
      B.forEach((e, i) => { const p = pilih.includes(i), S = e.querySelectorAll('span'); e.setAttribute('aria-pressed', p); e.style.borderColor = p ? adil ? 'var(--ok)' : D : 'var(--line)'; S.forEach((x, h) => { x.style.background = p && beda.includes(h) ? 'color-mix(in srgb, var(--w-j) 26%, transparent)' : ''; }); e.querySelector('small').textContent = p && adil ? `${P[i][3]}\u00a0detik` : ''; });
      const nama = h => `<b>${HAL[h]}</b>`, sebut = L => L.length < 2 ? nama(L[0]) : L.slice(0, -1).map(nama).join(', ') + (L.length > 2 ? ',' : '') + ' dan ' + nama(L[L.length - 1]);
      if(pilih.length < 2) kata(`Semua gelas berisi magnesium dan asam klorida. Pilih dua percobaan untuk menyelidiki ${nama(target)}.`);
      else if(adil){ dapat[HAL[target]] = 1; kata(`Adil. Hanya ${nama(target)} yang berbeda, jadi beda waktu habisnya pasti karena ${nama(target)}.`, 'ok'); }
      else kata(beda.length > 1 ? `Yang berbeda: ${sebut(beda)}. Kalau hasilnya berbeda, penyebabnya tidak jelas.` : `Yang berbeda hanya ${nama(beda[0])}. Kamu sedang menyelidiki ${nama(target)}.`, 'no');
      lapor(isi, {...dapat});
    }
    segar();
  });
  misi('adil', {suhu: k => k.suhu, konsentrasi: k => k.konsentrasi, bentuk: k => k.bentuk});

  /* ---------- 13. tangga suhu: setiap anak tangga 10 °C, lajunya 2 kali. Pada 40 °C reaksinya selesai dalam 16 menit ---------- */
  buat('tangga', isi => {
    const s = bidang(isi, 218, 'Tangga suhu dari 0 sampai 80 derajat Celsius. Setiap anak tangga 10 derajat. Busur menunjukkan lajunya dikali atau dibagi 2 setiap satu langkah dari 40 derajat. Hasilnya ada di bawah gambar.'), t = geser(kendali(isi), 'Suhu', [0, 80, 10, 40], v => v + ' °C', segar), angka = hasil(isi, ['Laju (kali semula)', 'Selesai dalam (menit)']), kata = kabar(isi);
    const X = i => 36 + 36 * i, Y = i => 160 - 13 * i, AWAL = 4, pecah = n => n < 0 ? '1/' + 2 ** -n : String(2 ** n); let bola = 0, henti = () => {};
    function lukis(){
      const n = t.v / 10 - AWAL; let o = '';
      for(let i = 0; i < 9; i++){ const jejak = n > 0 ? i > AWAL && i <= AWAL + n : i < AWAL && i >= AWAL + n, w = i === AWAL ? U : jejak ? n > 0 ? J : D : 'var(--line)'; o += `<rect x="${X(i) - 17}" y="${Y(i)}" width="34" height="${180 - Y(i)}" rx="4" fill="${w}"/>` + (i === AWAL || jejak ? `<text x="${X(i)}" y="${Y(i) + 15.5}" font-size="13" font-weight="700" text-anchor="middle" fill="var(--surface)">${pecah(i - AWAL)}</text>` : '') + kecil(X(i), 197, i * 10); }
      for(let j = 0; j < Math.abs(n); j++){ const a = AWAL + Math.sign(n) * j, b = a + Math.sign(n), w = n > 0 ? J : D, x1 = X(a), x2 = X(b), ya = Y(a) - 5, yb = Y(b) - 5, puncak = Math.min(ya, yb) - 24; o += `<path d="M${x1} ${ya}C${x1} ${puncak} ${x2} ${puncak} ${x2} ${yb}" fill="none" stroke="${w}" stroke-width="2.6"/><path d="M${x2 - 4.5} ${yb - 6}L${x2} ${yb}L${x2 + 4.5} ${yb - 6}" fill="none" stroke="${w}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>` + teks((x1 + x2) / 2, puncak + 1, n > 0 ? '×2' : ':2', warna(w)); }
      const i = AWAL + bola; o += `<circle cx="${r1(X(i))}" cy="${r1(Y(i) - 9)}" r="8" fill="${n > 0 ? J : n < 0 ? D : U}" stroke="var(--surface)" stroke-width="2.4"/>`; s.innerHTML = o + kecil(X(4), 214, 'suhu (°C)');
    }
    function segar(){
      const n = t.v / 10 - AWAL, lama = 16 / 2 ** n, dari = bola, m = Math.abs(n), kali = Array(m).fill('2').join(' × '); henti(); henti = gerakkan(.35, d => { bola = dari + (n - dari) * Math.min(1, d / .35); lukis(); });
      angka(pecah(n), desimal(lama));
      if(!n) kata('Pada 40 °C reaksi ini selesai dalam 16 menit. Setiap naik 10 °C, lajunya <b>2 kali</b>. Geser suhunya.');
      else if(n > 0) kata(`Naik ${10 * m} °C berarti ${m} langkah. Lajunya ${m > 1 ? kali + ' = ' : ''}<b>${2 ** m} kali</b>, jadi waktunya 16 : ${2 ** m} = <b>${desimal(lama)} menit</b>.`, 'ok');
      else kata(`Turun ${10 * m} °C berarti ${m} langkah. Lajunya menjadi <b>${pecah(n)}</b> semula, jadi waktunya 16 × ${2 ** m} = <b>${desimal(lama)} menit</b>.`, 'ok');
      lapor(isi, {n, lama});
    }
    segar();
  });
  misi('tangga', {delapan: k => k.n === 3, empat: k => k.lama === 4, dingin: k => k.lama === 128});

  /* ---------- 14. busa hidrogen peroksida dan KI. Lama busanya penuh 12 detik untuk 1 g KI, angka contoh ---------- */
  buat('busa', isi => {
    const s = bidang(isi, 250, 'Neraca berisi kalium iodida di kiri, gelas ukur berisi hidrogen peroksida dan sabun di tengah, dan jam sukat di kanan. Busa naik di dalam gelas ukur setelah reaksinya dimulai.'), ki = geser(kendali(isi), 'Kalium iodida (KI)', [0, 1, .25, .25], v => tulis(v, 2) + ' g', ulang), T = deret(isi, ['Tuang KI', tuang, 1], ['Timbang KI lagi', timbang]), kata = kabar(isi);
    const X = 196, ATAS = 40, DASAR = 206, LEBAR = 23, ID = 'buih-busa', r = acakan(31), lama = () => ki.v ? 12 / ki.v : Infinity, HENTI = 30; let t = 0, jalan = false, usai = false, ditimbang = false, henti = () => {}, coba = {};
    const buih = [...Array(150)].map(() => [r(), r(), 2 + 3.4 * r()]), butir = [...Array(26)].map(() => [r(), r(), 6.2 * r()]);
    function lukis(){
      const p = Math.min(1, t / lama()), h0 = 40, tinggi = h0 + (DASAR - ATAS - h0) * (ki.v ? p : .05 * Math.min(1, t / HENTI)), y = DASAR - tinggi, luber = batas((t - lama()) / 1.2, 0, 1), dituang = t > 0 || usai, cawan = !dituang || ditimbang, m = cawan ? ki.v : 0; let o = '';
      o += `<rect x="18" y="186" width="104" height="38" rx="7" fill="var(--surface-2)" stroke="${SAMAR}" stroke-width="2"/><rect x="40" y="195" width="60" height="21" rx="4" fill="#20303a"/><text x="70" y="210.5" font-size="14" font-weight="700" text-anchor="middle" fill="#9df0c4">${tulis(m, 2)} g</text><path d="M34 178h72l-9 8H43z" fill="var(--surface)" stroke="${SAMAR}" stroke-width="2" stroke-linejoin="round"/>` + (m ? butir.slice(0, Math.round(26 * m)).map(([a, b, q]) => `<rect x="${r1(52 + 34 * a)}" y="${r1(170 - 9 * m * b)}" width="7" height="7" rx="1" fill="#fff" stroke="${H}" stroke-width="1.4" transform="rotate(${r1(15 * q)} ${r1(55 + 34 * a)} ${r1(174 - 9 * m * b)})"/>`).join('') : '') + teks(70, 148, cawan ? 'KI' : '', warna(H)) + kecil(70, 241, ditimbang ? 'KI sesudah' : dituang ? '' : 'KI sebelum');
      o += `<rect x="${X - LEBAR}" y="${r1(y)}" width="${2 * LEBAR}" height="${r1(DASAR - y)}" fill="${D}" opacity=".16"/>` + (tinggi > h0 + 1 ? `<g>${buih.filter(([, b]) => b * (DASAR - ATAS - h0) < tinggi - h0).map(([a, b, q]) => `<circle cx="${r1(X - LEBAR + 3 + (2 * LEBAR - 6) * a)}" cy="${r1(DASAR - h0 - b * (DASAR - ATAS - h0))}" r="${r1(q)}" fill="var(--surface)" stroke="${J}" stroke-width="1.3"/>`).join('')}</g>` : '');
      if(luber) o += [...Array(34)].map((_, i) => { const [a, b, q] = buih[i], u = Math.PI * (i / 33); return `<circle cx="${r1(X - (LEBAR + 9 + 5 * a) * Math.cos(u) * luber)}" cy="${r1(ATAS + 2 - (20 * b + 5) * Math.sin(u) * luber + (Math.abs(Math.cos(u)) > .8 ? 34 * a * luber : 0))}" r="${r1(q + 1.4)}" fill="var(--surface)" stroke="${J}" stroke-width="1.3"/>`; }).join('');
      o += `<path d="M${X - LEBAR - 2} ${ATAS - 8}V${DASAR}a4 4 0 0 0 4 4h${2 * LEBAR - 4}a4 4 0 0 0 4-4V${ATAS - 8}" fill="none" stroke="${SAMAR}" stroke-width="2.6" stroke-linecap="round"/><path d="M${X - 38} 222h76l-8-10h-60z" fill="var(--surface-2)" stroke="${SAMAR}" stroke-width="2" stroke-linejoin="round"/>` + [...Array(7)].map((_, i) => `<path d="M${X + LEBAR - (i % 2 ? 8 : 13)} ${DASAR - 20 - 22 * i}h${i % 2 ? 8 : 13}" stroke="${SAMAR}" stroke-width="1.8"/>`).join('') + kecil(X, 241, 'H₂O₂ dan sabun');
      o += arloji(302, 92, Math.min(t, lama())) + teks(302, 146, desimal(Math.min(t, lama()), 0) + ' detik', warna('var(--ink)', 'font-size:16px')); s.innerHTML = o;
    }
    function segar(){
      lukis(); T[1].disabled = !(usai && ki.v) || ditimbang; T[1].style.opacity = T[1].disabled ? .45 : 1; T[0].disabled = jalan; T[0].textContent = usai ? 'Ulangi' : ki.v ? 'Tuang KI' : 'Tunggu tanpa KI';
      if(ditimbang) kata(`Massa KI <b>tetap ${tulis(ki.v, 2)} g</b>. KI ikut bereaksi, lalu terbentuk kembali.`, 'ok'); else if(!t) kata(ki.v ? 'Hidrogen peroksida terurai menjadi air dan oksigen. Sabun menangkap oksigennya menjadi busa.' : 'Tanpa KI, hidrogen peroksida dibiarkan terurai sendiri.');
      else if(!usai) kata(ki.v ? 'Oksigen terbentuk dan busanya naik.' : 'Hanya beberapa gelembung yang muncul.'); else kata(ki.v ? `Busanya penuh dalam <b>${desimal(lama(), 0)} detik</b>. Berapa sisa KI-nya? Tekan <b>Timbang KI lagi</b>.` : `Sudah ${HENTI} detik, busanya hampir tidak bertambah. Reaksinya <b>sangat lambat</b> tanpa KI.`, 'ok');
      lapor(isi, {...coba});
    }
    function ulang(){ henti(); t = 0; jalan = usai = ditimbang = false; segar(); }
    function tuang(){ if(jalan) return; if(usai) return ulang(); jalan = true; const akhir = ki.v ? lama() : HENTI, L = Math.min(6, akhir / 3.4); segar(); let kabarnya = false; henti = gerakkan(L + (ki.v ? .7 : 0), q => { t = q <= L ? Math.max(.01, q / L * akhir) : akhir + (q - L) / .7 * 1.2; lukis(); if(!kabarnya){ kabarnya = true; segar(); } }, () => { jalan = false; usai = true; coba[ki.v ? ki.v === 1 ? 'cepat' : 'ada' : 'tanpa'] = 1; segar(); lukis(); }); }
    function timbang(){ ditimbang = true; coba.timbang = 1; segar(); }
    segar();
  });
  misi('busa', {tanpa: k => k.tanpa, cepat: k => k.cepat, timbang: k => k.timbang});

  /* ---------- 15. tiga jalan penguraian H₂O₂: 75, 56, dan 18 kJ/mol. Energi sepuluh molekulnya angka contoh ---------- */
  buat('jalan', isi => {
    const s = bidang(isi, 254, 'Tiga jalan dari hidrogen peroksida ke air dan oksigen. Puncaknya 75 tanpa katalis, 56 dengan iodida, dan 18 dengan katalase. Sepuluh molekul dengan energi berbeda mencoba lewat. Angkanya ada di bawah gambar.');
    const JALAN = [['Tanpa', 75, 'var(--ink)'], ['Iodida', 56, H], ['Katalase', 18, H]], DH = -95, E = [31, 80, 14, 60, 45, 25, 70, 21, 58, 38], Y = e => 112 - e * .92, V = i => lereng([112, 0, 188, JALAN[i][1], 262, DH]), ID = 'kilau-jalan'; let pilih = 0, t = 0, jalan = false, usai = false, henti = () => {}; const coba = {};
    label(isi, 'Katalis'); const tandai = segmen(isi, 'Katalis yang dipakai', JALAN.map(j => j[0]), i => { pilih = i; ulang(); }); deret(isi, ['Lewatkan 10 molekul', mulai, 1]); const angka = hasil(isi, ['Energi aktivasi (kJ/mol)', 'Sampai ke produk (dari 10)']), kata = kabar(isi);
    const parkir = (n, kiri) => [kiri ? 30 + 16 * (n % 5) : 288 + 14.5 * (n % 5), Math.floor(n / 5) * 15];
    function letak(i, q){   // molekul ke-i, q detik sejak ia berangkat: [x, tinggi di atas jalan, sudah sampai?]
      const f = V(pilih), lolos = E[i] >= JALAN[pilih][1], [x0, naik] = parkir(i, 1); if(q <= 0) return [x0, naik, 0];
      let puncak = 188; if(!lolos) for(puncak = 112; f(puncak) < E[i] && puncak < 188; puncak++); const u = batas(q / 1.5, 0, 1);
      if(!lolos){ const w = Math.sin(Math.PI * Math.min(1, u)); return [x0 + (puncak - x0) * w, naik * (1 - Math.min(1, w * 3)), 0]; }
      const urut = E.slice(0, i).filter(e => e >= JALAN[pilih][1]).length, [x1, naik1] = parkir(urut, 0), v = u < .5 ? 2 * u * u : 1 - 2 * (1 - u) ** 2; return [x0 + (x1 - x0) * v, u > .9 ? naik1 * (u - .9) * 10 : naik * Math.max(0, 1 - 4 * u), u > .5 ? 1 : 0];
    }
    function lukis(){
      const [, ea, w] = JALAN[pilih], f = V(pilih); let o = kilau(ID);
      o += `<path d="M${kurva(f, 18, 350, Y)}L350 222L18 222Z" fill="var(--surface-2)"/>` + JALAN.map((_, i) => i === pilih ? '' : `<path d="M${kurva(V(i), 100, 270, Y)}" fill="none" stroke="${SAMAR}" stroke-width="1.8" stroke-dasharray="4 5"/>`).join('') + `<path d="M${kurva(f, 18, 350, Y)}" fill="none" stroke="${w}" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round"/>`;
      o += `<path d="M112 ${Y(0)}H196" stroke="${SAMAR}" stroke-width="1.5" stroke-dasharray="3 4"/>` + Alat.panah(188, Y(0) - 1, 188, Y(ea) + 3, U, 4) + (pilih ? `<path d="M188 ${r1(Y(75) - 4)}V${r1(Y(ea) - 3)}" stroke="${U}" stroke-width="1.6" stroke-dasharray="2 4"/>` : '') + teks(188, Y(75) - 10, `Eₐ ${ea}`, warna(U)) + Alat.panah(272, Y(0), 272, Y(DH) - 2, J, 4) + `<path d="M196 ${Y(0)}H280" stroke="${SAMAR}" stroke-width="1.5" stroke-dasharray="3 4"/>` + teks(282, Y(-24) + 5, 'ΔH −95', warna(J, 'text-anchor:start'));
      for(let i = 0; i < 10; i++){ const [x, naik, jadi] = letak(i, usai ? 9 : t - .22 * i), p = `cx="${r1(x)}" cy="${r1(Y(f(x)) - 9 - naik)}" r="7"`; o += `<circle ${p} fill="${jadi ? J : D}"/><circle ${p} fill="url(#${ID})"/>`; }
      s.innerHTML = o + teks(62, 146, 'H₂O₂', warna(D)) + teks(306, 219, 'air + oksigen', warna(J)) + kecil(4, 14, 'energi (kJ/mol)', 'start') + kecil(20, 240, 'jalannya reaksi', 'start');
    }
    function segar(){
      lukis(); const [nama, ea] = JALAN[pilih], n = E.filter(e => e >= ea).length; angka(ea, usai ? n : '?');
      if(!usai) kata(jalan ? 'Yang energinya kurang turun lagi.' : 'Energi kesepuluh molekul ini selalu sama, karena suhunya sama. Berapa yang bisa lewat?');
      else kata(pilih ? `<b>${n} molekul</b> lewat, padahal energinya tidak ditambah. Puncaknya yang lebih rendah. ΔH-nya tetap −95 kJ/mol.` : `Hanya <b>${n} molekul</b> yang energinya cukup. Coba jalan dengan katalis.`, 'ok'); lapor(isi, {...coba});
    }
    function ulang(){ henti(); t = 0; jalan = usai = false; segar(); }
    function mulai(){ if(jalan) return; ulang(); jalan = true; segar(); henti = gerakkan(3.6, q => { t = q; lukis(); }, () => { jalan = false; usai = true; coba['j' + pilih] = 1; segar(); }); }
    tandai(0); segar();
  });
  misi('jalan', {tanpa: k => k.j0, iodida: k => k.j1, katalase: k => k.j2});

  /* ---------- 16. kerja papain menurut suhu. Data: Indonesian Journal of Chemistry 5(2), 2005, hlm. 147-151, dalam U/mL ---------- */
  buat('enzim', isi => {
    const s = bidang(isi, 304, 'Di atas: enzim papain berwarna hijau memotong rantai protein biru menjadi potongan jingga. Di bawah: grafik kerja papain terhadap suhu dari pengukuranmu.'), SUHU = [32, 35, 40, 45, 50, 55, 60, 65, 70], AKTIF = [.672, .86, 1.085, 1.571, 2.469, 1.732, .567, .305, .226].map(a => a / 2.469);
    const g = grafik(46, 158, 296, 96, [28, 72, [30, 40, 50, 60, 70]], [0, 1, .5], 'suhu (°C)', 'kerja papain dibandingkan yang tercepat (%)', v => desimal(v), v => desimal(100 * v)), t = geser(kendali(isi), 'Suhu', [0, 8, 1, 0], i => SUHU[i] + ' °C', segar); deret(isi, ['Ukur', ukur, 1], ['↺', () => { D0 = {}; segar(); }]);
    const angka = hasil(isi, ['Kerja papain (%)', 'Suhu yang sudah diukur']), kata = kabar(isi); let D0 = {}, maju = 0, lalu = 0; s.innerHTML = '<g></g>' + g.o + '<g></g>'; const [atas, titik] = s.querySelectorAll('g');
    // papain digambar sebagai mulut yang menggigit rantai; di atas 50 °C bentuknya makin rusak
    function gerak(d){
      const rusak = batas((SUHU[t.v] - 50) / 20, 0, 1), a = AKTIF[t.v]; maju += Math.min(.05, Math.max(0, d - lalu)) * a * 64; lalu = d; const sisa = maju % 39, buka = Math.abs(Math.cos(Math.PI * sisa / 39)), m = (.16 + .5 * buka) * (1 - rusak) + rusak * (.75 + .1 * Math.sin(d * 3)), P = [];
      for(let i = 0; i <= 60; i++){ const q = Math.PI + m + (2 * Math.PI - 2 * m) * i / 60, r = 37 + rusak * (5 * Math.sin(3 * q + d) + 5 * Math.sin(5 * q - 1.4 * d + 1)); P.push(r1(182 + r * Math.cos(q)) + ' ' + r1(64 + r * Math.sin(q))); }
      let o = ''; for(let i = 0; i < 14; i++){ const x = 172 - 13 * i + sisa - 39; if(x > 6 && x < 166) o += `<circle cx="${r1(x)}" cy="64" r="7" fill="${D}" stroke="var(--surface)" stroke-width="1.6"/>`; }
      o += `<path d="M${182 - 6 * (1 - rusak)} 64L${P.join('L')}Z" style="fill:color-mix(in srgb, ${H} ${Math.round(100 - 65 * rusak)}%, var(--muted))" stroke="var(--surface)" stroke-width="2" stroke-linejoin="round"/>`;
      for(let k = 0; k < 4; k++) for(let j = 0; j < 3; j++){ const x = 226 + 52 * (sisa / 39 + k) - 52 + 11.5 * j; if(x > 222 && x < 354) o += `<circle cx="${r1(x)}" cy="64" r="6.4" fill="${J}" stroke="var(--surface)" stroke-width="1.6"/>`; }
      atas.innerHTML = o + teks(66, 40, 'rantai protein', warna(D)) + teks(292, 40, 'potongan', warna(J)) + teks(182, 119, rusak ? 'papain mulai rusak' : 'papain', warna(rusak ? 'var(--bad)' : H));
    }
    function segar(){
      const i = t.v, K = Object.keys(D0).map(Number).sort((a, b) => a - b), x = g.X(SUHU[i]), ada = D0[i]; let o = `<path d="M${x} 158V254" stroke="${U}" stroke-width="1.6" stroke-dasharray="3 4"/>`; o += jalur(g, K.map(k => [SUHU[k], AKTIF[k]]), D, 'opacity=".5"');
      for(const k of K) o += bulat(g.X(SUHU[k]), g.Y(AKTIF[k]), k === 4 ? H : D, 6); titik.innerHTML = o; angka(ada ? desimal(100 * AKTIF[i], 0) : '?', K.length + ' dari 9');
      if(!ada) kata(K.length ? 'Tekan <b>Ukur</b> untuk suhu ini.' : 'Papain memotong rantai protein di daging. Pilih suhunya, lalu tekan <b>Ukur</b>.'); else if(i === 4) kata('Paling cepat. <b>50 °C</b> adalah suhu terbaik papain.', 'ok');
      else if(i < 4) kata('Makin hangat, makin sering papain bertemu protein dan memotongnya.', 'ok'); else kata('Kerjanya turun. Panas <b>merusak bentuk</b> papain, jadi rantai protein tidak pas lagi di mulutnya.', 'ok');
      lapor(isi, {n: K.length, terbaik: D0[4], rusak: D0[8]});
    }
    function ukur(){ D0[t.v] = 1; segar(); }
    segar(); gerak(0); hidup(s, gerak);
  });
  misi('enzim', {terbaik: k => k.terbaik, rusak: k => k.rusak, lima: k => k.n >= 5});

  /* ---------- 17. 2CO + 2NO di permukaan logam konverter: menempel, putus, bergabung, lepas ---------- */
  buat('konverter', isi => {
    const s = bidang(isi, 222, 'Permukaan logam di dalam konverter. Dua molekul CO dan dua molekul NO turun, menempel, putus, bergabung menjadi CO₂ dan N₂, lalu lepas lagi.'), t = geser(kendali(isi), 'Waktu', [0, 100, 1, 0], v => v + '%', () => { henti(); segar(); }); deret(isi, ['Putar', putarkan, 1]); const kata = kabar(isi), ID = 'kilau-konverter'; let henti = () => {}, tahap0 = {};
    // [atom, letak menurut waktu: [waktu, x, y] …]
    const A = [['C', [0, 58, 58], [22, 70, 137], [50, 70, 137], [66, 87, 130], [74, 87, 130], [100, 87, 56]], ['O', [0, 58, 41], [22, 70, 120], [50, 70, 120], [66, 70, 130], [74, 70, 130], [100, 70, 56]],
      ['N', [0, 138, 74], [22, 135, 137], [34, 135, 137], [48, 160, 137], [66, 172, 132], [74, 172, 132], [100, 172, 44]], ['O', [0, 138, 57], [22, 135, 120], [34, 135, 120], [48, 107, 138], [66, 104, 130], [74, 104, 130], [100, 104, 56]],
      ['N', [0, 222, 62], [22, 225, 137], [34, 225, 137], [48, 200, 137], [66, 188, 132], [74, 188, 132], [100, 188, 44]], ['O', [0, 222, 45], [22, 225, 120], [34, 225, 120], [48, 253, 138], [66, 256, 130], [74, 256, 130], [100, 256, 60]],
      ['C', [0, 302, 72], [22, 290, 137], [50, 290, 137], [66, 273, 130], [74, 273, 130], [100, 273, 60]], ['O', [0, 302, 55], [22, 290, 120], [50, 290, 120], [66, 290, 130], [74, 290, 130], [100, 290, 60]]];
    const di = ([, ...K], v) => { let i = 0; while(i < K.length - 2 && v > K[i + 1][0]) i++; const [a, x, y] = K[i], [b, p, q] = K[i + 1], u = batas((v - a) / (b - a), 0, 1), w = u * u * (3 - 2 * u); return [x + (p - x) * w, y + (q - y) * w]; };
    const tahap = v => v < 20 ? 0 : v < 35 ? 1 : v < 52 ? 2 : v < 74 ? 3 : v < 97 ? 4 : 5, KATA = ['Gas CO dan NO dari mesin turun ke permukaan logam.', 'CO dan NO <b>menempel</b> di permukaan logam.', 'Ikatan N dan O <b>putus</b>. Atomnya menyebar di permukaan.', 'Atom O bergabung dengan CO menjadi <b>CO₂</b>. Dua atom N menjadi <b>N₂</b>.', 'CO₂ dan N₂ mulai lepas.', 'Semua gas sudah lepas. Permukaan logamnya <b>kosong lagi</b>, siap dipakai.'];
    function segar(){
      const v = t.v, n = tahap(v); let o = kilau(ID); const logam = (x, y) => `<circle cx="${x}" cy="${y}" r="15.5" fill="#aeb7c6"/><circle cx="${x}" cy="${y}" r="15.5" fill="url(#${ID})" stroke="rgba(20,24,40,.3)" stroke-width=".8"/>`;
      for(let i = 0; i < 12; i++) o += logam(-2 + 33 * i, 196); for(let i = 0; i < 11; i++) o += logam(14.5 + 33 * i, 167); o += susun(ID, A.map(a => [a[0], ...di(a, v)]), .86);
      const beri = (i, isi_, w, dy = -26) => { const [x, y] = di(A[i], v); return teks(x, y + dy, isi_, warna(w)); };
      if(n < 2) o += beri(1, 'CO', D, -18) + beri(3, 'NO', D, -18) + beri(5, 'NO', D, -18) + beri(7, 'CO', D, -18); if(n > 3) { const [x] = di(A[2], v), [, y] = di(A[2], v); o += beri(0, 'CO₂', J) + teks(x + 8, y - 26, 'N₂', warna(J)) + beri(6, 'CO₂', J); }
      s.innerHTML = o + `<text x="346" y="214" font-size="13" font-weight="700" text-anchor="end" fill="#1d2433" stroke="#dfe5ee" stroke-width="4" stroke-linejoin="round" paint-order="stroke">logam katalis</text>`; kata(KATA[n], n > 4 ? 'ok' : ''); tahap0[n] = 1; lapor(isi, {n, ...tahap0});
    }
    function putarkan(){ henti(); const awal = t.v > 96 ? 0 : t.v; henti = gerakkan((100 - awal) / 100 * 9, d => { t.v = Math.round(awal + d / 9 * 100); segar(); }); }
    segar();
  });
  misi('konverter', {putus: k => k.n === 2, kosong: k => k.n === 5});
  /* ---------- 18. 2NO + O₂ → 2NO₂: laju awalnya dihitung dengan tumpukan kubus NO × NO × O₂ ---------- */
  buat('kali', isi => {
    const AWAL = 36, ID = 'kilau-kali', z = .56, NO = [['N', -9, 0], ['O', 9, 0]], O2 = [['O', -9, 0], ['O', 9, 0]], COKELAT = '#b4591f', S = 20, OX = 280, OY = 196;
    const s = bidang(isi, 282, 'Kotak berisi molekul NO dan O₂ yang makin cokelat. Di bawahnya jam sukat dan tumpukan kubus. Satu kubus adalah laju awal. Hasilnya ada di bawah gambar.'), k = kendali(isi);
    const no = geser(k, 'NO', [1, 3, 1, 1], v => v + ' kali', ulang), o2 = geser(k, 'O₂', [1, 3, 1, 1], v => v + ' kali', ulang); deret(isi, ['Campurkan', campur, 1], ['↺', () => { no.v = o2.v = 1; ulang(); }]);
    const angka = hasil(isi, ['Waktu (detik)', 'Laju (kali)']), kata = kabar(isi); let t = 0, n = 0, jalan = false, henti = () => {}, akhir = 0;
    const f = () => no.v * no.v * o2.v, lama = () => AWAL / f(), r = acakan(41), acak = () => { const q = 2 * Math.PI * r(), v = 24 + 20 * r(); return [20 + 320 * r(), 20 + 94 * r(), v * Math.cos(q), v * Math.sin(q), 6.28 * r(), (r() - .5) * 2.4]; }, A = [...Array(12)].map(acak), B = [...Array(9)].map(acak);
    s.innerHTML = kilau(ID) + `<rect x="4" y="4" width="352" height="126" rx="12" fill="var(--surface-2)" stroke="${SAMAR}" stroke-width="1.6"/><g></g><rect x="4" y="4" width="352" height="126" rx="12" fill="${COKELAT}"/><g></g>`; const [kotak, bawah] = s.querySelectorAll('g'), kabut = s.querySelectorAll('rect')[1];
    const satu = (P, [x, y, u, v, a, p], q) => susun(ID, putar(P.map(([b, c, d]) => [b, c * z, d * z]), a + p * q, pantul(x + u * q, 18, 342), pantul(y + v * q, 18, 116)), z);
    const titik = (i, j, l) => r1(OX + (i - j) * S * .866) + ' ' + r1(OY + (i + j) * S / 2 - l * S), sisi = (P, w) => `<path d="M${P.map(p => titik(...p)).join('L')}Z" style="fill:${w}" stroke="var(--surface)" stroke-width="1.4" stroke-linejoin="round"/>`;
    const kubus = (i, j, l) => sisi([[i, j, l + 1], [i + 1, j, l + 1], [i + 1, j + 1, l + 1], [i, j + 1, l + 1]], `color-mix(in srgb, ${J} 62%, #fff)`) + sisi([[i, j + 1, l], [i + 1, j + 1, l], [i + 1, j + 1, l + 1], [i, j + 1, l + 1]], J) + sisi([[i + 1, j, l], [i + 1, j + 1, l], [i + 1, j + 1, l + 1], [i + 1, j, l + 1]], `color-mix(in srgb, ${J} 72%, #000)`);
    const gerak = q => { akhir = q; kotak.innerHTML = A.slice(0, 4 * no.v).map(m => satu(NO, m, q)).join('') + B.slice(0, 3 * o2.v).map(m => satu(O2, m, q)).join(''); };
    function segar(){
      const a = no.v, b = o2.v, T = lama(), usai = t >= T, F = f(); let o = arloji(38, 178, t) + teks(74, 175, (usai && T % .5 ? '≈ ' : '') + desimal(t, usai ? 1 : 0) + ' detik', warna('var(--ink)', 'text-anchor:start;font-size:17px')) + kecil(74, 195, 'awal: 36 detik', 'start') + `<rect x="24" y="228" width="28" height="28" rx="6" fill="var(--surface-2)"/><rect x="24" y="228" width="28" height="28" rx="6" fill="${COKELAT}" fill-opacity=".62"/>` + kecil(62, 247, 'warna contoh', 'start');
      kabut.setAttribute('fill-opacity', Math.round(62 * batas(t / T, 0, 1)) / 100);
      if(n){
        let i = 0; for(let l = 0; l < b; l++) for(let x = 0; x < a; x++) for(let y = 0; y < a; y++) if(i++ < n) o += kubus(x, y, l);
        const xk = OX - a * S * .866, y1 = OY + a * S * .75 + 21, dx = a * S * .433 + 20; o += kecil(xk - 7, OY + a * S / 2 - b * S / 2 + 5, `O₂ ×${b}`, 'end', D) + kecil(OX - dx, y1, `NO ×${a}`, 'middle', D) + kecil(OX + dx, y1, `NO ×${a}`, 'middle', D);
      } else o += [[[0, 0, 0], [0, 1, 0], [1, 1, 0], [1, 0, 0]], [[0, 1, 1], [1, 1, 1], [1, 0, 1], [0, 0, 1]]].map(P => `<path d="M${P.map(p => titik(...p)).join('L')}Z" fill="none" stroke="${SAMAR}" stroke-width="1.4" stroke-dasharray="3 4"/>`).join('') + `<path d="M${titik(0, 1, 0)}L${titik(0, 1, 1)}M${titik(1, 1, 0)}L${titik(1, 1, 1)}M${titik(1, 0, 0)}L${titik(1, 0, 1)}" stroke="${SAMAR}" stroke-width="1.4" stroke-dasharray="3 4"/>` + kecil(OX, OY + 44, '1 kubus = laju awal');
      bawah.innerHTML = o; angka(usai ? (T % .5 ? '≈ ' : '') + desimal(T, 1) : t ? '…' : '?', n ? F : t ? '…' : '?');
      if(!t) kata('NO dan O₂ tidak berwarna. Hasilnya, NO₂, berwarna cokelat. Tekan <b>Campurkan</b>.'); else if(!usai) kata('Tunggu sampai gasnya secokelat warna contoh.');
      else if(F === 1) kata('Perlu 36 detik. Ini laju awal, <b>satu kubus</b>. Sekarang ubah konsentrasinya.', 'ok'); else if(b === 1) kata(`Hanya NO yang dibuat ${a} kali, tetapi lajunya ${a} × ${a}, yaitu <b>${F} kali</b>.`, 'ok');
      else if(a === 1) kata(`Hanya O₂ yang dibuat ${b} kali, dan lajunya juga <b>${b} kali</b>.`, 'ok'); else kata(`Laju ${a} × ${a} × ${b}, yaitu <b>${F} kali</b>. Pengaruh NO dihitung dua kali, O₂ satu kali.`, 'ok');
    }
    function ulang(){ henti(); jalan = false; t = n = 0; segar(); gerak(akhir); }
    function campur(){ if(jalan) return; ulang(); jalan = true; const T = lama(), L = Math.max(.7, T / 6); henti = gerakkan(L, q => { t = Math.max(.01, Math.min(T - 1e-6, q / L * T)); segar(); }, () => { t = T; henti = gerakkan(.7, q => { n = Math.max(1, Math.round(q / .7 * f())); segar(); }, () => { n = f(); jalan = false; segar(); lapor(isi, {a: no.v, b: o2.v}); }); }); }
    segar(); gerak(0); hidup(s, gerak);
  });
  misi('kali', {no: k => k.a === 2 && k.b === 1, oksigen: k => k.a === 1 && k.b === 2, duabelas: k => k.a === 2 && k.b === 3});
  /* ---------- 19. tiga reaksi, tiga bentuk grafik: orde 0 di kawat yang penuh, orde 1 pecah sendiri, orde 2 harus bertumbukan ---------- */
  buat('bentuk', isi => {
    const ID = 'kilau-bentuk', L = 3, KURSI = 5, R = [
      {n: 'NH₃', P: [['H', 0, 15], ['H', 13, -7.5], ['H', -13, -7.5], ['N', 0, 0]], z: .5, r: () => KURSI, awal: 'Amonia terurai di permukaan <b>kawat tungsten</b> yang panas. Pilih konsentrasinya, lalu tekan <b>Ukur laju</b>.', usai: 'Grafiknya <b>mendatar</b>: orde 0. Kawatnya sudah penuh, jadi amonia tambahan harus menunggu.'},
      {n: 'N₂O₅', P: [['O', -25, -5], ['O', -17, 19], ['O', 25, -5], ['O', 17, 19], ['N', -14, 5], ['N', 14, 5], ['O', 0, -3]], z: .42, r: c => 3 * c, awal: 'Setiap molekul N₂O₅ <b>pecah sendiri</b>. Pilih konsentrasinya, lalu tekan <b>Ukur laju</b>.', usai: 'Grafiknya <b>lurus miring</b>: orde 1. Molekulnya 2 kali, yang pecah juga 2 kali.'},
      {n: 'NO₂', P: [['O', 11.1, 11.5], ['O', -16, 0], ['N', 0, 0]], z: .5, r: c => c * c, awal: 'Dua molekul NO₂ harus <b>bertumbukan</b> dulu. Pilih konsentrasinya, lalu tekan <b>Ukur laju</b>.', usai: 'Grafiknya <b>melengkung naik</b>: orde 2. Konsentrasinya 2 kali, lajunya 4 kali.'}];
    const s = bidang(isi, 322, 'Di atas: kotak berisi molekul pereaksi. Lingkaran jingga menandai molekul yang bereaksi. Di bawah: grafik laju terhadap konsentrasi dari pengukuranmu.'), g = grafik(40, 162, 304, 118, [0, .45, [.1, .2, .3, .4]], [0, 17, [0, 4, 8, 12, 16]], 'konsentrasi (M)', 'laju (reaksi per detik)', v => tulis(v, 1));
    let j = 0, p = -1, jalan = false, henti = () => {}, D0 = [{}, {}, {}], akhir = 0; const tandai = segmen(isi, 'Reaksi', R.map(x => x.n), i => { j = i; batal(); }), k = kendali(isi), c = geser(k, 'Konsentrasi', [1, 4, 1, 1], v => tulis(v * .1, 1) + ' M', batal);
    deret(isi, ['Ukur laju', ukur, 1], ['↺', () => { D0 = [{}, {}, {}]; batal(); }]); const angka = hasil(isi, ['Reaksi per detik', 'Orde']), kata = kabar(isi), r = acakan(19), M = [...Array(32)].map((_, i) => { const q = 2 * Math.PI * r(), v = 22 + 18 * r(); return [18 + 324 * ((i * 7 % 32) + r()) / 32, 18 + 84 * r(), v * Math.cos(q), v * Math.sin(q), 6.28 * r(), (r() - .5) * 2.2]; });
    s.innerHTML = kilau(ID) + `<rect x="4" y="4" width="352" height="116" rx="12" fill="var(--surface-2)" stroke="${SAMAR}" stroke-width="1.6"/><g></g>` + g.o + '<g></g>'; const [kotak, titik] = s.querySelectorAll('g'), saat = i => (i + .6) / (R[j].r(c.v) + .4) * L, terjadi = () => p < 0 ? 0 : [...Array(R[j].r(c.v))].filter((_, i) => saat(i) <= p).length;
    const cincin = (x, y, u) => u >= 0 && u < .45 ? `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r1(10 + 30 * u)}" fill="${J}" fill-opacity=".32" stroke="${J}" stroke-width="3.6" opacity="${r1(Math.min(1, 1.5 - 3.2 * u))}"/>` : '';
    function gerak(q){
      akhir = q; const x = R[j], bawah = j ? 108 : 74, di = i => { const [a, b, u, v, s0, w] = M[i]; return [pantul(a + u * q, 18, 342), pantul(b + v * q, 17, bawah), s0 + w * q]; }, satu = (X, Y, a) => susun(ID, putar(x.P.map(([b, u, v]) => [b, u * x.z, v * x.z]), a, X, Y), x.z); let o = '', atas = '';
      if(!j){
        o += `<rect x="10" y="101" width="340" height="13" rx="6.5" fill="#c9552b"/><rect x="10" y="103" width="340" height="4" rx="2" fill="#ffb27a" opacity=".85"/>`; for(let i = 0; i < 8 * c.v - KURSI; i++) o += satu(...di(i));
        for(let i = 0; i < KURSI; i++){ const X = 48 + 66 * i, u = p < 0 ? -1 : p - saat(i), jatuh = u > .1 && u < .5 ? 1 - (u - .1) / .4 : 0; o += satu(X, 92 - 34 * jatuh, 0); atas += cincin(X, 92, u); }
      } else if(j === 1){ const n = 6 * c.v; for(let i = 0; i < n; i++) o += satu(...di(i)); if(p >= 0) for(let i = 0; i < x.r(c.v); i++){ const [X, Y] = di(i * 5 % n); atas += cincin(X, Y, p - saat(i)); } }
      else {
        const n = 6 * c.v, T = [...Array(n)].map((_, i) => di(i)); if(p >= 0) for(let i = 0; i < x.r(c.v); i++){ const u = p - saat(i), w = Math.max(0, 1 - Math.abs(u) / .42), a = 2 * i % n, b = (2 * i + 1) % n; if(w > 0){ const X = (T[a][0] + T[b][0]) / 2, Y = (T[a][1] + T[b][1]) / 2, h = w * w * (3 - 2 * w); T[a] = [T[a][0] + (X - 9 - T[a][0]) * h, T[a][1] + (Y - T[a][1]) * h, T[a][2]]; T[b] = [T[b][0] + (X + 9 - T[b][0]) * h, T[b][1] + (Y - T[b][1]) * h, T[b][2]]; atas += cincin(X, Y, u); } }
        o += T.map(t => satu(...t)).join('');
      }
      kotak.innerHTML = o + atas;
    }
    function segar(){
      let o = ''; [0, 1, 2].filter(i => i !== j).concat(j).forEach(i => {
        const K = Object.keys(D0[i]).map(Number), jadi = K.length > 2, a = i === j ? '' : 'opacity=".38"', f = v => R[i].r(v * 10); if(jadi) o += jalur(g, [...Array(41)].map((_, h) => (i ? 0 : .06) + (.43 - (i ? 0 : .06)) * h / 40).filter(v => f(v) <= 17).map(v => [v, f(v)]), D, a);
        o += `<g ${a}>` + K.map(v => bulat(g.X(v * .1), g.Y(D0[i][v]), J, 6)).join('') + (jadi ? teks(g.X([.4, .4, .335][i]), g.Y([5, 12, 14.6][i]) + [21, 24, 0][i], 'orde ' + i, warna(D)) : '') + '</g>';
      });
      titik.innerHTML = o; const n = Object.keys(D0[j]).length, v = D0[j][c.v]; angka(jalan ? terjadi() : v ?? '?', n > 2 ? j : '?');
      if(jalan) kata(`Menghitung: <b>${terjadi()}</b> reaksi. Lingkaran jingga menandai setiap reaksi.`); else if(!n) kata(R[j].awal); else if(n > 2) kata(R[j].usai, 'ok'); else if(v == null) kata('Tekan <b>Ukur laju</b> untuk konsentrasi ini.'); else kata(`Lajunya ${v} reaksi per detik. Ukur juga di konsentrasi lain, sampai ada tiga titik.`, 'ok');
    }
    function batal(){ henti(); jalan = false; p = -1; segar(); gerak(akhir); }
    function ukur(){ if(jalan) return; jalan = true; p = 0; henti = gerakkan(L + .5, q => { p = q; segar(); }, () => { jalan = false; p = -1; D0[j][c.v] = R[j].r(c.v); segar(); const n = Object.keys(D0[j]).length; lapor(isi, {datar: j === 0 && n > 2, lurus: j === 1 && n > 2, lengkung: j === 2 && n > 2}); }); }
    tandai(0); segar(); gerak(0); hidup(s, gerak);
  });
  misi('bentuk', {datar: k => k.datar, lurus: k => k.lurus, lengkung: k => k.lengkung});
  /* ---------- 20. membandingkan dua percobaan 2NO + 2H₂. Lajunya dari r = 250[NO]²[H₂] ---------- */
  buat('banding', isi => {
    const P = [[.02, .03, .003], [.02, .06, .006], [.04, .03, .012], [.06, .06, .054]], N = ['NO', 'H₂'], ORDE = [2, 1], PK = '⁰¹²³', KOTAK = 11.6; let pilih = [], x = null; const dapat = [null, null];
    const kolom = 'display:grid;grid-template-columns:24px 1fr 1fr 1fr;gap:4px;align-items:center;text-align:center;font-variant-numeric:tabular-nums;';
    isi.appendChild(el(`<div style="${kolom}font-size:13.5px;font-weight:600;color:var(--muted);padding:0 10px 5px"><span></span><span>[NO] (M)</span><span>[H₂] (M)</span><span>laju (M/s)</span></div>`));
    const B = P.map((p, i) => { const e = el(`<button type="button" style="${kolom}width:100%;padding:7px 8px;margin-bottom:6px;border-radius:12px;border:2.5px solid var(--line);background:var(--surface);font-size:15px;font-weight:700;color:inherit" aria-label="Percobaan ${i + 1}: NO ${tulis(p[0], 2)} M, hidrogen ${tulis(p[1], 2)} M, laju ${tulis(p[2], 3)} M per detik"><span style="color:var(--muted)">${i + 1}</span>${p.map((v, h) => `<span style="border-radius:7px;padding:3px 0">${tulis(v, h > 1 ? 3 : 2)}</span>`).join('')}</button>`); isi.appendChild(e); e.onclick = () => { pilih = pilih.includes(i) ? pilih.filter(z => z !== i) : [...pilih, i].slice(-2); x = null; tandai(null); segar(); }; return e; });
    const s = bidang(isi, 124, 'Persamaan laju yang pangkatnya sedang dicari. Di bawahnya dua deret kotak: laju dari percobaan, dan laju menurut orde yang dicoba.'); label(isi, 'Coba ordenya'); const tandai = segmen(isi, 'Orde', ['0', '1', '2', '3'], i => { x = i; segar(); }), T = [...isi.querySelector('.segmen').children], kata = kabar(isi);
    const kali = f => Math.abs(f - 1) < 1e-6 ? 'tetap' : desimal(f, 1) + ' kali', deretan = (y, n, w) => [...Array(Math.round(n))].map((_, i) => `<rect x="${r1(8 + KOTAK * i)}" y="${y}" width="10" height="13" rx="2.4" fill="${w}"/>`).join('');
    function segar(){
      const [a, b] = pilih.length < 2 ? [] : [...pilih].sort((p, q) => P[p][2] - P[q][2]), f = a == null ? [] : [0, 1, 2].map(h => P[b][h] / P[a][h]), beda = f.length ? [0, 1].filter(h => Math.abs(f[h] - 1) > 1e-6) : [], h = beda.length === 1 ? beda[0] : null, cocok = h != null && x === ORDE[h]; if(cocok) dapat[h] = x;
      B.forEach((e, i) => { const p = pilih.includes(i); e.setAttribute('aria-pressed', p); e.style.borderColor = p ? h == null && f.length ? 'var(--bad)' : D : 'var(--line)'; [...e.children].slice(1, 3).forEach((z, k) => { z.style.background = p && beda.includes(k) ? 'color-mix(in srgb, var(--w-j) 28%, transparent)' : ''; }); }); T.forEach(z => { z.disabled = h == null; z.style.opacity = h == null ? .4 : ''; });
      const pangkat = (k, huruf) => `[${N[k]}]<tspan dy="-7" font-size="14" fill="${dapat[k] == null ? U : 'var(--ok)'}">${dapat[k] ?? huruf}</tspan><tspan dy="7">\u200a</tspan>`; let o = `<text x="180" y="22" font-size="19" font-weight="700" text-anchor="middle" fill="var(--ink)">r = k${pangkat(0, 'x')}${pangkat(1, 'y')}</text>`;
      if(h != null) o += teks(8, 50, `laju dari percobaan: ${kali(f[2])}`, warna(J, 'text-anchor:start')) + deretan(56, f[2], J) + (x == null ? teks(8, 98, 'pilih orde yang kotaknya sama banyak', warna(SAMAR, 'text-anchor:start;font-weight:600')) : teks(8, 98, `kalau ordenya ${x}: ${desimal(f[h])}${PK[x]} = ${desimal(f[h] ** x)} kali`, warna(D, 'text-anchor:start')) + deretan(104, f[h] ** x, D));
      else o += kecil(180, 78, f.length ? 'pengaruh NO dan H₂ tercampur' : 'pilih dua percobaan di tabel', 'middle', f.length ? 'var(--bad)' : SAMAR); s.innerHTML = o;
      const usai = dapat[0] != null && dapat[1] != null;
      if(!f.length) kata(usai ? 'Persamaan lajunya sudah lengkap: <b>r = k[NO]²[H₂]</b>.' : 'Pilih dua percobaan yang hanya <b>satu</b> konsentrasinya berbeda.', usai ? 'ok' : ''); else if(h == null) kata('NO dan H₂ sama-sama berubah. Penyebab perubahan lajunya tidak jelas. Ganti salah satu percobaannya.', 'no');
      else if(x == null) kata(`Hanya <b>${N[h]}</b> yang berubah, menjadi ${kali(f[h])}. Lajunya menjadi ${kali(f[2])}. Orde berapa yang cocok?`);
      else if(!cocok) kata(`Dengan orde ${x}, lajunya ${x ? 'menjadi ' + kali(f[h] ** x) : 'tetap'}. Percobaannya ${kali(f[2])}. Coba orde lain.`, 'no'); else kata(`Cocok. ${desimal(f[h])}${PK[x]} = ${desimal(f[2])}, jadi orde ${N[h]} adalah <b>${x}</b>.${usai ? ' Persamaannya <b>r = k[NO]²[H₂]</b>.' : ''}`, 'ok');
      lapor(isi, {h, no: dapat[0] != null, hidrogen: dapat[1] != null});
    }
    segar();
  });
  misi('banding', {pasangan: k => k.h === 0, no: k => k.no, hidrogen: k => k.hidrogen});
  /* ---------- 21. k penguraian H₂O₂ di empat suhu. Data Evonik: susut kurang dari 1% per tahun, dan 2,2 kali tiap 10 °C ---------- */
  buat('kunci', isi => {
    const SUHU = [20, 30, 40, 50], K0 = [.01, .022, .048, .106], t3 = v => tulis(+v.toFixed(3), 3), COKELAT = '#8f4d1c';
    const s = bidang(isi, 236, 'Di kiri: botol cokelat berisi molekul H₂O₂ yang terurai satu per satu. Di kanan: grafik laju terhadap konsentrasi. Setiap suhu punya garis sendiri, dan kemiringannya adalah k.'), g = grafik(136, 30, 178, 160, [0, 10.4, [0, 2, 4, 6, 8, 10]], [0, 1.1, [0, .2, .4, .6, .8, 1]], 'konsentrasi (M)', '', v => desimal(v), v => v ? tulis(v, 1) : '0');
    const k = kendali(isi), c = geser(k, 'H₂O₂', [1, 10, 1, 4], v => v + ' M', segar), t = geser(k, 'Suhu', [0, 3, 1, 0], i => SUHU[i] + ' °C', segar); deret(isi, ['Ukur laju', ukur, 1], ['↺', () => { D0 = [{}, {}, {}, {}]; segar(); }]); const angka = hasil(isi, ['Laju (M/tahun)', 'k (per tahun)']), kata = kabar(isi); let D0 = [{}, {}, {}, {}];
    s.innerHTML = '<g></g>' + g.o + kecil(98, 17, 'laju (M per tahun)', 'start') + '<g></g>'; const [botol, titik] = s.querySelectorAll('g'), r = acakan(23), sebar = (i, b) => { let f = 1, v = 0; for(i++; i; i = Math.floor(i / b)){ f /= b; v += f * (i % b); } return v; }, M = [...Array(30)].map((_, i) => [17 + 56 * sebar(i, 2), 98 + 106 * sebar(i, 3), 6.28 * r(), 3 + 2 * r()]);
    const BENTUK = 'M34 44H56V62C56 74 82 76 82 92V204A9 9 0 0 1 73 213H17A9 9 0 0 1 8 204V92C8 76 34 74 34 62Z';
    function gerak(q){
      const n = 3 * c.v, a = K0[t.v] * c.v, tiap = 1.15 / Math.max(a, .04), ke = Math.floor(q / Math.max(.32, tiap * .3)), u = q / Math.max(.32, tiap * .3) - ke, pilih = ke * 7 % n; let o = `<path d="${BENTUK}" fill="${COKELAT}" fill-opacity=".3"/><rect x="30" y="28" width="30" height="17" rx="4" fill="var(--ink)" opacity=".75"/>`;
      for(let i = 0; i < n; i++){ const [x, y, f, v] = M[i], X = x + 2.4 * Math.sin(q * v * .6 + f), Y = y + 2.4 * Math.cos(q * v * .5 + f); o += i === pilih && u < .75 ? `<circle cx="${r1(X)}" cy="${r1(Y)}" r="${r1(5 + 8 * u)}" fill="${J}" opacity="${r1(1 - u)}"/>` : `<circle cx="${r1(X)}" cy="${r1(Y)}" r="4.6" fill="${D}" stroke="var(--surface)" stroke-width="1.2"/>`; }
      botol.innerHTML = o + `<path d="${BENTUK}" fill="none" stroke="${COKELAT}" stroke-width="2.6" stroke-linejoin="round"/><path d="M17 100V170" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".45"/>`;
    }
    function segar(){
      const i = t.v, x = c.v, ada = D0[i][x], n = Object.keys(D0[i]).length; let o = '';
      [0, 1, 2, 3].filter(z => z !== i).concat(i).forEach(z => { const P = Object.keys(D0[z]).map(Number), a = z === i ? '' : 'opacity=".45"'; if(!P.length) return; o += `<g ${a}>` + (P.length > 1 ? `<path d="M${g.X(0)} ${g.Y(0)}L${g.X(10.3)} ${g.Y(K0[z] * 10.3)}" stroke="${D}" stroke-width="3.2" stroke-linecap="round"/>` + kecil(g.X(10.3) + 6, g.Y(K0[z] * 10.3) + 5, SUHU[z] + '°', 'start', 'var(--ink)') : '') + P.map(v => bulat(g.X(v), g.Y(D0[z][v]), J, 5.5)).join('') + '</g>'; });
      titik.innerHTML = o; angka(ada == null ? '?' : t3(ada), ada == null ? '?' : t3(K0[i])); const lain = [0, 1, 2, 3].filter(z => z !== i && Object.keys(D0[z]).length);
      if(ada == null) kata(n || lain.length ? 'Tekan <b>Ukur laju</b> untuk keadaan ini.' : 'Hidrogen peroksida di botol terurai pelan-pelan. Tekan <b>Ukur laju</b>.'); else if(n === 1 && !lain.length) kata(`k = laju : konsentrasi, yaitu ${t3(ada)} : ${x} = <b>${t3(K0[i])}</b> per tahun. Ubah konsentrasinya, lalu ukur lagi.`, 'ok');
      else if(!lain.length) kata(`Lajunya berubah, tetapi <b>k tetap</b> ${t3(K0[i])} per tahun. Sekarang ubah suhunya.`, 'ok'); else kata(`Pada ${SUHU[i]} °C, k = <b>${t3(K0[i])}</b> per tahun. ${n > 1 ? 'Di satu suhu k tetap, berapa pun konsentrasinya.' : 'Suhu mengubah k.'}`, 'ok');
      lapor(isi, {n: Math.max(...D0.map(d => Object.keys(d).length)), suhu: D0.filter(d => Object.keys(d).length).length, panas: Object.keys(D0[3]).length});
    }
    function ukur(){ D0[t.v][c.v] = K0[t.v] * c.v; segar(); }
    segar(); gerak(0); hidup(s, gerak);
  });
  misi('kunci', {tetap: k => k.n > 1, suhu: k => k.suhu > 1, besar: k => k.panas});

  /* ---------- 22. satuan k: mencoret M di atas dan di bawah ---------- */
  buat('satuan', isi => {
    const s = bidang(isi, 142, 'Satuan k ditulis sebagai pecahan. Di atas ada satu M dari satuan laju. Di bawah ada s, dan satu M untuk setiap orde.'), HASIL = ['M·s⁻¹', 's⁻¹', 'M⁻¹·s⁻¹', 'M⁻²·s⁻¹']; let n = 1, u = 0, henti = () => {}, dapat = {};
    label(isi, 'Orde total'); const tandai = segmen(isi, 'Orde total', ['0', '1', '2', '3'], i => { n = i; henti(); u = 0; segar(); }); deret(isi, ['Coret M yang sama', coret, 1]); const kata = kabar(isi);
    const petak = (x, y, t, w, pudar = 0) => `<g opacity="${r1(1 - .62 * pudar)}"><rect x="${r1(x - 17)}" y="${y - 17}" width="34" height="34" rx="9" fill="${w}"/><text x="${r1(x)}" y="${y + 6.5}" font-size="18" font-weight="700" text-anchor="middle" fill="var(--surface)">${t}</text></g>` + (pudar ? `<path d="M${r1(x - 21)} ${y + 21}L${r1(x - 21 + 42 * pudar)} ${r1(y + 21 - 42 * pudar)}" stroke="var(--bad)" stroke-width="4.5" stroke-linecap="round"/>` : '');
    function segar(){
      const usai = u >= 1, L = 42 * (n + 1), x0 = 132 - L / 2 + 21, w = n ? u : 0; let o = teks(22, 77, 'k =', 'style="font-size:19px"') + `<path d="M${132 - Math.max(L, 60) / 2} 71H${132 + Math.max(L, 60) / 2}" stroke="var(--ink)" stroke-width="2.6"/>` + petak(132, 44, 'M', D, w) + petak(x0, 99, 's', U); for(let i = 0; i < n; i++) o += petak(x0 + 42 * (i + 1), 99, 'M', D, i ? 0 : w);
      o += usai ? teks(238, 77, '=', 'style="font-size:19px"') + teks(304, 78, HASIL[n], warna('var(--ok)', 'font-size:21px')) : kecil(132, 18, 'dari satuan laju') + kecil(132, 135, n ? (n > 1 ? `s, dan M sebanyak ${n}` : 's, dan satu M') : 'hanya s'); s.innerHTML = o; if(usai) dapat[n] = 1;
      const b = `<b>${HASIL[n]}</b>`; if(!usai) kata(n ? `Satuan laju M/s dibagi M sebanyak ${n}. Coret M di atas dengan M di bawah.` : 'Pada orde 0, r = k. Adakah M di bawah yang bisa dicoret?'); else kata([`Tidak ada M di bawah. Satuannya ${b}, sama dengan satuan laju.`, `Semua M habis. Satuannya ${b}, dibaca per detik.`, `Tersisa satu M di bawah, jadi ditulis M⁻¹. Satuannya ${b}.`, `Tersisa dua M di bawah, jadi ditulis M⁻². Satuannya ${b}.`][n], 'ok'); lapor(isi, {...dapat});
    }
    function coret(){ henti(); henti = gerakkan(.7, d => { u = Math.min(1, d / .7); segar(); }, () => { u = 1; segar(); }); }
    tandai(1); segar();
  });
  misi('satuan', {satu: k => k[1], dua: k => k[2], tiga: k => k[3]});

  /* ---------- 23. dapur roti: tiga tahap berurutan, hasilnya mengikuti tahap yang paling lambat ---------- */
  buat('antre', isi => {
    const s = bidang(isi, 172, 'Dapur roti dari kiri ke kanan: mikser, adonan yang antre, oven, roti yang antre dibungkus, meja bungkus, dan roti yang jadi. Jumlah tiap tumpukan tertulis di atasnya.'), k = kendali(isi), NAMA = ['mikser', 'oven', 'pembungkus'], ALAS = 140, X = [33, 148, 263];
    const G = [['Mikser', 30], ['Oven', 20], ['Pembungkus', 40]].map(([n, v]) => geser(k, n, [10, 60, 10, v], v => v + ' per jam', ulang)); deret(isi, ['Jalankan 1 jam', mulai, 1]); const angka = hasil(isi, ['Roti jadi per jam', 'Masih antre']), kata = kabar(isi); let t = 0, jalan = false, henti = () => {};
    const roti = (x, y, w, pita) => `<ellipse cx="${r1(x)}" cy="${r1(y)}" rx="5" ry="3.7" fill="${w}" stroke="rgba(70,40,10,.6)" stroke-width=".9"/>` + (pita ? `<rect x="${r1(x - 1.6)}" y="${r1(y - 3.6)}" width="3.2" height="7.2" fill="#2f62d9"/>` : '');
    const tumpuk = (x, n, w, pita) => [...Array(n)].map((_, i) => roti(x - 22 + 11 * (i % 5), ALAS - 5 - 8.4 * Math.floor(i / 5), w, pita)).join('') + teks(x, ALAS - 12 - 8.4 * Math.ceil(n / 5), n);
    function lukis(){
      const [a, b, c] = G.map(g => g.v), L = Math.min(a, b, c), ab = Math.min(a, b), n = v => Math.round(v * t), usai = t >= 1, putar_ = jalan ? t * 60 : 0, ADON = '#f2e2bd', MATANG = '#c98338'; let o = `<path d="M6 ${ALAS + 4}H354" stroke="var(--line)" stroke-width="8" stroke-linecap="round"/><path d="M10 ${ALAS + 4}H350" stroke="${SAMAR}" stroke-width="2.4" stroke-dasharray="7 11" stroke-dashoffset="${r1(-t * 360)}"/>`;
      // mikser, oven, dan kantong; yang paling lambat diberi bingkai setelah dijalankan
      o += `<rect x="12" y="${ALAS - 7}" width="44" height="7" rx="3" fill="#cf4a36"/><rect x="12" y="${ALAS - 44}" width="11" height="40" rx="4" fill="#cf4a36"/><path d="M41 ${ALAS - 38}V${ALAS - 22}" stroke="#8d96a5" stroke-width="2.4"/><ellipse cx="41" cy="${ALAS - 25}" rx="${r1(1.4 + 4 * Math.abs(Math.cos(putar_)))}" ry="7" fill="none" stroke="#8d96a5" stroke-width="1.8"/><ellipse cx="41" cy="${ALAS - 24}" rx="12" ry="4" fill="${ADON}"/><path d="M28 ${ALAS - 24}H54Q53 ${ALAS - 8} 46 ${ALAS - 7}H36Q29 ${ALAS - 8} 28 ${ALAS - 24}Z" fill="#c3cad5" stroke="#8d96a5"/><rect x="12" y="${ALAS - 50}" width="44" height="15" rx="7.5" fill="#cf4a36"/>`;
      o += `<rect x="125" y="${ALAS - 50}" width="46" height="50" rx="5" fill="#e6eaee" stroke="#8d96a5"/>${[137, 148, 159].map(x => `<circle cx="${x}" cy="${ALAS - 42}" r="2.8" fill="#8d96a5"/>`).join('')}<rect x="130" y="${ALAS - 34}" width="36" height="28" rx="3" fill="#2a2d35"/><rect x="133" y="${ALAS - 31}" width="30" height="22" rx="2" fill="#ffae55" opacity="${r1(.55 + (jalan ? .25 * Math.abs(Math.sin(t * 20)) : 0))}"/>` + [[141, 22], [155, 22], [141, 12], [155, 12]].map(([x, y]) => roti(x, ALAS - y, MATANG)).join('');
      o += `<ellipse cx="263" cy="${ALAS - 38}" rx="14" ry="9" fill="${MATANG}" stroke="rgba(70,40,10,.6)"/><path d="M244 ${ALAS}V${ALAS - 37}l4.75 4 4.75 -4 4.75 4 4.75 -4 4.75 4 4.75 -4 4.75 4 4.75 -4V${ALAS}Z" fill="#d9b384" stroke="#a9824f"/><rect x="254" y="${ALAS - 24}" width="18" height="12" rx="2" fill="#2f62d9"/>`;
      [a, b, c].forEach((v, i) => { const kena = usai && v === L; if(kena) o += `<rect x="${X[i] - 28}" y="${ALAS - 56}" width="56" height="62" rx="9" fill="none" stroke="${U}" stroke-width="2.6"/>`; o += kecil(X[i], ALAS - 62, v + '/jam', 'middle', kena ? U : SAMAR); });
      s.innerHTML = o + tumpuk(90.5, n(a) - n(ab), ADON) + tumpuk(205.5, n(ab) - n(L), MATANG) + tumpuk(322.5, n(L), MATANG, 1) + ['mikser', 'antre', 'oven', 'antre', 'bungkus', 'jadi'].map((w, i) => kecil([33, 90.5, 148, 205.5, 263, 322.5][i], ALAS + 26, w)).join(''); angka(t ? n(L) : '?', t ? n(a) - n(L) : '?');
    }
    function segar(){
      lukis(); const V = G.map(g => g.v), L = Math.min(...V), lambat = NAMA.filter((_, i) => V[i] === L), sisa = V[0] - L;
      if(t < 1){ kata(jalan ? 'Dapurnya sedang bekerja …' : 'Atur kecepatan tiap alat, lalu tekan <b>Jalankan 1 jam</b>.'); return; }
      kata(`${L} roti jadi. Yang menentukan <b>${lambat.length > 2 ? 'ketiganya' : lambat.join(' dan ')}</b>, karena ${lambat.length > 1 ? 'sama lambatnya' : 'paling lambat'}. ` + (sisa ? `${sisa} masih antre.` : 'Tidak ada yang antre.'), 'ok'); lapor(isi, {jadi: L, a: V[0], b: V[1], c: V[2]});
    }
    function ulang(){ henti(); t = 0; jalan = false; segar(); }
    function mulai(){ if(jalan) return; ulang(); jalan = true; segar(); henti = gerakkan(3, d => { t = Math.min(1, d / 3); lukis(); }, () => { t = 1; jalan = false; segar(); }); }
    segar();
  });
  misi('antre', {aduk: k => k.a > 30 && k.b === 20 && k.c === 40, empat: k => k.jadi === 40, lain: k => k.a < k.b && k.a < k.c});

  /* ---------- 24. NO₂ + CO dalam dua tahap di bawah 225 °C: satu atom O dioper dua kali. Waktu 90 dan 0,01 detik angka contoh ---------- */
  buat('estafet', isi => {
    const s = bidang(isi, 228, 'Dua tahap reaksi NO₂ dan CO. Tahap 1: dua molekul NO₂ bertumbukan, satu atom O pindah, terbentuk NO₃ dan NO. Tahap 2: NO₃ memberikan satu atom O kepada CO, terbentuk NO₂ dan CO₂. Di bawahnya batang waktu kedua tahap.'), k = kendali(isi), ID = 'kilau-estafet', Y = 102, XK = 108, RAD = Math.PI / 180;
    const no2 = geser(k, 'NO₂', [1, 3, 1, 1], v => v + ' kali', ulang), co = geser(k, 'CO', [1, 3, 1, 1], v => v + ' kali', ulang); deret(isi, ['Jalankan', mulai, 1]); const angka = hasil(isi, ['Waktu (detik)', 'Laju (kali)']), kata = kabar(isi); let t = 0, jalan = false, usai = false, henti = () => {};
    const T1 = () => 90 / no2.v ** 2, T2 = () => .01 / co.v, pantul = () => [3, 1, 0][no2.v - 1], KENA = () => .8 + 1.1 * pantul(), AMBIL = () => KENA() + 1.5, AKHIR = () => AMBIL() + 1, halus = u => { u = batas(u, 0, 1); return u * u * (3 - 2 * u); }, antar = (a, b, u) => a + (b - a) * halus(u);
    const sudut = (x, y, r, q) => [x + r * Math.cos(q * RAD), y + r * Math.sin(q * RAD)];
    function lukis(){
      const tc = KENA(), ta = AMBIL(), jadi3 = halus((t - tc) / .25) * (1 - halus((t - ta) / .3)), q = 113 + 7 * jadi3, lewat = t >= tc, lepas = t >= ta; let o = kilau(ID), xr = 144, yr = Y, putar_ = 0;
      // molekul NO₂ kanan: datang, memantul beberapa kali, lalu tumbukan yang terakhir berhasil
      if(t < tc){ const i = Math.floor((t - .8) / 1.1); if(t < .8){ xr = antar(236, pantul() ? 152 : 144, t / .8); putar_ = pantul() * 70; } else { const u = (t - .8) / 1.1 - i; xr = 152 + 62 * 4 * u * (1 - u) - (i === pantul() - 1 ? 8 * u : 0); putar_ = (pantul() - i - u) * 70; } } else { xr = antar(144, 296, (t - tc) / 1); yr = antar(Y, Y - 20, (t - tc) / 1); }
      const P = [['O', ...sudut(XK, Y, 16, q)], ['O', ...sudut(XK, Y, 16, -q)], ['N', XK, Y]], R = [['O', ...sudut(xr, yr, 16, 46 + putar_ + (lewat ? 314 * halus((t - tc) / 1) : 0))], ['N', xr, yr]]; if(!lewat) R.unshift(['O', ...sudut(xr, yr, 16, 180 + putar_)]);
      const xc = t < ta ? antar(304, 140, (t - tc - .7) / .8) : antar(140, 290, (t - ta) / .9), yc = t < ta ? antar(Y + 30, Y, (t - tc - .7) / .8) : antar(Y, Y + 30, (t - ta) / .9), C = [['O', xc + 17, yc], ['C', xc, yc]]; if(lepas) C.unshift(['O', xc - 17, yc]); else if(lewat) P.unshift(['O', XK + 16, Y]);
      for(const [T, w] of [[tc, U], [ta, H]]) if(t >= T && t < T + .45) o += `<circle cx="126" cy="${Y}" r="${r1(20 + 60 * (t - T))}" fill="none" stroke="${w}" stroke-width="3" opacity="${r1(1 - (t - T) / .5)}"/>`;
      o += susun(ID, C) + susun(ID, R) + susun(ID, P) + teks(XK - 2, Y - 29, lewat && !lepas ? 'NO₃' : 'NO₂', warna(lewat && !lepas ? 'var(--ink)' : lepas ? J : D)) + teks(xr + 2, yr - 27, lewat ? 'NO' : 'NO₂', warna(lewat ? J : D)) + teks(xc + (lepas ? 0 : 8), yc + 32, lepas ? 'CO₂' : 'CO', warna(lepas ? J : D));
      if(lewat && !lepas) o += kecil(XK - 2, Y + 42, 'zat antara', 'middle', 'var(--ink)');
      // persediaan di baris atas
      o += kecil(14, 27, 'NO₂', 'start', D) + kecil(226, 27, 'CO', 'start', D); for(let i = 0; i < 2 * no2.v; i++) o += susun(ID, [['O', 62 + 27 * i - 6.5, 25.5], ['O', 62 + 27 * i + 6.5, 25.5], ['N', 62 + 27 * i, 20]], .46); for(let i = 0; i < co.v; i++) o += susun(ID, [['O', 262 + 30 * i + 4, 22], ['C', 262 + 30 * i - 4, 22]], .46);
      // batang waktu: 200 satuan = 90 detik
      const f1 = batas(t / tc, 0, 1), f2 = batas((t - ta) / .2, 0, 1); o += `<rect x="66" y="170" width="200" height="16" rx="4" fill="none" stroke="${SAMAR}" stroke-dasharray="3 4" opacity=".7"/>` + (f1 ? `<rect x="66" y="170" width="${r1(200 / 90 * T1() * f1)}" height="16" rx="4" fill="${U}"/>` : '') + (f2 ? `<rect x="66" y="198" width="3" height="16" rx="1.5" fill="${H}"/>` : '') + kecil(14, 182.5, 'tahap 1', 'start') + kecil(14, 210.5, 'tahap 2', 'start');
      const x1 = 66 + 200 / 90 * T1() * f1 + 8; o += f1 ? teks(x1, 183, desimal(T1() * f1, f1 < 1 ? 0 : 1) + ' detik', warna(U, 'text-anchor:start')) : ''; if(f2) o += teks(77, 211, desimal(T2(), 3) + ' detik', warna(H, 'text-anchor:start')); s.innerHTML = o;
    }
    function segar(){
      lukis(); const c = no2.v, d = co.v; angka(usai ? desimal(T1(), 1) : '?', usai ? c * c : '?');
      if(!usai) kata(!jalan ? 'Tekan <b>Jalankan</b> untuk mengukur waktu kedua tahapnya.' : t < KENA() ? '<b>Tahap 1.</b> Menunggu dua NO₂ bertumbukan dengan tepat …' : '<b>Tahap 2.</b> NO₃ langsung memberikan satu atom O kepada CO.');
      else kata(c > 1 ? `Lajunya <b>${c * c} kali</b> semula. Tahap 1 mempertemukan dua NO₂, jadi pengaruhnya ${c} × ${c}.` : d > 1 ? `CO-nya ${d} kali, tetapi lajunya <b>tetap</b>. CO baru dipakai di tahap 2.` : 'Hampir semua waktunya habis di <b>tahap 1</b>. Sekarang coba tambah CO atau NO₂.', 'ok'); if(usai) lapor(isi, {c, d});
    }
    function ulang(){ henti(); t = 0; jalan = usai = false; segar(); }
    function mulai(){ if(jalan) return; ulang(); jalan = true; segar(); let lalu = 0; henti = gerakkan(AKHIR(), d => { t = d; lukis(); const f = t < KENA() ? 1 : 2; if(f !== lalu){ lalu = f; segar(); } }, () => { t = AKHIR(); jalan = false; usai = true; segar(); }); }
    segar();
  });
  misi('estafet', {jadi: k => k.c, co: k => k.d === 3 && k.c === 1, no2: k => k.c === 3});
})();
