/* Alat bab Bilangan Bulat, pelajaran 9 sampai 11: susun, pohon, ubin, irisan, kalender, pilah.
   Bendanya render Blender, adegannya di contoh/blender/adegan_bulat7.py. Angka dan garisnya digambar kode. */
(() => {
  const {el, buat, lapor, misi, bidang, geser, segmen, gerakkan, goyang} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  // sepotong gambar: lembar W x H satuan, diambil dari (sx, sy) seluas sw x sh, dipasang di (x, y) selebar w
  const potong = (nama, W, H, sx, sy, sw, sh, x, y, w = sw, a = '') => `<svg x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(1)}" height="${(w * sh / sw).toFixed(1)}" viewBox="${sx} ${sy} ${sw} ${sh}" ${a}><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H}"/></svg>`;
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)" ${a}>${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, nama, tekan) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return nama.map((n, i) => { const b = el(`<button type="button" class="btn sm">${n}</button>`); d.appendChild(b); b.onclick = () => tekan(i); return b; }); };
  const halus = u => u * u * (3 - 2 * u), utuh = t => String(t).replace(/ /g, '&nbsp;'), fpb = (a, b) => b ? fpb(b, a % b) : a, kpk = (a, b) => a * b / fpb(a, b);
  // bola kayu bernomor: 0 biru, 1 jingga, 2 hijau
  const bola = (j, x, y, w, t, a = '') => `<g ${a}>${potong('bola', 120, 40, 40 * j + 1, 1, 38, 38, x - w / 2, y - w / 2, w)}<text x="${x}" y="${y + w * .17}" font-size="${w * (String(t).length > 2 ? .38 : .47)}" font-weight="800" text-anchor="middle" fill="#fff">${t}</text></g>`;
  // [2, 2, 3] → 2² × 3
  const pangkat = d => [...new Set(d)].sort((a, b) => a - b).map(p => { const n = d.filter(x => x === p).length; return n > 1 ? `${p}<sup>${n}</sup>` : p; }).join(' × ');

  /* ---------- 1. pot disusun berbaris: faktor dan bilangan prima ---------- */
  buat('susun', isi => {
    const s = bidang(isi, 204, 'Pot tanaman yang disusun berbaris'), k = kendali(isi), coba = new Map(), lebih = {}; const N = geser(k, 'Banyak pot', [2, 36, 1, 20], v => v, () => segar()), R = geser(k, 'Banyak baris', [1, 6, 1, 3], v => v, () => segar()), kata = kabar(isi), pot = (x, y, w) => potong('pot', 44, 44, 0, 0, 44, 44, x, y, w);
    const segar = () => { const n = N.v, r = Math.min(R.v, n), c = Math.floor(n / r), sisa = n % r, u = Math.min(30, 344 / Math.max(c, 1), 156 / r), x0 = 180 - c * u / 2, y0 = 80 - r * u / 2; let o = '';
      if(!coba.has(n)) coba.set(n, new Set()); coba.get(n).add(r); const uji = coba.get(n); for(let i = 0; i < r; i++) for(let j = 0; j < c; j++) o += pot(x0 + u * j, y0 + u * i, u * .98); for(let j = 0; j < sisa; j++) o += `<rect x="${180 + (j - sisa / 2) * 30}" y="168" width="28" height="28" rx="8" fill="none" stroke="var(--bad)" stroke-width="2" stroke-dasharray="4 3"/>` + pot(181 + (j - sisa / 2) * 30, 169, 26);
      if(!sisa) o += teks(180, 188, `${r} × ${c}`, 'style="font-size:18px;font-weight:800;fill:var(--w-s)"'); s.innerHTML = o; const akar = Math.floor(Math.sqrt(n)), semua = Array.from({length: akar}, (_, i) => i + 1), pas = [...uji].filter(q => n % q === 0 && q <= akar).sort((a, b) => a - b), lengkap = semua.every(q => uji.has(q) || q === 1), prima = lengkap && semua.every(q => q === 1 || n % q);
      kata(`${sisa ? `${r} baris berisi ${c}, sisa ${sisa} pot. Jadi ${r} <b>bukan faktor</b> ${n}.` : `<b>${utuh(`${n} = ${r} × ${c}`)}</b>, jadi ${r === c ? r : `${r} dan ${c}`} adalah faktor ${n}.`} ${prima ? `Semua banyak baris yang perlu sudah dicoba: ${n} hanya bisa menjadi satu baris. <b>${n} bilangan prima.</b>` : pas.length ? `Susunan ${n} pot yang sudah ketemu: ${pas.map(q => utuh(`${q} × ${n / q}`)).join(', ')}.` : ''}`, sisa ? 'no' : 'ok');
      lapor(isi, {n, r, sisa, semua: n === 24 && [1, 2, 3, 4].every(q => uji.has(q)), prima: n > 24 && n < 30 && prima}); };
    segar();
  });
  misi('susun', {semua: k => k.semua, prima: k => k.prima, persegi: k => k.n > 20 && k.r * k.r === k.n});

  /* ---------- 2. pohon faktor ---------- */
  buat('pohon', isi => {
    const ANGKA = [60, 90, 132, 150]; let n = 0, jalur, sisa, henti = () => {}, tumbuh = 1; const jejak = {}, tandai = segmen(isi, 'Pilih bilangan', ANGKA, i => mulai(i)), s = bidang(isi, 236, 'Pohon faktor. Bola biru masih bisa diuraikan, bola hijau bilangan prima'); s.style.marginTop = '10px';
    const PRIMA = [2, 3, 5, 7, 11], tombol = deret(isi, [...PRIMA.map(p => 'Bagi ' + p), 'Ulangi'], i => { if(i === 5) return mulai(n); const p = PRIMA[i]; if(sisa % p){ goyang(s); return kata(`${sisa} tidak habis dibagi ${p}: ${utuh(`${sisa} = ${Math.floor(sisa / p)} × ${p} + ${sisa % p}`)}.`, 'no'); } jalur.push(p); sisa /= p; if(PRIMA.includes(sisa)){ jalur.push(sisa); sisa = 1; (jejak[n] = jejak[n] || new Set()).add(jalur.join()); } henti(); henti = gerakkan(.4, w => { tumbuh = halus(w / .4); gambar(); }); segar(); }), kata = kabar(isi);
    const gambar = () => { const m = jalur.length, tamat = sisa === 1, lapis = tamat ? m - 1 : m; let o = '', v = ANGKA[n], x = 150, y = 26; const G = 44;
      for(let i = 0; i < lapis; i++){ const p = jalur[i], q = v / p, akhir = tamat && i === lapis - 1, t = i === lapis - 1 ? tumbuh : 1, xk = x - 38 * t, xn = x + 40 * t, yb = y + G * t; o = `<path d="M${x} ${y}L${xk} ${yb}M${x} ${y}L${xn} ${yb}" stroke="var(--muted)" stroke-width="3"/>` + o + bola(0, x, y, 40, v) + bola(2, xk, yb, 36, p, `opacity="${t.toFixed(2)}"`) + (akhir ? bola(2, xn, yb, 36, q, `opacity="${t.toFixed(2)}"`) : i === lapis - 1 ? bola(0, xn, yb, 40, q, `opacity="${t.toFixed(2)}"`) : ''); v = q; x += 40; y += G; }
      if(!m) o += bola(0, x, y, 40, v); s.innerHTML = o; };
    const segar = () => { if(!jalur.length || tumbuh === 1) gambar(); const tamat = sisa === 1, a = ANGKA[n], cara = (jejak[n] || new Set()).size; tombol.forEach((b, i) => { b.disabled = i < 5 ? tamat : !jalur.length; });
      kata(tamat ? `Semua ujungnya prima: <b>${utuh(`${a} = `)}${pangkat(jalur)}</b>.${cara > 1 ? ' Urutan membaginya berbeda, hasil akhirnya tetap sama.' : ' Coba ulangi dengan urutan pembagi yang lain.'}` : jalur.length ? `${utuh(`${a} = ${jalur.join(' × ')} × ${sisa}`)}. Bola biru ${sisa} masih bisa diuraikan.` : `Bola biru masih bisa diuraikan. Bagi ${a} dengan bilangan prima.`, tamat ? 'ok' : ''); lapor(isi, {n, tamat, cara}); };
    const mulai = i => { henti(); n = i; jalur = []; sisa = ANGKA[i]; tumbuh = 1; tandai(i); segar(); }; mulai(0);
  });
  misi('pohon', {tamat: k => k.tamat, beda: k => k.cara > 1});

  /* ---------- 3. ubin persegi di teras 300 cm x 180 cm ---------- */
  buat('ubin', isi => {
    const SISI = [10, 15, 20, 30, 36, 45, 50, 60, 90, 100], s = bidang(isi, 228, 'Teras 300 kali 180 sentimeter dilihat dari atas, ditutup ubin persegi'), k = kendali(isi), U = geser(k, 'Sisi ubin', [0, 9, 1, 8], v => SISI[v] + ' cm', () => segar()), kata = kabar(isi), pas = new Set(), z = 1.06;
    const segar = () => { const u = SISI[U.v], w = u * z, m = Math.floor(300 / u), n = Math.floor(180 / u), a = 300 % u, c = 180 % u, x0 = 28, y0 = 8, L = 318, T = 190.8; if(!a && !c) pas.add(u);
      let o = `<defs><pattern id="ubin-teras" x="${x0}" y="${y0}" width="${w}" height="${w}" patternUnits="userSpaceOnUse">${potong('ubin', 120, 60, 0, 0, 60, 60, 0, 0, w)}</pattern><clipPath id="tepi-teras"><rect x="${x0}" y="${y0}" width="${L}" height="${T}"/></clipPath></defs>` + `<g clip-path="url(#tepi-teras)">${[0, 1].map(i => potong('ubin', 120, 60, 60, 0, 60, 60, x0 + 192 * i, y0, 192)).join('')}</g><rect x="${x0}" y="${y0}" width="${m * w}" height="${n * w}" fill="url(#ubin-teras)"/>`;
      if(a) o += `<rect x="${x0 + m * w}" y="${y0}" width="${a * z}" height="${T}" fill="var(--bad)" fill-opacity=".38"/>`; if(c) o += `<rect x="${x0}" y="${y0 + n * w}" width="${m * w}" height="${c * z}" fill="var(--bad)" fill-opacity=".38"/>`;
      s.innerHTML = o + `<rect x="${x0}" y="${y0}" width="${L}" height="${T}" fill="none" stroke="var(--ink)" stroke-width="2"/>` + teks(187, 220, '300 cm') + teks(0, 0, '180 cm', 'transform="translate(19 103) rotate(-90)"');
      const sebab = [a ? `sisi 300 cm bersisa ${a} cm` : '', c ? `sisi 180 cm bersisa ${c} cm` : ''].filter(Boolean).join(' dan '); kata(sebab ? `Ubin ${u} cm tidak pas: ${sebab}. ${u} bukan faktor persekutuan 300 dan 180.` : `<b>Pas.</b> ${m} × ${n} ubin utuh, karena ${utuh(`300 : ${u} = ${m}`)} dan ${utuh(`180 : ${u} = ${n}`)}. Ukuran pas yang sudah ketemu: ${[...pas].sort((p, q) => p - q).join(', ')} cm.`, sebab ? 'no' : 'ok'); lapor(isi, {u, pas: pas.size}); };
    segar();
  });
  misi('ubin', {tiga: k => k.pas >= 3, besar: k => k.u === 60});

  /* ---------- 4. faktor prima yang sama dipindah ke tengah: FPB dan KPK ---------- */
  buat('irisan', isi => {
    const SOAL = [[20, 30, [2, 2, 5], [2, 3, 5]], [24, 90, [2, 2, 2, 3], [2, 3, 3, 5]], [28, 45, [2, 2, 7], [3, 3, 5]]]; let n = 0, kiri, kanan, tengah, beres, henti = () => {}, gerak = null; const selesai = new Set(), tandai = segmen(isi, 'Pilih dua bilangan', SOAL.map(q => `${q[0]} dan ${q[1]}`), i => mulai(i)), s = bidang(isi, 232, 'Dua lingkaran yang beririsan berisi faktor prima dua bilangan'); s.style.marginTop = '10px';
    const [cek, ulang] = deret(isi, ['Tidak ada lagi yang sama', 'Ulangi'], i => { if(i) return mulai(n); const p = kiri.find(x => kanan.includes(x)); if(p){ goyang(s); return kata(`Masih ada. Bilangan ${p} ada di kiri dan di kanan.`, 'no'); } beres = true; selesai.add(n); segar(); }), kata = kabar(isi);
    const letak = (d, i, cx) => { const m = d.length, dua = m > 2; return [cx + (dua ? (i % 2 ? 19 : -19) : 0), 116 + (dua ? (Math.floor(i / 2) - (Math.ceil(m / 2) - 1) / 2) * 40 : (i - (m - 1) / 2) * 42)]; };
    const gambar = () => { const u = gerak ? halus(gerak.t) : 1; let o = `<circle cx="126" cy="116" r="92" fill="var(--w-d)" fill-opacity=".13" stroke="var(--w-d)" stroke-width="2.6"/><circle cx="234" cy="116" r="92" fill="var(--w-j)" fill-opacity=".13" stroke="var(--w-j)" stroke-width="2.6"/>` + teks(40, 26, SOAL[n][0], 'style="font-size:21px;font-weight:800;fill:var(--w-d)"') + teks(320, 26, SOAL[n][1], 'style="font-size:21px;font-weight:800;fill:var(--w-j)"');
      kiri.forEach((p, i) => { const [x, y] = letak(kiri, i, 82); o += bola(0, x, y, 35, p, `data-s="0" data-i="${i}" role="button" tabindex="0" aria-label="Faktor ${p} dari ${SOAL[n][0]}" style="cursor:pointer"`); }); kanan.forEach((p, i) => { const [x, y] = letak(kanan, i, 278); o += bola(1, x, y, 35, p, `data-s="1" data-i="${i}" role="button" tabindex="0" aria-label="Faktor ${p} dari ${SOAL[n][1]}" style="cursor:pointer"`); });
      tengah.forEach((p, i) => { const y = 116 + (i - (tengah.length - 1) / 2) * 42; if(gerak && i === tengah.length - 1) o += bola(0, gerak.a[0] + (180 - gerak.a[0]) * u, gerak.a[1] + (y - gerak.a[1]) * u, 35, p) + bola(1, gerak.b[0] + (180 - gerak.b[0]) * u, gerak.b[1] + (y - gerak.b[1]) * u, 35, p, `opacity="${(1 - u).toFixed(2)}"`); else o += bola(2, 180, y, 37, p); }); s.innerHTML = o;
      s.querySelectorAll('[data-s]').forEach(e => { e.onclick = () => pindah(+e.dataset.s, +e.dataset.i); e.onkeydown = v => { if(v.key === 'Enter' || v.key === ' '){ v.preventDefault(); e.onclick(); } }; }); };
    const pindah = (sisi, i) => { if(beres || gerak) return; const [A, B] = sisi ? [kanan, kiri] : [kiri, kanan], p = A[i], j = B.indexOf(p); if(j < 0){ goyang(s); return kata(`${p} tidak punya pasangan di ${SOAL[n][sisi ? 0 : 1]}, jadi tetap di tempatnya.`, 'no'); }
      const [ik, iq] = sisi ? [j, i] : [i, j]; gerak = {a: letak(kiri, ik, 82), b: letak(kanan, iq, 278), t: 0}; kiri.splice(ik, 1); kanan.splice(iq, 1); tengah.push(p); henti = gerakkan(.5, w => { gerak.t = w / .5; gambar(); }, () => { gerak = null; segar(); }); };
    const segar = () => { gambar(); cek.disabled = beres; const f = tengah.reduce((a, x) => a * x, 1), [a, c] = SOAL[n], semua = [...kiri, ...tengah, ...kanan].sort((x, y) => x - y);
      kata(beres ? `FPB = bagian tengah = <b>${tengah.length ? (tengah.length > 1 ? utuh(`${tengah.join(' × ')} = ${f}`) : f) : '1'}</b>${tengah.length ? '' : ', karena tidak ada faktor prima yang sama'}. KPK = semua bola = <b>${utuh(`${semua.join(' × ')} = ${kpk(a, c)}`)}</b>. Periksa: ${utuh(`${f} × ${kpk(a, c)} = ${a} × ${c}`)}.` : tengah.length ? `${tengah.join(' dan ')} sudah di tengah. Masih ada yang sama di kiri dan kanan?` : 'Sentuh bilangan yang ada di kiri dan juga di kanan. Pasangannya pindah ke tengah.', beres ? 'ok' : ''); lapor(isi, {n, beres, semua: selesai.size === SOAL.length}); };
    const mulai = i => { henti(); gerak = null; n = i; kiri = [...SOAL[i][2]]; kanan = [...SOAL[i][3]]; tengah = []; beres = false; tandai(i); segar(); }; mulai(0);
  });
  misi('irisan', {satu: k => k.beres && k.n === 0, kosong: k => k.beres && k.n === 2, semua: k => k.semua});

  /* ---------- 5. kapan dua gerobak datang bersamaan ---------- */
  buat('kalender', isi => {
    const s = bidang(isi, 252, 'Kalender 31 hari dengan gambar gerobak sayur dan gerobak es'), k = kendali(isi), A = geser(k, 'Gerobak sayur datang tiap', [2, 8, 1, 4], v => v + ' hari', () => segar()), B = geser(k, 'Gerobak es datang tiap', [2, 8, 1, 7], v => v + ' hari', () => segar()), kata = kabar(isi), HARI = ['Sen', 'Sel', 'Rab', 'Kam', 'Jum', 'Sab', 'Min'];
    const segar = () => { const a = A.v, c = B.v, K = kpk(a, c); let o = HARI.map((h, i) => teks(30 + 50 * i, 16, h, 'style="font-size:14px;fill:var(--muted)"')).join('');
      for(let d = 1; d <= 31; d++){ const x = 6 + 50 * ((d - 1) % 7), y = 24 + 45 * Math.floor((d - 1) / 7), p = (d - 1) % a === 0, q = (d - 1) % c === 0; o += `<rect x="${x}" y="${y}" width="48" height="43" rx="8" fill="${p && q ? 'var(--w-s)' : 'var(--surface-2)'}" fill-opacity="${p && q ? .26 : 1}" stroke="${p && q ? 'var(--w-s)' : 'var(--line-2)'}" stroke-width="${p && q ? 2.4 : 1}"/><text x="${x + 5}" y="${y + 14}" font-size="13" font-weight="700" fill="var(--ink)">${d}</text>`; if(p) o += potong('gerobak', 160, 70, 6, 6, 74, 64, x + (q ? 1 : 13), y + 19, 25); if(q) o += potong('gerobak', 160, 70, 86, 0, 72, 70, x + (p ? 24 : 16), y + 17, 23); }
      s.innerHTML = o; const deretan = n => { const d = []; for(let i = n; i <= Math.min(K, 30); i += n) d.push(i); return d.length > 5 ? `${d.slice(0, 3).join(', ')}, …, ${d[d.length - 1]}` : d.join(', '); };
      kata(K <= 30 ? `Tanggal 1 keduanya datang. Sayur datang lagi sesudah ${deretan(a)} hari, es sesudah ${deretan(c)} hari. Bertemu lagi <b>${K} hari kemudian</b>, tanggal ${K + 1}.` : `Tanggal 1 keduanya datang. Bulan ini mereka tidak bertemu lagi, karena KPK ${a} dan ${c} adalah <b>${K} hari</b>.`, K <= 30 ? 'ok' : ''); lapor(isi, {a, c, K}); };
    segar();
  });
  misi('kalender', {lima: k => k.a === 3 && k.c === 5, seling: k => k.a !== k.c && k.K === k.c, lama: k => k.K > 30});

  /* ---------- 6. enam cerita: FPB atau KPK ---------- */
  buat('pilah', isi => {
    const SOAL = [['42 pensil dan 28 buku dibagi menjadi paket yang isinya sama. Paling banyak berapa paket?', 0, 'Barangnya dibagi rata ke sebanyak mungkin paket. Banyak paket harus faktor dari 42 dan 28.', 'FPB dari 42 dan 28 adalah 14 paket.'], ['Bus A berangkat tiap 20 menit, bus B tiap 25 menit. Kapan keduanya berangkat bersama lagi?', 1, 'Kejadiannya berulang. Waktunya harus kelipatan dari 20 dan 25.', 'KPK dari 20 dan 25 adalah 100 menit.'], ['Pita 90 cm dan 75 cm dipotong sama panjang tanpa sisa. Paling panjang berapa tiap potong?', 0, 'Pitanya dipotong habis. Panjang potongan harus faktor dari 90 dan 75.', 'FPB dari 90 dan 75 adalah 15 cm.'], ['Sosis dijual isi 10, roti isi 8. Paling sedikit berapa supaya jumlahnya sama?', 1, 'Dibeli berulang sampai sama banyak. Jumlahnya harus kelipatan dari 10 dan 8.', 'KPK dari 10 dan 8 adalah 40.'], ['Lampu merah berkedip tiap 9 detik, lampu biru tiap 12 detik. Kapan berkedip bersama lagi?', 1, 'Kedipannya berulang. Waktunya harus kelipatan dari 9 dan 12.', 'KPK dari 9 dan 12 adalah 36 detik.'], ['Kebun 48 m × 32 m dibagi menjadi petak persegi yang sama besar. Paling panjang berapa sisinya?', 0, 'Kebunnya dibagi habis. Sisi petak harus faktor dari 48 dan 32.', 'FPB dari 48 dan 32 adalah 16 m.']];
    let i = 0, pilih = -1; const sudah = new Set(), papan = el('<div class="kabar" style="margin-top:0;min-height:118px"></div>'); isi.appendChild(papan); const ruang = el('<div style="margin-top:14px"></div>'); isi.appendChild(ruang); const tandai = segmen(ruang, 'Pakai yang mana', ['Pakai FPB', 'Pakai KPK'], j => { pilih = j; segar(); }), kata = kabar(isi), [lagi] = deret(isi, ['Cerita berikutnya'], () => { i = (i + 1) % SOAL.length; pilih = -1; tandai(-1); segar(); });
    const segar = () => { const [t, j, sebab, hasil] = SOAL[i], ya = pilih === j; if(ya) sudah.add(i); lagi.disabled = !ya; papan.innerHTML = `<span class="muted" style="font-size:14px">Cerita ${i + 1} dari ${SOAL.length}</span><br><b style="font-size:18px;line-height:1.45">${t}</b>`; kata(pilih < 0 ? 'Barangnya dibagi habis, atau kejadiannya berulang?' : ya ? `<b>Tepat.</b> ${sebab} ${hasil}` : 'Belum tepat. Jawabannya lebih kecil atau lebih besar daripada kedua bilangannya?', pilih < 0 ? '' : ya ? 'ok' : 'no'); lapor(isi, {semua: sudah.size === SOAL.length}); };
    tandai(-1); segar();
  });
  misi('pilah', {semua: k => k.semua});
})();
