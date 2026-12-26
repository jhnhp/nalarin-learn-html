/* Alat bab Kinetika Kimia. Bendanya render Blender, adegannya di contoh/blender/adegan_k11_kinetika.py.
   Pelajaran 1-2: tumbuk, pilah, lintas, ukur.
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
  const deret = (isi, ...T) => { const d = el(`<div class="deret">${T.map(([t, , utama]) => `<button type="button" class="btn sm${utama ? ' primary' : ''}"${t === '↺' ? ' aria-label="Ulangi"' : ''}>${t}</button>`).join('')}</div>`); isi.appendChild(d); T.forEach(([, fn], i) => { d.children[i].onclick = fn; }); return [...d.children]; };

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
})();
