/* Alat bab Relasi dan Fungsi: jajan, mesin-minuman, saring, tebak-rumus, loker, titik-garis, sandi.
   Bendanya render Blender, adegannya di contoh/blender/adegan_kelas8.py. */
(() => {
  const {svg: S, el, tulis, buat, lapor, misi, bidang, geser, segmen} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/'), GELAP = '#1a1204';
  const gambar = (nama, x, y, w, h) => `<image href="${GAMBAR}${nama}.webp" x="${x}" y="${y}" width="${w}" height="${h}"/>`;
  // kotak ke-i dari lembar berisi n kotak sejajar, masing-masing cw x ch
  const kotak = (nama, n, i, cw, ch, x, y, w) => `<svg x="${x}" y="${y}" width="${w}" height="${w * ch / cw}" viewBox="${i * cw} 0 ${cw} ${ch}"><image href="${GAMBAR}${nama}.webp" width="${n * cw}" height="${ch}"/></svg>`;
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="14" font-weight="600" text-anchor="middle" fill="var(--ink)" ${a}>${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  const panah = (x1, y1, x2, y2, w = 'var(--ink)') => { const L = Math.hypot(x2 - x1, y2 - y1), u = (x2 - x1) / L, v = (y2 - y1) / L; return `<path d="M${x1} ${y1}L${x2 - u * 8} ${y2 - v * 8}" stroke="${w}" stroke-width="2.4" stroke-linecap="round"/><path d="M${x2} ${y2}L${x2 - u * 11 - v * 5.5} ${y2 - v * 11 + u * 5.5}L${x2 - u * 11 + v * 5.5} ${y2 - v * 11 - u * 5.5}Z" fill="${w}"/>`; };
  // bagian SVG yang bisa ditekan dengan jari atau papan ketik
  const tekan = (s, fn) => s.querySelectorAll('[data-t]').forEach(g => { g.setAttribute('role', 'button'); g.setAttribute('tabindex', 0); g.style.cursor = 'pointer'; g.onclick = () => fn(g.dataset.t); g.onkeydown = e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); fn(g.dataset.t, true); } }; });

  /* ---------- 1. siapa suka apa: satu relasi, tiga penyajian ---------- */
  buat('jajan', isi => {
    const A = ['Ani', 'Budi', 'Cici'], B = ['donat', 'apel', 'es teh', 'semangka'], ada = new Set(['0,0', '1,2']); let pilih = null;
    const s = bidang(isi, 236, 'Tiga anak di kiri dan empat jajanan di kanan. Tekan nama anak, lalu jajanannya.'), kata = kabar(isi), YA = i => 62 + i * 56, YB = j => 32 + j * 57;
    const s2 = bidang(isi, 168, 'Diagram Cartesius dari relasi yang sama');
    const segar = (fokus) => {
      const P = [...ada].map(x => x.split(',').map(Number)).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
      s.innerHTML = P.map(([i, j]) => panah(102, YA(i), 236, YB(j))).join('') + A.map((a, i) => `<g data-t="a${i}" aria-label="${a}" aria-pressed="${pilih === i}"><rect x="12" y="${YA(i) - 22}" width="84" height="44" rx="14" fill="${pilih === i ? 'var(--c)' : 'var(--surface-2)'}" stroke="var(--c)" stroke-width="2"/>${teks(54, YA(i) + 6, a, `style="font-size:16px;font-weight:700;${pilih === i ? 'fill:var(--surface)' : ''}"`)}</g>`).join('')
        + B.map((b, j) => `<g data-t="b${j}" aria-label="${b}"><rect x="242" y="${YB(j) - 26}" width="112" height="52" rx="12" fill="transparent"/>${kotak('jajanan', 4, j, 50, 50, 240, YB(j) - 26, 52)}${teks(294, YB(j) + 5, b, 'style="text-anchor:start;font-size:13px"')}</g>`).join('');
      tekan(s, (t, ketik) => { const k = +t[1]; if(t[0] === 'a') pilih = pilih === k ? null : k; else if(pilih === null){ segar(ketik && t); kata('Tekan nama anaknya dulu, baru jajanannya.'); return; } else { const q = pilih + ',' + k; ada.has(q) ? ada.delete(q) : ada.add(q); } segar(ketik && t); });
      const X = i => 130 + i * 78, Y = j => 118 - j * 30;
      s2.innerHTML = `<path d="M88 132H346M94 138V10" stroke="var(--ink)" stroke-width="2"/>` + A.map((a, i) => `<path d="M${X(i)} 132V20" stroke="var(--line-2)"/>` + teks(X(i), 154, a)).join('') + B.map((b, j) => `<path d="M94 ${Y(j)}H340" stroke="var(--line-2)"/>` + teks(84, Y(j) + 5, b, 'style="text-anchor:end;font-size:13px"')).join('') + P.map(([i, j]) => `<circle cx="${X(i)}" cy="${Y(j)}" r="8" fill="var(--c)"/>`).join('');
      kata(P.length ? `Pasangan berurutannya {${P.map(([i, j]) => `(${A[i]}, ${B[j]})`).join(', ')}}.` : 'Belum ada panah. Tekan nama anak, lalu jajanan yang ia suka.');
      const n = A.map((_, i) => P.filter(p => p[0] === i).length), m = B.map((_, j) => P.filter(p => p[1] === j).length); lapor(isi, {dua: n.some(x => x >= 2), rebut: m.some(x => x === 3)});
      if(fokus) s.querySelector(`[data-t="${fokus}"]`).focus();
    };
    segar();
  });
  misi('jajan', {dua: k => k.dua, rebut: k => k.rebut});

  /* ---------- 2. mesin minuman: tombol → minuman ---------- */
  buat('mesin-minuman', isi => {
    const MESIN = [[[0], [1], [0], [2]], [[1], [0, 2], [3], [1]], [[2], [3], [1], []]], NAMA = ['teh', 'jeruk', 'susu', 'cokelat'], T = [[226, 62], [290, 62], [226, 116], [290, 116]];
    let m = 0, catat = [[], [], [], []], keluar = null, kali = [0, 0, 0, 0];
    const tandai = segmen(isi, 'Pilih mesin', ['Mesin 1', 'Mesin 2', 'Mesin 3'], i => { m = i; catat = [[], [], [], []]; kali = [0, 0, 0, 0]; keluar = null; segar(); });
    const s = bidang(isi, 220, 'Mesin minuman dengan tombol A, B, C, dan D'), log = el('<div class="angka" style="grid-template-columns:repeat(4,1fr)"></div>'); isi.appendChild(log); const kata = kabar(isi); s.style.marginTop = '12px';
    const segar = fokus => {
      s.innerHTML = gambar('mesin-minuman', 0, 0, 360, 220) + T.map(([x, y], i) => `<g data-t="${i}" aria-label="Tombol ${'ABCD'[i]}"><rect x="${x - 26}" y="${y - 21}" width="52" height="42" rx="6" fill="transparent"/>${teks(x, y + 8, 'ABCD'[i], `style="font-size:22px;font-weight:800;fill:${GELAP}"`)}</g>`).join('') + (keluar >= 0 && keluar !== null ? kotak('gelas', 4, keluar, 50, 50, 84, 152, 54) : keluar === -1 ? teks(110, 185, 'kosong', 'style="fill:#fff"') : '');
      tekan(s, (t, ketik) => { const i = +t, h = MESIN[m][i]; keluar = h.length ? h[kali[i]++ % h.length] : (kali[i]++, -1); if(!catat[i].includes(keluar)) catat[i].push(keluar); segar(ketik && t); });
      log.innerHTML = catat.map((c, i) => `<div>${'ABCD'[i]}<b style="font-size:14px">${c.length ? c.map(x => x < 0 ? 'kosong' : NAMA[x]).join(', ') : '?'}</b></div>`).join('');
      const dua = catat.findIndex(c => c.length > 1), nol = catat.findIndex(c => c[0] === -1), lengkap = kali.every(k => k > 1);
      kata(dua >= 0 ? `Tombol ${'ABCD'[dua]} mengeluarkan dua minuman berbeda. Mesin ini <b>bukan fungsi</b>.` : nol >= 0 ? `Tombol ${'ABCD'[nol]} tidak mengeluarkan apa pun. Mesin ini <b>bukan fungsi</b>.` : lengkap ? 'Setiap tombol selalu mengeluarkan tepat satu minuman. Mesin ini <b>fungsi</b>, walaupun ada dua tombol yang minumannya sama.' : 'Tekan setiap tombol paling sedikit dua kali.', dua >= 0 || nol >= 0 || lengkap ? 'ok' : ''); lapor(isi, {m, dua: dua >= 0, nol: nol >= 0, lengkap});
      if(fokus) s.querySelector(`[data-t="${fokus}"]`).focus();
    };
    tandai(0); segar();
  });
  misi('mesin-minuman', {fungsi: k => k.m === 0 && k.lengkap, dua: k => k.dua, nol: k => k.nol});

  /* ---------- 3. domain dipilih, kodomain tetap, range ikut menyala ---------- */
  buat('saring', isi => {
    const D = [-3, -2, -1, 0, 1, 2, 3], K = [0, 1, 2, 4, 6, 8, 9], ada = new Set([1, 2]), YD = i => 48 + i * 32;
    const s = bidang(isi, 268, 'Domain di kiri dan kodomain di kanan, dihubungkan oleh aturan kuadrat'), kata = kabar(isi);
    const segar = fokus => { const d = D.filter(x => ada.has(x)), r = K.filter(k => d.some(x => x * x === k));
      s.innerHTML = teks(80, 20, 'Domain', 'style="font-weight:800;fill:var(--w-d)"') + teks(280, 20, 'Kodomain', 'style="font-weight:800;fill:var(--w-j)"') + `<rect x="238" y="28" width="84" height="232" rx="34" fill="var(--w-j)" fill-opacity=".09" stroke="var(--w-j)" stroke-width="2"/>`
        + d.map(x => panah(112, YD(D.indexOf(x)), 260, YD(K.indexOf(x * x)))).join('')
        + D.map((x, i) => `<g data-t="${x}" aria-label="${tulis(x)}" aria-pressed="${ada.has(x)}"><rect x="50" y="${YD(i) - 14}" width="60" height="28" rx="14" fill="${ada.has(x) ? 'var(--w-d)' : 'var(--surface-2)'}" stroke="var(--w-d)" stroke-width="1.6"/>${teks(80, YD(i) + 5, tulis(x), ada.has(x) ? 'style="fill:var(--surface);font-weight:800"' : 'style="fill:var(--muted)"')}</g>`).join('')
        + K.map((k, i) => (r.includes(k) ? `<circle cx="280" cy="${YD(i)}" r="14" fill="var(--w-s)"/>` : '') + teks(280, YD(i) + 5, k, r.includes(k) ? 'style="fill:var(--surface);font-weight:800"' : 'style="fill:var(--muted)"')).join('');
      tekan(s, (t, ketik) => { ada.has(+t) ? ada.delete(+t) : ada.add(+t); segar(ketik && t); });
      kata(d.length ? `Domain {${d.map(x => tulis(x)).join(', ')}} menghasilkan range <b>{${r.join(', ')}}</b>. Banyak anggotanya ${d.length} dan ${r.length}.` : 'Domainnya kosong. Tekan bilangan di kiri.'); lapor(isi, {d: d.length, r: r.join()}); if(fokus) s.querySelector(`[data-t="${fokus}"]`).focus(); };
    segar();
  });
  misi('saring', {sembilan: k => k.r === '0,4,9', hemat: k => k.d === 4 && k.r === '1,4'});

  /* ---------- 5. mesin tertutup: masukkan angka, tebak rumus ax + b ---------- */
  buat('tebak-rumus', isi => {
    const RAHASIA = [[2, 4], [-2, 5], [4, -3]]; let m = 0, coba = new Map(), benar = false, sudah = false;
    const tandai = segmen(isi, 'Pilih mesin', ['Mesin 1', 'Mesin 2', 'Mesin 3'], i => { m = i; coba = new Map(); sudah = benar = false; ga.v = 1; gb.v = 0; kata2(); segar(); });
    const s = bidang(isi, 150, 'Mesin fungsi: bilangan masuk dari corong kiri dan keluar dari pipa kanan'); s.style.marginTop = '12px';
    const k1 = kendali(isi), gx = geser(k1, 'Masukan x', [-3, 6, 1, 0], v => tulis(v), () => segar()), tb = el('<div class="deret"><button type="button" class="btn sm">Masukkan ke mesin</button></div>'); isi.appendChild(tb);
    const tabel = el('<div class="kabar"></div>'); isi.appendChild(tabel); const k2 = kendali(isi), ga = geser(k2, 'Tebakan a', [-5, 5, 1, 1], v => tulis(v), () => { sudah = false; segar(); }), gb = geser(k2, 'Tebakan b', [-5, 5, 1, 0], v => tulis(v), () => { sudah = false; segar(); });
    const cek = el('<div class="deret"><button type="button" class="btn sm">Cek rumusku</button></div>'); isi.appendChild(cek); const kata = kabar(isi); let keluar = null;
    const rumus = (a, b) => `f(x) = ${a === 0 ? '' : (a === 1 ? '' : a === -1 ? '−' : tulis(a)) + 'x'}${b ? (a ? (b > 0 ? ' + ' : ' − ') + Math.abs(b) : tulis(b)) : a ? '' : '0'}`;
    const kata2 = () => { keluar = null; };
    const segar = () => { const xs = [...coba].sort((p, q) => p[0] - q[0]);
      s.innerHTML = gambar('mesin-fungsi', 0, 0, 360, 150) + teks(180, 86, benar && sudah ? rumus(...RAHASIA[m]) : 'f(x) = ?', 'style="fill:#fff;font-size:19px;font-weight:800"') + teks(54, 14, tulis(gx.v), 'style="font-size:18px;font-weight:800;fill:var(--w-d)"') + (keluar === null ? '' : teks(318, 130, tulis(keluar), 'style="font-size:20px;font-weight:800;fill:var(--w-s)"'));
      tabel.innerHTML = xs.length ? 'Tercatat: ' + xs.map(([x, y]) => `f(${tulis(x)}) = <b>${tulis(y)}</b>`).join(', ') : 'Belum ada catatan. Masukkan beberapa bilangan dulu.';
      const [a, b] = [ga.v, gb.v], salah = xs.find(([x, y]) => a * x + b !== y);
      kata(!sudah ? `Tebakanmu: <b>${rumus(a, b)}</b>` : benar ? `<b>Cocok.</b> Rumusnya ${rumus(a, b)}.` : xs.length < 2 ? 'Satu catatan belum cukup. Banyak rumus yang cocok dengan satu titik.' : salah ? `Belum cocok. Menurut rumusmu f(${tulis(salah[0])}) = ${tulis(a * salah[0] + b)}, padahal mesinnya mengeluarkan ${tulis(salah[1])}.` : 'Belum cocok.', sudah && benar ? 'ok' : ''); lapor(isi, {m, benar: sudah && benar}); };
    tb.firstChild.onclick = () => { const x = gx.v; keluar = RAHASIA[m][0] * x + RAHASIA[m][1]; coba.set(x, keluar); segar(); };
    cek.firstChild.onclick = () => { sudah = true; benar = coba.size > 1 && ga.v === RAHASIA[m][0] && gb.v === RAHASIA[m][1]; segar(); };
    tandai(0); segar();
  });
  misi('tebak-rumus', {satu: k => k.m === 0 && k.benar, dua: k => k.m === 1 && k.benar, tiga: k => k.m === 2 && k.benar});

  /* ---------- 6. kunci dan loker: semua cara memasangkan ---------- */
  buat('loker', isi => {
    let n = 3, pasang = [null, null, null], pilih = null, cara = new Set();   // pasang[kunci] = loker
    const W = ['biru', 'jingga', 'hijau'], X = [60, 180, 300], tandai = segmen(isi, 'Banyak kunci dan loker', ['2 kunci', '3 kunci'], i => { n = i + 2; pasang = [null, null, null]; pilih = null; cara = new Set(); segar(); });
    const s = bidang(isi, 232, 'Loker A, B, C dan kuncinya. Tekan kunci, lalu lokernya.'); s.style.marginTop = '12px'; const t = el('<div class="deret"><button type="button" class="btn sm">Kosongkan loker</button></div>'); isi.appendChild(t); const kata = kabar(isi);
    const segar = fokus => { const lengkap = pasang.slice(0, n).every(x => x !== null); if(lengkap) cara.add(pasang.slice(0, n).join('')); const total = n === 2 ? 2 : 6;
      s.innerHTML = `<svg x="0" y="0" width="${n * 120}" height="150" viewBox="0 0 ${n * 120} 150">${gambar('loker', 0, 0, 360, 150)}</svg>` + X.slice(0, n).map((x, j) => { const k = pasang.indexOf(j); return `<g data-t="l${j}" aria-label="Loker ${'ABC'[j]}"><rect x="${x - 52}" y="4" width="104" height="142" fill="transparent"/>${teks(x, 76, 'ABC'[j], `style="font-size:22px;font-weight:800;fill:${GELAP}"`)}${k >= 0 ? kotak('kunci', 3, k, 80, 40, x - 42, 100, 80) : ''}</g>`; }).join('')
        + X.slice(0, n).map((x, k) => pasang[k] !== null ? '' : `<g data-t="k${k}" aria-label="Kunci ${W[k]}" aria-pressed="${pilih === k}"><rect x="${x - 50}" y="168" width="100" height="54" rx="14" fill="var(--surface-2)" stroke="${pilih === k ? 'var(--c)' : 'var(--line-2)'}" stroke-width="${pilih === k ? 3 : 1.5}"/>${kotak('kunci', 3, k, 80, 40, x - 42, 174, 84)}</g>`).join('');
      tekan(s, (q, ketik) => { const i = +q[1]; if(q[0] === 'k') pilih = i; else { const lama = pasang.indexOf(i); if(pilih === null){ if(lama >= 0) pasang[lama] = null; } else { if(lama >= 0) pasang[lama] = null; pasang[pilih] = i; pilih = null; } } segar(ketik && q); });
      const daftar = [...cara].map(c => [...c].map(x => 'ABC'[x]).join(' ')).join(' · ');
      kata(cara.size === total ? `<b>Lengkap.</b> Ada ${total} cara: ${daftar}.` : `Cara yang sudah kamu temukan: <b>${cara.size}</b>${daftar ? ` (${daftar})` : ''}. ${lengkap ? 'Kosongkan lokernya, lalu cari cara lain.' : 'Tekan sebuah kunci, lalu lokernya.'}`, cara.size === total ? 'ok' : ''); lapor(isi, {n, c: cara.size}); if(fokus) (s.querySelector(`[data-t="${fokus}"]`) || s.querySelector('[data-t]')).focus(); };
    t.firstChild.onclick = () => { pasang = [null, null, null]; pilih = null; segar(); }; tandai(1); segar();
  });
  misi('loker', {dua: k => k.n === 2 && k.c === 2, tiga: k => k.n === 3 && k.c === 6});

  /* ---------- 7. titik makin rapat sampai menjadi garis; f(x) = 2x − 3 ---------- */
  buat('titik-garis', isi => {
    const f = x => 2 * x - 3, X = x => 150 + x * 34, Y = y => 126 - y * 17; let j = 0;
    const tandai = segmen(isi, 'Isi domain', ['Bulat', 'Per 0,5', 'Per 0,1', 'Real'], i => { j = i; segar(); });
    const s = bidang(isi, 256, 'Grafik f(x) = 2x − 3'); s.style.marginTop = '12px'; const k = kendali(isi), g = geser(k, 'Nilai x', [-1, 5, .5, 0], v => tulis(v, v % 1 ? 1 : 0), () => segar()), kata = kabar(isi);
    const segar = () => { const x = g.v, y = f(x), langkah = [1, .5, .1][j], ada = j > 0 || Number.isInteger(x); let o = '';
      for(let i = -2; i <= 5; i++) o += `<path d="M${X(i)} ${Y(7)}V${Y(-7)}" stroke="var(--line-2)"/>` + (i ? teks(X(i), Y(0) + 17, tulis(i), 'style="font-size:13.5px;fill:var(--muted)"') : ''); for(let i = -6; i <= 6; i += 2) o += `<path d="M${X(-2.3)} ${Y(i)}H${X(5.4)}" stroke="var(--line-2)"/>` + (i ? teks(X(0) - 13, Y(i) + 5, tulis(i), 'style="font-size:13.5px;fill:var(--muted)"') : '');
      o += `<path d="M${X(-2.4)} ${Y(0)}H${X(5.6)}M${X(0)} ${Y(-7.2)}V${Y(7.2)}" stroke="var(--ink)" stroke-width="2"/>` + teks(X(5.6) + 10, Y(0) + 5, 'x') + teks(X(0) + 24, Y(7.2) + 12, 'f(x)');
      if(j === 3) o += `<path d="M${X(-1.6)} ${Y(f(-1.6))}L${X(4.8)} ${Y(f(4.8))}" stroke="var(--c)" stroke-width="3.5" stroke-linecap="round"/>`; else for(let i = 0; i * langkah <= 6 + 1e-9; i++){ const a = -1 + i * langkah; if(f(a) >= -6.7 && f(a) <= 7) o += `<circle cx="${X(a)}" cy="${Y(f(a))}" r="${[5, 4.2, 3][j]}" fill="var(--c)"/>`; }
      if(ada) o += `<path d="M${X(x)} ${Y(0)}V${Y(y)}H${X(0)}" fill="none" stroke="var(--w-j)" stroke-width="2" stroke-dasharray="5 4"/><circle cx="${X(x)}" cy="${Y(y)}" r="7.5" fill="var(--w-j)" stroke="var(--surface)" stroke-width="2.5"/>`;
      s.innerHTML = o; const z = tulis(x, x % 1 ? 1 : 0); kata(ada ? `f(${z}) = 2 × ${x < 0 ? `(${z})` : z} − 3 = <b>${tulis(y)}</b>, jadi titiknya (${z}; ${tulis(y)}).` + (y === 0 ? ' Titik ini tepat di sumbu x.' : j === 3 ? ' Semua titiknya menyambung menjadi garis lurus.' : '') : `${z} bukan bilangan bulat, jadi tidak ada di domain ini dan tidak punya titik.`, y === 0 && ada ? 'ok' : ''); lapor(isi, {j, y, ada}); };
    tandai(0); segar();
  });
  misi('titik-garis', {nol: k => k.ada && k.y === 0, garis: k => k.j === 3});

  /* ---------- 8. roda sandi: setiap huruf digeser k tempat ---------- */
  buat('sandi', isi => {
    const PESAN = ['GRQDW', 'WJAR'], JAWAB = ['DONAT', 'NARI'], BUKA = (p, k) => [...p].map(c => String.fromCharCode((c.charCodeAt(0) - 65 - k + 26) % 26 + 65)).join(''); let p = 0;
    const tandai = segmen(isi, 'Pilih pesan', ['Pesan 1', 'Pesan 2'], i => { p = i; g.v = 0; segar(); });
    const s = bidang(isi, 300, 'Roda sandi: lingkaran luar huruf asli, lingkaran dalam huruf sandinya'); s.style.marginTop = '12px'; s.style.maxWidth = '400px'; const k0 = kendali(isi), g = geser(k0, 'Geseran k', [0, 25, 1, 0], v => v, () => segar()), kata = kabar(isi);
    const segar = () => { const k = g.v; let o = gambar('roda-sandi', 30, 0, 300, 300);
      for(let i = 0; i < 26; i++){ const a = i / 26 * 2 * Math.PI, sin = Math.sin(a), cos = Math.cos(a), t = (r, h, z, w) => `<text x="${(180 + r * sin).toFixed(1)}" y="${(150 - r * cos + z * .36).toFixed(1)}" text-anchor="middle" font-size="${z}" font-weight="${w}" fill="${GELAP}">${h}</text>`; o += t(124, String.fromCharCode(65 + i), 15, 800) + t(86, String.fromCharCode(65 + (i + k) % 26), 14, 600); }
      s.innerHTML = o; const sandi = PESAN[p], b = BUKA(sandi, k), pas = b === JAWAB[p]; kata(`Sandinya <b>${sandi}</b>. Dengan geseran ${k}, dibaca <b>${b}</b>.${pas ? ' Terpecahkan!' : ''}`, pas ? 'ok' : ''); lapor(isi, {p, pas}); };
    tandai(0); segar();
  });
  misi('sandi', {satu: k => k.p === 0 && k.pas, dua: k => k.p === 1 && k.pas});
})();
