/* Alat bab Gelombang, Bunyi, dan Cahaya, pelajaran 1-5: pegas, tali, dua-perahu, rakit, pantul.
   Pelajaran 6-12 ada di bunyi.js, dan pelajaran 13-16 di cahaya.js.
   Arti warna di seluruh bab: biru gelombang utama, jingga gelombang kedua atau pantulan, hijau arah rambat dan cepat rambat, ungu hasil superposisi. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, panah} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', INK = 'var(--ink)', TAU = 2 * Math.PI;
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); }, sama = (a, b, t = 1e-6) => Math.abs(a - b) < t;
  // angka, tanda hitung, dan satuannya tidak boleh terpisah baris di HP
  const rapat = t => t.replace(/ ([=×÷+−≈]) /g, '\u00a0$1\u00a0').replace(/(\d) (m\/s|m|cm|Hz|s|kali)\b/g, '$1\u00a0$2');
  const gambar = (nama, x, y, w, h, a = '') => `<image href="${GAMBAR}${nama}.webp" x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" ${a}/>`;
  const teks = (x, y, t, w = INK, jangkar = 'middle', ukuran = 14, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="${ukuran}" font-weight="700" text-anchor="${jangkar}" style="fill:${w}" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const bulat = (x, y, w, r = 6) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  // garis y = f(x) dari x0 sampai x1
  const lintas = (x0, x1, f, langkah = 2) => { let d = ''; for(let x = x0; ; x = Math.min(x1, x + langkah)){ d += (d ? 'L' : 'M') + r1(x) + ' ' + r1(f(x)); if(x >= x1) return d; } };
  const kurva = (x0, x1, f, w, t = 3.6, a = '') => `<path d="${lintas(x0, x1, f)}" fill="none" stroke="${w}" stroke-width="${t}" stroke-linecap="round" stroke-linejoin="round" ${a}/>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); let lama = ''; return (t, jenis = '') => { if(t + jenis === lama) return; lama = t + jenis; k.className = 'kabar ' + jenis; k.innerHTML = rapat(t); }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const deret = (isi, daftar) => { const d = el('<div class="deret"></div>'); isi.appendChild(d); return daftar.map(([t, fn]) => { const b = el(`<button type="button" class="btn sm">${t}</button>`); b.onclick = () => fn(b); d.appendChild(b); return b; }); };
  // gerak terus-menerus: fn(detik sejak gambar sebelumnya). Berhenti di luar layar, dan mulai diam kalau siswa memilih gerak yang dikurangi.
  function jalan(isi, wadah, fn){
    let hidup = !matchMedia('(prefers-reduced-motion: reduce)').matches, tampak = false, lalu = 0, nomor = 0; const b = el('<button type="button" class="btn sm"></button>');
    const minta = () => { if(!nomor && hidup && tampak && !document.hidden) nomor = requestAnimationFrame(kini => { nomor = 0; const dt = Math.min(.05, (kini - lalu) / 1000); lalu = kini; fn(dt); minta(); }); }, mulai = () => { lalu = performance.now(); minta(); }, nama = () => { b.textContent = hidup ? 'Jeda' : 'Jalankan'; };
    b.onclick = () => { hidup = !hidup; nama(); mulai(); }; nama(); wadah.appendChild(b); new IntersectionObserver(([x]) => { tampak = x.isIntersecting; if(tampak) mulai(); }).observe(isi); document.addEventListener('visibilitychange', mulai);
  }

  /* ---------- 1. satu gelombang di pegas panjang; pegasnya 4 m = 268 satuan ---------- */
  buat('pegas', isi => {
    const X0 = 50, L = 268, Y = 92, V = 118, T = .85, LAMA = L / V + T + .5, s = bidang(isi, 176, 'Pegas panjang dengan pita jingga, dipegang di ujung kiri. Lonceng tergantung di ujung kanannya.'), k = kendali(isi), p = geser(k, 'Letak pita', [.5, 3.5, .5, 2], v => desimal(v) + ' m dari tangan', () => { t = -1; gambarkan(); }), kata = kabar(isi);
    let t = -1, jenis = 0, henti = () => {}, kirimJenis = new Set(), tempat = new Set();
    const [samping, dorong] = deret(isi, [['Goyang ke atas-bawah', () => kirim(0)], ['Dorong lalu tarik', () => kirim(1)]]);
    // satu getaran penuh, mulai dan selesai dengan halus
    const getar = u => { const q = (t - u * L / V) / T; return t < 0 || q <= 0 || q >= 1 ? 0 : Math.sin(TAU * q) * Math.sin(Math.PI * q) ** 1.2; };
    const pusat = u => { const g = getar(u); return jenis ? [X0 + L * u + 17 * g, Y] : [X0 + L * u, Y - 34 * g]; };
    function gulungan(a, b, depan){ let d = ''; for(let i = a; i < b; i++) for(let j = 0; j <= 8; j++){ const q = Math.PI * ((depan ? 0 : 1) + j / 8), [x, y] = pusat(Math.min(1, (i + (depan ? 0 : .5) + j / 16) / 44)); d += (j ? 'L' : 'M') + r1(x + 5 * Math.sin(q)) + ' ' + r1(y - 15 * Math.cos(q)); } return d; }
    function gambarkan(){
      const n = Math.round(p.v / 4 * 44), [x, y] = pusat(n / 44), [tx, ty] = pusat(0), g = getar(1), bunyi = t > L / V && t < LAMA ? Math.sin((t - L / V) * 26) * 16 * Math.exp(-(t - L / V) * 1.6) : 0, w = '#7d889b';
      let o = `<path d="M336 8V34M322 8H350" stroke="${SAMAR}" stroke-width="5" stroke-linecap="round"/><g transform="rotate(${r1(bunyi)} 336 34)"><path d="M336 34v8M322 72c4-6 4-12 5-18 1-8 5-12 9-12s8 4 9 12c1 6 1 12 5 18Z" fill="#e2b13c" stroke="#8a6414" stroke-width="2" stroke-linejoin="round"/><circle cx="336" cy="75" r="4.5" fill="#8a6414"/></g>`;
      if(Math.abs(bunyi) > 2) o += `<path d="M317 50q-7 9 0 18M309 45q-10 14 0 28M354 52q5 8 0 16" fill="none" stroke="${J}" stroke-width="2.6" stroke-linecap="round"/>`;
      const [ex, ey] = pusat(1); o += `<path d="M${r1(ex)} ${r1(ey)}C330 ${r1(ey)} 336 90 336 79" fill="none" stroke="${SAMAR}" stroke-width="2.4"/>`;
      o += `<path d="${gulungan(0, 44, false)}" fill="none" stroke="${w}" stroke-width="2" stroke-opacity=".7"/><path d="${gulungan(0, 44, true)}" fill="none" stroke="${w}" stroke-width="2.6" stroke-linecap="round"/>`;
      const X = X0 + L * n / 44; o += jenis ? `<path d="M${r1(X - 17)} ${Y + 48}h34" stroke="${J}" stroke-width="2" stroke-dasharray="3 4"/>` : `<path d="M${r1(X)} ${Y - 34}v68" stroke="${J}" stroke-width="2" stroke-dasharray="3 4"/>`;
      o += `<path d="${gulungan(n, n + 1, false)}${gulungan(n, n + 1, true)}" fill="none" stroke="${J}" stroke-width="4.6" stroke-linecap="round"/><path d="M${r1(x + 1)} ${r1(y + 14)}c-6 8 5 13 -3 24l7-3 5 5c4-10-4-16-3-26Z" fill="${J}" stroke="var(--surface)" stroke-width="1"/>`;
      o += gambar('lengan', tx - 45, ty - 16, 56, 32); if(t >= 0 && t < LAMA) o += panah(120, 160, 218, 160, H, 4) + teks(228, 165, 'arah rambat', H, 'start', 13); s.innerHTML = o;
    }
    function kirim(j){
      henti(); jenis = j; kata('Lihat pitanya, lalu lihat loncengnya.');
      henti = Alat.gerakkan(LAMA, d => { t = d; gambarkan(); }, () => { t = -1; gambarkan(); kirimJenis.add(j); tempat.add(p.v); kata(j ? 'Pitanya bergerak <b>maju-mundur, searah</b> arah rambat, lalu kembali ke tempatnya. Yang sampai ke lonceng hanya energinya.' : 'Pitanya bergerak <b>naik-turun, tegak lurus</b> arah rambat, lalu kembali ke tempatnya. Yang sampai ke lonceng hanya energinya.', 'ok'); lapor(isi, {atas: kirimJenis.has(0), dorong: kirimJenis.has(1), tempat: tempat.size}); });
    }
    kata('Kirim satu gelombang ke lonceng di ujung sana.'); gambarkan();
  });
  misi('pegas', {atas: k => k.atas, dorong: k => k.dorong, pindah: k => k.tempat > 1});

  /* ---------- 2. tali 8 m yang digoyang terus; tali ringan 2 m/s, tali berat 1 m/s; 40 satuan = 1 m ---------- */
  buat('tali', isi => {
    const X0 = 30, M = 40, Y = 92, XT = X0 + 4 * M, XA = X0 + 8 * M, s = bidang(isi, 206, 'Tali sepanjang 8 m yang ujung kirinya digoyang naik-turun'), k = kendali(isi), jenis = segmen(isi, 'Tali di sebelah kanan', ['Satu tali', 'Disambung tali berat'], i => { berat = i === 1; jenis(i); ubah(); }), kata = kabar(isi);
    let berat = false, fase = 0; const f = geser(k, 'Frekuensi goyangan', [.5, 2, .5, 1], v => desimal(v) + ' Hz', () => ubah()), a = geser(k, 'Amplitudo', [5, 25, 5, 15], v => v + ' cm', () => ubah());
    const LK = () => 2 / f.v, LN = () => (berat ? 1 : 2) / f.v, TINGGI = () => a.v * 1.5;
    // sudut fase gelombang di titik x, dalam satuan gambar
    const sudut = x => TAU * (fase - Math.min(x - X0, 4 * M) / M / LK() - Math.max(0, x - XT) / M / LN()), y = x => Y - TINGGI() * Math.sin(sudut(x));
    // dua puncak yang paling dekat dengan tengah daerah [a, b]
    function kurung(a, b, L, w){ const q = L * M, n = Math.round((sudut((a + b) / 2) - Math.PI / 2) / TAU), geserX = (sudut((a + b) / 2) - Math.PI / 2) / TAU - n; let x2 = (a + b) / 2 + geserX * q + (geserX < 0 ? q : 0), x1 = x2 - q; if(x1 < a - 1 || x2 > b + 1) return ''; const Yk = Y - 54; return `<path d="M${r1(x1)} ${Yk - 6}V${r1(Y - TINGGI() - 5)}M${r1(x2)} ${Yk - 6}V${r1(Y - TINGGI() - 5)}" stroke="${SAMAR}" stroke-width="1.6" stroke-dasharray="3 4"/>` + panah((x1 + x2) / 2, Yk, x1 + 1, Yk, INK, 2.4) + panah((x1 + x2) / 2, Yk, x2 - 1, Yk, INK, 2.4) + teks((x1 + x2) / 2, Yk - 9, 'λ = ' + desimal(L) + ' m', INK, 'middle', 14); }
    function gambarkan(){
      let o = `<path d="M${X0} ${Y}H${XA}" stroke="var(--line)" stroke-width="2"/>`; for(let i = 0; i <= 8; i++) o += `<path d="M${X0 + i * M} 158v${i % 2 ? 5 : 8}" stroke="${SAMAR}" stroke-width="1.6"/>` + (i % 2 ? '' : teks(X0 + i * M, 180, i + (i === 8 ? ' m' : ''), SAMAR, i === 8 ? 'end' : 'middle', 13)); o += `<path d="M${X0} 158H${XA}" stroke="${SAMAR}" stroke-width="1.6"/>`;
      o += kurva(X0, berat ? XT : XA, y, D, 4); if(berat) o += kurva(XT, XA, y, '#8a5a34', 8) + kurva(XT, XA, y, '#c08a55', 3) + `<circle cx="${XT}" cy="${r1(y(XT))}" r="5.500" fill="#5b6480" stroke="var(--surface)" stroke-width="1.500"/>`;
      o += berat ? kurung(X0, XT, LK()) + kurung(XT, XA, LN()) : kurung(X0, XA, LK());
      const P = berat ? [[X0 + 26, 2], [XT + 34, 1]] : [[X0 + 26, 2]]; for(const [x, v] of P) o += panah(x, 200, x + v * 22, 200, H, 3.4) + teks(x + v * 22 + 8, 205, 'v = ' + v + ' m/s', H, 'start', 13);
      o += bulat(X0 + 3 * M, y(X0 + 3 * M), J, 6.5) + (berat ? bulat(XT + 2 * M, y(XT + 2 * M), J, 6.5) : ''); s.innerHTML = o + gambar('lengan', X0 - 45, y(X0) - 16, 56, 32);
    }
    function ubah(){ gambarkan(); const b = v => desimal(v), t = (L, v) => `${b(L)} m × ${b(f.v)} Hz ${sama(+L.toFixed(2), L) ? '=' : '≈'} <b>${v} m/s</b>`; kata(berat ? `Tali ringan: ${t(LK(), 2)}.<br>Tali berat: ${t(LN(), 1)}.<br>Frekuensinya sama di kedua tali.` : `Panjang gelombang kali frekuensi: ${t(LK(), 2)}.`); lapor(isi, {f: f.v, a: a.v, berat, kiri: LK(), kanan: LN()}); }
    jenis(0); ubah(); const d = el('<div class="deret"></div>'); isi.appendChild(d); jalan(isi, d, dt => { fase += dt * f.v; gambarkan(); });
  });
  misi('tali', {rapat: k => sama(k.kiri, 1), tinggi: k => k.a === 25, berat: k => k.berat && sama(k.kanan, 2)});

  /* ---------- 3. dua perahu di ombak yang sama; 19 satuan = 1 m. Jarum di atas perahu berputar sekali tiap ayunan, tingginya mengikuti perahunya. ---------- */
  buat('dua-perahu', isi => {
    const X = 44, S = 19, Y = 146, A = 17, s = bidang(isi, 238, 'Perahu merah dan perahu hijau di ombak yang sama, masing-masing dengan jarum fase di atasnya'), k = kendali(isi), kata = kabar(isi); let fase = .12;
    const d = geser(k, 'Jarak kedua perahu', [4, 14, 1, 6], v => v + ' m', () => ubah()), L = geser(k, 'Panjang gelombang', [4, 10, 2, 8], v => v + ' m', () => ubah());
    const sudut = x => TAU * (fase - (x - X) / S / L.v), y = x => Y - A * Math.sin(sudut(x));
    const perahu = (x, nama) => { const miring = Math.atan(A * Math.cos(sudut(x)) * TAU / S / L.v) * 50; return `<g transform="translate(${r1(x)} ${r1(y(x))}) rotate(${r1(miring)})">${gambar(nama, -39, -44, 78, 54.6)}</g>`; };
    const jam = (x, w) => { const q = sudut(x), c = 38, R = 22; return `<circle cx="${r1(x)}" cy="${c}" r="${R}" fill="var(--surface)" stroke="${SAMAR}" stroke-width="2"/><path d="M${r1(x - R)} ${c}h${2 * R}" stroke="var(--line)" stroke-width="2"/>` + panah(x, c, x + (R - 3) * Math.cos(q), c - (R - 3) * Math.sin(q), w, 3.4); };
    function gambarkan(){ const x2 = X + d.v * S; s.innerHTML = `<path d="${lintas(0, 360, y)}L360 196H0Z" fill="${D}" fill-opacity=".2"/>` + kurva(0, 360, y, D, 4) + panah(150, 184, 206, 184, H, 3.4) + teks(214, 189, 'arah rambat', H, 'start', 13) + perahu(X, 'perahu') + perahu(x2, 'perahu-dua') + jam(X, '#d9493a') + jam(x2, '#2f8f8a') + `<path d="M${X} 206v20M${r1(x2)} 206v20" stroke="${SAMAR}" stroke-width="2"/>` + panah((X + x2) / 2, 220, X + 2, 220, INK, 2.6) + panah((X + x2) / 2, 220, x2 - 2, 220, INK, 2.6) + teks((X + x2) / 2, 212, d.v + ' m', INK, 'middle', 14); }
    function ubah(){
      gambarkan(); const q = d.v / L.v, r = q - Math.floor(q + 1e-9), bulat = sama(r, 0), lawan = sama(r, .5), pas = sama(+q.toFixed(2), q);
      kata(`Beda fase = ${d.v} ÷ ${L.v} ${pas ? '=' : '≈'} <b>${desimal(q)}</b>.<br>` + (bulat ? '<b>Sefase</b>: keduanya selalu naik-turun bersamaan.' : lawan ? '<b>Berlawanan fase</b>: satu di puncak ketika yang lain di lembah.' : `Perahu hijau tertinggal ${desimal(r)} ayunan.`), bulat || lawan ? 'ok' : ''); lapor(isi, {bulat, lawan, L: L.v});
    }
    ubah(); const e = el('<div class="deret"></div>'); isi.appendChild(e); jalan(isi, e, dt => { fase += dt * .45; gambarkan(); });
  });
  misi('dua-perahu', {sefase: k => k.bulat, lawan: k => k.lawan, lain: k => k.bulat && k.L !== 8});

  /* ---------- 4. merakit y = A sin(ωt ∓ kx); sumbu x 4 m, 80 satuan = 1 m ---------- */
  buat('rakit', isi => {
    const X0 = 24, M = 80, Y = 106, s = bidang(isi, 212, 'Gelombang yang bentuk dan geraknya mengikuti rumus di atasnya'), angka = hasil(isi, ['Panjang gelombang', 'Laju']), k = kendali(isi), arah = segmen(isi, 'Tanda di depan kx', ['ωt − kx', 'ωt + kx'], i => { kiri = i === 1; arah(i); ubah(); }), PI = v => (v === 1 ? '' : desimal(v)) + 'π';
    let kiri = false, fase = 0; const a = geser(k, 'A', [1, 5, 1, 3], v => v + ' cm', () => ubah()), w = geser(k, 'ω', [1, 4, 1, 2], v => PI(v) + ' rad/s', () => ubah()), q = geser(k, 'k', [1, 4, 1, 2], v => PI(v) + ' rad/m', () => ubah());
    const y = x => Y - a.v * 9 * Math.sin(TAU * fase - (kiri ? -1 : 1) * q.v * Math.PI * (x - X0) / M);
    function gambarkan(){
      let o = `<path d="M${X0} ${Y}H346" stroke="var(--line)" stroke-width="2"/><path d="M${X0} 50V168H346" stroke="${SAMAR}" stroke-width="1.6" fill="none"/>`; for(let i = 0; i <= 4; i++) o += `<path d="M${X0 + i * M} 168v6" stroke="${SAMAR}" stroke-width="1.6"/>` + teks(X0 + i * M, 190, i + (i === 4 ? ' m' : ''), SAMAR, i === 4 ? 'end' : 'middle', 13);
      const v = w.v / q.v, g = Math.min(120, 26 + v * 22); s.innerHTML = o + kurva(X0, X0 + 4 * M, y, D, 4) + bulat(X0, y(X0), J, 6.5) + (kiri ? panah(184 + g / 2, 42, 184 - g / 2, 42, H, 4) : panah(184 - g / 2, 42, 184 + g / 2, 42, H, 4)) + `<text x="184" y="24" text-anchor="middle" font-size="19" font-weight="700" style="fill:${INK}">y = <tspan style="fill:${J}">${tulis(a.v / 100, 2)}</tspan> sin(<tspan style="fill:var(--w-h)">${PI(w.v)}</tspan>t <tspan style="fill:${H}">${kiri ? '+' : '−'}</tspan> <tspan style="fill:${D}">${PI(q.v)}</tspan>x)</text>`;
    }
    function ubah(){ gambarkan(); const L = 2 / q.v, v = w.v / q.v, d = (x, sat) => (sama(+x.toFixed(2), x) ? '' : '≈ ') + desimal(x) + ' ' + sat; angka(d(L, 'm'), d(v, 'm/s')); lapor(isi, {kiri, L, v, a: a.v}); }
    arah(0); ubah(); const e = el('<div class="deret"></div>'); isi.appendChild(e); jalan(isi, e, dt => { fase += dt * w.v / 2; gambarkan(); });
  });
  misi('rakit', {panjang: k => sama(k.L, 2), kiri: k => k.kiri && k.a === 5, laju: k => !k.kiri && sama(k.v, 1.5)});

  /* ---------- 5. gelombang datang, pantulan, dan jumlahnya di tali 90 cm; 3,5 satuan = 1 cm. x dihitung dari ujung pantul di kanan. ---------- */
  buat('pantul', isi => {
    const XP = 334, M = 3.5, Y1 = 48, Y2 = 142, A = 21, s = bidang(isi, 236, 'Gelombang datang dan pantulannya di atas, jumlah keduanya di bawah'), k = kendali(isi), ujung = segmen(isi, 'Ujung kanan tali', ['Ujung terikat', 'Ujung bebas'], i => { bebas = i === 1; ujung(i); ubah(); }), kata = kabar(isi);
    let bebas = false, fase = .15; const L = geser(k, 'Panjang gelombang', [24, 80, 4, 60], v => v + ' cm', () => ubah()), c = geser(k, 'Letak garis hijau', [0, 80, 1, 34], v => v + ' cm dari ujung', () => ubah());
    const datang = x => A * Math.sin(TAU * (fase + (XP - x) / M / L.v)), pantul = x => (bebas ? 1 : -1) * A * Math.sin(TAU * (fase - (XP - x) / M / L.v)), jumlah = x => datang(x) + pantul(x);
    const besar = d => Math.abs((bebas ? Math.cos : Math.sin)(TAU * d / L.v));   // 0 di simpul, 1 di perut
    function gambarkan(){
      let o = `<path d="M20 ${Y1}H${XP}M20 ${Y2}H${XP}" stroke="var(--line)" stroke-width="2"/>`, t = '';
      for(let n = 0; ; n++){ const d = n * L.v / 4; if(d > 88) break; const x = XP - d * M, simpul = bebas ? n % 2 === 1 : n % 2 === 0; t += simpul ? `<circle cx="${r1(x)}" cy="${Y2}" r="5" fill="${INK}"/>` + teks(x, 208, 'S', INK, 'middle', 13) : teks(x, 208, 'P', U, 'middle', 13); }
      o += `<path d="${lintas(20, XP, x => Y2 - 2 * A * besar((XP - x) / M))}" fill="none" stroke="${U}" stroke-width="1.6" stroke-opacity=".45"/><path d="${lintas(20, XP, x => Y2 + 2 * A * besar((XP - x) / M))}" fill="none" stroke="${U}" stroke-width="1.6" stroke-opacity=".45"/>`;
      o += kurva(20, XP, x => Y1 - datang(x), D, 3) + kurva(20, XP, x => Y1 - pantul(x), J, 3) + kurva(20, XP, x => Y2 - jumlah(x), U, 4.4) + t;
      o += panah(26, 14, 60, 14, D, 3) + teks(67, 19, 'datang', D, 'start', 13) + panah(XP, 14, XP - 34, 14, J, 3) + teks(XP - 41, 19, 'pantulan', J, 'end', 13) + teks(20, 92, 'jumlahnya', U, 'start', 13);
      o += bebas ? `<path d="M${XP + 6} ${Y1 - 26}V${Y1 + 30}M${XP + 6} ${Y2 - 50}V${Y2 + 50}" stroke="${SAMAR}" stroke-width="4" stroke-linecap="round"/><circle cx="${XP + 6}" cy="${r1(Y2 - jumlah(XP))}" r="7" fill="none" stroke="${INK}" stroke-width="3"/>` : `<rect x="${XP}" y="${Y1 - 28}" width="12" height="56" rx="2" fill="${SAMAR}"/><rect x="${XP}" y="${Y2 - 50}" width="12" height="100" rx="2" fill="${SAMAR}"/>`;
      const x = XP - c.v * M; s.innerHTML = o + `<path d="M${r1(x)} ${Y2 - 52}V${Y2 + 52}" stroke="${H}" stroke-width="2.4" stroke-dasharray="5 4"/>` + bulat(x, Y2 - jumlah(x), H, 6) + `<path d="M${XP} 222H${r1(x)}" stroke="${H}" stroke-width="2.6"/><path d="M${XP} 217v10M${r1(x)} 217v10" stroke="${H}" stroke-width="2.6"/>` + (c.v > 24 ? teks((x + XP) / 2, 227, c.v + ' cm', H, 'middle', 13) : teks(x - 8, 227, c.v + ' cm', H, 'end', 13));
    }
    function ubah(){
      gambarkan(); const b = besar(c.v), simpul = b < .02, perut = b > .999, d = c.v / L.v; kata(simpul ? '<b>Simpul.</b> Kedua gelombang selalu saling menghapus di sini.' : perut ? '<b>Perut.</b> Kedua gelombang saling menguatkan, jadi ayunannya paling lebar.' : `Ayunan di garis hijau ${desimal(b * 100, 0)}% dari ayunan terlebar.`, simpul || perut ? 'ok' : ''); lapor(isi, {simpul, perut, bebas, x: c.v, L: L.v, d});
    }
    ujung(0); ubah(); const e = el('<div class="deret"></div>'); isi.appendChild(e); jalan(isi, e, dt => { fase += dt * .4; gambarkan(); });
  });
  misi('pantul', {simpul: k => !k.bebas && k.simpul && k.x > 0, perut: k => !k.bebas && k.perut, bebas: k => k.bebas && k.simpul});
})();
