/* Alat untuk pelajaran 5, 6, 8, 9, dan 10 Gerak dan Gaya. Arti warnanya sama di semua gambar bab ini:
   biru gaya, jingga gaya lawan, hijau kecepatan atau percepatan, ungu resultan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, panah, panahTepi, geser, segmen, hasil, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');   // render Blender, adegannya di contoh/blender/adegan_gaya.py
  const BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', HIJAU = 'var(--w-s)', UNGU = 'var(--w-r)';
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="13" fill="var(--ink)" ${a}>${t}</text>`, tengah = 'text-anchor="middle"';
  const orang = (x, y, warna, miring = 0) => `<g transform="translate(${x} ${y}) rotate(${miring})" stroke="${warna}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"><circle cx="0" cy="-54" r="8" fill="${warna}" stroke="none"/><path d="M0 -44V-22L-8 0M0 -22L8 0"/></g>`;

  /* ---------- 5. tarik tambang ---------- */
  buat('tambang', isi => {
    const s = bidang(isi, 208, 'Dua tim tarik tambang dengan panah gaya ke kiri, ke kanan, dan resultannya. Angkanya ada di bawah gambar.');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const N = v => tulis(v) + ' N', a = geser(kot, 'Tim kiri menarik', [0, 800, 50, 500], N, gambar), b = geser(kot, 'Tim kanan menarik', [0, 800, 50, 300], N, gambar);
    const kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    function gambar(){
      const F = a.v, G = b.v, R = G - F, geserTali = R / 800 * 26, k = 118 / 800, m = 180 + geserTali; let o = '<path d="M8 124H352" stroke="var(--line-2)" stroke-width="3"/><path d="M180 116v16" stroke="var(--muted)" stroke-width="2"/>';
      o += `<path d="M${40 + geserTali} 88H${320 + geserTali}" stroke="var(--ink)" stroke-width="3.5"/><path d="M${m} 80v26l-6 7h12l-6 -7" fill="var(--bad)" stroke="var(--bad)" stroke-width="3" stroke-linejoin="round"/>`;
      for(const [x, sisi] of [[62, -1], [98, -1], [262, 1], [298, 1]]){ const w = sisi < 0 ? BIRU : JINGGA; o += orang(x + geserTali, 122, w, sisi * 16) + `<path d="M${x + geserTali + sisi * 10} 86L${x + geserTali - sisi * 6} 88" stroke="${w}" stroke-width="5" stroke-linecap="round"/>`; }
      o += panah(m - 4, 40, m - 4 - F * k, 40, BIRU) + panah(m + 4, 40, m + 4 + G * k, 40, JINGGA);
      o += teks(8, 20, `ke kiri ${N(F)}`, 'font-weight="700"') + teks(352, 20, `ke kanan ${N(G)}`, 'font-weight="700" text-anchor="end"');
      o += R ? panah(180, 162, 180 + R * k, 162, UNGU, 6) : `<circle cx="180" cy="162" r="5" fill="${UNGU}"/>`;
      o += teks(180, 194, `resultan ${N(Math.abs(R))}${R ? R < 0 ? ' ke kiri' : ' ke kanan' : ''}`, tengah + ' font-weight="700"');
      s.innerHTML = o;
      kabar.innerHTML = R ? `Arahnya berlawanan, jadi dikurangkan: ${tulis(Math.max(F, G))} − ${tulis(Math.min(F, G))} = <b>${N(Math.abs(R))} ke ${R < 0 ? 'kiri' : 'kanan'}</b>.` : F ? '<b>Seimbang.</b> Kedua tarikan tetap ada, tetapi resultannya nol. Tali yang tadinya diam tetap diam.' : 'Belum ada yang menarik.';
      lapor(isi, {F, G, R});
    }
    gambar();
  });
  misi('tambang', {kanan: k => k.R === 150, imbang: k => !k.R && k.F >= 400, balik: k => k.F === 650 && k.R === -200});

  /* ---------- 6. massa dan berat di tiga tempat ---------- */
  buat('timbang', isi => {
    const TEMPAT = [['Bumi', 10, '#4d8fd9'], ['Mars', 3.7, '#c8643c'], ['Bulan', 1.6, '#9a9ca6']]; let n = 0;
    const tandai = segmen(isi, 'Tempat menimbang', TEMPAT.map(x => x[0]), i => { n = i; gambar(); });
    const s = bidang(isi, 236, 'Tas digantung di neraca pegas, dan tas yang sama di neraca lengan. Angkanya ada di bawah gambar.'); s.style.marginTop = '12px';
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const g = geser(kot, 'Massa tas', [1, 40, 1, 6], v => v + ' kg', gambar);
    const isiAngka = hasil(isi, ['Massa', 'Berat']);
    function gambar(){
      const [nama, gr, warna] = TEMPAT[n], m = g.v, w = m * gr, turun = 16 + w * .19, b = 13 + m * .22; let o = `<path d="M0 214Q180 194 360 214V236H0Z" fill="${warna}"/><path d="M180 12V196" stroke="var(--line)" stroke-width="1.5"/>`;
      // neraca pegas: makin berat, makin panjang pegasnya
      let p = `M64 26`; for(let i = 1; i <= 10; i++) p += `L${64 + (i % 2 ? 9 : -9)} ${(26 + (i - .5) * turun / 10).toFixed(1)}`; p += `L64 ${(26 + turun).toFixed(1)}v12`;
      const y = 38 + turun; o += `<path d="M28 24H100" stroke="var(--ink)" stroke-width="5" stroke-linecap="round"/><path d="${p}" fill="none" stroke="var(--ink)" stroke-width="2.5" stroke-linejoin="round"/>`;
      const tas = (x, atas) => `<path d="M${x - b * .45} ${atas + 6}q0 -8 ${b * .45} -8t${b * .45} 8" fill="none" stroke="var(--ink)" stroke-width="3"/><rect x="${x - b}" y="${atas + 5}" width="${2 * b}" height="${1.5 * b}" rx="5" fill="var(--surface-2)" stroke="var(--ink)" stroke-width="2.4"/>`;
      o += tas(64, y) + panah(64, y + 5 + b * .75, 64, y + 5 + b * .75 + 14 + w * .11, BIRU, 4.5);
      o += teks(88, 46, 'neraca pegas') + teks(88, 64, tulis(w, w % 1 ? 1 : 0) + ' N', 'font-weight="700"');
      // neraca lengan membandingkan massa, jadi selalu seimbang di mana pun
      o += `<path d="M270 188V96M236 190H304M212 96H328M212 96v42M328 96v42" stroke="var(--ink)" stroke-width="3" stroke-linecap="round" fill="none"/><path d="M186 138H238M302 138H354" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/>`;
      const kecil = 9 + m * .16, k2 = b; o += `<g transform="translate(212 137) scale(.62) translate(0 ${-(1.5 * k2 + 6)})">${tas(0, 0)}</g><rect x="${328 - kecil}" y="${136 - 1.5 * kecil}" width="${2 * kecil}" height="${1.5 * kecil}" rx="3" fill="${JINGGA}"/>`;
      o += teks(270, 46, 'neraca lengan', tengah) + teks(270, 64, m + ' kg', tengah + ' font-weight="700"');
      s.innerHTML = o; isiAngka(m + ' kg', tulis(w, w % 1 ? 1 : 0) + ' N'); lapor(isi, {n, m});
    }
    tandai(0); gambar();
  });
  misi('timbang', {bulan: k => k.n === 2 && k.m === 20, mars: k => k.n === 1 && k.m === 30, sama: k => k.n === 0 && k.m === 4});

  /* ---------- 8. bola digelindingkan di empat permukaan; perlambatannya angka contoh ---------- */
  buat('gelinding', isi => {
    const JALUR = [['Rumput', 1, 'rumput'], ['Lantai', .3, 'lantai'], ['Es', .1, 'es'], ['Tanpa gesekan', 0, 'licin']], V0 = 3, LAMA = 40, jauh = [0, 0, 0, 0], sudah = [0, 0, 0, 0]; let aktif = -1, henti = () => {}, kini = {v: V0, t: 0};
    isi.appendChild(el('<p style="margin:0 0 10px;font-size:15px">Semua bola dilepas dengan kecepatan 3&nbsp;m/s. Pilih permukaannya.</p>'));
    const tandai = segmen(isi, 'Permukaan', JALUR.map(x => x[0]), i => { henti(); aktif = i; jauh[i] = sudah[i] = 0; henti = gerakkan(i === 3 ? 8 : Math.max(1.2, V0 / JALUR[i][1] / 5), (w) => { const a = JALUR[i][1], lama = a ? V0 / a : LAMA, t = lama * w / (i === 3 ? 8 : Math.max(1.2, lama / 5)); kini = {v: V0 - a * t, t}; jauh[i] = V0 * t - a * t * t / 2; gambar(); }, () => { sudah[i] = 1; gambar(); lapor(isi, {i}); }); });
    const s = bidang(isi, 276, 'Empat jalur sepanjang 50 meter dengan bola yang menggelinding. Jaraknya tertulis di tiap jalur.'); s.style.marginTop = '12px';
    // lintasan dan bola dari Blender dipasang sekali; yang diganti hanya letak dan sikap bolanya. Bola digambar lebih besar daripada skala jaraknya
    const X = m => 42 + m * 292 / 50, Y = i => 48 + i * 64, LANGKAH = 24, dasar = Alat.svg('g'), atas = Alat.svg('g');
    dasar.innerHTML = JALUR.map(([, , nama], i) => `<image href="${GAMBAR}lintasan-${nama}.webp" x="0" y="${Y(i) - 17}" width="360" height="34"/><g><ellipse cx="4" cy="1" rx="14" ry="3.5" fill="#0a0f2c" opacity=".35"/><svg x="-20" y="-32.2" width="40" height="38" viewBox="0 0 40 38"><image href="${GAMBAR}bola-menggelinding.webp" width="960" height="38"/></svg></g>`).join('');
    s.append(dasar, atas); const bola = [...dasar.querySelectorAll('g')].map(g => ({g, sikap: g.querySelector('svg')}));
    const isiAngka = hasil(isi, ['Waktu', 'Kecepatan', 'Jarak']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    function gambar(){
      let o = '';
      JALUR.forEach(([nama, a], i) => {
        const y = Y(i), d = jauh[i], x = X(d), luar = d > 50, putar = Math.round((x - X(0)) / 14 / (2 * Math.PI) * LANGKAH) % LANGKAH;
        bola[i].g.setAttribute('transform', `translate(${x} ${y})`); bola[i].g.style.display = luar ? 'none' : ''; bola[i].sikap.setAttribute('viewBox', `${putar * 40} 0 40 38`);
        o += teks(8, y - 32, nama, i === aktif ? 'font-weight="700"' : '');
        if(d || i === aktif) o += teks(352, y - 32, (luar ? 'keluar layar, ' : '') + tulis(d, d % 1 ? 1 : 0) + ' m', 'text-anchor="end" font-weight="700"');
        if(luar) o += panahTepi(312, y - 13, 350, y - 13, HIJAU, 4);
        else if(i === aktif && !sudah[i]) o += panahTepi(x + 17, y - 13, x + 17 + kini.v * 13, y - 13, HIJAU, 4) + (a ? panahTepi(x - 17, y - 2, x - 17 - 12 - a * 14, y - 2, JINGGA, 4) : '');
      });
      for(let m = 0; m <= 50; m += 10) o += `<text x="${X(m)}" y="270" font-size="13" fill="var(--muted)" text-anchor="middle">${m}${m === 50 ? ' m' : ''}</text>`;
      atas.innerHTML = o; if(aktif < 0){ isiAngka('0 s', '3 m/s', '0 m'); kabar.textContent = 'Permukaan mana yang membuat bola paling cepat berhenti?'; return; }
      isiAngka(tulis(kini.t, 0) + ' s', tulis(Math.max(0, kini.v), 1) + ' m/s', tulis(jauh[aktif], 1) + ' m');
      kabar.innerHTML = !sudah[aktif] ? 'Panah hijau kecepatan, panah jingga gaya gesek.' : aktif === 3 ? '<b>Setelah 40 detik kecepatannya masih 3 m/s.</b> Tidak ada gaya yang mengubahnya, jadi bola terus bergerak lurus.' : `<b>Berhenti setelah ${tulis(kini.t, 0)} s.</b> Gaya gesek mengurangi kecepatannya sampai nol.`;
    }
    gambar();
  });
  misi('gelinding', {rumput: k => k.i === 0, jauh: k => k.i === 2, terus: k => k.i === 3});

  /* ---------- 9. gaya, massa, dan percepatan ---------- */
  buat('gerobak', isi => {
    const s = bidang(isi, 200, 'Gerobak ditarik ke kanan dengan panah tarikan, gesekan, dan resultan, beserta posisinya setiap setengah detik. Angkanya ada di bawah gambar.');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const N = v => v + ' N';
    const f = geser(kot, 'Tarikan', [0, 60, 2, 12], N, ubah), k = geser(kot, 'Gesekan', [0, 20, 2, 0], N, ubah), m = geser(kot, 'Massa gerobak', [1, 12, 1, 6], v => v + ' kg', ubah);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Jalankan 2 detik</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Resultan gaya', 'Percepatan']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar); let t = 0, henti = () => {};
    const R = () => Math.max(0, f.v - k.v), a = () => R() / m.v;
    baris.firstChild.onclick = () => { henti(); henti = gerakkan(2, w => { t = w; gambar(); }); };
    function ubah(){ henti(); t = 0; gambar(); lapor(isi, {F: f.v, k: k.v, m: m.v, a: a()}); }
    function gambar(){
      const X = q => 74 + Math.min(300, a() * q * q / 2 * 12), x = X(t), b = 14 + m.v * 1.5, y = 128, gesek = Math.min(k.v, f.v); let o = `<path d="M0 ${y}H360" stroke="var(--line-2)" stroke-width="4"/>`;
      for(let q = 0; q <= t + 1e-9; q += .5) o += `<circle cx="${X(q)}" cy="${y + 14}" r="4" fill="${HIJAU}"/>`;
      o += `<rect x="${x - 26}" y="${y - 12 - b}" width="52" height="${b}" rx="4" fill="var(--surface-2)" stroke="var(--ink)" stroke-width="2.4"/><circle cx="${x - 15}" cy="${y - 7}" r="7" fill="var(--ink)"/><circle cx="${x + 15}" cy="${y - 7}" r="7" fill="var(--ink)"/>` + teks(x, y - 7 - b / 2, m.v + ' kg', tengah + ' font-weight="700"');
      const L = v => v * 2.4, ta = y - 12 - b / 2; o += panah(x + 27, ta, x + 27 + L(f.v), ta, BIRU) + panah(x - 27, ta, x - 27 - L(gesek), ta, JINGGA) + panah(x, 58, x + L(R()), 58, UNGU, 6);
      o += teks(12, 18, `tarikan ${f.v} N`, 'font-weight="700"') + teks(180, 18, `gesekan ${gesek} N`, tengah + ' font-weight="700"') + teks(348, 18, `resultan ${R()} N`, 'text-anchor="end" font-weight="700"') + `<path d="M12 25h40" stroke="${BIRU}" stroke-width="4"/><path d="M160 25h40" stroke="${JINGGA}" stroke-width="4"/><path d="M308 25h40" stroke="${UNGU}" stroke-width="4"/>`;
      if(a()) o += panah(12, 172, 12 + Math.min(300, a() * 14), 172, HIJAU, 5) + teks(12, 194, `percepatan ${tulis(a(), a() % 1 ? 1 : 0)} m/s²`);
      s.innerHTML = o; isiAngka(R() + ' N', tulis(a(), a() % 1 ? 1 : 0) + ' m/s²');
      kabar.innerHTML = !f.v ? 'Gerobak belum ditarik.' : R() ? `${R()} N dibagi ${m.v} kg.` : 'Tarikannya belum melebihi gesekan, jadi gerobak yang diam tetap diam.';
    }
    gambar();
  });
  misi('gerobak', {empat: k => k.k === 0 && k.m === 9 && Math.abs(k.a - 4) < 1e-9, gesek: k => k.k === 10 && Math.abs(k.a - 2) < 1e-9, diam: k => k.F >= 10 && !k.a});

  /* ---------- 10. dua orang di papan luncur saling mendorong ---------- */
  buat('papan-luncur', isi => {
    const s = bidang(isi, 190, 'Dua orang di papan luncur saling mendorong. Gaya dan percepatannya tertulis di gambar.'), LAMA = .5;
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const kg = v => v + ' kg';
    const a = geser(kot, 'Orang kiri', [30, 90, 5, 50], kg, ubah), b = geser(kot, 'Orang kanan', [30, 90, 5, 75], kg, ubah), f = geser(kot, 'Dorongan', [60, 300, 30, 150], v => v + ' N', ubah);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Dorong!</button><label class="saklar"><input type="checkbox"> <span>Ganti orang kanan dengan dinding</span></label></div>'); isi.appendChild(baris);
    const c = baris.querySelector('input'), isiAngka = hasil(isi, ['Percepatan kiri', 'Percepatan kanan']); let t = -1, henti = () => {};
    c.onchange = () => { b.g.style.opacity = c.checked ? .45 : 1; b.r.disabled = c.checked; ubah(); };
    baris.firstChild.onclick = () => { henti(); henti = gerakkan(2.5, w => { t = w; gambar(); }, () => lapor(isi, {a: a.v, b: b.v, dinding: c.checked})); };
    function ubah(){ henti(); t = -1; gambar(); lapor(isi, {}); }
    function gambar(){
      const A = f.v / a.v, B = c.checked ? 0 : f.v / b.v, geserX = q => { const w = Math.max(0, t), p = Math.min(w, LAMA); return (q * p * p / 2 + q * LAMA * Math.max(0, w - LAMA)) * 30; }, x1 = 160 - geserX(A), x2 = 200 + geserX(B), y = 138, tekan = t < LAMA; let o = `<path d="M0 ${y + 10}H360" stroke="var(--line-2)" stroke-width="4"/>`;
      const papan = x => `<path d="M${x - 22} ${y}h44" stroke="var(--ink)" stroke-width="5" stroke-linecap="round"/><circle cx="${x - 13}" cy="${y + 5}" r="4" fill="var(--ink)"/><circle cx="${x + 13}" cy="${y + 5}" r="4" fill="var(--ink)"/>`;
      const besar = (x, m, w) => `<g transform="translate(${x} ${y - 2}) scale(${(.72 + m / 170).toFixed(2)}) translate(${-x} ${-y})">${orang(x, y, w)}</g>`;
      o += papan(x1) + besar(x1, a.v, BIRU) + (c.checked ? `<rect x="196" y="40" width="26" height="${y - 32}" fill="var(--surface-2)" stroke="var(--ink)" stroke-width="2.4"/><path d="M196 66h26M196 92h26M196 118h26M209 40v26M209 92v26" stroke="var(--ink)" stroke-width="1.4"/>` : papan(x2) + besar(x2, b.v, JINGGA));
      if(tekan){ const L = 24 + f.v * .3; o += `<path d="M${x1 + 4} 100H${c.checked ? 194 : x2 - 4}" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/>` + panah(x1 - 14, 100, x1 - 14 - L, 100, BIRU) + panah(x2 + (c.checked ? 24 : 14), 100, x2 + (c.checked ? 24 : 14) + L, 100, JINGGA); }
      else o += panah(x1 - 14, 100, x1 - 14 - A * 12, 100, HIJAU) + (B ? panah(x2 + 14, 100, x2 + 14 + B * 12, 100, HIJAU) : '');
      o += teks(12, 20, tekan ? `gaya ${f.v} N ke kiri` : `melaju ${tulis(A * LAMA, 1)} m/s`, 'font-weight="700"') + teks(348, 20, tekan ? `gaya ${f.v} N ke kanan` : c.checked ? 'dinding diam' : `melaju ${tulis(B * LAMA, 1)} m/s`, 'text-anchor="end" font-weight="700"') + teks(12, 180, a.v + ' kg') + teks(348, 180, c.checked ? 'dinding, menempel di Bumi' : b.v + ' kg', 'text-anchor="end"');
      s.innerHTML = o; isiAngka(tulis(A, 1) + ' m/s²', c.checked ? 'hampir 0' : tulis(B, 1) + ' m/s²');
    }
    gambar();
  });
  misi('papan-luncur', {sama: k => !k.dinding && k.a && k.a === k.b, dua: k => !k.dinding && k.a && k.a * 2 === k.b, dinding: k => !!k.dinding});
})();
