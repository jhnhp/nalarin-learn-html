/* Alat bab Sistem Pengukuran. Bendanya render Blender, adegannya di contoh/blender/adegan_ipa10_ukur.py.
   Pelajaran 1-3: tongkat, pilah, koma, dimensi. Pelajaran 4-5: sorong, mikrometer, mata.
   Pelajaran 6-9: penting, stopwatch, timbang, garis. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, lapis, geser, segmen, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)', TINTA = 'var(--ink)';
  const r1 = v => +v.toFixed(1), r2 = v => +v.toFixed(2);
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r2(x)}" y="${r2(y)}" width="${r2(w)}" height="${r2(h)}" ${a}/>`;
  const teks = (x, y, t, w = TINTA, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" style="fill:${w};${a}">${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...nama) => { const d = el(`<div class="deret">${nama.map(t => `<button type="button" class="btn sm">${t}</button>`).join('')}</div>`); isi.appendChild(d); return [...d.children]; };
  const ATAS = '⁰¹²³⁴⁵⁶⁷⁸⁹', pangkat = n => (n < 0 ? '⁻' : '') + String(Math.abs(n)).split('').map(c => ATAS[c]).join('');
  // isian angka dengan tombol Periksa; periksa(nilai) hanya dipanggil kalau isinya angka
  const isian = (isi, label, periksa) => {
    const d = el(`<div class="deret" style="align-items:center"><label style="display:flex;align-items:center;gap:8px;font-size:15px;font-weight:600">${label}<input type="text" inputmode="decimal" autocomplete="off" style="width:96px;padding:9px 10px;border:1.5px solid var(--line-2);border-radius:10px;background:var(--surface);color:var(--ink);font:inherit"></label><button type="button" class="btn sm">Periksa</button></div>`), i = d.querySelector('input'), coba = () => { const v = Alat.angka(i.value); if(isNaN(v)) Alat.goyang(i); else periksa(v); };
    isi.appendChild(d); d.querySelector('button').onclick = coba; i.addEventListener('keydown', e => { if(e.key === 'Enter') coba(); }); return {kosongkan(){ i.value = ''; }};
  };

  /* ---------- 1. papan yang sama diukur dengan jengkal yang berbeda; papan 184 cm = 322 satuan ---------- */
  buat('tongkat', isi => {
    const P = 184, U = 322 / P; let n = 0; const s = bidang(isi, 128, 'Papan yang diukur dengan jengkal. Banyaknya jengkal berubah kalau panjang jengkalnya berubah.'), k = kendali(isi), g = geser(k, 'Panjang satu jengkal', [16, 24, .5, 20], v => tulis(v, v % 1 ? 1 : 0) + ' cm', segar), angka = hasil(isi, ['Hasil ukur', 'Panjang papan']), kata = kabar(isi), coba = new Set();
    function segar(){
      const L = g.v, b = P / L; let o = `<rect x="19" y="26" width="322" height="26" rx="4" fill="#d9a566" stroke="#8a5a34" stroke-width="1.5"/><path d="M26 34C110 30 210 42 334 34M26 44C130 48 220 38 334 45" stroke="#a9743f" fill="none" stroke-width="1.2"/>`;
      for(let i = 0; i < Math.ceil(b - 1e-9); i++){ const x = 19 + i * L * U, w = Math.min(L * U, 341 - x), penuh = i + 1 <= b + 1e-9; o += `<rect x="${r1(x + 1)}" y="68" width="${r1(Math.max(2, w - 2))}" height="26" rx="5" style="fill:${penuh ? D : J}" fill-opacity="${i % 2 ? .55 : .9}"/>` + (w > 14 ? teks(x + w / 2, 114, i + 1, penuh ? D : J) : ''); }
      s.innerHTML = teks(180, 16, 'Papan yang sama') + o; n = b; coba.add(L); angka(tulis(b, 1) + ' jengkal', '184 cm');
      kata(Math.abs(b - Math.round(b)) < 1e-9 ? `Tepat ${tulis(b)} jengkal. Orang lain dengan jengkal berbeda mendapat angka lain.` : 'Jengkal terakhir tidak utuh, jadi bagiannya hanya bisa dikira-kira.'); lapor(isi, {L, b});
    }
    segar();
  });
  misi('tongkat', {sepuluh: k => k.b > 10, delapan: k => k.b === 8});

  /* ---------- 2. besaran pokok atau turunan ---------- */
  buat('pilah', isi => {
    const S = [['Waktu', 1, 'Satuannya sekon, berdiri sendiri.'], ['Kecepatan', 0, 'Satuannya m/s, gabungan meter dan sekon.'], ['Suhu mutlak', 1, 'Satuannya kelvin, berdiri sendiri.'], ['Volume', 0, 'Satuannya m³, yaitu m × m × m.'], ['Jumlah zat', 1, 'Satuannya mol, berdiri sendiri.'], ['Gaya', 0, 'Newton hanyalah nama singkat dari kg·m/s².'], ['Kuat arus listrik', 1, 'Satuannya ampere, berdiri sendiri.'], ['Massa jenis', 0, 'Satuannya kg/m³, gabungan kilogram dan meter.']];
    let n = 0, salah = 0, jadi = false; const nomor = el('<p style="text-align:center;font-size:14px;color:var(--muted);margin:0"></p>'), soal = el('<p style="font:800 25px var(--display);text-align:center;margin:6px 0 2px"></p>'); isi.append(nomor, soal);
    const [ya, bukan] = deret(isi, 'Pokok', 'Turunan'), kata = kabar(isi), [lagi] = deret(isi, 'Berikutnya'); ya.parentNode.style.justifyContent = 'center';
    const jawab = b => { if(jadi) return; const [, kunci, sebab] = S[n]; if(b === kunci){ jadi = true; kata('Benar. ' + sebab, 'ok'); Alat.tampil(lagi.parentNode, true); lagi.textContent = n === S.length - 1 ? 'Ulangi dari awal' : 'Berikutnya'; }else{ salah++; kata('Belum tepat. Apakah satuannya tersusun dari satuan lain?', 'no'); } lapor(isi, {habis: jadi && n === S.length - 1, salah: salah}); };
    ya.onclick = () => jawab(1); bukan.onclick = () => jawab(0); lagi.onclick = () => { if(n === S.length - 1){ n = 0; salah = 0; }else n++; jadi = false; segar(); };
    function segar(){ nomor.textContent = `Besaran ${n + 1} dari ${S.length}`; soal.textContent = S[n][0]; kata('Besaran pokok atau turunan?'); Alat.tampil(lagi.parentNode, false); }
    segar();
  });
  misi('pilah', {habis: k => k.habis, bersih: k => k.habis && !k.salah});

  /* ---------- 2b. menggeser koma sampai menjadi notasi ilmiah ---------- */
  buat('koma', isi => {
    const S = [['Tebal rambut', '0.00008', 'm', 'Kira-kira 80 mikrometer'], ['Jari-jari Bumi', '6370000', 'm', 'Kira-kira 6.370 kilometer'], ['Tebal kertas', '0.00012', 'm', 'Angka contoh']]; let n = 0; const pilih = segmen(isi, 'Pilih ukuran', S.map(x => x[0]), i => { n = i; g.v = 0; segar(); }), s = bidang(isi, 118, 'Bilangan yang komanya digeser, dan pangkat sepuluh yang mengimbanginya'); s.style.marginTop = '10px'; const k = kendali(isi), g = geser(k, 'Geser koma', [-8, 8, 1, 0], v => v ? `${Math.abs(v)} langkah ke ${v > 0 ? 'kanan' : 'kiri'}` : 'belum digeser', segar), kata = kabar(isi);
    // geser koma sebuah bilangan desimal (teks) sejauh v ke kanan tanpa galat pembulatan
    const pindah = (t, v) => { let [a, b = ''] = t.split('.'); while(v > 0){ a += b[0] || '0'; b = b.slice(1); v--; } while(v < 0){ b = (a.slice(-1) || '0') + b; a = a.slice(0, -1); v++; } a = a.replace(/^0+(?=\d)/, '') || '0'; b = b.replace(/0+$/, ''); return [a, b]; };
    function segar(){
      const [, t, satuan, ket] = S[n], v = g.v, [a, b] = pindah(t, v), pas = a.length === 1 && a !== '0', bil = a.replace(/\B(?=(\d{3})+$)/g, '.') + (b ? ',' + b : ''), [p, q] = pindah(t, 0), awal = p.replace(/\B(?=(\d{3})+$)/g, '.') + (q ? ',' + q : '');
      s.innerHTML = teks(180, 24, `${awal} ${satuan}`, SAMAR, 'font-size:17px') + teks(180, 52, '=', SAMAR) + teks(180, 88, `${bil} × 10${pangkat(-v)} ${satuan}`, pas ? H : TINTA, `font-size:${bil.length > 11 ? 20 : 26}px;font-weight:800`);
      kata(pas ? `Pas: hanya satu angka bukan nol di depan koma. ${ket}.` : a === '0' ? 'Masih diawali nol. Geser komanya ke kanan.' : 'Angka di depan koma lebih dari satu. Geser komanya ke kiri.', pas ? 'ok' : ''); lapor(isi, {n, pas});
    }
    pilih(0); segar();
  });
  misi('koma', {rambut: k => k.n === 0 && k.pas, bumi: k => k.n === 1 && k.pas, kertas: k => k.n === 2 && k.pas});

  /* ---------- 3. menyusun dimensi dari M, L, dan T ---------- */
  buat('dimensi', isi => {
    const S = [['Percepatan', 'perubahan kecepatan : waktu', 'm/s²', [0, 1, -2]], ['Gaya', 'massa × percepatan', 'kg·m/s²', [1, 1, -2]], ['Daya', 'gaya × jarak : waktu', 'kg·m²/s³', [1, 2, -3]]]; let n = 0; const pilih = segmen(isi, 'Pilih besaran', S.map(x => x[0]), i => { n = i; G.forEach(x => { x.v = 0; }); segar(); }), atas = el('<div style="text-align:center;margin-top:12px"><div data-r style="font-size:16px"></div><div data-d style="font:800 27px var(--display);margin:8px 0 2px;min-height:36px"></div></div>'); isi.appendChild(atas); const k = kendali(isi), G = [['Pangkat M (massa)'], ['Pangkat L (panjang)'], ['Pangkat T (waktu)']].map(([t]) => geser(k, t, [-3, 3, 1, 0], v => tulis(v), segar)), kata = kabar(isi);
    const satuan = (p, h) => p.map((v, i) => v ? `${h[i]}${v === 1 ? '' : pangkat(v)}` : '').filter(Boolean);
    function segar(){
      const [nama, rumus, sat, kunci] = S[n], p = G.map(x => x.v), beda = p.map((v, i) => v !== kunci[i]), pas = !beda.some(Boolean); atas.querySelector('[data-r]').innerHTML = `<b>${nama}</b> = ${rumus}`; atas.querySelector('[data-d]').textContent = satuan(p, ['[M]', '[L]', '[T]']).join('') || '–'; atas.querySelector('[data-d]').style.color = pas ? 'var(--ok)' : '';
      kata(pas ? `Cocok. Satuannya ${sat}, jadi dimensinya ${satuan(kunci, ['[M]', '[L]', '[T]']).join('')}.` : p.some(Boolean) ? `Yang sudah tepat: ${['M', 'L', 'T'].filter((_, i) => !beda[i]).join(', ') || 'belum ada'}. Satuan susunanmu ${satuan(p, ['kg', 'm', 's']).join('·')}.` : 'Atur ketiga pangkatnya. Pangkat negatif berarti dibagi.', pas ? 'ok' : ''); lapor(isi, {n, pas});
    }
    pilih(0); segar();
  });
  misi('dimensi', {percepatan: k => k.n === 0 && k.pas, gaya: k => k.n === 1 && k.pas, daya: k => k.n === 2 && k.pas});

  /* ---------- 4. jangka sorong. Gambar atas 1 mm = 3 satuan; kaca pembesarnya 1 mm = 13 satuan ---------- */
  const petunjukBaca = 'Baca skalanya, lalu tulis hasilnya.';
  buat('sorong', isi => {
    const S = [['Baut', 8.7, 0], ['Kelereng', 16.2, 1], ['Pipa', 23.4, 2]], X0 = 28; let n = 0, benar = false, bantu = false;
    const pilih = segmen(isi, 'Pilih benda', S.map(x => x[0]), i => { n = i; benar = bantu = false; g.v = 45; tulisan.kosongkan(); segar(); }), s = bidang(isi, 268, 'Jangka sorong menjepit benda. Di bawahnya skala utama dan skala nonius diperbesar.'); s.style.marginTop = '10px';
    const k = kendali(isi), g = geser(k, 'Geser rahang', [0, 50, .1, 45], () => '', segar), tulisan = isian(isi, 'Hasil (mm)', v => { const w = S[n][1]; bantu = true; benar = d() === w && Math.abs(v - w) < .005; const u = Math.floor(w), q = Math.round((w - u) * 10); segar(); kata(d() !== w ? 'Rapatkan dulu rahangnya sampai menyentuh benda.' : `${benar ? 'Benar.' : Math.abs(v - w / 10) < .005 ? 'Itu dalam cm. Tulis dalam mm.' : 'Belum tepat.'} Skala utama ${u} mm, garis nonius ke-${q} berimpit: ${u} + ${q} × 0,1 = ${benar ? `<b>${tulis(w, 1)} mm</b> = ${tulis(w / 10, 2)} cm` : '…'}`, benar ? 'ok' : 'no'); }), kata = kabar(isi), d = () => Math.max(S[n][1], g.v);
    function segar(){
      const w = S[n][1], x = d(), L = w * 3, jepit = x === w; g.g.querySelector('output').textContent = jepit ? 'menjepit' : 'belum menyentuh';
      // benda: sel 3 satuan Blender di lembar 9 × 3, lebarnya 1 satuan
      const kaliber = `<svg x="${r2(X0 - L)}" y="${r2(80 - L * 1.5)}" width="${r2(3 * L)}" height="${r2(3 * L)}" viewBox="${S[n][2] * 30} 0 30 30">${gambar('benda-ukur', 0, 0, 90, 30)}</svg>` + gambar('sorong-tetap', 0, 8, 360, 96);
      let o = kaliber; for(let m = 0; m <= 100; m += 5) o += `<path d="M${X0 + 3 * m} 48v${m % 10 ? -6 : -10}" stroke="#22262e" stroke-width="1"/>`; o += gambar('sorong-geser', X0 + 3 * x - 6, 0, 90, 96);
      const P = 13, y = 196, pusat = x + 5, X = m => 180 + (m - pusat) * P, u = Math.floor(x + 1e-9), q = Math.round((x - u) * 10); let z = `<rect x="6" y="122" width="348" height="140" rx="12" style="fill:var(--surface-2)" stroke="var(--line-2)"/><svg x="8" y="124" width="344" height="136" viewBox="8 124 344 136"><rect x="0" y="146" width="360" height="50" fill="#d6dbe4"/><rect x="${r2(X(x) - 8)}" y="196" width="${r2(9 * P + 34)}" height="46" fill="#b9c2d1"/>`;
      for(let m = Math.max(0, Math.ceil(pusat - 14)); m <= pusat + 14; m++) z += `<path d="M${r2(X(m))} ${y}v${m % 10 === 0 ? -26 : m % 5 === 0 ? -20 : -14}" stroke="${bantu && jepit && m === u ? '#c8372d' : '#22262e'}" stroke-width="${bantu && jepit && m === u ? 2.6 : 1.3}"/>` + (m % 10 === 0 ? `<text x="${r2(X(m))}" y="166" text-anchor="middle" font-size="14" font-weight="700" fill="#22262e">${m / 10}</text>` : '');
      for(let i = 0; i <= 10; i++){ const xx = X(x + .9 * i), kena = bantu && jepit && i === q; z += `<path d="M${r2(xx)} ${y}v${i % 5 ? 13 : 19}" stroke="${kena ? '#c8372d' : '#22262e'}" stroke-width="${kena ? 2.6 : 1.3}"/>` + (i % 5 ? '' : `<text x="${r2(xx)}" y="232" text-anchor="middle" font-size="14" font-weight="700" fill="#22262e">${i}</text>`); }
      s.innerHTML = o + z + '</svg>' + teks(14, 140, 'Skala utama (cm)', TINTA, 'text-anchor:start;font-size:13px') + teks(14, 257, 'Skala nonius', TINTA, 'text-anchor:start;font-size:13px');
      if(!bantu) kata(jepit ? petunjukBaca : 'Geser rahangnya ke kiri sampai menyentuh benda.'); lapor(isi, {n, benar});
    }
    pilih(0); segar();
  });
  misi('sorong', {baut: k => k.n === 0 && k.benar, kelereng: k => k.n === 1 && k.benar, pipa: k => k.n === 2 && k.benar});

  /* ---------- 4b. mikrometer. Gambar atas 1 mm = 4 satuan; kaca pembesarnya 1 mm = 22 satuan ---------- */
  buat('mikrometer', isi => {
    const S = [['Kawat', 2.31, '#c98a3a'], ['Pelat', 4.86, '#8fa0b8'], ['Mur', 6.42, '#6f7a8c']], X0 = 35; let n = 0, benar = false, bantu = false;
    const pilih = segmen(isi, 'Pilih benda', S.map(x => x[0]), i => { n = i; benar = bantu = false; g.v = 9; tulisan.kosongkan(); segar(); }), s = bidang(isi, 254, 'Mikrometer sekrup menjepit benda. Di bawahnya skala utama dan skala putar diperbesar.'); s.style.marginTop = '10px';
    const k = kendali(isi), g = geser(k, 'Putar selubung', [0, 10, .01, 9], () => '', segar), tulisan = isian(isi, 'Hasil (mm)', v => { const w = S[n][1]; bantu = true; benar = d() === w && Math.abs(v - w) < .0005; const u = Math.floor(w * 2 + 1e-9) / 2, q = Math.round((w - u) * 100); segar(); kata(d() !== w ? 'Putar dulu sampai porosnya menyentuh benda.' : `${benar ? 'Benar.' : Math.abs(v - w + .5) < .0005 ? 'Garis setengah milimeternya terlewat.' : 'Belum tepat.'} Skala utama ${tulis(u, 1)} mm, skala putar ${q}: ${tulis(u, 1)} + ${q} × 0,01 = ${benar ? `<b>${tulis(w, 2)} mm</b>` : '…'}`, benar ? 'ok' : 'no'); }), kata = kabar(isi), d = () => Math.max(S[n][1], g.v);
    function segar(){
      const [, w, warna] = S[n], x = d(), jepit = x === w; g.g.querySelector('output').textContent = jepit ? 'menjepit' : 'belum menyentuh'; const b = n ? `<rect x="${X0}" y="${n === 1 ? 6 : 14}" width="${r2(w * 4)}" height="${n === 1 ? 50 : 30}" rx="2" fill="${warna}" stroke="#4a5263"/>` : `<circle cx="${r2(X0 + w * 2)}" cy="29" r="${r2(w * 2)}" fill="${warna}" stroke="#7a4f1c"/>`;
      let o = gambar('mikro-rangka', 0, 0, 360, 90) + b + gambar('mikro-putar', X0 + 4 * x - 2, 12, 240, 35);
      // kaca pembesar: selubung dalam dengan garis tengah di y = 170, tepi selubung luar di x = T
      const P = 22, T = 214, y = 172, X = m => T - (x - m) * P, u = Math.floor(x * 2 + 1e-9) / 2, q = Math.round((x - u) * 100), mrh = (ya, a) => `stroke="${bantu && jepit && ya ? '#c8372d' : '#22262e'}" stroke-width="${bantu && jepit && ya ? 2.8 : a}"`;
      let z = `<defs><linearGradient id="mk-a" x2="0" y2="1"><stop offset="0" stop-color="#9aa4b5"/><stop offset=".4" stop-color="#eef1f6"/><stop offset="1" stop-color="#98a2b3"/></linearGradient></defs><rect x="6" y="98" width="348" height="150" rx="12" style="fill:var(--surface-2)" stroke="var(--line-2)"/><svg x="8" y="100" width="344" height="146" viewBox="8 100 344 146"><rect x="0" y="136" width="${T}" height="72" fill="url(#mk-a)"/><path d="M0 ${y}H${T}" stroke="#22262e" stroke-width="1.4"/>`;
      for(let i = 0; i <= 2 * x + 1e-9; i++){ const m = i / 2, xx = X(m); if(xx < 8) continue; z += `<path d="M${r2(xx)} ${y}v${i % 2 ? 15 : -15}" ${mrh(m === u, 1.4)}/>` + (i % 2 || xx > T - 9 ? '' : `<text x="${r2(xx)}" y="152" text-anchor="middle" font-size="14" font-weight="700" fill="#22262e">${m}</text>`); }
      z += `<path d="M${T} 122L${T + 34} 104H360V240H${T + 34}L${T} 222Z" fill="url(#mk-a)" stroke="#6c7687"/>`; const putar = x * 100 % 50;
      for(let j = Math.ceil(putar - 6); j <= putar + 6; j++){ const v = (j % 50 + 50) % 50, yy = y - (j - putar) * 8.4; z += `<path d="M${T} ${r2(yy)}h${v % 5 ? 14 : 24}" ${mrh(Math.abs(j - putar) < 1e-6 && v === q % 50, 1.3)}/>` + (v % 5 ? '' : `<text x="${T + 30}" y="${r2(yy + 5)}" font-size="15" font-weight="700" fill="#22262e">${v}</text>`); }
      s.innerHTML = o + z + '</svg>' + teks(14, 119, 'Skala utama (mm)', TINTA, 'text-anchor:start;font-size:13px') + teks(14, 236, 'Garis bawah: setengah mm', TINTA, 'text-anchor:start;font-size:13px');
      if(!bantu) kata(jepit ? petunjukBaca : 'Geser ke kiri sampai porosnya menyentuh benda.'); lapor(isi, {n, benar});
    }
    pilih(0); segar();
  });
  misi('mikrometer', {kawat: k => k.n === 0 && k.benar, pelat: k => k.n === 1 && k.benar, mur: k => k.n === 2 && k.benar});

  /* ---------- 5. letak mata saat membaca silinder ukur; 1 mL = 12 satuan. Meniskus di sumbu tabung, skala di dinding depan ---------- */
  buat('mata', isi => {
    const Y = v => 214 - (v - 14) * 12, V = 21, s = bidang(isi, 236, 'Silinder ukur dari samping, dan mata pengamat yang bisa dinaikkan atau diturunkan'), k = kendali(isi), g = geser(k, 'Tinggi mata', [-6, 6, .5, 4], v => v ? `${tulis(Math.abs(v), v % 1 ? 1 : 0)} cm ${v > 0 ? 'di atas' : 'di bawah'} permukaan` : 'sejajar permukaan', segar), angka = hasil(isi, ['Terbaca', 'Sebenarnya']), kata = kabar(isi);
    function segar(){
      const h = g.v, xm = 84, xs = 128, xe = 292, ye = Y(V) - h * 14, ys = Y(V) + (ye - Y(V)) * (xs - xm) / (xe - xm), baca = Math.round((14 + (214 - ys) / 12) * 2) / 2; let o = `<path d="M40 22V214Q40 222 48 222H120Q128 222 128 214V22" fill="none" style="stroke:var(--muted)" stroke-width="3"/><path d="M42 ${Y(V) - 9}Q48 ${Y(V)} ${xm} ${Y(V)}Q120 ${Y(V)} 126 ${Y(V) - 9}V213Q126 220 119 220H49Q42 220 42 213Z" fill="#5fb4e0" fill-opacity=".55"/><path d="M42 ${Y(V) - 9}Q48 ${Y(V)} ${xm} ${Y(V)}Q120 ${Y(V)} 126 ${Y(V) - 9}" fill="none" stroke="#2a7fb0" stroke-width="2.4"/>`;
      for(let v = 15; v <= 29; v++) o += `<path d="M128 ${Y(v)}h${v % 5 ? -10 : -18}" style="stroke:var(--ink)" stroke-width="1.5"/>` + (v % 5 ? '' : teks(136, Y(v) + 5, v, TINTA, 'text-anchor:start'));
      o += `<path d="M${xe - 14} ${r1(ye)}L${xm} ${Y(V)}" style="stroke:${h ? J : H}" stroke-width="2.4" stroke-dasharray="6 5"/><circle cx="${xs}" cy="${r1(ys)}" r="5.5" style="fill:${h ? J : H}" stroke="var(--surface)" stroke-width="2"/>`;
      const a = Math.atan2(Y(V) - ye, xe - xm) * 180 / Math.PI; o += `<g transform="translate(${xe + 8} ${r1(ye)}) rotate(${r1(-a)})"><path d="M-24 0Q0 -20 24 0Q0 20 -24 0Z" fill="#fff" stroke="#3a2a22" stroke-width="2.4"/><circle cx="-9" r="9.5" fill="#6b4123"/><circle cx="-12" r="4.6" fill="#1b120d"/></g>`; s.innerHTML = o + teks(xe + 8, ye + 36 > 230 ? ye - 28 : ye + 36, 'mata', SAMAR);
      angka(tulis(baca, baca % 1 ? 1 : 0) + ' mL', V + ' mL'); kata(h === 0 ? 'Garis pandangnya mendatar, jadi yang terbaca tepat di dasar lengkungan.' : baca === V ? 'Hampir sejajar. Selisihnya terlalu kecil untuk terbaca.' : `Garis pandangnya memotong skala di ${h > 0 ? 'atas' : 'bawah'} permukaan air. Hasilnya terlalu ${h > 0 ? 'besar' : 'kecil'}.`, h === 0 ? 'ok' : ''); lapor(isi, {h, baca});
    }
    segar();
  });
  misi('mata', {besar: k => k.baca >= 22.5, kecil: k => k.baca <= 19.5, tepat: k => k.h === 0});

  /* ---------- 6. mengetuk angka penting ---------- */
  buat('penting', isi => {
    const S = [['0,0507', '000111'], ['24,60', '11111'], ['7.300', '11100'], ['0,900', '01111']].map(([t, p]) => { const a = [...t].map((c, i) => [c, /\d/.test(c)]); return {t, a, p}; });
    // kunci tiap angka: 1 bila penting; dihitung dari aturan, bukan dari daftar di atas
    const penting = t => { const digit = t.replace(/\./g, ''), koma = digit.includes(','), k = []; let mulai = false; const pol = [...digit]; pol.forEach(c => { if(c === ',') return; if(c !== '0') mulai = true; k.push(mulai ? 1 : 0); }); if(!koma) for(let i = k.length - 1; i >= 0 && pol[i] === '0'; i--) k[i] = 0; return k; };
    let n = 0, tanda = [], jadi = false; const tuntas = new Set(), pilih = segmen(isi, 'Pilih bilangan', S.map(x => x.t), i => { n = i; mulai(); }), w = el('<div style="display:flex;justify-content:center;align-items:flex-end;gap:5px;margin:18px 0 6px"></div>'); isi.appendChild(w); const kata = kabar(isi), [cek] = deret(isi, 'Periksa');
    function mulai(){ jadi = false; const kunci = penting(S[n].t); tanda = kunci.map(() => 0); let j = 0; w.innerHTML = ''; S[n].a.forEach(([c, angka]) => { if(!angka){ w.appendChild(el(`<b style="font:800 34px var(--display)">${c}</b>`)); return; } const i = j++, b = el(`<button type="button" aria-pressed="false" style="font:800 34px var(--display);width:46px;height:58px;border-radius:12px;border:2px solid var(--line-2);background:var(--surface);color:var(--ink);cursor:pointer">${c}</button>`); b.onclick = () => { tanda[i] ^= 1; b.setAttribute('aria-pressed', !!tanda[i]); b.style.background = tanda[i] ? 'var(--w-d)' : 'var(--surface)'; b.style.color = tanda[i] ? 'var(--surface)' : 'var(--ink)'; kata('Ketuk semua angka penting, lalu periksa.'); }; w.appendChild(b); }); kata('Ketuk semua angka penting, lalu periksa.'); lapor(isi, {tuntas: [...tuntas]}); }
    cek.onclick = () => { const kunci = penting(S[n].t), banyak = kunci.reduce((a, b) => a + b, 0), kurang = kunci.some((v, i) => v && !tanda[i]), lebih = kunci.some((v, i) => !v && tanda[i]); jadi = !kurang && !lebih; if(jadi) tuntas.add(n); kata(jadi ? `Benar, ${banyak} angka penting.` : lebih ? (S[n].t.includes(',') ? 'Ada nol di depan yang ikut terpilih. Nol di depan hanya menunjukkan letak koma.' : 'Nol di akhir bilangan tanpa koma tidak dihitung.') : 'Masih ada yang terlewat. Nol di tengah, dan nol di belakang koma setelah angka bukan nol, ikut dihitung.', jadi ? 'ok' : 'no'); lapor(isi, {tuntas: [...tuntas]}); };
    pilih(0); mulai();
  });
  misi('penting', {dua: k => k.tuntas.length >= 2, semua: k => k.tuntas.length === 4});

  /* ---------- 7. mengukur waktu ayunan dengan jari sendiri; satu ayunan 1,80 s ---------- */
  buat('stopwatch', isi => {
    const T = 1.8, A = .42; let data = [], awal = null, nomor = 0; const s = bidang(isi, 188, 'Bandul yang berayun, dan stopwatch yang kamu jalankan sendiri'), [ukur, ulang] = deret(isi, 'Mulai', 'Hapus data'), daftar = el('<p style="font-size:15px;margin:10px 0 0;font-variant-numeric:tabular-nums;min-height:24px"></p>'); isi.appendChild(daftar); const angka = hasil(isi, ['Rata-rata', 'Ketidakpastian']), kata = kabar(isi);
    const sikap = t => { const a = A * Math.cos(2 * Math.PI * t / T), x = 120 + 128 * Math.sin(a), y = 16 + 128 * Math.cos(a), w = awal === null ? (data.length ? data[data.length - 1] : 0) : t; s.innerHTML = `<rect x="70" y="6" width="100" height="10" rx="4" fill="#6b4123"/><path d="M120 16L${r1(x)} ${r1(y)}" style="stroke:var(--ink)" stroke-width="1.8"/><path d="M${r1(120 + 128 * Math.sin(A))} 118v44" style="stroke:var(--w-j)" stroke-width="2" stroke-dasharray="4 4"/><circle cx="${r1(x)}" cy="${r1(y)}" r="15" fill="#d9493a" stroke="#8f2a1f" stroke-width="1.5"/><circle cx="288" cy="88" r="50" style="fill:var(--surface-2)" stroke="#2f3540" stroke-width="7"/><rect x="281" y="22" width="14" height="12" rx="3" fill="#2f3540"/>` + teks(288, 96, tulis(w, 2), TINTA, 'font-size:25px;font-weight:800') + teks(288, 116, 's', SAMAR) + teks(120 + 128 * Math.sin(A), 180, 'mulai', J, 'font-size:13px'); };
    const detak = kini => { if(awal === null || !s.isConnected) return; const t = (kini - awal) / 1000; sikap(t); if(t > 8){ awal = null; ukur.textContent = 'Mulai'; kata('Terlalu lama. Hitung satu ayunan saja, lalu ulangi.', 'no'); return; } nomor = requestAnimationFrame(detak); };
    ukur.onclick = () => { if(awal === null){ if(data.length >= 8) return; awal = performance.now(); ukur.textContent = 'Berhenti'; kata('Tekan Berhenti saat bandul kembali ke garis putus-putus.'); nomor = requestAnimationFrame(detak); }else{ const t = Math.round((performance.now() - awal) / 10) / 100; awal = null; cancelAnimationFrame(nomor); ukur.textContent = 'Mulai'; if(t < .9){ kata('Itu belum satu ayunan. Tunggu sampai bandul kembali.', 'no'); sikap(0); return; } data.push(t); segar(); } };
    ulang.onclick = () => { data = []; awal = null; ukur.textContent = 'Mulai'; segar(); };
    function segar(){
      sikap(0); const N = data.length, r = data.reduce((a, b) => a + b, 0) / (N || 1), dx = N > 1 ? Math.sqrt(data.reduce((a, b) => a + (b - r) ** 2, 0) / (N - 1) / N) : 0; daftar.textContent = N ? 'Data (s): ' + data.map(v => tulis(v, 2)).join('; ') : 'Belum ada data.'; angka(N ? tulis(r, 2) + ' s' : '–', N > 1 ? '± ' + tulis(Math.max(dx, .01), 2) + ' s' : '–');
      kata(N < 1 ? 'Satu ayunan: dari garis putus-putus sampai kembali lagi.' : N < 5 ? `${N} data. Ulangi sampai paling sedikit 5.` : `Hasilmu (${tulis(r, 2)} ± ${tulis(Math.max(dx, .01), 2)}) s. Bandulnya dibuat berayun 1,80 s.`, N >= 5 ? 'ok' : ''); lapor(isi, {N, r, dx, meleset: Math.abs(r - T)});
    }
    segar();
  });
  misi('stopwatch', {lima: k => k.N >= 5, rapat: k => k.N >= 5 && k.dx <= .05});

  /* ---------- 8. geseran nol dan goyangan; beban sebenarnya 50,0 g. Goyangannya pola tetap supaya bisa diulang ---------- */
  buat('timbang', isi => {
    const G = [-.9, .5, 1, -.4, -1, .2, .8, -.6, -.1, .5]; let banyak = 3; const s = bidang(isi, 176, 'Hasil menimbang berulang kali sebagai titik di garis bilangan, dibandingkan dengan massa sebenarnya 50 gram'), k = kendali(isi), a = geser(k, 'Angka saat kosong', [-3, 3, .5, 1.5], v => (v > 0 ? '+' : '') + tulis(v, 1) + ' g', segar), b = geser(k, 'Goyangan tiap timbang', [0, 3, .5, 2], v => tulis(v, 1) + ' g', segar), n = geser(k, 'Banyak penimbangan', [1, 10, 1, 3], v => tulis(v) + ' kali', segar), angka = hasil(isi, ['Rata-rata', 'Meleset']), kata = kabar(isi);
    function segar(){
      const X = v => 180 + (v - 50) * 26, d = G.slice(0, n.v).map(v => 50 + a.v + b.v * v), r = d.reduce((x, y) => x + y, 0) / d.length, m = Math.round((r - 50) * 10) / 10, tinggi = {}; let o = `<path d="M10 118H350" style="stroke:var(--ink)" stroke-width="1.8"/>`; for(let v = 44; v <= 56; v++) o += `<path d="M${X(v)} 114v8" style="stroke:var(--ink)"/>` + (v % 2 ? '' : teks(X(v), 139, v, SAMAR, 'font-size:13px;font-weight:600'));
      o += `<path d="M180 22V118" style="stroke:var(--w-s)" stroke-width="2.6"/>` + teks(180, 15, 'sebenarnya 50 g', H); d.forEach(v => { const q = Math.round(X(v) / 13); tinggi[q] = (tinggi[q] || 0) + 1; o += `<circle cx="${r1(X(v))}" cy="${118 - 11 - (tinggi[q] - 1) * 14}" r="6" style="fill:var(--w-d)" fill-opacity=".85" stroke="var(--surface)" stroke-width="1.5"/>`; }); o += `<path d="M${r1(X(r))} 146l-8 13h16Z" style="fill:var(--w-j)"/>` + teks(X(r), 173, 'rata-rata', J, 'font-size:13px'); s.innerHTML = o;
      angka(tulis(r, 1) + ' g', (m > 0 ? '+' : '') + tulis(m, 1) + ' g'); kata(a.v && !b.v ? 'Semua hasil meleset sama jauh. Mengulang tidak memperbaikinya.' : !a.v && b.v ? 'Hasilnya menyebar di kedua sisi. Makin banyak diulang, rata-ratanya makin dekat ke 50 g.' : a.v ? 'Titiknya menyebar, dan pusatnya ikut bergeser dari 50 g.' : 'Tidak ada kesalahan sama sekali. Timbangan sungguhan tidak pernah sesempurna ini.'); lapor(isi, {a: a.v, b: b.v, n: n.v, m});
    }
    segar();
  });
  misi('timbang', {sistematik: k => k.b === 0 && k.a !== 0 && k.n >= 5, acak: k => k.a === 0 && k.b >= 1 && k.n === 10, nol: k => k.a === 0 && k.b >= 1 && k.m === 0});

  /* ---------- 9. garis terbaik: pertambahan panjang pegas terhadap massa beban (angka contoh) ---------- */
  const PEGAS = [[50, 2.1], [100, 3.8], [150, 6.3], [200, 7.9], [250, 10.2]];
  buat('garis', isi => {
    const X = v => 46 + v, Y = v => 196 - v * 13.6, s = bidang(isi, 236, 'Lima titik data pegas dan satu garis lurus dari titik nol yang kemiringannya bisa diubah'), k = kendali(isi), g = geser(k, 'Kemiringan garis', [.01, .07, .001, .022], v => tulis(v, 3) + ' cm/g', segar), m = geser(k, 'Baca pada massa', [0, 300, 10, 0], v => v + ' g', segar), angka = hasil(isi, ['Jumlah selisih', 'Pertambahan panjang']), kata = kabar(isi);
    function segar(){
      const a = g.v, sel = PEGAS.reduce((t, [x, y]) => t + Math.abs(y - a * x), 0), ujung = Math.min(300, 13.6 / a); let o = ''; for(let v = 0; v <= 300; v += 50) o += `<path d="M${X(v)} 196V20" style="stroke:var(--line-2)"/>` + teks(X(v), 214, v, SAMAR, 'font-size:13px;font-weight:600'); for(let v = 0; v <= 12; v += 2) o += `<path d="M46 ${Y(v)}H346" style="stroke:var(--line-2)"/>` + (v ? teks(38, Y(v) + 5, v, SAMAR, 'font-size:13px;font-weight:600;text-anchor:end') : '');
      o += `<path d="M46 196H350M46 196V14" style="stroke:var(--ink)" stroke-width="1.8"/>` + PEGAS.map(([x, y]) => `<path d="M${X(x)} ${r1(Y(y))}V${r1(Y(Math.min(13, a * x)))}" style="stroke:var(--w-j)" stroke-width="3"/>`).join('') + `<path d="M46 196L${r1(X(ujung))} ${r1(Y(a * ujung))}" style="stroke:var(--w-d)" stroke-width="3"/>` + PEGAS.map(([x, y]) => `<circle cx="${X(x)}" cy="${r1(Y(y))}" r="5.5" style="fill:var(--ink)" stroke="var(--surface)" stroke-width="1.5"/>`).join('');
      if(m.v && a * m.v <= 13) o += `<path d="M${X(m.v)} 196V${r1(Y(a * m.v))}H46" fill="none" style="stroke:var(--w-s)" stroke-width="2.2" stroke-dasharray="5 4"/>`; s.innerHTML = o + teks(52, 14, 'pertambahan panjang (cm)', TINTA, 'text-anchor:start;font-size:13px') + teks(346, 232, 'massa beban (g)', TINTA, 'text-anchor:end;font-size:13px');
      angka(tulis(sel, 1) + ' cm', m.v ? tulis(a * m.v, 1) + ' cm' : '–'); kata(sel <= 1.05 ? 'Garisnya lewat di tengah titik-titik. Selisih yang tersisa berasal dari kesalahan acak.' : 'Batang jingga menunjukkan jarak tiap titik ke garismu. Buat sependek mungkin.', sel <= 1.05 ? 'ok' : ''); lapor(isi, {sel, m: m.v});
    }
    segar();
  });
  misi('garis', {pas: k => k.sel <= 1.05, baca: k => k.sel <= 1.05 && k.m === 120, ramal: k => k.sel <= 1.05 && k.m === 300});
})();
