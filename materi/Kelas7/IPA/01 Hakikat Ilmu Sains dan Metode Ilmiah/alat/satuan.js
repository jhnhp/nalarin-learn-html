/* Alat bab Hakikat Ilmu Sains, pelajaran 3 dan 4: rakit, tangga, kubik, laju.
   Bendanya render Blender, adegannya di contoh/blender/adegan_ilmiah7_alat.py. Garis, huruf, dan angkanya digambar kode. */
(() => {
  const {buat, misi, el, lapor, bidang, geser, segmen, gerakkan, goyang, tulis, hasil} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  // sepotong gambar: lembar W x H satuan, diambil dari (sx, sy) seluas sw x sh, dipasang di (x, y) seluas w x h
  const potong = (nama, W, H, sx, sy, sw, sh, x, y, w = sw, h = w * sh / sw, a = '') => `<svg x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${w.toFixed(2)}" height="${h.toFixed(2)}" viewBox="${sx} ${sy} ${sw} ${sh}" preserveAspectRatio="none" ${a}><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H}" preserveAspectRatio="none"/></svg>`;
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)" ${a}>${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, ...T) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return T.map(([t, fn, jenis]) => { const b = el(`<button type="button" class="btn sm${jenis ? '' : ' ghost'}">${t}</button>`); b.onclick = fn; d.appendChild(b); return b; }); };
  const satu = t => `<span style="white-space:nowrap">${t}</span>`, lunak = t => t * t * (3 - 2 * t);
  const BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', HIJAU = 'var(--w-s)', SAMAR = 'var(--muted)';

  /* ---------- 1. merakit satuan turunan dari m, kg, dan s ---------- */
  buat('rakit', isi => {
    // nama, arti, pangkat m, kg, s
    const T = [['Luas lantai', 'panjang × lebar', 2, 0, 0], ['Volume kardus', 'panjang × lebar × tinggi', 3, 0, 0], ['Kecepatan mobil', 'jarak : waktu', 1, 0, -1], ['Massa jenis logam', 'massa : volume', -3, 1, 0], ['Percepatan bola', 'perubahan kecepatan : waktu', 1, 0, -2], ['Gaya dorong', 'massa × percepatan', 1, 1, -2]];
    const PANGKAT = ['', '', '²', '³', '⁴', '⁵', '⁶'];
    let n = 0, e = [0, 0, 0], jejak = [], jadi = new Set(); const s = bidang(isi, 168, 'Gambar besaran turunan dan satuan yang sedang dirakit'), B = deret(isi, ['× m', () => tambah(0, 1)], ['× kg', () => tambah(1, 1)], [': m', () => tambah(0, -1)], [': s', () => tambah(2, -1)], ['Hapus', () => mundur()]), kata = kabar(isi), [bL, bU] = deret(isi, ['Lanjut', () => { n = Math.min(5, n + 1); mulai(); }, 1], ['Ulangi dari awal', () => { n = 0; jadi = new Set(); mulai(); }]);
    const satuan = a => { const H = ['m', 'kg', 's'], f = q => q.map(i => H[i] + PANGKAT[Math.abs(a[i])]), atas = f([1, 0, 2].filter(i => a[i] > 0)), bawah = f([1, 0, 2].filter(i => a[i] < 0)); return [atas, bawah]; }, sebaris = a => { const [x, y] = satuan(a); return `${x.join(' ') || '1'}${y.length ? '/' + y.join(' ') : ''}`; };
    const gambar = () => { const [a, b] = satuan(e), kosong = !a.length && !b.length, tepat = T[n].slice(2).every((v, i) => v === e[i]), w = tepat ? HIJAU : 'var(--ink)', U = 'font-size="34" font-weight="800"'; let o = potong('satuan-turunan', 480, 70, 80 * n, 0, 80, 70, 10, 20, 150, 131);
      o += teks(258, 34, T[n][0], 'style="font-size:17px"') + teks(258, 55, T[n][1], `style="font-size:14px;fill:${SAMAR}"`);
      o += kosong ? `<rect x="208" y="76" width="100" height="70" rx="12" fill="none" stroke="var(--line-2)" stroke-width="2.2" stroke-dasharray="7 6"/>${teks(258, 118, 'satuan?', `style="fill:${SAMAR}"`)}` : b.length ? `<text x="258" y="104" ${U} text-anchor="middle" fill="${w}">${a.join(' ') || '1'}</text><path d="M206 116H310" stroke="${w}" stroke-width="3" stroke-linecap="round"/><text x="258" y="150" ${U} text-anchor="middle" fill="${w}">${b.join(' ')}</text>` : `<text x="258" y="122" ${U} text-anchor="middle" fill="${w}">${a.join(' ')}</text>`; s.innerHTML = o; };
    const PETUNJUK = ['Panjang dan lebar sama-sama diukur dalam meter.', 'Ada tiga ukuran yang dikalikan, semuanya dalam meter.', 'Jarak dalam meter, waktu dalam sekon. Titik dua berarti dibagi.', 'Massa dalam kilogram. Volume adalah m × m × m, dan semuanya menjadi pembagi.', 'Kecepatan sudah m/s. Bagi sekali lagi dengan waktu.', 'Mulai dari kilogram, lalu kalikan dengan satuan percepatan.'];
    const mulai = () => { e = [0, 0, 0]; jejak = []; B.forEach(b => { b.disabled = false; }); B[4].disabled = true; Alat.tampil(bL, false); Alat.tampil(bU, false); gambar(); kata(`Soal ${n + 1} dari 6. ${PETUNJUK[n]}`); };
    const mundur = () => { if(!jejak.length) return; const [i, d] = jejak.pop(); e[i] -= d; B[4].disabled = !jejak.length; gambar(); kata(`Soal ${n + 1} dari 6. ${PETUNJUK[n]}`); };
    const tambah = (i, d) => { if(Math.abs(e[i] + d) > 4){ goyang(s); return kata('Terlalu banyak. Hapus beberapa langkah dulu.', 'no'); } e[i] += d; jejak.push([i, d]); B[4].disabled = false; gambar(); const hapus = e[i] === 0 ? 'm : m = 1, jadi keduanya saling menghapus. ' : '';
      if(T[n].slice(2).every((v, j) => v === e[j])){ jadi.add(n); B.forEach(b => { b.disabled = true; }); Alat.tampil(bL, n < 5); Alat.tampil(bU, n === 5); kata(`Tepat. ${T[n][0]} memakai satuan <b>${satu(sebaris(e))}</b>.${n === 5 ? ' Satuan ini punya nama sendiri: newton (N).' : ''}`, 'ok'); lapor(isi, {jadi: jadi.size}); }
      else kata(`${hapus}Sekarang satuannya ${satu(sebaris(e))}. ${PETUNJUK[n]}`); };
    mulai();
  });
  misi('rakit', {dua: k => k.jadi >= 2, empat: k => k.jadi >= 4, enam: k => k.jadi === 6});

  /* ---------- 2. tangga satuan ---------- */
  buat('tangga', isi => {
    const S = [{nama: 'Panjang', u: ['km', 'hm', 'dam', 'm', 'dm', 'cm', 'mm'], k: 10, x: 1.6, dari: 0, ke: 3, g: 'tangga-tujuh'}, {nama: 'Massa', u: ['kg', 'hg', 'dag', 'g', 'dg', 'cg', 'mg'], k: 10, x: 750, dari: 3, ke: 0, g: 'tangga-tujuh'}, {nama: 'Waktu', u: ['jam', 'menit', 's'], k: 60, x: 1.5, dari: 0, ke: 2, g: 'tangga-tiga'}];
    let m = 0, i = 0, pos = 0, x = 0, jalan = false, henti = () => {}; const beres = new Set(), angka = v => tulis(v, Math.min(7, (String(+v.toPrecision(10)).split('.')[1] || '').length));
    const tandai = segmen(isi, 'Besaran', S.map(q => q.nama), k => { m = k; siap(); }), s = bidang(isi, 226, 'Tangga satuan. Tiap anak tangga adalah satu satuan, dan anak berransel berdiri di salah satunya.'); s.style.marginTop = '10px'; const k = kendali(isi), G = geser(k, 'Rencana', [-6, 6, 1, 0], v => v ? `${v > 0 ? 'turun' : 'naik'} ${Math.abs(v)}` : 'belum ada', () => ubah()), [b, bU] = deret(isi, ['Jalan', () => melangkah(), 1], ['Kembali ke awal', () => siap()]), kata = kabar(isi);
    const L = () => m === 2 ? {n: 3, w: 112, y: j => 74.5 + 48.9 * j} : {n: 7, w: 48, y: j => 74.5 + 19.07 * j};
    const gambar = (lompat = 0) => { const q = S[m], t = L(), px = 12 + t.w * (pos + .5), j0 = Math.floor(pos), f = pos - j0, py = t.y(j0) + (f ? (t.y(Math.min(t.n - 1, j0 + 1)) - t.y(j0)) * f : 0) - lompat; let o = potong(q.g, 344, 160, 0, 0, 344, 160, 8, 60);
      for(let j = 0; j < t.n; j++){ const cx = 12 + t.w * (j + .5), y = t.y(j) + (j === t.n - 1 && m < 2 ? 19 : 29); o += `<rect x="${cx - 20}" y="${y - 15}" width="40" height="21" rx="6" fill="${j === q.ke ? HIJAU : 'var(--surface)'}" fill-opacity="${j === q.ke ? 1 : .94}"/>` + teks(cx, y + 1, q.u[j], j === q.ke ? 'style="fill:#fff"' : ''); }
      o += `<g transform="translate(${px.toFixed(1)} 0)${m === 1 ? ' scale(-1 1)' : ''}">${potong('pendaki', 74, 74, 0, 0, 74, 74, -39, py - 70)}</g>`; o += `<text x="352" y="38" font-size="27" font-weight="800" text-anchor="end" fill="var(--ink)">${angka(x)} <tspan fill="${BIRU}">${q.u[Math.round(pos)]}</tspan></text>`; s.innerHTML = o; };
    const soal = () => { const q = S[m]; return `Ubah ${satu(`${tulis(q.x, q.x % 1 ? 1 : 0)} ${q.u[q.dari]}`)} menjadi ${q.u[q.ke]}.`; }, ubah = () => { b.disabled = jalan || !G.v; };
    const siap = () => { henti(); jalan = false; const q = S[m], n = q.u.length - 1; i = pos = q.dari; x = q.x; G.r.min = -n; G.r.max = n; G.v = 0; Alat.tampil(bU, false); ubah(); gambar(); kata(`${soal()} Naik atau turun, dan berapa anak tangga? Tiap anak tangga ${q.k === 10 ? 'bernilai 10 kali' : 'bernilai 60 kali'}.`); };
    const melangkah = () => { const q = S[m], v = G.v, arah = Math.sign(v), tuju = i + v; if(jalan || !v) return; if(tuju < 0 || tuju >= q.u.length){ goyang(s); return kata(`Dari ${q.u[i]} tidak ada ${Math.abs(v)} anak tangga ${v > 0 ? 'ke bawah' : 'ke atas'}.`, 'no'); }
      jalan = true; ubah(); const x0 = x, langkah = () => { const p0 = i; henti = gerakkan(.42, t => { const f = lunak(t / .42); pos = p0 + arah * f; gambar(16 * Math.sin(Math.PI * f)); }, () => { i = p0 + arah; pos = i; x = +(arah > 0 ? x * q.k : x / q.k).toPrecision(12); gambar(); if(i !== tuju) return langkah(); jalan = false; G.v = 0; ubah(); Alat.tampil(bU, true); const jejak = Array(Math.abs(v)).fill(q.k).join(arah > 0 ? ' × ' : ' : '), h = `${angka(x0)} ${arah > 0 ? '×' : ':'} ${jejak} = <b>${angka(x)}</b> ${q.u[i]}`;
        if(i === q.ke){ beres.add(m); kata(`${h}. ${arah > 0 ? 'Satuannya mengecil, jadi angkanya membesar.' : 'Satuannya membesar, jadi angkanya mengecil.'}`, 'ok'); } else kata(`${h}. Kamu berhenti di ${q.u[i]}, padahal tujuannya ${q.u[q.ke]}. Lanjutkan dari sini.`, 'no'); lapor(isi, {beres: [...beres]}); }); }; langkah(); };
    tandai(0); siap();
  });
  misi('tangga', {panjang: k => k.beres.includes(0), massa: k => k.beres.includes(1), waktu: k => k.beres.includes(2)});

  /* ---------- 3. mengisi satu meter kubik dengan kotak satu liter ---------- */
  buat('kubik', isi => {
    // sumbu a ke kanan belakang, b ke kiri belakang, c ke atas: kotak berusuk 15 satuan, sudut kamera 25 derajat, diputar 30 derajat
    const A = [12.99, -3.17], B = [-7.5, -5.49], C = [0, -13.595], O = [198, 252], di = (a, b, c) => [O[0] + a * A[0] + b * B[0] + c * C[0], O[1] + a * A[1] + b * B[1] + c * C[1]];
    const s = bidang(isi, 262, 'Rangka satu meter kubik yang diisi kotak satu liter, di samping seorang anak'), k = kendali(isi), G = geser(k, 'Isi', [1, 28, 1, 1], v => v < 11 ? `${v} kotak` : v < 20 ? `${v - 9} baris` : `${v - 18} lapis`, () => segar()), h = hasil(isi, ['Banyak kotak', 'Dalam liter', 'Dalam m³']), kata = kabar(isi);
    const tempel = (nama, w, t, p) => { const [x, y] = di(...p); return potong(nama, w, t, 0, 0, w, t, x - w / 2, y - t / 2); }, garis = (...P) => P.map((p, i) => `${i ? 'L' : 'M'}${di(...p).map(v => v.toFixed(1))}`).join('');
    const segar = () => { const v = G.v, n = v < 11 ? v : v < 20 ? 10 * (v - 9) : 100 * (v - 18); let o = '';
      const rangka = a => `stroke="var(--muted)" stroke-width="1.8" stroke-dasharray="5 5" fill="none" ${a || ''}`; o += `<path d="${garis([10, 0, 0], [10, 10, 0], [0, 10, 0])}${garis([10, 10, 0], [10, 10, 10])}" ${rangka('opacity=".6"')}/>`;
      if(v < 11) for(let i = v - 1; i >= 0; i--) o += tempel('kotak-satu', 26, 26, [i + .5, .5, .5]); else if(v < 20) for(let j = v - 10; j >= 0; j--) o += tempel('kotak-baris', 144, 56, [5, j + .5, .5]); else for(let c = 0; c < v - 18; c++) o += tempel('kotak-lapis', 210, 106, [5, 5, c + .5]);
      o += `<path d="${garis([10, 0, 0], [0, 0, 0], [0, 10, 0], [0, 10, 10], [0, 0, 10], [10, 0, 10], [10, 0, 0])}${garis([0, 0, 0], [0, 0, 10])}${garis([0, 10, 10], [10, 10, 10], [10, 0, 10])}" ${rangka()}/>`;
      o += potong('anak-susu', 130, 216, 0, 0, 130, 216, -8, 36) + teks(284, 254, '1 m', `style="font-size:14px;fill:${SAMAR}"`) + teks(346, 156, '1 m', `style="font-size:14px;fill:${SAMAR}"`); s.innerHTML = o; h(tulis(n), `${tulis(n)} L`, `${tulis(n / 1000, n % 1000 ? (n % 100 ? (n % 10 ? 3 : 2) : 1) : 0)} m³`);
      kata(v < 10 ? 'Satu kotak berisi 1 liter, sama dengan kotak susu yang dibawa anak itu. Rusuknya 10 cm.' : v === 10 ? 'Satu baris penuh: 10 kotak sepanjang 1 m.' : v < 19 ? `${v - 9} baris berisi ${satu(`${v - 9} × 10 = ${n} kotak`)}.` : v === 19 ? 'Satu lapis penuh: 10 × 10 = 100 kotak.' : v < 28 ? `${v - 18} lapis berisi ${satu(`${v - 18} × 100 = ${n} kotak`)}.` : '10 × 10 × 10 = <b>1.000 kotak</b>. Jadi 1 m³ sama dengan 1.000 liter.', v === 28 ? 'ok' : ''); lapor(isi, {n}); };
    segar();
  });
  misi('kubik', {lapis: k => k.n === 100, sebagian: k => k.n === 400, penuh: k => k.n === 1000});

  /* ---------- 4. km/jam menjadi m/s: berjalan satu detik ---------- */
  buat('laju', isi => {
    const X0 = 20, M = 11, s = bidang(isi, 164, 'Mobil di jalan lurus dengan penanda jarak 0 sampai 30 meter'), k = kendali(isi), G = geser(k, 'Kelajuan mobil', [9, 108, 9, 18], v => `${v} km/jam`, () => segar()), [b] = deret(isi, ['Jalankan 1 detik', () => jalan(), 1]), h = hasil(isi, ['Jarak dalam 1 detik', 'Kelajuan']), kata = kabar(isi); s.innerHTML = potong('jalan', 360, 120, 0, 0, 360, 120, 0, 0); const atas = Alat.svg('g', {}, s); let berjalan = false, henti = () => {};
    const ms = v => tulis(v / 3.6, (v / 3.6) % 1 ? 1 : 0), gambar = (d, selesai) => { const x = X0 + M * d; let o = potong('mobil', 44, 22, 0, 0, 44, 22, x - 41, 73); for(let i = 0; i <= 30; i++) o += `<path d="M${X0 + M * i} 120v${i % 5 ? 6 : 11}" stroke="var(--ink)" stroke-width="${i % 5 ? 1.2 : 2}"/>${i % 5 ? '' : teks(X0 + M * i, 146, i, 'style="font-size:14px"')}`; o += `<path d="M${X0} 120H${X0 + M * 30}" stroke="var(--ink)" stroke-width="2"/>` + teks(180, 161, 'jarak (m)', `style="font-size:14px;fill:${SAMAR}"`); if(d > 0) o += `<path d="M${X0} 111H${x.toFixed(1)}" stroke="${HIJAU}" stroke-width="6" stroke-linecap="round"/>`; if(selesai) o += `<rect x="${Math.min(300, Math.max(4, X0 + M * d / 2 - 28))}" y="84" width="56" height="22" rx="7" fill="var(--surface)"/>` + teks(Math.min(300, Math.max(4, X0 + M * d / 2 - 28)) + 28, 100, `${ms(G.v)} m`, `style="fill:${HIJAU}"`); atas.innerHTML = o; };
    const segar = () => { henti(); berjalan = false; b.disabled = false; gambar(0); h('?', '? m/s'); kata('Tebak dulu berapa meter mobil ini maju dalam satu detik, lalu jalankan.'); };
    const jalan = () => { if(berjalan) return; berjalan = true; b.disabled = true; const v = G.v; henti = gerakkan(1, t => gambar(v / 3.6 * t), () => { berjalan = false; b.disabled = false; gambar(v / 3.6, true); h(`${ms(v)} m`, `${ms(v)} m/s`); kata(`${v} km = ${tulis(v * 1000)} m, dan 1 jam = 3.600 s. ${satu(`${tulis(v * 1000)} : 3.600 = <b>${ms(v)}</b>`)}, jadi kelajuannya ${satu(`${ms(v)} m/s`)}.`, 'ok'); lapor(isi, {v}); }); };
    segar();
  });
  misi('laju', {sepuluh: k => k.v === 36, dualima: k => k.v === 90});
})();
