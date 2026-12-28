/* Alat bab Eksponen dan Logaritma.
   Pelajaran 1-5: sebar, satukan, tangga, setengah, akar, sekawan.
   Pelajaran 6-8: grafik, koloni, nilai, timbang.
   Pelajaran 9-12: balik, mistar, basis, tabung, skala. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen, hasil} = Alat;
  const D = 'var(--w-d)', J = 'var(--w-j)', H = 'var(--w-s)', SAMAR = 'var(--muted)', r1 = v => +v.toFixed(1);
  const desimal = (v, maks = 2) => { const t = +v.toFixed(maks); return tulis(t, (String(Math.abs(t)).split('.')[1] || '').length); };
  const naik = n => String(n).replace(/[-\d]/g, c => c === '-' ? '⁻' : '⁰¹²³⁴⁵⁶⁷⁸⁹'[c]), turun = n => String(n).replace(/\d/g, c => '₀₁₂₃₄₅₆₇₈₉'[c]);
  const warna = (w, lain = '') => `style="fill:${w};${lain}"`;
  const teks = (x, y, t, a = '') => `<text x="${r1(x)}" y="${r1(y)}" font-size="14" font-weight="700" text-anchor="middle" fill="var(--ink)" stroke="var(--surface)" stroke-width="4" stroke-linejoin="round" paint-order="stroke" ${a}>${t}</text>`;
  const bulat = (x, y, w, r = 6) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${w}" stroke="var(--surface)" stroke-width="2"/>`;
  const kotak = (x, y, w, h, isi, a = '') => `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" rx="4" fill="${isi}" ${a}/>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  // pecahan tegak di dalam kalimat
  const pecah = (a, b) => `<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.35;margin:0 3px"><span style="padding:0 5px">${a}</span><span style="border-top:2px solid currentColor;padding:0 5px">${b}</span></span>`;

  /* ---------- 1. video yang dibagikan ---------- */
  buat('sebar', isi => {
    const s = bidang(isi, 226, 'Setiap titik adalah satu orang. Setiap kolom adalah satu putaran.'), k = kendali(isi), a = geser(k, 'Dibagikan ke', [2, 4, 1, 2], v => v + ' orang', segar), n = geser(k, 'Putaran', [1, 6, 1, 2], v => 'ke-' + v, segar), angka = hasil(isi, ['Perkaliannya', 'Penerima baru']); let enam = new Set();
    function segar(){
      const b = a.v, p = n.v, X = i => 22 + i * 316 / p, Y = (i, j) => { const m = b ** i, t = Math.min(190, m * 26); return 126 - t / 2 + t * (j + .5) / m; }; let garis = '', titik = bulat(X(0), 126, J, 8), nama = '';
      for(let i = 1; i <= p; i++){
        const m = b ** i, padat = m > 64, w = i === p ? D : 'var(--w-d)';
        if(padat){ garis += `<path d="M${X(i - 1)} 31L${X(i)} 31V221L${X(i - 1)} 221Z" fill="var(--line-2)" opacity=".55"/>`; titik += kotak(X(i) - 6, 31, 12, 190, w); }
        else for(let j = 0; j < m; j++){ garis += `<path d="M${r1(X(i - 1))} ${r1(Y(i - 1, Math.floor(j / b)))}L${r1(X(i))} ${r1(Y(i, j))}" stroke="var(--line-2)" stroke-width="1.6"/>`; titik += `<circle cx="${r1(X(i))}" cy="${r1(Y(i, j))}" r="${r1(Math.max(1.6, Math.min(7, 85 / m)))}" fill="${w}"/>`; }
        nama += teks(X(i) - (i === p ? 8 : 0), 18, tulis(m), i === p ? warna(D, 'font-size:16px') : warna(SAMAR));
      }
      s.innerHTML = garis + titik + nama; const m = b ** p; angka(p < 5 ? Array(p).fill(b).join(' × ') : `${b} dikali ${p} kali`, `${b}${naik(p)} = ${tulis(m)}`); if(m === 64) enam.add(b); lapor(isi, {m, dua: enam.size});
    }
    segar();
  });
  misi('sebar', {lapan: k => k.m === 81, dua: k => k.dua >= 2});

  /* ---------- 1b. menghitung faktor ---------- */
  buat('satukan', isi => {
    let op = 0; const pilih = segmen(isi, 'Pilih operasi', ['Kali', 'Bagi', 'Dipangkatkan'], i => { op = i; segar(); }), s = bidang(isi, 196, 'Setiap kotak adalah satu faktor a'); s.style.marginTop = '12px'; const k = kendali(isi), m = geser(k, 'Pangkat pertama', [1, 6, 1, 3], v => v, segar), n = geser(k, 'Pangkat kedua', [1, 6, 1, 2], v => v, segar), kata = kabar(isi);
    const satu = (x, y, w, coret) => kotak(x, y, 24, 24, w, coret ? 'opacity=".28"' : '') + `<text x="${r1(x + 12)}" y="${r1(y + 17)}" font-size="15" font-weight="700" text-anchor="middle" fill="#fff" ${coret ? 'opacity=".5"' : ''}>a</text>` + (coret ? `<path d="M${r1(x + 2)} ${r1(y + 22)}L${r1(x + 22)} ${r1(y + 2)}" stroke="var(--bad)" stroke-width="2.6"/>` : '');
    function segar(){
      const p = m.v, q = n.v, U = 27; let o = '', h;
      if(op === 0){ const x0 = 180 - (p + q) * U / 2; h = p + q; for(let i = 0; i < p + q; i++) o += satu(x0 + i * U + (i >= p ? 5 : -5), 88, i < p ? '#2f62d9' : '#c96a10'); o += teks(x0 + p * U / 2 - 5, 76, `${p} faktor`, warna(D)) + teks(x0 + (p + q / 2) * U + 5, 76, `${q} faktor`, warna(J)) + teks(180, 150, `${p} + ${q} = ${h} faktor`, 'style="font-size:17px"'); }
      else if(op === 1){ const x0 = 180 - Math.max(p, q) * U / 2; h = p - q; for(let i = 0; i < p; i++) o += satu(x0 + i * U, 52, '#2f62d9', i < q); for(let i = 0; i < q; i++) o += satu(x0 + i * U, 98, '#c96a10', i < p); o += `<path d="M${x0 - 6} 87H${x0 + Math.max(p, q) * U + 3}" stroke="var(--ink)" stroke-width="2.4"/>` + teks(180, 156, h > 0 ? `tersisa ${h} faktor di atas` : h < 0 ? `tersisa ${-h} faktor di bawah` : 'semuanya tercoret, hasilnya 1', 'style="font-size:17px"'); }
      else{ const x0 = 180 - p * U / 2, y0 = 82 - q * U / 2; h = p * q; for(let j = 0; j < q; j++) for(let i = 0; i < p; i++) o += satu(x0 + i * U, y0 + j * U, j % 2 ? '#c96a10' : '#2f62d9'); o += teks(180, 188, `${q} baris × ${p} = ${h} faktor`, 'style="font-size:17px"'); }
      s.innerHTML = o; const a = `a${naik(p)}`, b = `a${naik(q)}`, z = h === 1 ? 'a' : h === 0 ? '1' : `a${naik(h)}`;
      kata(op === 0 ? `${a} × ${b} = <b>${z}</b>` : op === 1 ? `${a} : ${b} = <b>${h < 0 ? '1 : a' + naik(-h) : z}</b>${h <= 0 ? '. Kasus ini dibahas di pelajaran berikutnya.' : ''}` : `(${a})${naik(q)} = <b>${z}</b>`); lapor(isi, {op, h});
    }
    pilih(0); segar();
  });
  misi('satukan', {tujuh: k => k.op === 0 && k.h === 7, empat: k => k.op === 1 && k.h === 4, duabelas: k => k.op === 2 && k.h === 12});

  /* ---------- 2. menuruni tangga pangkat ---------- */
  buat('tangga', isi => {
    const B = [2, 3, 10]; let n = 0, nol = new Set(); const pilih = segmen(isi, 'Pilih basis', B.map(b => 'Basis ' + b), i => { n = i; g.v = 3; segar(); }), s = bidang(isi, 236, 'Tujuh anak tangga dari pangkat 3 sampai pangkat minus 3'); s.style.marginTop = '12px'; const k = kendali(isi), g = geser(k, 'Pangkat', [-3, 3, 1, 3], v => tulis(v), segar), kata = kabar(isi); g.r.style.direction = 'rtl';
    function segar(){
      const b = B[n], e = g.v; let o = '';
      for(let i = 0; i < 7; i++){ const p = 3 - i, y = 8 + i * 32, x = 28 + i * 14, buka = p >= e, ini = p === e, v = b ** Math.abs(p);
        o += `<rect x="${x}" y="${y}" width="${212}" height="28" rx="7" fill="${ini ? 'var(--w-d)' : 'var(--line-2)'}" opacity="${buka ? 1 : .5}"/>` + `<text x="${x + 16}" y="${y + 20}" font-size="17" font-weight="800" fill="${ini ? '#fff' : 'var(--ink)'}">${b}${naik(p)}</text><text x="${x + 196}" y="${y + 20}" font-size="16" font-weight="700" text-anchor="end" fill="${ini ? '#fff' : 'var(--ink)'}">${!buka ? '?' : p < 0 ? '1/' + tulis(v) : tulis(v)}</text>` + (i && buka ? `<path d="M${x + 222} ${y - 14}q16 14 2 27" fill="none" stroke="var(--w-j)" stroke-width="2.4"/><path d="M${x + 218} ${y + 9}l5 8 6 -7z" fill="var(--w-j)"/>` + teks(x + 236, y + 5, ': ' + b, warna(J, 'text-anchor:start')) : ''); }
      s.innerHTML = o; if(e === 0) nol.add(b); kata(e > 0 ? `Turun satu anak tangga berarti dibagi ${b}.` : e === 0 ? `${b} dibagi ${b} adalah <b>1</b>, jadi ${b}⁰ = 1.` : `Tetap dibagi ${b}. Jadi ${b}${naik(e)} = <b>1/${tulis(b ** -e)}</b>.`, e <= 0 ? 'ok' : ''); lapor(isi, {b, e, nol: nol.size});
    }
    pilih(0); segar();
  });
  misi('tangga', {nol: k => k.nol === 3, sembilan: k => k.b === 3 && k.e === -2, seribu: k => k.b === 10 && k.e === -3});

  /* ---------- 3. lompatan yang sama besar ---------- */
  buat('setengah', isi => {
    const S = [[2, 9], [3, 8], [2, 2]]; let n = 0; const pilih = segmen(isi, 'Pilih tujuan', ['2 lompatan ke 9', '3 ke 8', '2 ke 2'], i => { n = i; g.v = 1.2; segar(); }), s = bidang(isi, 150, 'Garis bilangan. Setiap lompatan mengalikan dengan bilangan yang sama.'); s.style.marginTop = '12px'; const k = kendali(isi), g = geser(k, 'Setiap lompatan dikali', [1, 4, .01, 1.2], v => tulis(v, 2), segar), kata = kabar(isi);
    function segar(){
      const [m, N] = S[n], f = g.v, X = v => 14 + v * 300 / N, y = 104, pas = Math.abs(f - N ** (1 / m)) < .0051; let o = `<path d="M8 ${y}H352" stroke="var(--ink)" stroke-width="1.8"/>`;
      for(let v = 0; v <= N * 1.1; v++) o += `<path d="M${r1(X(v))} ${y - 4}v8" stroke="var(--ink)"/>` + teks(X(v), y + 22, v, warna(v === N ? H : SAMAR, v === N ? 'font-size:17px' : 'font-weight:600'));
      o += `<path d="M${X(N)} ${y - 8}v-46" stroke="${H}" stroke-width="2.4"/><path d="M${X(N)} ${y - 54}h22l-6 8 6 8h-22z" fill="${H}"/>`; let p = 1;
      for(let i = 0; i < m; i++){ const q = p * f, a = X(p), b = X(Math.min(q, N * 1.4)), t = Math.min(62, 18 + (b - a) * .42); if(a < 356) o += `<path d="M${r1(a)} ${y}Q${r1((a + b) / 2)} ${r1(y - t * 1.7)} ${r1(b)} ${y}" fill="none" stroke="${J}" stroke-width="3"/>`; p = q; if(X(p) < 356) o += bulat(X(p), y, i === m - 1 ? D : J, 7); }
      s.innerHTML = o + bulat(X(1), y, D, 7); const c = Array(m).fill(desimal(f)).join(' × ');
      kata(pas ? `Pas. ${N}<sup>1/${m}</sup> ${n === 2 ? '≈' : '='} <b>${desimal(f)}</b>${n === 2 ? ', yaitu √2.' : m === 2 ? ', yaitu √' + N + '.' : ', yaitu akar pangkat tiga dari ' + N + '.'}` : `${c} = <b>${desimal(p)}</b>. ${p > N ? 'Terlalu jauh.' : 'Belum sampai.'}`, pas ? 'ok' : ''); lapor(isi, {n, pas});
    }
    pilih(0); segar();
  });
  misi('setengah', {satu: k => k.n === 0 && k.pas, dua: k => k.n === 1 && k.pas, tiga: k => k.n === 2 && k.pas});

  /* ---------- 4. persegi yang bisa dipotong ---------- */
  buat('akar', isi => {
    const s = bidang(isi, 226, 'Persegi yang luasnya sama dengan bilangan di dalam akar, dipotong menjadi persegi yang sama besar'), k = kendali(isi), g = geser(k, 'Luas persegi', [2, 80, 1, 28], v => v, segar), kata = kabar(isi);
    function segar(){
      const n = g.v; let k2 = 1; for(let i = 2; i * i <= n; i++) if(n % (i * i) === 0) k2 = i; const b = n / k2 / k2, U = 20.5, L = Math.sqrt(n) * U, x0 = 180 - L / 2, y0 = 104 - L / 2, t = L / k2; let o = '';
      for(let i = 0; i < k2; i++) for(let j = 0; j < k2; j++) o += kotak(x0 + i * t + .8, y0 + j * t + .8, t - 1.6, t - 1.6, (i + j) % 2 ? '#4f7de6' : '#2f62d9') + (t > 17 ? `<text x="${r1(x0 + (i + .5) * t)}" y="${r1(y0 + (j + .5) * t + 5)}" font-size="${t > 26 ? 16 : 13}" font-weight="700" text-anchor="middle" fill="#fff">${b}</text>` : '');
      s.innerHTML = o + teks(180, y0 + L + 20, `sisinya √${n}`, warna(D)); const rapi = b === 1 ? String(k2) : (k2 > 1 ? k2 : '') + '√' + b;
      kata(k2 > 1 ? `${n} = ${k2 * k2} × ${b}, jadi √${n} = <b>${rapi}</b>. Sisinya terdiri dari ${k2} potong ${b === 1 ? 'sepanjang 1' : '√' + b}.` : `√${n} sudah paling sederhana. ${n} tidak bisa dibagi 4, 9, 16, 25, atau kuadrat lain.`, k2 > 1 ? 'ok' : ''); lapor(isi, {n, k: k2, b});
    }
    segar();
  });
  misi('akar', {duatiga: k => k.k === 2 && k.b === 3, tigalima: k => k.k === 3 && k.b === 5, polos: k => k.k === 1 && k.n > 30});

  /* ---------- 5. memilih pengali ---------- */
  buat('sekawan', isi => {
    const S = [{t: '1/√3', a: '1', b: '√3', P: [['3', '3', '3√3', 'Penyebutnya 3√3, akarnya masih ada.'], ['√3', '√3', '3', 'Karena √3 × √3 = 3.', 1], ['√3 + 1', '√3 + 1', '3 + √3', 'Penyebutnya 3 + √3, akarnya masih ada.']]},
      {t: '4/(3 − √5)', a: '4', b: '3 − √5', P: [['√5', '4√5', '3√5 − 5', 'Suku 3 ikut terkali √5, jadi akarnya masih ada.'], ['3 − √5', '4(3 − √5)', '14 − 6√5', 'Mengkuadratkan 3 − √5 menyisakan suku tengah −6√5.'], ['3 + √5', '4(3 + √5)', '9 − 5', 'Penyebutnya 4, jadi pecahannya sama dengan 3 + √5.', 1]]},
      {t: '2/(√7 + √3)', a: '2', b: '√7 + √3', P: [['√7 − √3', '2(√7 − √3)', '7 − 3', 'Penyebutnya 4, jadi pecahannya sama dengan (√7 − √3) : 2.', 1], ['√7', '2√7', '7 + √21', 'Muncul akar baru, √21.'], ['√7 + √3', '2(√7 + √3)', '10 + 2√21', 'Suku tengahnya 2√21, jadi akarnya masih ada.']]}];
    let n = 0; const pilih = segmen(isi, 'Pilih pecahan', S.map(x => x.t), i => { n = i; soal(); }), layar = el('<div style="font:800 21px var(--display);text-align:center;min-height:76px;margin:16px 0 8px;display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:4px"></div>'), tanya = el('<p style="margin:0 0 8px;text-align:center">Kalikan atas dan bawah dengan …</p>'), d = el('<div class="deret" style="justify-content:center"></div>'); isi.append(layar, tanya, d); const kata = kabar(isi);
    function soal(){
      const {a, b, P} = S[n]; layar.innerHTML = pecah(a, b); d.innerHTML = ''; kata('Cari pengali yang membuat akar di penyebut hilang.'); lapor(isi, {n, pas: false});
      P.forEach(([m, u, v, sebab, ok]) => { const t = el(`<button type="button" class="btn">${m}</button>`); d.appendChild(t); t.onclick = () => { layar.innerHTML = pecah(a, b) + ' × ' + pecah(m, m) + ' = ' + pecah(u, v); kata((ok ? 'Akarnya hilang. ' : 'Belum. ') + sebab, ok ? 'ok' : 'no'); lapor(isi, {n, pas: !!ok}); }; });
    }
    pilih(0); soal();
  });
  misi('sekawan', {satu: k => k.n === 0 && k.pas, dua: k => k.n === 1 && k.pas, tiga: k => k.n === 2 && k.pas});

  // bidang koordinat: (cx, cy) letak titik asal, ux dan uy panjang satu satuan
  const kisi = ({cx, cy, ux, uy, x: [x0, x1], y: [y0, y1], lx = 1, ly = 1, nx = 'x', ny = 'y', tx = v => tulis(v), ty = v => tulis(v)}) => {
    const X = a => r1(cx + a * ux), Y = b => r1(cy - b * uy), T = (x, y, t, a = 'middle') => teks(x, y, t, warna(SAMAR, `font-size:13px;font-weight:600;text-anchor:${a}`)); let o = '', label = '';
    for(let i = x0; i <= x1 + 1e-9; i += lx){ o += `<path d="M${X(i)} ${Y(y0)}V${Y(y1)}" stroke="var(--line-2)"/>`; if(i || x0 >= 0) label += T(X(i), Y(0) + 17, tx(i)); }
    for(let j = y0; j <= y1 + 1e-9; j += ly){ o += `<path d="M${X(x0)} ${Y(j)}H${X(x1)}" stroke="var(--line-2)"/>`; if(j) label += T(X(Math.max(x0, 0)) - 6, Y(j) + 4.5, ty(j), 'end'); }
    o += `<path d="M${X(x0)} ${Y(0)}H${X(x1) + 8}M${X(Math.max(x0, 0))} ${Y(y0)}V${Y(y1) - 8}" stroke="var(--ink)" stroke-width="1.8"/>`; label += T(X(x1) + 8, Y(0) - 8, nx, 'end') + T(X(Math.max(x0, 0)) + 8, Y(y1) + 1, ny, 'start');
    const kurva = (f, w, p = x0, q = x1) => { let d = ''; for(let i = 0; i <= 160; i++){ const x = p + (q - p) * i / 160; d += (i ? 'L' : 'M') + X(x) + ' ' + r1(Math.max(-400, cy - f(x) * uy)); } const u = X(x0), v = Y(y1), l = r1(X(x1) - u), t = r1(Y(y0) - v + 3); return `<svg x="${u}" y="${v}" width="${l}" height="${t}" viewBox="${u} ${v} ${l} ${t}"><path d="${d}" fill="none" stroke="${w}" stroke-width="3.4" stroke-linejoin="round"/></svg>`; };
    return {o, label, X, Y, kurva};
  };

  /* ---------- 6. grafik k · aˣ ---------- */
  buat('grafik', isi => {
    const s = bidang(isi, 250, 'Grafik fungsi eksponen untuk x dari −3 sampai 3'), k = kendali(isi), a = geser(k, 'Basis a', [.25, 4, .25, 2], v => desimal(v), segar), c = geser(k, 'Pengali k', [1, 6, 1, 1], v => v, segar), kata = kabar(isi);
    function segar(){
      const p = a.v, q = c.v, f = x => q * p ** x, G = kisi({cx: 180, cy: 222, ux: 50, uy: 20.5, x: [-3, 3], y: [0, 10], ly: 2}); let o = G.o + G.kurva(f, D) + G.label;
      for(let x = -2; x <= 2; x++) if(f(x) <= 10) o += bulat(G.X(x), G.Y(f(x)), x ? D : J, x ? 5 : 7);
      if(f(2) <= 10 && f(2) > .5) o += teks(G.X(2) + (p > 1 ? -9 : 6), G.Y(f(2)) - 12, `(2, ${desimal(f(2))})`, warna(D, `text-anchor:${p > 1 ? 'end' : 'start'}`)); o += q === 1 && p > 1 ? teks(G.X(0) - 12, G.Y(q) + 1, '(0, 1)', warna(J, 'text-anchor:end')) : teks(G.X(0) + (p > 1 ? 10 : 12), G.Y(q) + (p > 1 ? 18 : -10), `(0, ${q})`, warna(J, 'text-anchor:start')); s.innerHTML = o;
      const rumus = `f(x) = ${q === 1 ? '' : q + ' · '}${p % 1 ? '(' + desimal(p) + ')' : p}ˣ`; kata(`<b>${rumus}</b>. ` + (p > 1 ? `Setiap x bertambah 1, nilainya dikali ${desimal(p)}. Grafiknya naik.` : p < 1 ? `Setiap x bertambah 1, nilainya dikali ${desimal(p)}. Grafiknya turun, tetapi tidak pernah menyentuh nol.` : 'Dikali 1 terus, jadi nilainya tetap. Ini bukan fungsi eksponen.')); lapor(isi, {p, q});
    }
    segar();
  });
  misi('grafik', {sembilan: k => k.p === 3 && k.q === 1, turun: k => k.p < 1 && k.q === 4, lurus: k => k.p === 1});

  /* ---------- 7. koloni bakteri: 5 di awal, membelah dua setiap 20 menit ---------- */
  buat('koloni', isi => {
    const s = bidang(isi, 212, 'Cawan petri dilihat dari atas. Setiap titik adalah satu bakteri.'), k = kendali(isi), g = geser(k, 'Waktu', [0, 160, 20, 0], v => v + ' menit', segar), angka = hasil(isi, ['Pembelahan', 'Rumusnya', 'Banyak bakteri']);
    function segar(){
      const n = g.v / 20, m = 5 * 2 ** n; let o = `<circle cx="180" cy="106" r="101" fill="#e9c98a" stroke="#b9c6d2" stroke-width="5"/>`, d = '';
      for(let i = 0; i < m; i++){ const r = 91 * Math.sqrt((i + .5) / 1280), t = i * 2.39996; d += `M${r1(180 + r * Math.cos(t))} ${r1(106 + r * Math.sin(t))}h.01`; } s.innerHTML = o + `<path d="${d}" stroke="#a8321f" stroke-width="4" stroke-linecap="round"/>`;
      angka(n + ' kali', `5 × 2${naik(n)}`, tulis(m)); lapor(isi, {m});
    }
    segar();
  });
  misi('koloni', {delapan: k => k.m === 40, limaratus: k => k.m === 640});

  /* ---------- 7b. nilai barang yang naik atau turun sekian persen ---------- */
  buat('nilai', isi => {
    const s = bidang(isi, 214, 'Batang yang tingginya nilai barang setiap tahun'), k = kendali(isi), p = geser(k, 'Perubahan tiap tahun', [-40, 40, 5, -10], v => (v > 0 ? '+' : '') + tulis(v) + '%', segar), t = geser(k, 'Lihat tahun', [0, 8, 1, 3], v => 'ke-' + v, segar), kata = kabar(isi);
    function segar(){
      const q = 1 + p.v / 100, n = t.v, nilai = i => 100 * q ** i, U = 168 / Math.max(240, Math.min(600, nilai(8))), y = 184; let o = '';
      const garis = (v, nama) => `<path d="M10 ${r1(y - v * U)}H352" stroke="${H}" stroke-width="1.8" stroke-dasharray="5 4"/>` + teks(352, y - v * U - 5, nama, warna(H, 'text-anchor:end;font-size:13px')); let g = q < 1 ? garis(50, 'setengahnya') : q > 1 ? garis(200, 'dua kali lipat') : '';
      for(let i = 0; i <= 8; i++){ const h = Math.min(176, nilai(i) * U), x = 14 + i * 38; o += kotak(x, y - h, 28, h, i === n ? D : 'var(--line-2)') + teks(x + 14, y + 18, i, warna(i === n ? D : SAMAR)); }
      const h = Math.min(176, nilai(n) * U); s.innerHTML = o + g + teks(28 + n * 38, Math.max(14, y - h - 6), desimal(nilai(n), 1), warna(D, 'font-size:16px')) + `<path d="M8 ${y}H352" stroke="var(--ink)" stroke-width="1.8"/>`;
      kata(q === 1 ? 'Nilainya tetap 100.' : `Setiap tahun dikali ${desimal(q)}. Setelah ${n} tahun: 100 × ${desimal(q)}${naik(n)} ≈ <b>${desimal(nilai(n), 1)}</b>.`); lapor(isi, {p: p.v, n});
    }
    segar();
  });
  misi('nilai', {setengah: k => k.p === -15 && k.n === 5, dua: k => k.p === 20 && k.n === 4});

  /* ---------- 8. neraca dua pangkat ---------- */
  buat('timbang', isi => {
    const S = [['2ˣ', '16', x => 2 ** x, () => 16, 4, '16 = 2⁴, jadi x = 4.'], ['9ˣ', '27', x => 9 ** x, () => 27, 1.5, '9ˣ = 3²ˣ dan 27 = 3³, jadi 2x = 3.'], ['2ˣ⁺³', '4ˣ', x => 2 ** (x + 3), x => 4 ** x, 3, '4ˣ = 2²ˣ, jadi x + 3 = 2x.']]; let n = 0;
    const pilih = segmen(isi, 'Pilih persamaan', S.map(x => `${x[0]} = ${x[1]}`), i => { n = i; g.v = 1; segar(); }), s = bidang(isi, 190, 'Neraca yang membandingkan kedua ruas'); s.style.marginTop = '12px'; const k = kendali(isi), g = geser(k, 'Nilai x', [0, 5, .5, 1], v => desimal(v), segar), kata = kabar(isi);
    function segar(){
      const [a, b, f, h, jawab, sebab] = S[n], x = g.v, u = f(x), v = h(x), pas = x === jawab, m = pas ? 0 : Math.max(-14, Math.min(14, Math.log2(v / u) * 5)), sudut = m * Math.PI / 180, lengan = 108, xa = 180 - lengan * Math.cos(sudut), ya = 92 - lengan * Math.sin(sudut), xb = 360 - xa, yb = 184 - ya;
      const piring = (X, Y, w, t, z) => { const l = Math.max(26, Math.min(62, 22 + 7 * Math.log2(z + 1))); return `<path d="M${r1(X - 46)} ${r1(Y + 4)}h92l-12 11h-68z" fill="#cf9a3c"/>` + kotak(X - l / 2 - 6, Y + 3 - l, l + 12, l, w) + `<text x="${r1(X)}" y="${r1(Y + 8 - l / 2)}" font-size="16" font-weight="800" text-anchor="middle" fill="#fff">${desimal(z, 1)}</text>` + teks(X, Y + 34, t, warna(w, 'font-size:17px')); };
      s.innerHTML = `<path d="M174 92h12l8 82h-28z" fill="#8c5a34"/><rect x="128" y="172" width="104" height="11" rx="4" fill="#6b4123"/><path d="M${r1(xa)} ${r1(ya + 8)}L${r1(xb)} ${r1(yb + 8)}" stroke="#cf9a3c" stroke-width="7" stroke-linecap="round"/><circle cx="180" cy="100" r="8" fill="#a87424"/>` + piring(xa, ya, '#2f62d9', a, u) + piring(xb, yb, '#c96a10', b, v);
      kata(pas ? 'Seimbang. ' + sebab : u < v ? 'Ruas kanan masih lebih besar.' : 'Ruas kiri sekarang lebih besar.', pas ? 'ok' : ''); lapor(isi, {n, pas});
    }
    pilih(0); segar();
  });
  misi('timbang', {satu: k => k.n === 0 && k.pas, dua: k => k.n === 1 && k.pas, tiga: k => k.n === 2 && k.pas});

  /* ---------- 9. satu fakta, dua cara menulis ---------- */
  buat('balik', isi => {
    const s = bidang(isi, 150, 'Bentuk pangkat di atas dan bentuk logaritma di bawahnya'), k = kendali(isi), b = geser(k, 'Basis', [2, 10, 1, 2], v => v, segar), c = geser(k, 'Pangkat', [-3, 5, 1, 3], v => tulis(v), segar), kata = kabar(isi);
    function segar(){
      const B = b.v, c0 = c.v, A = c0 < 0 ? '1/' + tulis(B ** -c0) : tulis(B ** c0), t = (x, y, isi_, w, u, a = 'middle') => `<text x="${x}" y="${y}" font-size="${u}" font-weight="800" text-anchor="${a}" fill="${w}">${isi_}</text>`, q = tulis(c0);
      s.innerHTML = kotak(20, 6, 320, 62, 'var(--line-2)', 'opacity=".55"') + kotak(20, 82, 320, 62, 'var(--line-2)', 'opacity=".55"') + t(112, 49, B, D, 34, 'end') + t(115, 32, q, J, 21, 'start') + t(160, 48, '=', 'var(--ink)', 26) + t(182, 48, A, H, 28, 'start') + t(76, 112, B, D, 20, 'end') + t(79, 125, 'log', 'var(--ink)', 28, 'start') + t(130, 125, A, H, 28, 'start') + t(158 + A.length * 15, 125, '=', 'var(--ink)', 26) + t(180 + A.length * 15, 125, q, J, 28, 'start');
      kata(c0 === 0 ? 'Bilangan apa pun yang dipangkatkan 0 hasilnya 1, jadi logaritma dari 1 selalu 0.' : c0 < 0 ? `Logaritmanya negatif karena ${A} lebih kecil dari 1.` : `${B} dipangkatkan ${q} menjadi ${A}. Logaritma menanyakan pangkatnya.`); lapor(isi, {B, c: c0});
    }
    segar();
  });
  misi('balik', {tiga: k => k.B === 3 && k.c === 4, nol: k => k.c === 0, negatif: k => k.B === 5 && k.c === -2});

  /* ---------- 10. mistar hitung ---------- */
  buat('mistar', isi => {
    const s = bidang(isi, 176, 'Dua skala logaritma. Skala atas bisa digeser.'), k = kendali(isi), a = geser(k, 'Angka 1 di atas digeser ke', [1, 5, .5, 1], v => desimal(v), segar), b = geser(k, 'Baca di atas angka', [1, 9, .5, 5], v => desimal(v), segar), kata = kabar(isi), L = 316, X0 = 20;
    const skala = (x0, y, arah) => { let o = ''; for(let i = 10; i <= 100; i += i < 50 ? 1 : 5){ const v = i / 10, x = x0 + L * Math.log10(v), h = i % 10 === 0 ? 17 : i % 5 === 0 ? 11 : 6; o += `<path d="M${r1(x)} ${y}v${arah * h}" stroke="#26324a" stroke-width="${i % 10 ? 1 : 1.8}"/>`; if(i % 10 === 0) o += `<text x="${r1(x)}" y="${y + (arah > 0 ? 32 : -22)}" font-size="${i >= 80 ? 13 : 15}" font-weight="700" text-anchor="middle" fill="#26324a">${v}</text>`; } return o; };
    function segar(){
      const p = a.v, q = b.v, h = p * q, luar = h > 10.0001, d = L * Math.log10(p), xq = X0 + d + L * Math.log10(q);
      s.innerHTML = `<rect x="4" y="92" width="352" height="46" rx="5" fill="#ecdcb6" stroke="#8c5a34" stroke-width="2"/><g><rect x="${r1(X0 + d - 14)}" y="44" width="${L + 28}" height="46" rx="5" fill="#f8f1dd" stroke="#8c5a34" stroke-width="2"/>${skala(X0 + d, 89, -1)}</g>${skala(X0, 93, 1)}` + `<path d="M${X0} 30H${r1(X0 + d)}" stroke="${D}" stroke-width="5"/><path d="M${r1(X0 + d)} 30H${r1(xq)}" stroke="${J}" stroke-width="5"/>` + (d > 26 ? teks(X0 + d / 2, 20, 'log ' + desimal(p), warna(D)) : '') + (luar ? '' : (xq - X0 - d > 26 ? teks((X0 + d + xq) / 2, 20, 'log ' + desimal(q), warna(J)) : '') + `<path d="M${r1(xq)} 36V146" stroke="#d9302c" stroke-width="2.2"/>` + teks(xq, 164, desimal(h), warna('#d9302c', 'font-size:18px')));
      kata(luar ? 'Hasilnya lebih dari 10, jadi keluar dari mistar.' : `Panjangnya dijumlahkan: log ${desimal(p)} + log ${desimal(q)} = log ${desimal(h)}. Jadi ${desimal(p)} × ${desimal(q)} = <b>${desimal(h)}</b>.`, luar ? 'no' : ''); lapor(isi, {p, q, h});
    }
    segar();
  });
  misi('mistar', {enam: k => k.p === 2 && k.q === 3, sepuluh: k => k.p === 2.5 && k.q === 4, bagi: k => k.p === 3 && k.h === 9});

  /* ---------- 11. mengukur log a dengan log b ---------- */
  buat('basis', isi => {
    const s = bidang(isi, 142, 'Batang log a diukur dengan batang log b'), k = kendali(isi), b = geser(k, 'Basis b', [2, 10, 1, 3], v => v, segar), a = geser(k, 'Numerus a', [2, 100, 1, 20], v => v, segar), angka = hasil(isi, ['log a', 'log b', 'log a : log b']), kata = kabar(isi);
    function segar(){
      const B = b.v, A = a.v, U = 160, la = Math.log10(A), lb = Math.log10(B), h = la / lb, rapi = Math.abs(h * 2 - Math.round(h * 2)) < 1e-9; let o = kotak(18, 26, la * U, 34, D) + teks(18, 18, `log ${A}`, warna(D, 'text-anchor:start'));
      for(let i = 0; i < h - 1e-9; i++){ const w = Math.min(1, h - i) * lb * U; o += kotak(18 + i * lb * U + .8, 72, w - 1.6, 34, J, i % 2 ? 'opacity=".72"' : '') + (w > 22 ? `<text x="${r1(18 + i * lb * U + w / 2)}" y="94" font-size="14" font-weight="700" text-anchor="middle" fill="#fff">${h - i >= 1 - 1e-9 ? i + 1 : desimal(h - i, 1)}</text>` : ''); }
      s.innerHTML = o + teks(18, 128, `sepotong = log ${B}`, warna(J, 'text-anchor:start')); angka(tulis(la, 3), tulis(lb, 3), tulis(h, 2)); kata(`${naik(B)}log ${A} ${rapi ? '=' : '≈'} <b>${desimal(h)}</b>, karena log ${B} muat ${desimal(h)} kali di dalam log ${A}.`); lapor(isi, {B, A, h});
    }
    segar();
  });
  misi('basis', {sepuluh: k => k.B === 2 && k.A === 10, tujuh: k => k.B === 7 && k.A === 49, setengah: k => Math.abs(k.h - 1.5) < 1e-9});

  /* ---------- 12. kapan tabungannya sampai ---------- */
  buat('tabung', isi => {
    const s = bidang(isi, 232, 'Grafik tabungan terhadap tahun dan garis tujuannya'), k = kendali(isi), i = geser(k, 'Bunga tiap tahun', [2, 20, 1, 5], v => v + '%', segar), m = geser(k, 'Tujuannya', [2, 5, 1, 2], v => v + ' kali lipat', segar), kata = kabar(isi);
    function segar(){
      const q = 1 + i.v / 100, N = m.v, t = Math.log(N) / Math.log(q), G = kisi({cx: 34, cy: 200, ux: 7.6, uy: 29, x: [0, 40], y: [0, 6], lx: 10, nx: 'tahun', ny: 'kali lipat'}); let o = G.o + G.kurva(x => q ** x, D) + G.label + `<path d="M${G.X(0)} ${G.Y(N)}H${G.X(40)}" stroke="${H}" stroke-width="2.2" stroke-dasharray="6 4"/>`;
      if(t <= 40) o += `<path d="M${G.X(t)} ${G.Y(N)}V${G.Y(0)}" stroke="${J}" stroke-width="2.4"/>` + bulat(G.X(t), G.Y(N), J, 7) + teks(G.X(t) + (t > 30 ? -8 : 10), G.Y(N) + (t > 30 ? -12 : 22), desimal(t, 1) + ' tahun', warna(J, `text-anchor:${t > 30 ? 'end' : 'start'};font-size:16px`)); s.innerHTML = o;
      kata(`${desimal(q)}ᵗ = ${N}, jadi t = log ${N} : log ${desimal(q)} ≈ <b>${desimal(t, 1)} tahun</b>.${t > 40 ? ' Titiknya di luar grafik.' : ''}`); lapor(isi, {i: i.v, N, t});
    }
    segar();
  });
  misi('tabung', {tiga: k => k.i === 6 && k.N === 3, cepat: k => k.N === 2 && k.t < 6});

  /* ---------- 12b. skala yang melompat sepuluh kali ---------- */
  buat('skala', isi => {
    const S = [['pH', [0, 14, 1], 1, v => 'pH ' + v, 'Keasamannya'], ['Gempa', [1, 9, 1], 1, v => 'M ' + v, 'Getaran tanahnya'], ['Bunyi', [0, 120, 10], 10, v => v + ' dB', 'Intensitas bunyinya']], mula = [[4, 5], [4, 5], [40, 50]]; let n = 0, a, b;
    const pilih = segmen(isi, 'Pilih skala', S.map(x => x[0]), i => { n = i; siap(); }), s = bidang(isi, 96, 'Setiap langkah di skala berarti sepuluh kali lipat'); s.style.marginTop = '12px'; const k = kendali(isi), kata = kabar(isi);
    function siap(){ const [, u, , f] = S[n]; k.innerHTML = ''; a = geser(k, 'Yang pertama', [...u, mula[n][0]], f, segar); b = geser(k, 'Yang kedua', [...u, mula[n][1]], f, segar); segar(); }
    function segar(){
      const [, [p, q, l], langkah, f, apa] = S[n], X = v => 24 + (v - p) * 312 / (q - p), u = Math.min(a.v, b.v), w = Math.max(a.v, b.v), d = (w - u) / langkah; let o = `<path d="M16 62H344" stroke="var(--ink)" stroke-width="1.8"/>`;
      for(let v = p; v <= q; v += l){ const ini = v === a.v || v === b.v, lewat = q - p > 100 ? v % 20 : n ? 0 : v % 2; o += `<path d="M${r1(X(v))} 57v10" stroke="var(--ink)"/>` + (lewat && !ini ? '' : teks(X(v), 86, v, warna(ini ? D : SAMAR, ini ? 'font-size:16px' : 'font-weight:600'))); if(v >= u && v < w) o += `<path d="M${r1(X(v))} 58Q${r1(X(v + l / 2))} 22 ${r1(X(v + l))} 58" fill="none" stroke="${J}" stroke-width="2.6"/>`; }
      s.innerHTML = o + (d ? teks(Math.max(40, Math.min(320, X((u + w) / 2))), 22, d === 1 ? '× 10' : `${d} kali "× 10"`, warna(J, 'font-size:15px')) : '') + bulat(X(a.v), 62, D, 7) + bulat(X(b.v), 62, D, 7); const besar = n === 0 ? u : w, kecil = n === 0 ? w : u;
      kata(d ? `${apa} pada ${f(besar)} adalah 10${naik(d)} = <b>${tulis(10 ** d)} kali</b> ${f(kecil)}.` : 'Keduanya sama.'); lapor(isi, {n, d, u, w});
    }
    pilih(0); siap();
  });
  misi('skala', {ph: k => k.n === 0 && k.d === 3, gempa: k => k.n === 1 && k.u === 5 && k.w === 7, bunyi: k => k.n === 2 && k.u === 60 && k.w === 90});
})();
