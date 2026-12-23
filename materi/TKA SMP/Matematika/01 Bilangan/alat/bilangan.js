/* Empat alat untuk TKA SMP bab Bilangan: bus (KPK), kucing (senilai dan berbalik nilai), beruntun (persen), akar. */
(() => {
  const {svg: S, el, tulis, buat, misi, lapor} = Alat;
  const geser = (nama, min, max, langkah, nilai) => el(`<label><span>${nama}</span><output></output><input type="range" min="${min}" max="${max}" step="${langkah}" value="${nilai}"></label>`);
  const bidang = (isi, w, h, ket, lebar = 560) => { const s = S('svg', {viewBox: `0 0 ${w} ${h}`, class: 'bidang', role: 'img', 'aria-label': ket}, isi); s.style.maxWidth = lebar + 'px'; s.style.margin = '0 auto'; return s; };
  const kendali = (isi, ...g) => { const k = el('<div class="geser"></div>'); g.forEach(x => k.appendChild(x)); isi.appendChild(k); return k; };
  const nilai = g => +g.querySelector('input').value, keluar = (g, t) => { g.querySelector('output').textContent = t; };
  const ubin = (isi, ...nama) => { const k = el(`<div class="angka">${nama.map(n => `<div>${n}<b></b></div>`).join('')}</div>`); isi.appendChild(k); return [...k.querySelectorAll('b')]; };
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (html, jenis = '') => { if(k.innerHTML !== html) k.innerHTML = html; k.className = 'kabar ' + jenis; }; };
  const teks = (s, x, y, t, a = {}) => S('text', {x, y, 'font-size': 13, fill: 'var(--ink)', ...a}, s, t);
  const fpb = (a, b) => b ? fpb(b, a % b) : a;

  /* ---------- dua bus yang berangkat bersama lagi ---------- */
  buat('bus', isi => {
    const X = m => 24 + m * 5.2, s = bidang(isi, 360, 168, 'Garis waktu 60 menit dengan keberangkatan bus A dan bus B');
    for(let m = 0; m <= 60; m += 10){ S('line', {x1: X(m), y1: 26, x2: X(m), y2: 122, stroke: 'var(--line)', 'stroke-width': 1}, s); teks(s, X(m), 159, m, {'text-anchor': 'middle', fill: 'var(--muted)'}); }
    teks(s, 24, 16, 'Bus A', {'font-weight': 700, fill: 'var(--c)'}); teks(s, 24, 135, 'Bus B', {'font-weight': 700, fill: 'var(--warn)'});
    for(const y of [40, 110]) S('line', {x1: X(0), y1: y, x2: X(60), y2: y, stroke: 'var(--line-2)', 'stroke-width': 3, 'stroke-linecap': 'round'}, s);
    const isian = S('g', {}, s), ga = geser('Bus A berangkat setiap', 2, 12, 1, 5), gb = geser('Bus B berangkat setiap', 2, 12, 1, 8), k = kendali(isi, ga, gb);
    const [bKpk, bKali] = ubin(isi, 'Bertemu lagi setelah (KPK)', 'Hasil kali kedua selang'), kata = kabar(isi);
    const segar = () => {
      const a = nilai(ga), b = nilai(gb), kpk = a * b / fpb(a, b); isian.innerHTML = '';
      for(let m = 0; m <= 60; m += kpk) S('line', {x1: X(m), y1: 40, x2: X(m), y2: 110, stroke: 'var(--ok)', 'stroke-width': 4, 'stroke-linecap': 'round'}, isian);
      for(let m = 0; m <= 60; m += a) S('circle', {cx: X(m), cy: 40, r: 4.5, fill: 'var(--c)', stroke: 'var(--surface)', 'stroke-width': 1.2}, isian);
      for(let m = 0; m <= 60; m += b) S('circle', {cx: X(m), cy: 110, r: 4.5, fill: 'var(--warn)', stroke: 'var(--surface)', 'stroke-width': 1.2}, isian);
      keluar(ga, a + ' menit'); keluar(gb, b + ' menit'); bKpk.textContent = `${kpk} menit`; bKali.textContent = a * b;
      const f = fpb(a, b);
      kata(a === b ? 'Selangnya sama, jadi keduanya selalu berangkat bersama.' : f === 1 ? `${a} dan ${b} tidak punya faktor yang sama selain 1, jadi KPK-nya sama dengan hasil kalinya.${kpk > 60 ? ' Itu sudah di luar gambar.' : ''}`
        : `${a} dan ${b} sama-sama habis dibagi ${f}. Hasil kalinya ${a * b}, dan KPK-nya ${a * b} : ${f} = ${kpk}.`);
      lapor(isi, {a, b, kpk});
    };
    k.oninput = segar; segar();
  });
  misi('bus', {'tiga-enam': k => k.a !== k.b && k.kpk === 36, kali: k => k.a !== k.b && k.kpk < k.a * k.b, habis: k => k.a !== k.b && k.kpk === Math.max(k.a, k.b)});

  /* ---------- makanan kucing: 18 kg, 60 gram per ekor per hari ---------- */
  buat('kucing', isi => {
    const s = bidang(isi, 360, 238, 'Deretan kucing, batang kebutuhan makanan per hari, dan batang lama persediaan'), kucing = [];
    for(let i = 0; i < 30; i++){ const x = 29 + i % 10 * 33.5, y = 24 + Math.floor(i / 10) * 32, g = S('g', {}, s);
      S('path', {d: `M${x - 10} ${y + 2}L${x - 9} ${y - 12}L${x - 2} ${y - 7}H${x + 2}L${x + 9} ${y - 12}L${x + 10} ${y + 2}A10 9 0 0 1 ${x - 10} ${y + 2}Z`, 'stroke-width': 1.4, 'stroke-linejoin': 'round', stroke: 'var(--ink)'}, g);
      S('circle', {cx: x - 3.8, cy: y, r: 1.3, fill: 'var(--ink)'}, g); S('circle', {cx: x + 3.8, cy: y, r: 1.3, fill: 'var(--ink)'}, g); kucing.push(g); }
    const baris = (y, nama, warna) => { teks(s, 16, y, nama, {'font-weight': 600}); S('rect', {x: 16, y: y + 8, width: 328, height: 18, rx: 6, fill: 'var(--surface-2)'}, s); return {b: S('rect', {x: 16, y: y + 8, height: 18, rx: 6, fill: warna}, s), t: teks(s, 344, y, '', {'text-anchor': 'end', 'font-weight': 700})}; };
    const makan = baris(136, 'Kebutuhan per hari', 'var(--c)'), lama = baris(196, 'Lama persediaan', 'var(--warn)');
    const g = geser('Banyak kucing', 5, 30, 1, 10), k = kendali(isi, g), [t1, t2] = ubin(isi, 'Kebutuhan : kucing', 'Kucing × lama'), kata = kabar(isi);
    const segar = () => {
      const n = nilai(g), gr = 60 * n, h = 300 / n, bulat = Number.isInteger(h);
      kucing.forEach((e, i) => { e.setAttribute('opacity', i < n ? 1 : .16); e.firstChild.setAttribute('fill', i < n ? 'color-mix(in srgb,var(--warn) 45%,var(--surface))' : 'var(--surface-2)'); });
      makan.b.setAttribute('width', 328 * gr / 1800); makan.t.textContent = tulis(gr) + ' gram'; lama.b.setAttribute('width', 328 * h / 60); lama.t.textContent = (bulat ? '' : '± ') + tulis(h, bulat ? 0 : 1) + ' hari';
      keluar(g, n + ' ekor'); t1.textContent = '60 gram'; t2.textContent = '300';
      kata(n === 10 ? 'Dengan 10 kucing, persediaannya cukup untuk 30 hari. Sekarang ubah banyak kucingnya.' : `Kucingnya ${n > 10 ? 'bertambah' : 'berkurang'} menjadi ${n}. Kebutuhan per hari ikut ${n > 10 ? 'naik' : 'turun'}, tetapi persediaannya ${n > 10 ? 'lebih cepat habis' : 'tahan lebih lama'}. Kedua angka di atas tidak berubah.`);
      lapor(isi, {n, h});
    };
    k.oninput = segar; segar();
  });
  misi('kucing', {lama: k => k.h === 12, ganda: k => k.n === 20});

  /* ---------- dua perubahan persen berturut-turut ---------- */
  buat('beruntun', isi => {
    const awal = 200000, L = 300 / 450000, s = bidang(isi, 360, 176, 'Tiga batang: harga awal, sesudah perubahan pertama, dan sesudah perubahan kedua');
    const baris = ['Harga awal', 'Perubahan 1', 'Perubahan 2'].map((n, i) => { const y = 18 + i * 56; teks(s, 16, y, n, {'font-weight': 600}); return {b: S('rect', {x: 16, y: y + 8, height: 22, rx: 5, fill: ['var(--line-2)', 'color-mix(in srgb,var(--c) 45%,var(--surface))', 'var(--c)'][i]}, s), t: teks(s, 344, y, '', {'text-anchor': 'end', 'font-weight': 700})}; });
    for(const y of [22, 78, 134]) S('line', {x1: 16 + awal * L, y1: y, x2: 16 + awal * L, y2: y + 30, stroke: 'var(--ink)', 'stroke-width': 1.6, 'stroke-dasharray': '4 4'}, s);
    const g1 = geser('Perubahan 1', -50, 50, 5, 0), g2 = geser('Perubahan 2', -50, 50, 5, 0), k = kendali(isi, g1, g2), [t1, t2] = ubin(isi, 'Dikalikan', 'Perubahan seluruhnya'), kata = kabar(isi);
    const persen = (p, d = 0) => p === 0 ? 'tetap' : (p > 0 ? 'naik ' : 'turun ') + tulis(Math.abs(p), d) + '%', kali = p => tulis(1 + p / 100, p % 10 ? 2 : p ? 1 : 0);
    const segar = () => {
      const a = nilai(g1), b = nilai(g2), h1 = awal * (100 + a) / 100, h2 = h1 * (100 + b) / 100, total = (100 + a) * (100 + b) / 100 - 100, d = Number.isInteger(total) ? 0 : Number.isInteger(total * 10) ? 1 : 2;
      [awal, h1, h2].forEach((h, i) => { baris[i].b.setAttribute('width', h * L); baris[i].t.textContent = 'Rp' + tulis(h); });
      keluar(g1, persen(a)); keluar(g2, persen(b)); t1.textContent = `${kali(a)} × ${kali(b)}`; t2.textContent = persen(total, d);
      kata(!a && !b ? 'Geser kedua perubahannya. Garis putus-putus menandai harga awal.' : total === 0 ? 'Kembali tepat ke harga awal. Bandingkan persen naik dan persen turunnya.' : a && b ? `Kalau persennya dijumlahkan, hasilnya "${persen(a + b)}". Yang benar <b>${persen(total, d)}</b>, karena perubahan kedua dihitung dari Rp${tulis(h1)}.` : 'Baru satu perubahan. Geser yang satunya juga.');
      lapor(isi, {a, b, total});
    };
    k.oninput = segar; segar();
  });
  misi('beruntun', {empatpuluh: k => k.a < 0 && k.b < 0 && k.total === -40, kembali: k => k.a > 0 && k.total === 0});

  /* ---------- sisi persegi dari luasnya ---------- */
  buat('akar', isi => {
    const K = 23, X = 20, Y = 200, G = u => 20 + u * 40, s = bidang(isi, 360, 262, 'Persegi dengan luas yang bisa digeser, dan panjang sisinya pada garis bilangan');
    const kotak = a => S('rect', {x: X, ...a}, s), besar = kotak({fill: 'none', stroke: 'var(--muted)', 'stroke-width': 1.5, 'stroke-dasharray': '4 4'}), isiP = kotak({fill: 'color-mix(in srgb,var(--c) 28%,var(--surface))', stroke: 'var(--c)', 'stroke-width': 2.4}), kecil = kotak({fill: 'none', stroke: 'var(--ink)', 'stroke-width': 1.5, 'stroke-dasharray': '4 4'});
    const t = [44, 78, 98, 132, 152].map((y, i) => teks(s, 226, y, '', i ? {fill: i % 2 ? 'var(--muted)' : 'var(--ink)', 'font-weight': i % 2 ? 500 : 700} : {'font-size': 19, 'font-weight': 800}));
    S('line', {x1: G(0), y1: 234, x2: G(8), y2: 234, stroke: 'var(--line-2)', 'stroke-width': 3, 'stroke-linecap': 'round'}, s);
    for(let i = 0; i <= 8; i++){ S('line', {x1: G(i), y1: 228, x2: G(i), y2: 240, stroke: 'var(--ink)', 'stroke-width': 1.4}, s); teks(s, G(i), 257, i, {'text-anchor': 'middle'}); }
    const titik = S('circle', {cy: 234, r: 7, fill: 'var(--c)', stroke: 'var(--surface)', 'stroke-width': 2}, s), g = geser('Luas persegi', 2, 64, 1, 20), k = kendali(isi, g), kata = kabar(isi);
    const pasang = (e, r) => { e.setAttribute('y', Y - r * K); e.setAttribute('width', r * K); e.setAttribute('height', r * K); };
    const segar = () => {
      const n = nilai(g), r = Math.sqrt(n), b = Math.floor(r + 1e-9), pas = b * b === n; pasang(isiP, r); pasang(kecil, b); pasang(besar, pas ? b : b + 1); kecil.style.display = besar.style.display = pas ? 'none' : '';
      titik.setAttribute('cx', G(r)); keluar(g, n);
      const w = [pas ? `√${n} = ${b}` : `√${n} ≈ ${tulis(r, 2)}`, ...(pas ? ['Sisinya bulat', `${b} × ${b} = ${n}`, '', ''] : ['Persegi di dalam', `${b} × ${b} = ${b * b}`, 'Persegi di luar', `${b + 1} × ${b + 1} = ${(b + 1) ** 2}`])]; t.forEach((e, i) => { e.textContent = w[i]; });
      kata(pas ? `${n} adalah bilangan kuadrat, jadi akarnya tepat ${b} dan rasional.` : `${n} ada di antara ${b * b} dan ${(b + 1) ** 2}, jadi √${n} ada di antara ${b} dan ${b + 1}. Akarnya irasional.`, pas ? 'ok' : '');
      lapor(isi, {n, pas});
    };
    k.oninput = segar; segar();
  });
  misi('akar', {bulat: k => k.pas && k.n > 30, mepet: k => k.n === 48});
})();
