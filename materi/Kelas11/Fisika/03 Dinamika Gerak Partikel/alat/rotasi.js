/* Alat untuk pelajaran 18 sampai 21 Dinamika Gerak Partikel. Arti warnanya sama di seluruh bab:
   biru gaya, jingga gaya lawan, hijau kecepatan atau percepatan, ungu resultan. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, panahTepi, lapis, sikap, pilihSikap, geser, segmen, hasil, gerakkan} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');   // render Blender, adegannya di contoh/blender/adegan_f11_dinamika_rotasi.py
  const BIRU = 'var(--w-d)', JINGGA = 'var(--w-j)', HIJAU = 'var(--w-s)', UNGU = 'var(--w-r)';
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="13" fill="var(--ink)" ${a}>${t}</text>`, tebal = 'font-weight="700"';
  const satuan = (v, s, d = 0) => `${tulis(v, d)}\u00a0${s}`, bulat = v => Math.round(v * 1e6) / 1e6;
  const rapat = t => t.replace(/ /g, '\u00a0');   // hitungan pendek yang tidak boleh terpotong di ujung baris
  // gerak yang terus berjalan selama gambarnya terlihat di layar
  const TENANG = matchMedia('(prefers-reduced-motion: reduce)').matches;   // siswa meminta sedikit gerakan: gambarnya diam
  const hidup = (s, fn) => { let n = 0, awal; if(TENANG) return fn(0); const detak = kini => { awal ??= kini; fn((kini - awal) / 1000); n = requestAnimationFrame(detak); }; new IntersectionObserver(([e]) => { cancelAnimationFrame(n); if(e.isIntersecting) n = requestAnimationFrame(detak); }).observe(s); };

  /* ---------- 18. pedal sepeda: momen gaya bergantung pada lengan, gaya, dan sudutnya ---------- */
  buat('pedal', isi => {
    const CX = 190, CY = 110, PM = 350, PANJANG = [.1, .2]; let n = 1, nol = {}, cara = {}, jeda;
    const tandai = segmen(isi, 'Panjang engkol', PANJANG.map(p => `Engkol ${tulis(p, 1)}\u00a0m`), i => { n = i; gambar(); });
    const s = bidang(isi, 236, 'Kaki menginjak pedal sepeda. Panah biru gaya injakan, garis jingga lengan gayanya, dan panah ungu momen gaya pada poros. Angkanya ditulis di bawah gambar.'); s.style.marginTop = '12px';
    const [dasar, atas] = lapis(s, `<defs><linearGradient id="pudar-kaki" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset=".45" stop-color="#fff"/></linearGradient><mask id="tutup-kaki" maskUnits="userSpaceOnUse" x="-90" y="-140" width="150" height="160"><rect x="-90" y="-140" width="150" height="160" fill="url(#pudar-kaki)"/></mask></defs>
      <image href="${GAMBAR}engkol-dasar.webp" width="360" height="230"/><image class="engkol" href="${GAMBAR}engkol-putar.webp" x="-85" y="-85" width="170" height="170"/><g class="kaki"><image href="${GAMBAR}sepatu-pedal.webp" x="-80" y="-135" width="130" height="150" mask="url(#tutup-kaki)"/></g>`), engkol = dasar.querySelector('.engkol'), kaki = dasar.querySelector('.kaki');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const q = geser(kot, 'Sudut engkol', [0, 180, 15, 0], v => v + '°', gambar), f = geser(kot, 'Gaya injakan', [50, 300, 50, 300], v => satuan(v, 'N'), gambar);
    const isiAngka = hasil(isi, ['Lengan gaya', 'Momen gaya']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    function gambar(){
      const r = PANJANG[n], a = q.v * Math.PI / 180, sin = bulat(Math.sin(a)), lengan = bulat(r * sin), T = bulat(lengan * f.v), px = CX + r * PM * Math.sin(a), py = CY - r * PM * Math.cos(a), ujung = py + 10 + f.v * .12; let o = '';
      engkol.setAttribute('transform', `translate(${CX} ${CY}) rotate(${q.v})`); kaki.setAttribute('transform', `translate(${px.toFixed(1)} ${py.toFixed(1)})`);
      o += `<path d="M${px.toFixed(1)} ${Math.min(py + 6, CY - 8).toFixed(1)}V${Math.max(ujung, CY + 14).toFixed(1)}" stroke="var(--surface)" stroke-width="4.5"/><path d="M${px.toFixed(1)} ${Math.min(py + 6, CY - 8).toFixed(1)}V${Math.max(ujung, CY + 14).toFixed(1)}" stroke="${BIRU}" stroke-width="1.6" stroke-dasharray="5 4"/>`;   // garis kerja gaya
      if(lengan > 1e-6) o += `<path d="M${CX} ${CY}H${px.toFixed(1)}" stroke="var(--surface)" stroke-width="9"/><path d="M${CX} ${CY}H${px.toFixed(1)}M${CX} ${CY - 7}v14M${px.toFixed(1)} ${CY - 7}v14" stroke="${JINGGA}" stroke-width="4.5"/>`; o += `<circle cx="${CX}" cy="${CY}" r="5.5" fill="${JINGGA}" stroke="var(--surface)" stroke-width="2"/>`;
      if(T > .5){ const R = 54, b = 2.97, c = b + .3 + T / 60 * 1.7, X = t => CX + R * Math.cos(t), Y = t => CY + R * Math.sin(t), d = `M${X(b).toFixed(1)} ${Y(b).toFixed(1)}A${R} ${R} 0 0 1 ${X(c).toFixed(1)} ${Y(c).toFixed(1)}`, ux = -Math.sin(c), uy = Math.cos(c), w = 3 + T / 20, h = 6 + T / 12;   // di kiri poros, supaya tidak menimpa panah gaya: makin panjang dan tebal, makin besar momen gayanya
        o += `<path d="${d}" fill="none" stroke="var(--surface)" stroke-width="${(w + 4).toFixed(1)}"/><path d="${d}" fill="none" stroke="${UNGU}" stroke-width="${w.toFixed(1)}"/><path d="M${(X(c) + ux * h * 1.5).toFixed(1)} ${(Y(c) + uy * h * 1.5).toFixed(1)}L${(X(c) - uy * h - ux).toFixed(1)} ${(Y(c) + ux * h - uy).toFixed(1)}L${(X(c) + uy * h - ux).toFixed(1)} ${(Y(c) - ux * h - uy).toFixed(1)}Z" fill="${UNGU}" stroke="var(--surface)" stroke-width="2"/>`; }
      o += panahTepi(px, py + 6, px, ujung, BIRU, 3.6 + f.v / 125); atas.innerHTML = o;
      const pas = v => tulis(v, Math.abs(v * 10 % 1) < 1e-6 || Math.abs(v * 10 % 1 - 1) < 1e-6 ? (Math.abs(v % 1) < 1e-6 ? 0 : 1) : 2), hampir = sin && ![.5, 1].includes(sin); isiAngka(pas(lengan) + '\u00a0m', satuan(T, 'N\u00a0m', T % 1 ? 1 : 0));
      const hit = `<b>${rapat(`${pas(r)} × ${f.v} × sin ${q.v}° ${hampir ? '≈' : '='} ${tulis(T, T % 1 ? 1 : 0)}`)}\u00a0N\u00a0m</b>`, ke = Object.keys({...cara, ...(T === 30 ? {[`${n} ${f.v} ${q.v}`]: 1} : {})}).length;
      kabar.innerHTML = !sin ? '<b>Nol!</b> Garis gayanya lurus melewati poros, jadi sekuat apa pun diinjak, engkol tidak berputar.' : T === 30 ? `${hit}. Ini cara ke-${ke} untuk mendapat 30\u00a0N\u00a0m.` : `${hit}. ${sin === 1 ? 'Engkolnya mendatar, jadi lengannya paling panjang.' : 'Garis gayanya lebih dekat ke poros, jadi lengannya lebih pendek.'}`;
      clearTimeout(jeda); jeda = setTimeout(() => { if(!sin) nol[q.v] = 1; if(T === 30) cara[`${n} ${f.v} ${q.v}`] = 1; lapor(isi, {T, nol: Object.keys(nol).length, cara: Object.keys(cara).length}); }, 300);   // yang sekadar lewat saat digeser tidak dicatat
    }
    tandai(1); gambar();
  });
  misi('pedal', {nol: k => k.nol === 2, puncak: k => k.T === 60, tiga: k => k.cara >= 3});

  /* ---------- 19. jungkat-jungkit: papan mendatar kalau momen gaya kedua sisinya sama ---------- */
  buat('jungkit', isi => {
    const X0 = 180, Y0 = 92, PM = 50, AYAH = 60, ANAK = [20, 30, 40], BESAR = [1, 1.12, 1.24]; let n = 0, miring = 0, henti = () => {};
    const tandai = segmen(isi, 'Massa anak', ANAK.map((m, i) => `${i ? '' : 'Anak '}${m}\u00a0kg`), i => { n = i; ubah(); });
    const s = bidang(isi, 244, 'Papan jungkat-jungkit dengan ayah di kiri dan anaknya di kanan. Di bawahnya dua batang momen gaya. Hasilnya ditulis di bawah gambar.'); s.style.marginTop = '12px';
    const skala = [-3, -2, -1, 1, 2, 3].map(m => `<path d="M${m * PM} 5v7" stroke="var(--muted)" stroke-width="1.6"/>`).join('');
    const [dasar, atas] = lapis(s, `<path d="M0 154H360V160H0Z" fill="var(--w-s)" opacity=".35"/><image href="${GAMBAR}penyangga-jungkit.webp" x="${X0 - 45}" y="${Y0 + 3}" width="90" height="60"/><g class="papan"><image href="${GAMBAR}papan-jungkit.webp" x="-170" y="-8" width="340" height="16"/>${skala}<image class="ayah" href="${GAMBAR}ayah-duduk.webp" y="-61" width="60" height="80"/><g class="anak"><image href="${GAMBAR}anak-duduk.webp" x="-28" y="-41" width="50" height="60"/></g></g>`), papan = dasar.querySelector('.papan'), ayah = dasar.querySelector('.ayah'), anak = dasar.querySelector('.anak');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const kata = v => satuan(v, 'm', v % 1 ? 1 : 0), a = geser(kot, 'Jarak ayah', [.5, 3, .5, 2], kata, ubah), b = geser(kot, 'Jarak anak', [.5, 3, .5, 2], kata, ubah);
    const kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const T = () => [AYAH * 10 * a.v, ANAK[n] * 10 * b.v];
    function ubah(){
      const [p, k] = T(), dari = miring, ke = Math.sign(k - p) * 14; henti(); gambar();
      henti = gerakkan(Math.abs(ke - dari) / 40 + .05, t => { const u = Math.min(1, t / (Math.abs(ke - dari) / 40 + .05)); miring = dari + (ke - dari) * u * u * (3 - 2 * u); gambar(); }, () => { miring = ke; gambar(); lapor(isi, {datar: p === k, m: ANAK[n], a: a.v}); });
    }
    function gambar(){
      const [p, k] = T(), c = Math.cos(miring * Math.PI / 180), d = Math.sin(miring * Math.PI / 180), L = 142 / 1800, w = ANAK[n] * 10; let o = '';
      papan.setAttribute('transform', `translate(${X0} ${Y0}) rotate(${miring.toFixed(2)})`); ayah.setAttribute('x', -a.v * PM - 24); anak.setAttribute('transform', `translate(${b.v * PM} -5) scale(${BESAR[n]})`);
      const di = (x, y) => [X0 + x * c - y * d, Y0 + x * d + y * c], [ax, ay] = di(-a.v * PM, 8), [bx, by] = di(b.v * PM, 8); o += panahTepi(ax, ay, ax, ay + 40, JINGGA, 5) + panahTepi(bx, by, bx, by + w / 15, JINGGA, 5);
      o += teks(X0 - 10, 189, 'ayah memutar ke kiri', 'text-anchor="end"') + teks(X0 + 10, 189, 'anak memutar ke kanan') + `<path d="M${X0} 178v64" stroke="var(--muted)" stroke-width="1.6"/><rect x="${(X0 - 1 - p * L).toFixed(1)}" y="196" width="${(p * L).toFixed(1)}" height="16" fill="${UNGU}"/><rect x="${X0 + 1}" y="196" width="${(k * L).toFixed(1)}" height="16" fill="${UNGU}"/>`;
      o += teks(X0 - 10, 230, `600 × ${tulis(a.v, a.v % 1 ? 1 : 0)} = ${tulis(p)}`, tebal + ' text-anchor="end"') + teks(X0 + 10, 230, `${w} × ${tulis(b.v, b.v % 1 ? 1 : 0)} = ${tulis(k)}`, tebal); atas.innerHTML = o;
      const t = p === k ? '<b>Setimbang.</b> Momen gaya kedua sisinya sama besar, jadi papannya mendatar.' : `Momen gaya di sisi <b>${p > k ? 'ayah' : 'anak'}</b> lebih besar, jadi papannya turun di sisi itu.`; if(kabar.innerHTML !== t) kabar.innerHTML = t;
    }
    tandai(0); ubah();
  });
  misi('jungkit', {dua: k => k.datar && k.m === 20, empat: k => k.datar && k.m === 40, jauh: k => k.datar && k.a === 1.5});

  /* ---------- 19. papan perancah: gaya tumpu berubah saat tukang berjalan ---------- */
  buat('perancah', isi => {
    const X0 = 56, PM = 48, Y = 124, C = 4, P = 300, W = 600; let miring = 0, henti = () => {};
    const s = bidang(isi, 226, 'Tukang berdiri di papan yang disangga dua kuda-kuda, A di ujung kiri dan C di dekat ujung kanan. Panah biru gaya tumpu, panah jingga berat. Angkanya ditulis di bawah gambar.'), XC = X0 + C * PM;
    const [dasar, atas] = lapis(s, `<path d="M0 195H360V201H0Z" fill="var(--muted)" opacity=".35"/>${[X0 + 6, XC].map(x => `<image href="${GAMBAR}kuda-kuda.webp" x="${x - 30}" y="${Y + 6}" width="60" height="64"/>`).join('')}<g class="papan"><image href="${GAMBAR}papan-perancah.webp" x="${X0 - 5 - XC}" y="-3" width="250" height="14"/><image class="tukang" href="${GAMBAR}tukang.webp" y="-106" width="60" height="110"/></g>`), papan = dasar.querySelector('.papan'), tukang = dasar.querySelector('.tukang');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const x = geser(kot, 'Letak tukang dari A', [0, 5, .25, 1], v => satuan(v, 'm', v % 1 ? (v * 2 % 1 ? 2 : 1) : 0), ubah);
    const isiAngka = hasil(isi, ['Gaya tumpu di A', 'Gaya tumpu di C']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const tumpu = () => { const c = (P * 2.5 + W * x.v) / C; return c > P + W + 1e-9 ? [0, P + W, true] : [bulat(P + W - c), bulat(c), false]; };
    function ubah(){ const [NA, , jatuh] = tumpu(), dari = miring, ke = jatuh ? 11 : 0, lama = Math.abs(ke - dari) / 26 + .02; henti(); gambar(); henti = gerakkan(lama, t => { miring = dari + (ke - dari) * (t / lama) ** 2; gambar(); }, () => { miring = ke; gambar(); lapor(isi, {NA, jatuh, x: x.v}); }); }
    function gambar(){
      const [NA, NC, jatuh] = tumpu(), L = .062, xt = X0 + x.v * PM; let o = ''; papan.setAttribute('transform', `translate(${XC} ${Y}) rotate(${miring.toFixed(2)})`); tukang.setAttribute('x', (xt - XC - 27).toFixed(1));
      const a = miring * Math.PI / 180, di = (u, v) => [XC + (u - XC) * Math.cos(a) - v * Math.sin(a), Y + (u - XC) * Math.sin(a) + v * Math.cos(a)], [wx, wy] = di(xt, -52), [px, py] = di(X0 + 2.5 * PM, 10), angka = (u, v, t, r = 'start') => `<text x="${u.toFixed(1)}" y="${v.toFixed(1)}" font-size="13" font-weight="700" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" paint-order="stroke" text-anchor="${r}">${t}</text>`;
      o += panahTepi(wx, wy, wx, wy + W * L, JINGGA, 5) + angka(wx - 12, wy + 22, rapat('600 N'), 'end') + panahTepi(px, py, px, py + P * L + 4, JINGGA, 5) + angka(px - 10, py + 19, rapat('300 N'), 'end'); if(NA) o += panahTepi(X0 + 6, Y + 12 + NA * L, X0 + 6, Y + 10, BIRU, 5.5); o += panahTepi(XC, Y + 12 + NC * L, XC, Y + 10, BIRU, 5.5);
      o += angka(X0 + 6, 219, 'A', 'middle') + angka(XC, 219, 'C', 'middle'); atas.innerHTML = o; isiAngka(satuan(NA, 'N', NA % 1 ? 1 : 0), satuan(NC, 'N', NC % 1 ? 1 : 0));
      const t = jatuh ? '<b>Terjungkit!</b> Tukang terlalu jauh di luar C, dan berat papan tidak cukup menahannya.' : !NA ? '<b>Tepat akan terjungkit.</b> A sudah tidak menahan apa-apa: ' + rapat('300 × 1,5 = 600 × 0,75') + '.' : `Ke atas ${tulis(NA, NA % 1 ? 1 : 0)} + ${tulis(NC, NC % 1 ? 1 : 0)} = ${tulis(P + W)}\u00a0N, sama dengan berat papan dan tukang.`; if(kabar.innerHTML !== t) kabar.innerHTML = t;
    }
    ubah();
  });
  misi('perancah', {sama: k => k.NA === 450, lepas: k => k.NA === 0 && !k.jatuh, jatuh: k => k.jatuh});

  /* ---------- 20. meja putar: momen inersia bergantung pada massa dan kuadrat jaraknya ---------- */
  buat('inersia', isi => {
    const CX = 180, CY = 116, PM = 200, MASSA = [1, 2, 4], BESAR = [.72, .92, 1.2]; let n = 0, sudut = 0, w = 0, laju = [], jalan = false, henti = () => {};
    const tandai = segmen(isi, 'Massa tiap beban', MASSA.map((m, i) => `${i ? '' : 'Beban '}${m}\u00a0kg`), i => { n = i; ulang(); });
    const s = bidang(isi, 232, 'Empat beban pada empat lengan yang berputar, dilihat dari atas. Hasil putarannya ditulis di bawah gambar.'); s.style.marginTop = '12px';
    const [dasar, atas] = lapis(s, `<g class="putar"><image href="${GAMBAR}meja-putar.webp" x="-115" y="-115" width="230" height="230"/>${[0, 1, 2, 3].map(() => `<image class="beban" href="${GAMBAR}beban-putar.webp"/>`).join('')}</g>`), putar = dasar.querySelector('.putar'), beban = [...dasar.querySelectorAll('.beban')];
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const r = geser(kot, 'Jarak beban', [.2, .5, .1, .2], v => satuan(v, 'm', 1), ulang), T = geser(kot, 'Momen gaya', [1, 4, 1, 2], v => satuan(v, 'N\u00a0m'), ulang);
    const baris = el('<div class="deret"><button type="button" class="btn sm primary">Putar 2 detik</button></div>'); isi.appendChild(baris);
    const isiAngka = hasil(isi, ['Momen inersia (kg\u00a0m²)', 'Percepatan sudut (rad/s²)']), kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    const I = () => bulat(4 * MASSA[n] * r.v ** 2), A = () => T.v / I();
    function ulang(){ henti(); jalan = false; w = 0; gambar(); }
    baris.firstChild.onclick = () => { ulang(); jalan = true; const a = A(), awal = sudut; henti = gerakkan(3.5, t => { w = a * Math.min(t, 2); sudut = awal + (t < 2 ? a * t * t / 2 : a * 2 + a * 2 * (t - 2)); gambar(); }, () => { w = a * 2; const kini = {m: MASSA[n], r: r.v, T: T.v, I: I(), a}; lapor(isi, {...kini, lalu: laju.slice()}); laju.push(kini); gambar(true); }); };
    function gambar(selesai){
      putar.setAttribute('transform', `translate(${CX} ${CY}) rotate(${(-sudut * 180 / Math.PI % 360).toFixed(2)})`); const b = 30 * BESAR[n], R = r.v * PM; beban.forEach((e, i) => { const q = i * Math.PI / 2; for(const [k, v] of Object.entries({x: R * Math.cos(q) - b / 2, y: R * Math.sin(q) - b / 2, width: b, height: b})) e.setAttribute(k, v.toFixed(1)); });
      // momen gaya digambar di kanan alat, supaya tidak menutupi bebannya
      const RT = 126, k = .1 + T.v * .12, X = a => CX + RT * Math.cos(a), Y = a => CY + RT * Math.sin(a), d = `M${X(k).toFixed(1)} ${Y(k).toFixed(1)}A${RT} ${RT} 0 0 0 ${X(-k).toFixed(1)} ${Y(-k).toFixed(1)}`, ux = -Math.sin(k), uy = -Math.cos(k), tebalnya = 3 + T.v, h = 6 + T.v;
      atas.innerHTML = `<circle cx="${CX}" cy="${CY}" r="${R}" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="4 5"/><path d="${d}" fill="none" stroke="${UNGU}" stroke-width="${tebalnya}"/><path d="M${(X(-k) + ux * h * 1.5).toFixed(1)} ${(Y(-k) + uy * h * 1.5).toFixed(1)}L${(X(-k) - uy * h - ux).toFixed(1)} ${(Y(-k) + ux * h - uy).toFixed(1)}L${(X(-k) + uy * h - ux).toFixed(1)} ${(Y(-k) - ux * h - uy).toFixed(1)}Z" fill="${UNGU}"/>` + teks(CX + RT + 10, CY + 4.5, rapat(`${T.v} N m`), tebal);
      const i = I(), a = A(), pas = v => tulis(v, [0, 1, 2].find(d => Math.abs(v * 10 ** d - Math.round(v * 10 ** d)) < 1e-6) ?? 2), tepat = Math.abs(a * 100 - Math.round(a * 100)) < 1e-6; isiAngka(pas(i), jalan ? pas(a) : '…');
      const t = `<b>${rapat(`I = 4 × ${MASSA[n]} × ${pas(r.v)}² = ${pas(i)}`)}</b>`, kata = selesai ? `${t}, jadi <b>${rapat(`α = ${T.v} ÷ ${pas(i)} ${tepat ? '=' : '≈'} ${pas(a)}`)}</b>. Sesudah 2 detik, kecepatannya ${rapat(`${tulis(a * 2, a * 2 % 1 > .05 && a * 2 % 1 < .95 ? 1 : 0)} rad/s`)}.` : `${t}. ${jalan ? 'Momen gayanya tetap, jadi putarannya makin cepat.' : 'Tebak dulu cepat atau lambat, lalu putar.'}`; if(kabar.innerHTML !== kata) kabar.innerHTML = kata;
    }
    tandai(0); gambar();
  });
  misi('inersia', {seperempat: k => { const l = k.lalu[k.lalu.length - 1]; return !!l && l.m === k.m && l.T === k.T && Math.abs(k.a - l.a / 4) < 1e-6; }, kembar: k => k.lalu.some(l => l.m !== k.m && Math.abs(l.I - k.I) < 1e-6), satu: k => Math.abs(k.a - 1) < 1e-6});

  /* ---------- 21. penari es: momentum sudut tetap, momen inersia dan kecepatan sudut bertukar ---------- */
  buat('penari', isi => {
    const I = [4, 3, 2, 1.5, 1], KATA = ['terentang', 'agak terentang', 'setengah', 'agak rapat', 'rapat'], L0 = 12, CX = 262, CY = 86; let gesek = 0, L = L0, sudut = .6, lalu = null, sudah = false;
    const tandai = segmen(isi, 'Gesekan es', ['Tanpa gesekan', 'Ada gesekan'], i => { gesek = i; L = i && TENANG ? 5 : L0; sudah = false; gambar(true); });
    const s = bidang(isi, 262, 'Penari es dilihat dari samping dan dari atas. Di bawahnya batang momen inersia, kecepatan sudut, dan momentum sudut.'); s.style.marginTop = '12px';
    const [dasar, atas] = lapis(s, `<ellipse cx="92" cy="163" rx="70" ry="8" fill="var(--w-d)" opacity=".16"/>${sikap(GAMBAR + 'penari-samping.webp', 150, 165, 5, 'x="17" y="0"')}${[19, 38, 57].map(r => `<circle cx="${CX}" cy="${CY}" r="${r}" fill="none" stroke="var(--line)" stroke-width="1.4"/>`).join('')}<g class="atas">${sikap(GAMBAR + 'penari-atas.webp', 150, 150, 5, 'x="-75" y="-75"')}</g>`), [samping, puncak] = dasar.querySelectorAll('.sikap'), putar = dasar.querySelector('.atas');
    const kot = el('<div class="geser"></div>'); isi.appendChild(kot); const q = geser(kot, 'Lengan', [0, 4, 1, 0], v => KATA[v], () => gambar(true));
    const kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);
    function gambar(ubah){
      const i = I[q.v], w = L / i, X = 134, pas = v => tulis(v, Math.abs(v - Math.round(v)) < .05 ? 0 : 1); if(ubah){ pilihSikap(samping, q.v); pilihSikap(puncak, q.v); }
      putar.setAttribute('transform', `translate(${CX} ${CY}) rotate(${(-sudut * 180 / Math.PI % 360).toFixed(1)})`); let o = '';
      [['Momen inersia', i * 26, JINGGA, rapat(`${pas(i)} kg m²`)], ['Kecepatan sudut', w * 8.7, HIJAU, rapat(`${pas(w)} rad/s`)], ['Momentum sudut', L * 8.7, UNGU, rapat(`${pas(L)} kg m²/s`)]].forEach(([nama, p, warna, t], j) => { const y = 188 + 26 * j; o += teks(126, y + 12.5, nama, 'text-anchor="end"') + `<rect x="${X}" y="${y}" width="${Math.max(1, p).toFixed(1)}" height="16" fill="${warna}"/>` + teks(X + p + 7, y + 12.5, t, tebal); }); atas.innerHTML = o;
      const kata = gesek ? (L < .05 ? '<b>Penarinya berhenti.</b> Pilih Tanpa gesekan untuk memutarnya lagi.' : L < 6 ? '<b>Momentum sudutnya habis perlahan.</b> Gesekan es memberi momen gaya dari luar.' : 'Gesekan es memberi momen gaya dari luar. Amati batang ungunya.') : q.v ? `Momentum sudutnya tetap: <b>${rapat(`${pas(i)} × ${pas(L0 / i)} = ${L0}`)}</b>. Lengan lebih rapat, putaran lebih cepat.` : `Lengan terentang: <b>${rapat(`4 × 3 = ${L0}`)}</b>. Sekarang rapatkan lengannya.`; if(kabar.innerHTML !== kata) kabar.innerHTML = kata;
      if(ubah) lapor(isi, {w, gesek, L}); else if(gesek && L < 6 && !sudah){ sudah = true; lapor(isi, {w, gesek, L}); }
    }
    hidup(s, t => { const dt = lalu == null ? 0 : Math.min(.05, Math.max(0, t - lalu)); lalu = t; if(gesek) L = Math.max(0, L - dt * 1.6); sudut += L / I[q.v] * dt; gambar(false); });
    tandai(0); gambar(true);
  });
  misi('penari', {empat: k => !k.gesek && Math.abs(k.w - 12) < 1e-6, enam: k => !k.gesek && Math.abs(k.w - 6) < 1e-6, gesek: k => !!k.gesek && k.L < 6});
})();
