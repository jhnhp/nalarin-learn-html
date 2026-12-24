/* Alat bab Tekanan pada Zat, bagian pertama: paku, botol, selam, bejana, dongkrak.
   Bendanya render Blender, adegannya di contoh/blender/adegan_tekanan8.py. Cairan, pancuran, panah, dan angkanya digambar kode; kaca di gambarnya tembus pandang. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, gerakkan, lapis, seret, panahTepi} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  // sepotong gambar: lembar W x H satuan, diambil dari (sx, sy) seluas sw x sh, dipasang di (x, y) selebar w
  const potong = (nama, W, H, sx, sy, sw, sh, x, y, w = sw, a = '') => `<svg x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${(w * sh / sw).toFixed(1)}" viewBox="${sx} ${sy} ${sw} ${sh}" ${a}><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H}"/></svg>`;
  const gambar = (nama, w, h, x = 0, y = 0, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${x}" y="${y}" width="${w}" height="${h}" ${a}/>`;
  // atribut yang ditulis dua kali: yang pertama yang dipakai, jadi penggantinya (a) ditulis sebelum bawaannya
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" ${a} font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)">${t}</text>`;
  const TEPI = 'paint-order="stroke" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round"';
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, nama, tekan) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return nama.map((n, i) => { const b = el(`<button type="button" class="btn sm">${n}</button>`); d.appendChild(b); b.onclick = () => tekan(i); return b; }); };
  // sederet pilihan dengan namanya di kiri, atau di atasnya kalau layarnya sempit
  const pilihan = (isi, nama, daftar, pilih, atas = 0) => { const d = el(`<div style="display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;margin-top:${atas}px"><span style="font-size:15px;font-weight:600">${nama}</span></div>`); isi.appendChild(d); return segmen(d, nama, daftar, pilih); };
  const utuh = t => String(t).replace(/ /g, '&nbsp;'), n1 = v => v.toFixed(1), jepit = (a, x, b) => Math.max(a, Math.min(b, x)), mulus = t => t * t * (3 - 2 * t), atur = (e, a) => { for(const k in a) e.setAttribute(k, a[k]); };
  const acak = benih => () => { benih = (benih * 16807) % 2147483647; return benih / 2147483647; };
  const catatan = (isi, kepala, banyak = 4) => { const t = el(`<div class="tabel" style="margin-top:14px;display:none"><table style="width:100%;font-size:14.5px"><thead><tr>${kepala.map(k => `<th>${k}</th>`).join('')}</tr></thead><tbody></tbody></table></div>`), b = t.querySelector('tbody'); isi.appendChild(t); return r => { t.style.display = r.length ? '' : 'none'; b.innerHTML = r.slice(-banyak).reverse().map(k => `<tr>${k.map(x => `<td>${utuh(x)}</td>`).join('')}</tr>`).join(''); }; };

  // tombol yang mati terlihat redup; kalau matinya hanya sekejap selama gerakan pendek, tampilannya tidak berkedip
  document.head.appendChild(el('<style>.baru .alat .btn:disabled{opacity:.42;cursor:default;transition:opacity .2s .45s}</style>'));

  /* ---------- 1. paku: gaya yang sama dibagi ke sedikit atau banyak ujung ---------- */
  buat('paku', isi => {
    // setiap ujung paku luasnya 1 mm² dan setiap buku beratnya 10 N; balonnya pecah kalau tekanan di setiap ujung lewat KUAT
    const N = [1, 4, 9, 25, 100], KUAT = 3e6, tekan = (F, n) => F / (n * 1e-6), X = 174, UJUNG = 218;
    // letak satu ujung paku di setiap papan, tempat kaca pembesarnya menunjuk
    const TITIK = [[174, 218], [153, 223], [147, 227], [146, 227], [145, 227]], Y0 = 236, SKALA = 16.2 / 1e6, r = acak(31);
    let i = 0, buku = 0, pecah = false, henti = () => {}, jejak = {}, tahan = 0, jebol = Infinity; const data = [], pernah = new Set();
    const tN = pilihan(isi, 'Jumlah paku', N.map(String), k => { i = k; baru(); }), s = bidang(isi, 270, 'Balon di atas papan berpaku. Di atas balon ada papan penekan tempat menumpuk buku.'); s.style.marginTop = '8px';
    const [dasar, atas] = lapis(s, `<g data-g="alas"></g><g data-g="balon">${potong('balon-buku', 960, 110, 0, 0, 160, 110, 0, 0)}</g><g data-g="sobek">${potong('balon-buku', 960, 110, 160, 0, 160, 110, X - 64, 168, 128)}</g><g data-g="papan">${potong('balon-buku', 960, 110, 320, 0, 160, 110, X - 80, -110)}</g>${[0, 1, 2, 3, 4, 5].map(j => `<g data-g="b${j}">${potong('balon-buku', 960, 110, 480 + 160 * (j % 3), 0, 160, 110, X - 80, -110)}</g>`).join('')}`);
    const G = k => dasar.querySelector(`[data-g="${k}"]`), alas = G('alas'), balon = G('balon'), sobek = G('sobek'), papan = G('papan'), tumpuk = [0, 1, 2, 3, 4, 5].map(j => G('b' + j));
    const [tambah, ambil, ganti] = deret(isi, ['Tambah buku', 'Ambil buku', 'Balon baru'], k => [() => taruh(1), () => taruh(-1), baru][k]()), kata = kabar(isi), tabel = catatan(isi, ['Paku', 'Gaya', 'Tekanan', 'Balon']);
    const PECAHAN = Array.from({length: 14}, (_, k) => [k * 25.7 + 12 * r(), 70 + 90 * r(), 5 + 5 * r(), 500 * r() - 250]);
    const tulisN = f => tulis(f, f % 1 > .04 ? 1 : 0) + ' N';
    // kaca pembesar: satu ujung paku yang mendesak kulit balon
    const lup = (f, P) => { const cx = 42, yt = 194, d = pecah ? 0 : 3 + 21 * Math.min(1, P / KUAT);
      return `<clipPath id="pk-lup"><circle cx="${cx}" cy="190" r="35"/></clipPath><circle cx="${cx}" cy="190" r="35" fill="#eaf1fb"/><g clip-path="url(#pk-lup)"><path d="M${cx - 2.6} ${yt}H${cx + 2.6}L${cx + 9.5} ${yt + 19}V230H${cx - 9.5}V${yt + 19}Z" fill="url(#pk-baja)"/>` +
        (pecah ? `<path d="M6 186q12 -5 17 3q4 8 11 6q-6 9 -15 7q-9 -1 -13 6Z" fill="#df4938" stroke="#a92c1f" stroke-width="1.6" stroke-linejoin="round"/><path d="M82 180q-11 0 -13 9q-3 9 -11 8q8 8 15 4q6 -3 11 4Z" fill="#df4938" stroke="#a92c1f" stroke-width="1.6" stroke-linejoin="round"/>` :
        `<path d="M0 150H88V${n1(yt + d)}C${cx + 26} ${n1(yt + d)} ${cx + 11} ${n1(yt + d * .5)} ${cx + 2.8} ${yt}H${cx - 2.8}C${cx - 11} ${n1(yt + d * .5)} ${cx - 26} ${n1(yt + d)} 0 ${n1(yt + d)}Z" fill="#ef7462" stroke="#b3301f" stroke-width="3"/><path d="M14 168q10 -12 28 -12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".5"/>`) + `</g><circle cx="${cx}" cy="190" r="35" fill="none" stroke="var(--muted)" stroke-width="2.4"/>` + teks(cx, 126, 'tiap ujung', 'font-size="14" fill="var(--muted)"') + teks(cx, 146, tulisN(f), 'font-size="18" font-weight="800"'); };
    // batang tekanan; daerah hijau dan merahnya hasil percobaan siswa sendiri
    const batang = P => { const y = p => n1(Y0 - Math.min(p, 1e7) * SKALA), t = 1e7 * SKALA, X1 = 283;
      return `<rect x="${X1}" y="${y(1e7)}" width="18" height="${n1(t)}" rx="5" fill="var(--surface-2)" stroke="var(--line-2)" stroke-width="1.4"/>` + (P > 0 ? `<rect x="${X1}" y="${n1(Math.min(Y0 - 2, Y0 - P * SKALA))}" width="18" height="${n1(Math.max(2, P * SKALA))}" rx="${n1(Math.min(5, P * SKALA / 2))}" fill="var(--c)"/>` : '') + [2, 4, 6, 8].map(k => `<path d="M${X1} ${y(k * 1e6)}h5" stroke="var(--muted)" stroke-width="1.2"/>`).join('') +
        (tahan ? `<path d="M${X1 + 24} ${Y0}V${y(tahan)}" stroke="var(--ok)" stroke-width="5"/>${teks(X1 + 31, +y(tahan) + 12, 'utuh', 'text-anchor="start" font-size="14" fill="var(--ok)"')}` : '') + (jebol < 1e8 ? `<path d="M${X1 + 24} ${n1(+y(jebol) + (jebol >= 1e7 ? 4 : 0))}V${y(1e7)}" stroke="var(--bad)" stroke-width="5"/>${teks(X1 + 31, jebol >= 1e7 ? +y(jebol) + 9 : +y(jebol) - 1, 'pecah', 'text-anchor="start" font-size="14" fill="var(--bad)"')}` : '') + teks(X1 + 12, 66, '10 juta Pa', 'font-size="14" fill="var(--muted)"') + teks(X1 + 9, 252, '0', 'font-size="14" fill="var(--muted)"'); };
    // F gaya yang sudah sampai ke balon, jatuh = [jarak buku teratas dari tempatnya, terlihat], ledak = detik sejak pecah, kembung = balon baru yang sedang mengembang
    const lukis = ({F = buku * 10, beban = buku * 10, jatuh = [0, 1], ledak = pecah ? 9 : -1, kembung = 1, y: yP} = {}) => { const t = (100 - .633 * F) * kembung, l = Math.sqrt(100 / Math.max(t, 30)) * (.35 + .65 * kembung), n = N[i], W = beban, P = tekan(W, n);
      atur(balon, {transform: `translate(${n1(X - 80 * l)} ${n1(UJUNG + 4 - 1.1 * t)}) scale(${l.toFixed(3)} ${(t / 100).toFixed(3)})`, opacity: ledak < 0 ? 1 : 0}); atur(sobek, {opacity: ledak < 0 ? 0 : jepit(0, (ledak - .12) / .2, 1)});
      const y = yP ?? UJUNG + 4 - t + 14; atur(papan, {transform: `translate(0 ${n1(y)})`}); tumpuk.forEach((b, j) => atur(b, {transform: `translate(0 ${n1(y - 8 - 14 * j - (j === buku - 1 ? jatuh[0] : 0))})`, opacity: j < buku ? j === buku - 1 ? jatuh[1] : 1 : 0}));
      const Q = ledak >= 0 && ledak < .6 ? `<g transform="translate(${X} 172)">${ledak < .22 ? `<path d="${Array.from({length: 24}, (_, k) => { const a = k * Math.PI / 12, q = (k % 2 ? 26 : 58) * (.55 + 2.2 * ledak); return (k ? 'L' : 'M') + n1(q * Math.cos(a)) + ' ' + n1(q * Math.sin(a)); }).join('')}Z" fill="#fff3c4" stroke="#ffb52e" stroke-width="3" opacity="${n1(1 - ledak / .24)}"/>` : ''}${PECAHAN.map(([a, v, u, putar]) => { const q = a * Math.PI / 180, x = Math.cos(q) * (26 + v * ledak * 1.5), yy = Math.sin(q) * (26 + v * ledak * 1.5) + 150 * ledak * ledak; return `<path d="M${-u} ${-u * .6}Q0 ${-u * 1.3} ${u} ${-u * .4}Q${u * .5} ${u * .5} ${-u * .2} ${u}Z" fill="#df4938" transform="translate(${n1(x)} ${n1(yy)}) rotate(${n1(putar * ledak)}) " opacity="${n1(1 - ledak / .62)}"/>`; }).join('')}</g>` : '';
      const [tx, ty] = TITIK[i]; atas.innerHTML = '<defs><linearGradient id="pk-baja"><stop offset="0" stop-color="#5a6473"/><stop offset=".45" stop-color="#e4eaf2"/><stop offset="1" stop-color="#4a5362"/></linearGradient></defs>' + Q + (pecah ? '' : `<path d="M76 198L${tx - 4} ${ty}" stroke="var(--surface)" stroke-width="4" opacity=".7"/><path d="M76 198L${tx - 4} ${ty}" stroke="var(--muted)" stroke-width="1.6"/><circle cx="${tx}" cy="${ty}" r="4.4" fill="none" stroke="var(--muted)" stroke-width="1.8"/>`) + lup(W / n, P) + batang(P) +
        `<g fill="var(--muted)">${[[42, 'gaya'], [148, 'luas ujungnya'], [288, 'tekanan']].map(([x, k]) => teks(x, 15, k, 'font-size="14" fill="var(--muted)"')).join('')}</g>` + teks(42, 37, W + ' N', 'font-size="18" font-weight="800"') + teks(92, 37, '÷', 'font-size="18" fill="var(--muted)"') + teks(148, 37, n + ' mm²', 'font-size="18" font-weight="800"') + teks(204, 37, '=', 'font-size="18" fill="var(--muted)"') + teks(288, 37, tulis(P) + ' Pa', 'font-size="18" font-weight="800"'); };
    const kunci = v => { tambah.disabled = v || pecah || buku >= 6; ambil.disabled = v || pecah || !buku; ganti.disabled = v; };
    const baru = () => { henti(); tN(i); buku = 0; pecah = false; alas.innerHTML = potong('papan-paku', 1000, 250, 200 * i, 0, 200, 250, X - 100, 20); kunci(true); kata(i || data.length ? `Balon baru di atas ${N[i]} paku. Tumpuk bukunya satu per satu.` : 'Balonnya duduk di atas satu paku. Letakkan satu buku di papan penekan.'); henti = gerakkan(.32, t => lukis({kembung: .2 + .8 * mulus(t / .32)}), () => { kunci(false); lukis(); }); };
    const taruh = arah => { henti(); const dari = buku * 10, ke = dari + 10 * arah, n = N[i], P = tekan(ke, n), rusak = arah > 0 && P > KUAT; if(arah > 0) buku++; kunci(true);
      if(arah < 0){ henti = gerakkan(.3, t => { const q = mulus(t / .3); lukis({F: dari - 10 * q, beban: ke, jatuh: [46 * q, 1 - q]}); }, () => { buku--; tuntas(P); }); return; }
      // bukunya jatuh dulu, lalu bebannya sampai ke balon; balonnya pecah tepat saat tekanannya lewat batas
      const A = .2, B = .24, habis = rusak ? A + B * jepit(.05, (KUAT * n * 1e-6 - dari) / 10, 1) : A + B; let yAkhir = 0;
      henti = gerakkan(rusak ? habis + .75 : habis, t => { const q = mulus(jepit(0, (t - A) / B, 1)), F = dari + 10 * q;
        if(t < habis || !rusak){ yAkhir = UJUNG + 18 - (100 - .633 * F); lukis({F, beban: t < A ? dari : ke, ledak: -1, jatuh: t < A ? [54 * (1 - (t / A) ** 2), Math.min(1, t / A * 1.6)] : [0, 1]}); }
        else { pecah = true; const u = t - habis, jarak = 228 - yAkhir, T = Math.sqrt(jarak / 900), y = u < T ? yAkhir + 900 * u * u : 228 - Math.abs(Math.sin((u - T) * 17)) * 7 * Math.exp(-(u - T) * 9); lukis({ledak: u, y}); } }, () => { if(rusak) pecah = true; tuntas(P); }); };
    const tuntas = P => { const n = N[i], F = buku * 10, f = F / n; kunci(false); if(buku){ if(!data.some(d => d.n === n && d.buku === buku)) data.push({n, buku, F, P, pecah}); if(pecah) jebol = Math.min(jebol, P), pernah.add(n); else tahan = Math.max(tahan, P); }
      if(pecah && n === 1 && buku === 1) jejak.satu = true; if(!pecah && buku === 6) jejak.utuh = true; if(pecah && n === 9 && buku === 3) jejak.batas = true; lukis(pecah ? {y: 228} : {});
      const batas = tahan && pernah.size > 1 ? ` Sejauh ini balonnya tahan sampai ${utuh(tulis(tahan) + ' Pa')} dan pecah di ${utuh(tulis(jebol) + ' Pa')}, berapa pun jumlah pakunya.` : '';
      if(!buku) kata(`Belum ada buku di atas ${n === 1 ? 'papannya' : n + ' paku ini'}.`); else if(pecah) kata((n === 1 ? `<b>Pecah.</b> Satu ujung paku menanggung ${utuh(F + ' N')} sendirian, jadi tekanannya ${utuh(tulis(P) + ' Pa')}.` : `<b>Pecah.</b> ${utuh(F + ' N')} terbagi ke ${n} ujung, tetapi setiap ujung masih menekan ${utuh(tulisN(f))}. Tekanannya ${utuh(tulis(P) + ' Pa')}.`) + batas, 'no');
      else kata(`<b>Masih utuh.</b> ${utuh(F + ' N')} terbagi ke ${n} ujung, jadi setiap ujung hanya menekan ${utuh(tulisN(f))}.${buku === 6 ? ' Bukunya sudah habis dan balonnya tidak pecah.' : ''}`, 'ok');
      tabel(data.map(d => [d.n, d.F + ' N', tulis(d.P) + ' Pa', d.pecah ? 'pecah' : 'utuh'])); lapor(isi, {...jejak}); };
    baru();
  });
  misi('paku', {satu: k => k.satu, utuh: k => k.utuh, batas: k => k.batas});
})();
