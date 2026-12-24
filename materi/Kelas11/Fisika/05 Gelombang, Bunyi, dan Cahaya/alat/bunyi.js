/* Alat bab Gelombang, Bunyi, dan Cahaya, pelajaran 6-12: cari-retak, dawai, pipa, bandul, kolom-udara, doppler, layangan, desibel.
   Arti warna: biru gelombang utama, jingga gema atau gelombang kedua, hijau arah rambat dan cepat rambat, ungu hasil superposisi.
   Bunyi hanya terdengar setelah tombol Dengarkan ditekan, pelan, dan berhenti sendiri. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil, panah} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', U = 'var(--w-r)', SAMAR = 'var(--muted)', INK = 'var(--ink)', TAU = 2 * Math.PI;
  const r1 = v => +v.toFixed(1), desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); }, sama = (a, b, t = 1e-6) => Math.abs(a - b) < t;
  // angka, tanda hitung, dan satuannya tidak boleh terpisah baris di HP
  const rapat = t => t.replace(/ ([=×÷+−≈]) /g, '\u00a0$1\u00a0').replace(/(\d) (m\/s|cm\/μs|μs|m|cm|Hz|dB|N|s|kali)(?![\w])/g, '$1\u00a0$2');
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

  /* bunyi dari Web Audio. Tombolnya hanya dipasang kalau perambannya bisa, volumenya dibatasi, dan hanya satu bunyi yang terdengar pada satu saat. */
  const AC = window.AudioContext || window.webkitAudioContext; let ac = null, diam = () => {};
  // susun(ac, tujuan, awal) memasang sumber bunyinya dan mengembalikan daftar yang harus dihentikan
  function bunyikan(susun, lama, keras = .16){
    diam(); ac ??= new AC(); if(ac.state === 'suspended') ac.resume(); const g = ac.createGain(), t = ac.currentTime + .04; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(keras, t + .015); g.gain.setValueAtTime(keras, t + lama - .12); g.gain.linearRampToValueAtTime(0, t + lama); g.connect(ac.destination);
    const sumber = susun(ac, g, t); sumber.forEach(o => { o.start(t); o.stop(t + lama + .02); }); let hidup = true; const ini = diam = () => { if(!hidup) return; hidup = false; g.gain.cancelScheduledValues(0); g.gain.setTargetAtTime(0, ac.currentTime, .015); setTimeout(() => g.disconnect(), 120); }; setTimeout(() => { hidup = false; if(diam === ini) diam = () => {}; }, lama * 1000 + 200);
  }
  // satu nada dari beberapa getaran sinus; bagian: [kelipatan frekuensi, kuat, lama meluruh dalam detik atau 0]
  const nada = (f, bagian) => (ac, g, t) => { const jumlah = bagian.reduce((a, b) => a + b[1], 0); return bagian.filter(([n]) => n * f < 9000).map(([n, k, l]) => { const o = ac.createOscillator(), v = ac.createGain(); o.frequency.value = n * f; v.gain.setValueAtTime(k / jumlah, t); if(l) v.gain.setTargetAtTime(0, t, l); o.connect(v).connect(g); return o; }); };
  const PETIK = [1, 2, 3, 4, 5, 6, 7, 8].map(n => [n, 1 / n, .9 / n ** .7]), TIUP = [[1, 1, 0], [2, .22, 0], [3, .1, 0]];
  const dengarkan = (wadah, fn, kata = 'Dengarkan') => { if(!AC) return; const b = el(`<button type="button" class="btn sm">${kata}</button>`); b.onclick = fn; wadah.appendChild(b); return b; };

  /* ---------- 6. mencari retak dengan gema; balok 30 x 12 cm, 10 satuan = 1 cm. Layarnya 0 sampai 130 mikrodetik. ---------- */
  buat('cari-retak', isi => {
    const X0 = 32, Y0 = 70, C = 10, TS = 226, T0 = 26, SKALA = 2.28, BAHAN = [{nama: 'besi', v: .5, x: 19, d: 5, atas: '#d3dae6', a: '#b4bfce', b: '#8793a8', t: 'Bunyi merambat 5.000 m/s di besi. Itu 0,5 cm setiap μs.'}, {nama: 'plastik', v: .2, x: 9, d: 4, atas: '#ffe39a', a: '#ffd36b', b: '#eeb43c', t: 'Bunyi merambat 2.000 m/s di plastik ini. Itu 0,2 cm setiap μs.'}];
    const s = bidang(isi, 322, 'Balok dengan alat pemeriksa di atasnya. Layar di bawahnya menampilkan gema terhadap waktu.'), jenis = segmen(isi, 'Bahan balok', ['Balok besi', 'Balok plastik'], i => { henti(); m = i; bor = null; jenis(i); ubah(); }), k = kendali(isi), kata = kabar(isi);
    let m = 0, bor = null, henti = () => {}; const kena = [false, false], buka = [false, false];
    const x = geser(k, 'Letak alat pemeriksa', [1, 29, 1, 4], v => v + ' cm', () => { henti(); bor = null; ubah(); }), d = geser(k, 'Kedalaman bor', [1, 11, 1, 8], v => v + ' cm', () => { henti(); bor = null; ubah(); });
    const [lihat, tombolBor] = deret(isi, [['Gerak lambat', () => putar()], ['Bor di sini', () => bora()]]);
    const X = v => X0 + v * C, tepat = () => Math.abs(x.v - BAHAN[m].x) <= 1;
    // tinggi garis di layar pada saat t mikrodetik
    function layar(t){ const b = BAHAN[m], p = (t0, h, l = 1.3) => h * Math.exp(-(((t - t0) / l) ** 2)); return p(1.5, 44) + (tepat() ? p(2 * b.d / b.v, 34) + p(24 / b.v, 16) : p(24 / b.v, 38)) + 1.1 * Math.sin(t * 2.7) * Math.sin(t * .9); }
    function gambarkan(t = null, dalam = null){
      const b = BAHAN[m], a = X(x.v), retak = tepat(), g = 2 * b.d / b.v, dasar = 24 / b.v, X1 = X0 + 300, Y1 = Y0 + 120;
      let o = `<defs><linearGradient id="g11r${m}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${b.a}"/><stop offset="1" stop-color="${b.b}"/></linearGradient></defs><path d="M${X0} ${Y0}l16 -16H${X1 + 12}L${X1} ${Y0}Z" fill="${b.atas}"/><path d="M${X1} ${Y0}l12 -16V${Y1 - 14}L${X1} ${Y1}Z" fill="${b.b}" /><path d="M${X1} ${Y0}l12 -16V${Y1 - 14}L${X1} ${Y1}Z" fill="#000" fill-opacity=".18"/><rect x="${X0}" y="${Y0}" width="300" height="120" fill="url(#g11r${m})"/>`;
      for(let i = 0; i <= 12; i += 2) o += `<path d="M${X0 - 6} ${Y0 + i * C}h6" stroke="${SAMAR}" stroke-width="1.6"/>` + (i % 4 ? '' : teks(X0 - 9, Y0 + i * C + 5, i, SAMAR, 'end', 13)); o += teks(X0 - 4, Y0 - 12, 'cm', SAMAR, 'end', 13);
      // lubang bor dan garis kedalaman yang dipilih
      const yb = Y0 + d.v * C; if(dalam != null || bor){ const ujung = dalam != null ? Y0 + dalam * C : yb; o += `<path d="M${a - 5} ${Y0 - 8}V${r1(ujung - 6)}l5 6l5 -6V${Y0 - 8}Z" fill="#2b3346"/>`; } else o += `<path d="M${a - 26} ${yb}h52" stroke="#1d2536" stroke-width="2.4" stroke-dasharray="5 4"/><path d="M${a} ${Y0}V${yb}" stroke="#1d2536" stroke-width="1.6" stroke-dasharray="3 5"/>`;
      if(buka[m]){ const q = X(b.x), y = Y0 + b.d * C; o += `<path d="M${q - 21} ${y + 2}l7 -6l6 5l8 -7l7 7l8 -5l6 6l-7 4l-8 -4l-7 7l-7 -6l-7 4Z" fill="#1d2536"/>`; }
      // peraba dan kabelnya
      if(dalam == null) o += `<path d="M${a} 34C${a} 14 ${a < 180 ? a + 60 : a - 60} 6 ${a < 180 ? a + 90 : a - 90} 6" fill="none" stroke="#39435a" stroke-width="4" stroke-linecap="round"/><rect x="${a - 13}" y="30" width="26" height="27" rx="5" fill="#2b3346"/><rect x="${a - 13}" y="36" width="26" height="6" fill="#f5b82e"/><rect x="${a - 15}" y="56" width="30" height="7" rx="2" fill="#5b6780"/>`;
      else o += `<rect x="${a - 11}" y="${r1(Y0 + dalam * C - 82)}" width="22" height="${r1(34)}" rx="5" fill="#f07b2f"/><rect x="${a - 6}" y="${r1(Y0 + dalam * C - 50)}" width="12" height="12" rx="2" fill="#5b6780"/><path d="M${a - 3.5} ${r1(Y0 + dalam * C - 40)}h7V${r1(Y0 + dalam * C - 5)}l-3.500 5l-3.500 -5Z" fill="#cfd6e4" stroke="#5b6780" stroke-width="1"/>`;
      // muka gelombang yang turun (biru) dan gemanya (jingga)
      if(t != null){ const muka = (dd, w, l, naik) => { const y = Y0 + dd * C, h = naik ? -5 : 5; return `<path d="M${a - l} ${r1(y - h)}Q${a} ${r1(y + h)} ${a + l} ${r1(y - h)}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-opacity=".75"/><path d="M${a - l} ${r1(y - h)}Q${a} ${r1(y + h)} ${a + l} ${r1(y - h)}" fill="none" stroke="${w}" stroke-width="4" stroke-linecap="round"/>`; };
        const s1 = t * b.v; if(s1 <= 12) o += muka(s1, D, 15, false); else if(s1 <= 24) o += muka(24 - s1, J, 15, true); if(retak && s1 > b.d && s1 <= 2 * b.d) o += muka(2 * b.d - s1, J, 11, true); }
      // layar
      const kini = t == null ? 130 : Math.min(130, t), YB = TS + 66, tx = v => T0 + 12 + v * SKALA; o += `<rect x="10" y="${TS - 14}" width="340" height="106" rx="12" fill="#f5b82e"/><rect x="${T0 - 6}" y="${TS - 6}" width="320" height="90" rx="6" fill="#16202c"/>`;
      for(const v of [0, 50, 100]) o += `<path d="M${r1(tx(v))} ${TS}V${YB + 2}" stroke="#fff" stroke-opacity=".14" stroke-width="1.4"/><text x="${r1(tx(v))}" y="${YB + 15}" font-size="13" font-weight="700" text-anchor="${v ? 'middle' : 'start'}" fill="#c4d0e2">${v}${v === 100 ? ' μs' : ''}</text>`;
      o += `<path d="${lintas(0, kini, v => YB - layar(v), .5).replace(/([ML])([\d.]+)/g, (q, c, v) => c + r1(tx(+v)))}" fill="none" stroke="#7ef0c0" stroke-width="2.4" stroke-linejoin="round"/>`;
      const puncak = (v, h, w, n) => kini >= v ? `<text x="${r1(v > 100 ? tx(130) : tx(v))}" y="${r1(YB - h - 6)}" font-size="13" font-weight="700" text-anchor="${v > 100 ? 'end' : 'middle'}" fill="${w}">${n}</text>` : '';
      if(retak) o += puncak(g, 34, '#ffb067', g + ' μs') + puncak(dasar, 16, '#a9f3d6', 'dasar ' + dasar); else o += puncak(dasar, 38, '#a9f3d6', 'dasar ' + dasar + ' μs'); s.innerHTML = o;
    }
    function ubah(){
      gambarkan(); const b = BAHAN[m], retak = tepat(), g = 2 * b.d / b.v;
      if(!bor) kata(retak ? `Ada gema yang datang lebih awal, setelah ${g} μs. Setiap μs bunyi menempuh ${desimal(b.v)} cm. Atur kedalaman bornya, lalu bor.` : b.t + ' Geser alatnya dan perhatikan layar.', retak ? 'ok' : ''); lapor(isi, {letak: retak, bahan: m, besi: kena[0], plastik: kena[1]});
    }
    // satu detik di layar = 24 mikrodetik di besi, atau 60 di plastik
    function putar(){ henti(); bor = null; const b = BAHAN[m], habis = 24 / b.v + 6, laju = m ? 45 : 18; kata(tepat() ? 'Sebagian bunyi memantul di retak dan pulang lebih dulu. Sisanya memantul di dasar balok.' : 'Bunyi turun sampai dasar balok, memantul, lalu pulang.'); henti = Alat.gerakkan(habis / laju, t => gambarkan(t * laju), () => { gambarkan(); }); }
    function bora(){
      henti(); const b = BAHAN[m], tuju = d.v; bor = null; henti = Alat.gerakkan(.5 + tuju * .09, t => gambarkan(null, Math.max(0, Math.min(tuju, (t - .2) / .09))), () => {
        bor = true; const pas = tepat() && tuju === b.d; if(pas){ kena[m] = true; buka[m] = true; } gambarkan();
        kata(pas ? `<b>Kena!</b> Retaknya ${b.d} cm di bawah permukaan. Bunyinya menempuh ${2 * b.d} cm, pergi dan pulang.` : !tepat() ? 'Tidak ada retak di sini. Cari dulu letak yang memberi gema tambahan di layar.' : tuju === 2 * b.d ? 'Belum kena. Itu jarak pergi <b>dan</b> pulang. Bagi dua.' : 'Belum kena. Kalikan cepat rambat dengan waktu gemanya, lalu bagi dua.', pas ? 'ok' : 'no'); ubah();
      });
    }
    jenis(0); ubah();
  });
  misi('cari-retak', {letak: k => k.letak && k.bahan === 0, bor: k => k.besi, plastik: k => k.plastik});

  /* ---------- 7. satu dawai gitar 80 cm, 1,25 g setiap meter; 3,15 satuan = 1 cm. Tegangan 2k² N memberi cepat rambat 40k m/s. ---------- */
  buat('dawai', isi => {
    const XJ = 288, C = 3.15, Y = 71, s = bidang(isi, 186, 'Gitar dilihat dari atas dengan satu dawai yang bergetar di antara capo dan jembatan'), angka = hasil(isi, ['Cepat rambat', 'Frekuensi']), k = kendali(isi), kata = kabar(isi); let fase = .25;
    const L = geser(k, 'Panjang dawai', [20, 80, 5, 80], v => v + ' cm', () => ubah()), F = geser(k, 'Tegangan', [4, 8, 1, 4], v => 2 * v * v + ' N', () => ubah()), n = geser(k, 'Banyak perut', [1, 4, 1, 1], v => v, () => ubah()), f = () => n.v * 40 * F.v / (2 * L.v / 100);
    s.innerHTML = gambar('gitar-atas', 0, 6, 360, 130) + '<g></g>'; const atas = s.lastChild;
    function gambarkan(){
      const x0 = XJ - L.v * C, bentuk = x => 21 * Math.sin(Math.PI * n.v * (x - x0) / (XJ - x0)), q = Math.cos(TAU * fase); let o = '';
      for(const u of [1, -1]) o += `<path d="${lintas(x0, XJ, x => Y + u * bentuk(x))}" fill="none" stroke="#fff" stroke-width="1.8" stroke-opacity=".75"/>`;
      o += `<path d="M36 ${Y}H${r1(x0)}" stroke="#fff" stroke-width="3" stroke-opacity=".9"/><path d="${lintas(x0, XJ, x => Y - q * bentuk(x))}" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>` + kurva(x0, XJ, x => Y - q * bentuk(x), U, 4.4);
      for(let i = 1; i < n.v; i++) o += bulat(x0 + i * (XJ - x0) / n.v, Y, '#1d2536', 5);
      if(L.v < 80) o += `<rect x="${r1(x0 - 9)}" y="${Y - 31}" width="10" height="62" rx="5" fill="#1d2536"/><rect x="${r1(x0 - 9)}" y="${Y - 40}" width="10" height="14" rx="4" fill="#f5b82e"/>`;
      o += `<path d="M${r1(x0)} 142v18M${XJ} 142v18" stroke="${SAMAR}" stroke-width="2"/>` + panah((x0 + XJ) / 2, 151, x0 + 2, 151, INK, 2.6) + panah((x0 + XJ) / 2, 151, XJ - 2, 151, INK, 2.6) + teks((x0 + XJ) / 2, 176, 'L = ' + L.v + ' cm', INK, 'middle', 15); atas.innerHTML = o;
    }
    function ubah(){ gambarkan(); const N = n.v, b = 2 * L.v / N; angka(40 * F.v + ' m/s', (sama(+f().toFixed(0), f()) ? '' : '≈ ') + tulis(f(), 0) + ' Hz'); kata(`<b>${N > 1 ? 'Nada atas ke-' + (N - 1) : 'Nada dasar'}</b>, ${N} perut.<br>λ = 2 × ${L.v}${N > 1 ? ' ÷ ' + N : ''} ${sama(+b.toFixed(1), b) ? '=' : '≈'} ${desimal(b, 1)} cm`); lapor(isi, {L: L.v, F: 2 * F.v * F.v, n: N, f: f()}); }
    const d = el('<div class="deret"></div>'); isi.appendChild(d); dengarkan(d, () => bunyikan(nada(f(), PETIK), 2.4, .2)); ubah(); jalan(isi, d, dt => { fase += dt * (.5 + f() / 260); gambarkan(); });
  });
  misi('dawai', {pendek: k => k.n === 1 && k.F === 32 && sama(k.f, 200), tegang: k => k.n === 1 && k.L === 80 && sama(k.f, 200), perut: k => k.L === 80 && k.F === 32 && k.n === 3});

  /* ---------- 8. kolom udara di pipa bambu; 5 satuan = 1 cm, cepat rambat 340 m/s. Titik-titiknya partikel udara yang bergerak maju-mundur. ---------- */
  buat('pipa', isi => {
    const X0 = 32, C = 5, Y = 62, R = 30, s = bidang(isi, 178, 'Pipa bambu yang dibelah. Titik biru adalah udara di dalamnya, garis ungu menunjukkan lebar getarannya.'), angka = hasil(isi, ['Panjang gelombang', 'Frekuensi']), ujung = segmen(isi, 'Ujung kanan pipa', ['Ujung terbuka', 'Ujung tertutup'], i => { tutup = i === 1; ujung(i); ubah(); }), k = kendali(isi), kata = kabar(isi);
    let tutup = false, fase = .1; const L = geser(k, 'Panjang pipa', [20, 60, 5, 60], v => v + ' cm', () => ubah()), n = geser(k, 'Nada', [0, 2, 1, 0], v => v ? 'nada atas ke-' + v : 'nada dasar', () => ubah());
    // banyaknya seperempat gelombang di dalam pipa
    const q = () => tutup ? 2 * n.v + 1 : 2 * (n.v + 1), LAMDA = () => 4 * L.v / q(), f = () => 34000 / LAMDA(), lebar = u => Math.cos(Math.PI / 2 * q() * u);
    isi.querySelector('.segmen').parentNode.style.marginTop = '14px'; const acak = i => { const v = Math.sin(i * 127.1 + 3.7) * 43758.5; return v - Math.floor(v); };
    function gambarkan(){
      const P = L.v * C, X1 = X0 + P, g = Math.sin(TAU * fase), kolom = Math.round(P / 9), geserX = Math.min(9, P / q() * .16);
      let o = `<rect x="${X0}" y="${Y - R}" width="${P}" height="${2 * R}" fill="${D}" fill-opacity=".10"/>`;
      for(let i = 0; i < kolom; i++) for(let j = 0; j < 6; j++){ const u = (i + .5 + (acak(i * 6 + j) - .5) * .8) / kolom, x = X0 + u * P + g * geserX * lebar(u); o += `<circle cx="${r1(x)}" cy="${r1(Y - R + 7 + j * 9.2 + (acak(i * 6 + j + 900) - .5) * 5)}" r="2" fill="${D}" fill-opacity=".75"/>`; }
      for(const a of [1, -1]) o += `<path d="${lintas(X0, X1, x => Y - a * 22 * lebar((x - X0) / P))}" fill="none" stroke="var(--surface)" stroke-width="6" stroke-opacity=".7"/>` + kurva(X0, X1, x => Y - a * 22 * lebar((x - X0) / P), U, 3);
      // dinding bambu, ruasnya, dan tutupnya
      for(const y of [Y - R - 9, Y + R]) o += `<rect x="${X0}" y="${y}" width="${P}" height="9" rx="2" fill="#d9b266" stroke="#a87b3a" stroke-width="1.4"/>`; for(let x = 90; x < P - 14; x += 100) o += `<path d="M${X0 + x} ${Y - R - 10}v11M${X0 + x} ${Y + R - 1}v11" stroke="#a87b3a" stroke-width="3" stroke-linecap="round"/>`;
      if(tutup) o += `<rect x="${X1 - 1}" y="${Y - R - 9}" width="10" height="${2 * R + 18}" rx="3" fill="#a87b3a"/>`;
      for(let i = 0; i <= q(); i++){ const x = X0 + i * P / q(), simpul = i % 2 === 1; o += simpul ? `<circle cx="${r1(x)}" cy="${Y}" r="5" fill="${INK}" stroke="var(--surface)" stroke-width="2"/>` : ''; o += teks(x, Y + R + 25, simpul ? 'S' : 'P', simpul ? INK : U, 'middle', 13); }
      o += `<path d="M${X0} 130v16M${X1} 130v16" stroke="${SAMAR}" stroke-width="2"/>` + panah((X0 + X1) / 2, 138, X0 + 2, 138, INK, 2.6) + panah((X0 + X1) / 2, 138, X1 - 2, 138, INK, 2.6) + teks(Math.max((X0 + X1) / 2, 60), 165, 'L = ' + L.v + ' cm', INK, 'middle', 15); s.innerHTML = o;
    }
    const PECAHAN = ['', '¼λ', '½λ', '¾λ', 'λ', '1¼λ', '1½λ'];
    function ubah(){ gambarkan(); const b = LAMDA(), d = (v, m) => (sama(+v.toFixed(m), v) ? '' : '≈ ') + desimal(v, m); angka(d(b, 0) + ' cm', d(f(), 0) + ' Hz'); kata(`<b>${n.v ? 'Nada atas ke-' + n.v : 'Nada dasar'}</b> pipa ${tutup ? 'tertutup' : 'terbuka'}.<br>Pipanya memuat <b>${PECAHAN[q()]}</b>.`); lapor(isi, {tutup, L: L.v, n: n.v}); }
    ujung(0); const d = el('<div class="deret"></div>'); isi.appendChild(d); dengarkan(d, () => bunyikan(nada(f(), TIUP), 1.6, .14)); ubah(); jalan(isi, d, dt => { fase += dt * (.6 + f() / 1500); gambarkan(); });
  });
  misi('pipa', {buka: k => !k.tutup && k.n === 0 && k.L === 40, tutup: k => k.tutup && k.n === 0 && k.L === 40, atas: k => k.tutup && k.n === 1});

  /* ---------- 9a. tiga bandul kecil dan satu bandul pendorong pada tali yang sama; 3,3 satuan = 1 cm. Geraknya 1,7 kali lebih cepat daripada aslinya. ---------- */
  buat('bandul', isi => {
    const Y0 = 30, C = 3.3, KECIL = [['A', 15], ['B', 25], ['C', 42]], XK = [142, 208, 286], XD = 66, PILIHAN = [15, 20, 25, 32, 42], LAMA = 9, s = bidang(isi, 206, 'Bandul pendorong dan tiga bandul kecil yang digantung pada satu tali'), k = kendali(isi), kata = kabar(isi), MULAI = 'Tekan Lepaskan, lalu lihat bandul biru mana yang ikut berayun lebar.';
    let henti = () => {}, t = 0, a = 0, kecil = []; const L = geser(k, 'Panjang bandul pendorong', [0, 4, 1, 2], v => PILIHAN[v] + ' cm', () => { henti(); mulai(); gambarkan(); kata(MULAI); }); deret(isi, [['Lepaskan', () => lepas()]]);
    function mulai(){ t = 0; a = -.30; kecil = KECIL.map(() => ({q: 0, w: 0, luas: 0})); }
    // tiap bandul kecil didorong lemah oleh goyangan tali; langkah waktunya tetap supaya hasilnya selalu sama
    function maju(sampai){ const dt = 1 / 240, wd = Math.sqrt(980 / PILIHAN[L.v]); while(t < sampai){ t += dt; a = -.30 * Math.cos(wd * t) * Math.exp(-.012 * t); kecil.forEach((b, i) => { const w = Math.sqrt(980 / KECIL[i][1]); b.w += (-w * w * b.q - .10 * b.w + .22 * w * a) * dt; b.q += b.w * dt; b.luas = Math.max(b.luas, Math.abs(b.q)); }); } }
    const tali = x => Y0 + 5 * Math.sin(Math.PI * (x - 16) / 328);
    function bandul(x, l, q, r, w, nama, luas){
      const y0 = tali(x), P = l * C, X = u => x + P * Math.sin(u), YY = u => y0 + P * Math.cos(u); let o = '';
      if(luas > .03) o += `<path d="M${r1(X(-luas))} ${r1(YY(luas))}A${P} ${P} 0 0 0 ${r1(X(luas))} ${r1(YY(luas))}" fill="none" stroke="${w}" stroke-width="${r * 1.5}" stroke-opacity=".22" stroke-linecap="round"/>`;
      o += `<path d="M${x} ${r1(y0)}L${r1(X(q))} ${r1(YY(q))}" stroke="${SAMAR}" stroke-width="2"/><circle cx="${r1(X(q))}" cy="${r1(YY(q))}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="1.5"/><circle cx="${r1(X(q) - r * .3)}" cy="${r1(YY(q) - r * .35)}" r="${r1(r * .26)}" fill="#fff" fill-opacity=".7"/>`;
      return o + teks(x, 18, nama, w, 'middle', 14) + teks(x, 202, l + ' cm', SAMAR, 'middle', 13);
    }
    function gambarkan(){ s.innerHTML = `<path d="M14 ${Y0 - 14}V186M346 ${Y0 - 14}V186" stroke="#a87b3a" stroke-width="7" stroke-linecap="round"/><path d="${lintas(14, 346, tali)}" fill="none" stroke="${INK}" stroke-width="3"/>` + bandul(XD, PILIHAN[L.v], a, 13, J, 'pendorong', 0) + KECIL.map(([n, l], i) => bandul(XK[i], l, kecil[i].q, 9, D, n, kecil[i].luas)).join(''); }
    function lepas(){
      henti(); mulai(); let sudah = false; const i = KECIL.findIndex(b => b[1] === PILIHAN[L.v]); kata('Perhatikan ayunan yang terus membesar.');
      henti = Alat.gerakkan(LAMA, d => { maju(d * 1.7); gambarkan(); if(d >= 4.5 && !sudah){ sudah = true; kata(i >= 0 ? `<b>Bandul ${KECIL[i][0]}</b> berayun paling lebar. Panjangnya sama dengan bandul pendorong, jadi frekuensinya juga sama.` : 'Semua hanya bergoyang sedikit. Tidak ada yang frekuensinya sama dengan bandul pendorong.', i >= 0 ? 'ok' : ''); lapor(isi, {ikut: i >= 0 ? KECIL[i][0] : ''}); } });
    }
    mulai(); gambarkan(); kata(MULAI);
  });
  misi('bandul', {c: k => k.ikut === 'C', a: k => k.ikut === 'A', tidak: k => k.ikut === ''});

  /* ---------- 9b. garpu tala di atas tabung berisi air; 2,5 satuan = 1 cm. Di sebelah tabung, kerasnya bunyi di setiap letak yang sudah dilewati. ---------- */
  buat('kolom-udara', isi => {
    const Y0 = 62, C = 2.5, XT = 52, LT = 46, XG = 150, F = [500, 680], s = bidang(isi, 268, 'Garpu tala di atas tabung kaca berisi air, dan kerasnya bunyi untuk setiap panjang kolom udara'), garpu = segmen(isi, 'Garpu tala', ['Garpu 500 Hz', 'Garpu 680 Hz'], i => { m = i; garpu(i); ubah(); }), k = kendali(isi), kata = kabar(isi);
    let m = 0, tunda = 0, vol = null; const jejak = [new Map(), new Map()], temu = [new Set(), new Set()], L = geser(k, 'Panjang kolom udara', [6, 72, .5, 6], v => desimal(v, 1) + ' cm', () => ubah());
    const lamda = () => 34000 / F[m], keras = l => .13 / Math.hypot(Math.cos(TAU * l / lamda()), .13), puncak = () => { const q = L.v / (lamda() / 4); return sama(q, Math.round(q)) && Math.round(q) % 2 ? Math.round(q) : 0; };
    function gambarkan(){
      const ya = Y0 + L.v * C, YB = Y0 + 74 * C, K = keras(L.v), X = v => XG + 14 + v * 132; let o = '';
      o += `<rect x="${XT}" y="${r1(ya)}" width="${LT}" height="${r1(YB - ya)}" fill="${D}" fill-opacity=".45"/><path d="M${XT} ${r1(ya)}h${LT}" stroke="${D}" stroke-width="3"/>`;
      const lebar = y => 19 * K * Math.abs(Math.sin(TAU * (ya - y) / C / lamda())); if(K > .2) for(const a of [1, -1]){ let d = ''; for(let y = Y0; y <= ya; y += 2) d += (d ? 'L' : 'M') + r1(XT + LT / 2 + a * lebar(y)) + ' ' + r1(y); o += `<path d="${d}" fill="none" stroke="${U}" stroke-width="3" stroke-linecap="round" stroke-opacity="${r1(Math.min(1, K * 1.4))}"/>`; }
      o += `<path d="M${XT} ${Y0 - 4}V${YB + 6}q0 6 6 6H${XT + LT - 6}q6 0 6 -6V${Y0 - 4}" fill="none" stroke="#8fa3c4" stroke-width="4" stroke-linecap="round"/>`;
      // garpu tala di atas mulut tabung, dan bunyi yang keluar
      o += `<g transform="translate(${XT + LT / 2} 40)"><path d="M-46 0H-10" stroke="#5b6780" stroke-width="6" stroke-linecap="round"/><path d="M30 -9H-2q-8 0 -8 9t8 9H30" fill="none" stroke="#5b6780" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>`;
      for(let i = 0; i < 3; i++) if(K > .25 + i * .25) o += `<path d="M${XT - 14 - i * 9} ${Y0 + 8 - i * 4}q-7 ${10 + i * 4} 0 ${20 + i * 8}" fill="none" stroke="${J}" stroke-width="3" stroke-linecap="round"/>`;
      // grafik di sebelah tabung, sumbu tegaknya sejajar dengan tabung
      o += `<path d="M${XG} ${Y0}V${YB}" stroke="${SAMAR}" stroke-width="1.8"/>`; for(let v = 0; v <= 70; v += 10) o += `<path d="M${XG - 5} ${Y0 + v * C}h5" stroke="${SAMAR}" stroke-width="1.6"/>` + (v % 20 ? '' : teks(XG - 9, Y0 + v * C + 5, v, SAMAR, 'end', 13)); o += teks(XG - 9, Y0 - 12, 'cm', SAMAR, 'end', 13) + teks(XG + 14, Y0 - 12, 'kerasnya bunyi', SAMAR, 'start', 13);
      for(const [l, v] of jejak[m]) o += `<path d="M${XG + 3} ${r1(Y0 + l * C)}H${r1(X(v))}" stroke="${v > .9 ? U : D}" stroke-width="2.2" stroke-opacity="${v > .9 ? 1 : .5}"/>`;
      o += `<path d="M${XT + LT + 4} ${r1(ya)}H${r1(X(K) + 4)}" stroke="${J}" stroke-width="1.8" stroke-dasharray="4 4"/>` + bulat(X(K), ya, J, 6); for(const q of temu[m]) o += teks(XG + 154, Y0 + q * lamda() / 4 * C + (sama(q * lamda() / 4, L.v) ? 20 : 5), desimal(q * lamda() / 4, 1) + ' cm', U, 'start', 13); s.innerHTML = o;
    }
    function ubah(){
      const K = keras(L.v), q = puncak(); jejak[m].set(L.v, K); if(vol) vol.gain.setTargetAtTime(K, ac.currentTime, .05); gambarkan(); clearTimeout(tunda); const T = temu[m], isiQ = ['', '¼λ', '', '¾λ', '', '1¼λ'];
      kata(q ? `<b>Bunyinya paling keras.</b> Kolom udaranya memuat ${isiQ[q]}.` : K > .45 ? 'Mulai keras. Geser sedikit lagi.' : 'Bunyinya pelan. Geser permukaan airnya perlahan.', q ? 'ok' : '');
      tunda = setTimeout(() => { if(q) T.add(q); gambarkan(); if(T.size > 1 && q){ const [a, b] = [...T].sort((x, y) => x - y), h = lamda() / 4; kata(`Jarak dua letak terdekat ${desimal(h * 2, 1)} cm. Itu ½λ, jadi λ = ${desimal(h * 4, 1)} cm dan<br>v = ${desimal(h * 4 / 100)} × ${F[m]} = <b>340 m/s</b>.`, 'ok'); } lapor(isi, {m, satu: temu[0].has(1), dua: temu[0].has(3), lain: temu[1].size > 1}); }, 260);
    }
    garpu(0); const d = el('<div class="deret"></div>'); isi.appendChild(d);
    dengarkan(d, () => bunyikan((ac, g, t) => { vol = ac.createGain(); vol.gain.value = keras(L.v); vol.connect(g); return nada(F[m], [[1, 1, 0], [2, .06, 0]])(ac, vol, t); }, 8, .2), 'Bunyikan garpu tala'); ubah();
  });
  misi('kolom-udara', {satu: k => k.satu, dua: k => k.dua, lain: k => k.lain});

  /* ---------- 10. ambulans dan pengendara motor berpapasan tepat di tengah putaran 6 detik. Sirene 640 Hz, bunyi 340 m/s.
     Di gambar, bunyi 200 satuan/detik dan laju kendaraan dibuat 3 kali lebih besar supaya merapatnya gelombang terlihat. Angka frekuensinya tetap yang sebenarnya. ---------- */
  buat('doppler', isi => {
    const LAMA = 6, TM = 3, V = 200, T = .24, XM = 180, Y = 96, YJ = 140, FS = 640, YG = 202, s = bidang(isi, 236, 'Ambulans dan pengendara motor yang berpapasan, dengan lingkaran gelombang bunyi dari sirene. Grafik di bawahnya adalah gelombang yang sampai ke telinga pengendara.'), angka = hasil(isi, ['Saat mendekat', 'Saat menjauh']), k = kendali(isi), kata = kabar(isi); let t = 1.6;
    const vs = geser(k, 'Laju ambulans', [0, 40, 5, 10], v => v + ' m/s', () => ubah()), vp = geser(k, 'Laju motor', [0, 20, 5, 0], v => v + ' m/s', () => ubah()), A = () => vs.v / 340 * 3 * V, B = () => vp.v / 340 * 3 * V, diamSemua = () => !vs.v && !vp.v;
    // letak ambulans dan motor pada detik ke-u; kalau keduanya diam, jaraknya tetap
    const xa = u => diamSemua() ? 100 : XM + A() * (u - TM), xm = u => diamSemua() ? 270 : XM - B() * (u - TM), dekat = () => FS * (340 + vp.v) / (340 - vs.v), jauh = () => FS * (340 - vp.v) / (340 + vs.v);
    // saat sebuah bunyi dikirim, kalau sampai ke pengendara pada detik ke-u; dihitung dari saat berpapasan
    const kirim = u => { const q = u - TM; return q * (q < 0 ? (V + B()) / (V - A()) : (V - B()) / (V + A())); };
    let grafik = '';
    function gambarkan(){
      let o = `<rect x="0" y="${YJ - 10}" width="360" height="26" fill="#69738a"/><path d="M0 ${YJ + 3}H360" stroke="#fff" stroke-width="2.4" stroke-dasharray="20 16" stroke-opacity=".8"/><path d="M0 ${YJ - 11}H360" stroke="#b9c1d0" stroke-width="3"/>`;
      for(let n = Math.floor(t / T); n * T > t - 2.4; n--){ const r = V * (t - n * T); if(r > 1) o += `<circle cx="${r1(xa(n * T))}" cy="${Y}" r="${r1(r)}" fill="none" stroke="${D}" stroke-width="2.4" stroke-opacity="${(Math.max(.12, .85 - r / 480)).toFixed(2)}"/>`; }
      o += gambar('ambulans-samping', xa(t) - 60, YJ - 48, 90, 52) + `<g transform="translate(${r1(xm(t))} 0) scale(-1 1)">${gambar('motor', -31, YJ - 56, 64, 60)}</g><rect x="0" y="156" width="360" height="80" fill="var(--surface)"/>`;
      const alas = (x, w) => `<rect x="${x}" y="6" width="${w}" height="39" rx="8" fill="var(--surface)" fill-opacity=".88"/>`; if(vs.v) o += alas(8, 82) + panah(20, 18, 20 + 24 + vs.v, 18, H, 3.4) + teks(16, 38, 'ambulans', H, 'start', 13); if(vp.v) o += alas(294, 58) + panah(340, 18, 340 - 24 - vp.v, 18, J, 3.4) + teks(344, 38, 'motor', J, 'end', 13);
      s.innerHTML = o + grafik + `<path d="M${r1(30 + t / LAMA * 300)} ${YG - 22}V${YG + 22}" stroke="${J}" stroke-width="2.6"/>` + bulat(30 + t / LAMA * 300, YG - 22, J, 5);
    }
    function ubah(){
      grafik = `<path d="M30 ${YG}H330" stroke="var(--line)" stroke-width="2"/>` + `<path d="${lintas(30, 330, x => YG - 15 * Math.sin(TAU * kirim((x - 30) / 300 * LAMA) / T), .7)}" fill="none" stroke="${D}" stroke-width="2.4" stroke-linejoin="round"/>` + teks(30, 174, 'yang sampai ke telinga pengendara', INK, 'start', 13) + (diamSemua() ? '' : `<path d="M180 ${YG - 18}V${YG + 18}" stroke="${SAMAR}" stroke-width="1.6" stroke-dasharray="3 4"/>` + teks(105, 234, 'mendekat', SAMAR, 'middle', 13) + teks(255, 234, 'menjauh', SAMAR, 'middle', 13));
      gambarkan(); const w = v => (sama(+v.toFixed(0), v) ? '' : '≈ ') + tulis(v, 0) + ' Hz'; angka(w(dekat()), w(jauh()));
      kata(diamSemua() ? 'Keduanya diam. Nadanya sama dengan nada aslinya, 640 Hz.' : !vp.v ? 'Di depan ambulans gelombangnya merapat. Di belakangnya merenggang.' : !vs.v ? 'Jarak antargelombangnya sama. Pengendara menyongsong gelombang, jadi lebih banyak yang sampai setiap detik.' : 'Gelombangnya merapat, dan pengendara menyongsongnya. Perubahannya semakin besar.'); lapor(isi, {vs: vs.v, vp: vp.v, dekat: dekat(), jauh: jauh()});
    }
    ubah(); const d = el('<div class="deret"></div>'); isi.appendChild(d);
    dengarkan(d, () => { t = 0; bunyikan((ac, g, t0) => { const o = nada(1, [[1, 1, 0], [2, .3, 0], [3, .12, 0]])(ac, g, t0); o.forEach((x, i) => { const n = i + 1; x.frequency.setValueAtTime(dekat() * n, t0); if(!diamSemua()){ x.frequency.setValueAtTime(dekat() * n, t0 + TM - .25); x.frequency.linearRampToValueAtTime(jauh() * n, t0 + TM + .25); } }); return o; }, LAMA, .12); }, 'Dengarkan papasannya');
    jalan(isi, d, dt => { t = (t + dt) % LAMA; gambarkan(); });
  });
  misi('doppler', {sumber: k => !k.vp && k.vs === 20, pendengar: k => !k.vs && k.vp > 0, besar: k => k.dekat > 750});

  /* ---------- 11. dua bilah gangsa; jendela gambarnya 1 detik selebar 312 satuan. Getarannya digambar 22 kali per detik, bukan 400, tetapi selisihnya tepat. ---------- */
  buat('layangan', isi => {
    const X0 = 24, W = 312, Y1 = 104, Y2 = 182, F1 = 400, s = bidang(isi, 246, 'Dua bilah gangsa, gelombang keduanya, dan hasil penjumlahannya selama satu detik'), k = kendali(isi), kata = kabar(isi); let jarum = -1, henti = () => {}, tunda = 0; const tiga = new Set();
    const f = geser(k, 'Bilah kedua', [394, 406, 1, 402], v => v + ' Hz', () => ubah()), D2 = () => f.v - F1, awal = () => D2() ? Math.PI : 0;
    const satu = x => Math.sin(TAU * 22 * (x - X0) / W), dua = x => Math.sin(TAU * (22 + D2()) * (x - X0) / W + awal()), selubung = x => 2 * Math.abs(Math.cos((TAU * D2() * (x - X0) / W + awal()) / 2));
    const bilah = (x, w, nama) => `<path d="M${x} 26q56 -13 112 0v15q-56 -13 -112 0Z" fill="#c98a3a" stroke="#8a5a1d" stroke-width="1.6" stroke-linejoin="round"/><path d="M${x + 6} 28q50 -10 100 0" fill="none" stroke="#f3cf93" stroke-width="2.4" stroke-linecap="round"/><circle cx="${x + 22}" cy="30" r="2.6" fill="#5b3a10"/><circle cx="${x + 90}" cy="30" r="2.6" fill="#5b3a10"/>` + teks(x + 56, 64, nama, w, 'middle', 15);
    function gambarkan(){
      const n = Math.abs(D2()); let o = bilah(40, D, F1 + ' Hz') + bilah(208, J, f.v + ' Hz') + kurva(X0, X0 + W, x => Y1 - 13 * satu(x), D, 2.2, 'stroke-opacity=".9"') + kurva(X0, X0 + W, x => Y1 - 13 * dua(x), J, 2.2, 'stroke-opacity=".9"');
      for(const a of [1, -1]) o += `<path d="${lintas(X0, X0 + W, x => Y2 - a * 17 * selubung(x))}" fill="none" stroke="${U}" stroke-width="1.6" stroke-dasharray="4 4" stroke-opacity=".7"/>`;
      o += kurva(X0, X0 + W, x => Y2 - 17 * (satu(x) + dua(x)), U, 2.6) + teks(X0, 141, 'jumlah keduanya', U, 'start', 13); for(let i = 0; i < n; i++) o += teks(X0 + (i + .5) / n * W, 229, i + 1, INK, 'middle', 14);
      o += `<path d="M${X0} 236v6M${X0 + W} 236v6M${X0} 239H${X0 + W}" stroke="${SAMAR}" stroke-width="1.6" fill="none"/>` + teks(X0 + W, 141, '1 detik', SAMAR, 'end', 13); if(jarum >= 0) o += `<path d="M${r1(X0 + (jarum % 1) * W)} 84V218" stroke="${H}" stroke-width="2.6"/>`; s.innerHTML = o;
    }
    function ubah(){ henti(); diam(); jarum = -1; gambarkan(); const n = Math.abs(D2()); kata(n ? `Selisihnya ${n} Hz. Bunyinya mengeras lalu melemah <b>${n} kali setiap detik</b>.` : 'Frekuensinya sama. Bunyinya rata, tanpa layangan.', n ? '' : 'ok'); clearTimeout(tunda); tunda = setTimeout(() => { if(n === 3) tiga.add(f.v); lapor(isi, {n, tiga: tiga.size}); }, 260); }
    const d = el('<div class="deret"></div>'); isi.appendChild(d); const BILAH = [[1, 1, 3.6], [2.76, .10, .25], [5.4, .05, .08]];
    dengarkan(d, () => { henti(); bunyikan((ac, g, t) => { const balik = ac.createGain(); balik.gain.value = D2() ? -1 : 1; balik.connect(g); return [...nada(F1, BILAH)(ac, g, t), ...nada(f.v, BILAH)(ac, balik, t)]; }, 4, .13); henti = Alat.gerakkan(4, t => { jarum = t; gambarkan(); }, () => { jarum = -1; gambarkan(); }); }, 'Pukul keduanya'); ubah();
  });
  misi('layangan', {lima: k => k.n === 5, tiga: k => k.tiga > 1, hilang: k => k.n === 0});

  /* ---------- 12. 1, 10, atau 100 mesin jahit; satu mesin 70 dB di jarak 1 m. Skala desibelnya 2,5 satuan = 1 dB. ---------- */
  buat('desibel', isi => {
    const X0 = 112, C = 20.5, YL = 118, XM = 30, s = bidang(isi, 256, 'Mesin jahit di kiri dan seorang pendengar di kanan. Di bawahnya ada skala desibel dari 0 sampai 120.'), angka = hasil(isi, ['Intensitas (W/m²)', 'Taraf intensitas']), pilih = segmen(isi, 'Banyak mesin', ['1 mesin', '10 mesin', '100 mesin'], i => { n = 10 ** i; pilih(i); ubah(); }), k = kendali(isi), kata = kabar(isi); isi.querySelector('.segmen').parentNode.style.marginTop = '14px';
    let n = 1, vol = null, tunda = 0; const r = geser(k, 'Jarak dari mesin', [1, 10, 1, 1], v => v + ' m', () => ubah()), taraf = d => 70 + 10 * Math.log10(n) - 20 * Math.log10(d), PANGKAT = {'-': '⁻', 0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹'};
    const ilmiah = v => { const e = Math.floor(Math.log10(v) + 1e-9); return desimal(v / 10 ** e, 1) + ' × 10' + String(e).replace(/./g, c => PANGKAT[c]); }, kuat = () => 10 ** ((taraf(r.v) - 90) / 20);
    function gambarkan(){
      const x = X0 + r.v * C, ti = Math.round(taraf(r.v)), xt = XM + ti * 2.5; let o = `<defs><linearGradient id="g12d"><stop offset="0" stop-color="#58b98f"/><stop offset=".5" stop-color="#f5d04e"/><stop offset=".705" stop-color="#f08c2e"/><stop offset=".71" stop-color="#d9482b"/><stop offset="1" stop-color="#b8341c"/></linearGradient></defs><path d="M8 ${YL}H352" stroke="${SAMAR}" stroke-width="2.4" stroke-linecap="round"/>`;
      for(let R = 62; R < 290; R += 20){ const d = Math.max(.6, (R - 52) / C), a = Math.min(1, Math.max(0, (taraf(d) - 44) / 46)); o += `<path d="M${r1(60 + R * Math.cos(.62))} ${r1(88 - R * .3)}A${R} ${R} 0 0 1 ${r1(60 + R * Math.cos(.32))} ${r1(88 + Math.min(28, R * .3))}" fill="none" stroke="${D}" stroke-width="${r1(1.4 + 3 * a)}" stroke-linecap="round" stroke-opacity="${(.1 + .75 * a).toFixed(2)}"/>`; }
      const kolom = n === 1 ? 1 : n === 10 ? 4 : 10, w = n === 1 ? 74 : n === 10 ? 25 : 10, h = w * .8; for(let i = 0; i < n; i++){ const b = Math.floor(i / kolom), isiBaris = Math.min(kolom, n - b * kolom); o += gambar('mesin-jahit', 60 - isiBaris * w / 2 + (i % kolom) * w, YL - 1 - (b + 1) * h + (n === 1 ? 5 : 0), w, h); }
      o += `<path d="M${r1(x - 7)} ${YL - 1}V88h14V${YL - 1}h-5.500V96h-3V${YL - 1}Z" fill="#46557f"/><rect x="${r1(x - 10)}" y="60" width="20" height="34" rx="8" fill="#5b6fae"/><circle cx="${r1(x)}" cy="46" r="11.500" fill="#9a6240"/><path d="M${r1(x - 10)} 41A11.500 11.500 0 1 1 ${r1(x + 9)} 53Q${r1(x + 5)} 42 ${r1(x - 10)} 41Z" fill="#231b1b"/><ellipse cx="${r1(x + 1)}" cy="48" rx="2.600" ry="3.600" fill="#c08560"/>`;
      o += `<path d="M${X0} ${YL + 8}v14M${r1(x)} ${YL + 8}v14" stroke="${SAMAR}" stroke-width="2"/>` + panah((X0 + x) / 2, YL + 15, X0 + 1, YL + 15, INK, 2.2) + panah((X0 + x) / 2, YL + 15, x - 1, YL + 15, INK, 2.2) + teks((X0 + x) / 2, YL + 38, r.v + ' m', INK, 'middle', 14);
      o += `<rect x="${XM}" y="198" width="300" height="15" rx="7.500" fill="url(#g12d)"/><path d="M${r1(xt)} 201l-8 -13h16Z" fill="${INK}" stroke="var(--surface)" stroke-width="1.500"/>` + teks(Math.min(318, xt), 182, ti + ' dB', ti >= 85 ? 'var(--bad)' : INK, 'middle', 17); for(let d = 0; d <= 120; d += 20) o += teks(XM + d * 2.5, 231, d, SAMAR, 'middle', 13); for(const [d, t] of [[20, 'bisikan'], [60, 'percakapan'], [93, 'bor beton']]) o += teks(XM + d * 2.5, 250, t, INK, 'middle', 13); s.innerHTML = o;
    }
    function ubah(){
      gambarkan(); const ti = Math.round(taraf(r.v)), q = n / r.v ** 2, beda = Math.abs(ti - 70), awal = 'satu mesin di jarak 1 m'; angka(rapat(ilmiah(q * 1e-5)), ti + ' dB'); vol?.gain.setTargetAtTime(kuat(), ac.currentTime, .04);
      kata((n === 1 && r.v === 1 ? 'Ini satu mesin di jarak 1 m. Tambah mesinnya, atau menjauhlah.' : sama(q, 1) ? `Intensitasnya sama dengan ${awal}, jadi tarafnya juga <b>sama</b>.` : q > 1 ? `Intensitasnya <b>${desimal(q, 1)} kali</b> ${awal}, tetapi tarafnya hanya naik <b>${beda} dB</b>.` : `Intensitasnya tinggal <b>${sama(1 / q, Math.round(1 / q)) ? '1/' + Math.round(1 / q) : desimal(q, 2) + ' kali'}</b> ${awal}. Tarafnya turun <b>${beda} dB</b>.`) + (ti >= 85 ? ' Ini melewati batas 85 dB.' : ''), ti >= 85 ? 'no' : ''); clearTimeout(tunda); tunda = setTimeout(() => lapor(isi, {n, r: r.v, ti}), 260);
    }
    const d = el('<div class="deret"></div>'); isi.appendChild(d); dengarkan(d, () => bunyikan((ac, g, t) => { const N = ac.sampleRate, b = ac.createBuffer(1, N, N), x = b.getChannelData(0), o = ac.createBufferSource(), f = ac.createBiquadFilter(); for(let i = 0; i < N; i++) x[i] = (Math.random() * 2 - 1) * (.2 + .8 * Math.exp(-((i / N * 14) % 1) * 7)); f.type = 'lowpass'; f.frequency.value = 2600; vol = ac.createGain(); vol.gain.value = kuat(); o.buffer = b; o.loop = true; o.connect(f).connect(vol).connect(g); return [o]; }, 6, .2)); ubah();
  });
  misi('desibel', {sepuluh: k => k.n === 10 && k.r === 1, aman: k => k.n === 100 && k.ti < 85, sama: k => k.n === 100 && k.r === 10});
})();
