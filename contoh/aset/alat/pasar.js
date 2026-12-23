/* Dua alat untuk halaman Ekonomi: model permintaan-penawaran dan grafik harga cabai dari BPS. */
(() => {
  const {svg: S, el, tulis, buat, lapor} = Alat;
  const rupiah = ribu => 'Rp' + tulis(ribu * 1000);
  const tulisSelisih = n => (n > 0 ? 'naik ' : 'turun ');

  /* ---------- model pasar: Qd = 110 + d − P, Qs = −40 + s + 1,5P (P ribu rupiah per kg, Q ton per hari) ---------- */
  buat('pasar', isi => {
    const M = 110, X0 = 38, X1 = 290, Y0 = 288, Y1 = 28, x = q => X0 + q / M * (X1 - X0), y = p => Y0 - p / M * (Y0 - Y1);
    const minta = (p, d) => M + d - p, jual = (p, s) => -40 + s + 1.5 * p, temu = (d, s) => (150 + d - s) / 2.5;
    isi.classList.add('pasar');
    const pilih = el('<div class="deret" style="margin-top:0"><span class="segmen" role="group" aria-label="Keadaan pasar"></span></div>'); isi.appendChild(pilih);
    const asal = el('<p class="muted asal hidden"></p>'); isi.appendChild(asal);
    isi.appendChild(el('<div class="kunci"><span><i style="--w:var(--w-d)"></i>D: permintaan</span><span><i style="--w:var(--w-s)"></i>S: penawaran</span></div>'));
    const s = S('svg', {viewBox: '0 0 360 330', class: 'bidang', role: 'img', 'aria-label': 'Grafik permintaan dan penawaran cabai. Keadaannya dijelaskan dengan kata di bawah grafik.'}); s.style.maxWidth = '500px'; s.style.margin = '0 auto'; isi.appendChild(s);
    const teks = (a, t) => S('text', {'font-size': 13, fill: 'var(--muted)', ...a}, s, t);
    for(let p = 0; p <= 100; p += 20){ S('line', {x1: X0, x2: X1, y1: y(p), y2: y(p), stroke: p ? 'var(--line)' : 'var(--line-2)', 'stroke-width': 1}, s); teks({x: X0 - 7, y: y(p) + 4.5, 'text-anchor': 'end'}, p); }
    for(let q = 25; q <= 100; q += 25) teks({x: x(q), y: Y0 + 18, 'text-anchor': 'middle'}, q);
    teks({x: 2, y: 13}, 'Harga (ribu rupiah per kg)'); teks({x: X1, y: Y0 + 37, 'text-anchor': 'end'}, 'Jumlah (ton per hari)');
    const garis = (w, a = {}) => S('path', {fill: 'none', stroke: w, 'stroke-width': 2, 'stroke-linecap': 'round', ...a}, s);
    const D0 = garis('var(--w-d)', {opacity: .32}), S0 = garis('var(--w-s)', {opacity: .32}), pandu = garis('var(--muted)', {'stroke-width': 1.5, 'stroke-dasharray': '6 4'}), patok = garis('var(--ink)', {'stroke-width': 1.5, 'stroke-dasharray': '6 4'}), celah = garis('var(--bad)', {'stroke-width': 6});
    const Dk = garis('var(--w-d)', {'stroke-width': 2.6}), Sk = garis('var(--w-s)', {'stroke-width': 2.6}), arah = garis('var(--ink)', {'stroke-width': 1.8, 'stroke-linejoin': 'round'});
    const huruf = t => S('text', {'font-size': 15, 'font-weight': 800, 'text-anchor': 'middle', fill: 'var(--ink)'}, s, t), hD = huruf('D'), hS = huruf('S');
    const bulat = () => S('circle', {r: 5.5, fill: 'var(--ink)', stroke: 'var(--surface)', 'stroke-width': 2}, s), titik = bulat(), tD = bulat(), tS = bulat();
    const label = S('text', {'font-size': 14, 'font-weight': 700, fill: 'var(--ink)', stroke: 'var(--surface)', 'stroke-width': 4, 'paint-order': 'stroke', 'stroke-linejoin': 'round'}, s), kurang = S('text', {'font-size': 14, 'font-weight': 700, 'text-anchor': 'middle', fill: 'var(--ink)', stroke: 'var(--surface)', 'stroke-width': 4, 'paint-order': 'stroke', 'stroke-linejoin': 'round'}, s);
    const pt1 = teks({x: X1 + 6, fill: 'var(--ink)', 'font-weight': 600}), pt2 = teks({x: X1 + 6, fill: 'var(--ink)', 'font-weight': 600});

    const kot = el('<div class="geser"></div>'); isi.appendChild(kot);
    const geser = (nama, min, max, langkah, v) => { const g = el(`<label><span>${nama}</span><output></output><input type="range" min="${min}" max="${max}" step="${langkah}" value="${v}"></label>`); kot.appendChild(g); return {g, r: g.querySelector('input'), o: g.querySelector('output')}; };
    const gd = geser('Permintaan', -25, 25, 5, 0), gs = geser('Penawaran', -25, 25, 5, 0);
    const saklar = el('<div class="deret"><label class="saklar"><input type="checkbox"> <span>Patok harga paling mahal</span></label></div>'); isi.appendChild(saklar);
    const kot2 = el('<div class="geser hidden"></div>'); isi.appendChild(kot2); const gc = geser('Harga patokan', 45, 85, 5, 60); kot2.appendChild(gc.g);
    const nilai = el('<div class="angka"><div>Harga per kg<b></b></div><div>Ingin dibeli<b></b></div><div>Ingin dijual<b></b></div></div>'); isi.appendChild(nilai); const kotak = [...nilai.querySelectorAll('b')];
    const kabar = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(kabar);

    const KEADAAN = [['Hari biasa', 0, 0], ['Menjelang Lebaran', 25, 0], ['Hujan terus', 0, -25], ['Lebaran + kiriman', 25, 25]];
    const tombol = KEADAAN.map(([n, d, p]) => { const b = el(`<button type="button">${n}</button>`); b.onclick = () => atur(d, p, null); pilih.firstElementChild.appendChild(b); return b; });
    const c = saklar.querySelector('input');
    function atur(d, p, harga, dari){ gd.r.value = d; gs.r.value = p; c.checked = harga != null; if(harga != null) gc.r.value = harga; asal.textContent = dari || ''; asal.classList.toggle('hidden', !dari); segar(); }
    const jalur = (q1, p1, q2, p2) => `M${x(q1).toFixed(1)} ${y(p1).toFixed(1)}L${x(q2).toFixed(1)} ${y(p2).toFixed(1)}`;
    const gD = d => { const a = Math.max(0, d), b = Math.min(M, M + d); return [a, M + d - a, b, M + d - b]; }, gS = v => { const b = Math.min(M, 1.5 * M - 40 + v), h = q => (q + 40 - v) / 1.5; return [0, h(0), b, h(b)]; };
    const panah = (q1, q2, p) => { const a = x(q1), b = x(q2), t = y(p), k = Math.sign(b - a) * 7; return `M${a} ${t}H${b}M${b - k} ${t - 5}L${b} ${t}L${b - k} ${t + 5}`; };
    function segar(){
      const d = +gd.r.value, v = +gs.r.value, h = +gc.r.value, P = temu(d, v), Q = minta(P, d), tahan = c.checked && h < P, harga = tahan ? h : P, qd = minta(harga, d), qs = jual(harga, v);
      [[gd, d], [gs, v]].forEach(([g, n]) => g.o.textContent = n ? (n > 0 ? '+' : '−') + Math.abs(n) + ' ton' : 'biasa'); gc.o.textContent = rupiah(h); kot2.classList.toggle('hidden', !c.checked);
      const kd = gD(d), ks = gS(v); Dk.setAttribute('d', jalur(...kd)); Sk.setAttribute('d', jalur(...ks)); D0.setAttribute('d', d ? jalur(...gD(0)) : ''); S0.setAttribute('d', v ? jalur(...gS(0)) : '');
      hD.setAttribute('x', x(kd[2]) - 5); hD.setAttribute('y', y(kd[3]) - 15); hS.setAttribute('x', x(ks[2]) - 16); hS.setAttribute('y', y(ks[3]) + 1);
      arah.setAttribute('d', (Math.abs(d) >= 10 ? panah(23 + Math.sign(d) * 2, 21 + d, 88) : '') + (Math.abs(v) >= 10 ? panah(26 + Math.sign(v) * 2, 26 + v - Math.sign(v) * 2, 44) : ''));
      pandu.setAttribute('d', tahan ? '' : `M${X0} ${y(P)}H${x(Q)}V${Y0}`); titik.setAttribute('cx', x(Q)); titik.setAttribute('cy', y(P)); titik.style.opacity = tahan ? .35 : 1;
      label.textContent = tahan || c.checked && Math.abs(h - P) < 8 ? '' : `Rp${tulis(P)} ribu`; label.setAttribute('x', x(Q) + 19); label.setAttribute('y', y(P) + 5);
      patok.setAttribute('d', c.checked ? `M${X0} ${y(h)}H${X1}` : ''); pt1.textContent = c.checked ? 'Patokan' : ''; pt2.textContent = c.checked ? `Rp${h} ribu` : ''; pt1.setAttribute('y', y(h) - 3); pt2.setAttribute('y', y(h) + 13);
      tD.style.display = tS.style.display = tahan ? '' : 'none'; celah.setAttribute('d', tahan ? `M${x(qs)} ${y(h)}H${x(qd)}` : ''); [[tD, qd], [tS, qs]].forEach(([t, q]) => { t.setAttribute('cx', x(q)); t.setAttribute('cy', y(h)); });
      kurang.textContent = tahan ? `kurang ${tulis(qd - qs, (qd - qs) % 1 ? 1 : 0)} ton` : ''; kurang.setAttribute('x', x((qd + qs) / 2)); kurang.setAttribute('y', y(h) + 37);
      const ton = n => tulis(n, n % 1 ? 1 : 0) + ' ton'; kotak[0].textContent = rupiah(harga); kotak[1].textContent = ton(qd); kotak[2].textContent = ton(qs);
      tombol.forEach((b, i) => b.setAttribute('aria-pressed', !c.checked && KEADAAN[i][1] === d && KEADAAN[i][2] === v));
      const dP = P - 60, dQ = Q - 50; kabar.className = 'kabar' + (tahan ? ' no' : '');
      kabar.innerHTML = tahan ? `<b>Kurang ${ton(qd - qs)}.</b> Di harga patokan ${rupiah(h)}, pembeli mencari ${ton(qd)} tetapi pedagang hanya mau menjual ${ton(qs)}. Sebagian pembeli pulang tanpa cabai.`
        : (c.checked ? `Patokan ${rupiah(h)} tidak berpengaruh, karena harga pasarnya ${h === P ? 'sudah sama' : 'sudah lebih murah'}. ` : '')
        + (!d && !v ? 'Di harga Rp60.000, jumlah yang ingin dibeli sama dengan yang ingin dijual: 50 ton. Titik temu itu disebut <b>harga keseimbangan</b>.'
          : `Dibanding hari biasa, harganya <b>${dP ? tulisSelisih(dP) + rupiah(Math.abs(dP)) : 'tetap'}</b> dan jumlah yang terjual <b>${dQ ? tulisSelisih(dQ) + ton(Math.abs(dQ)) : 'tetap'}</b>.`);
      lapor(isi, {harga, tahan, kurang: tahan ? qd - qs : 0});
    }
    [gd, gs, gc].forEach(g => g.r.oninput = () => { asal.classList.add('hidden'); segar(); }); c.onchange = () => { asal.classList.add('hidden'); segar(); };
    addEventListener('peran', e => [() => atur(25, 0, 60, 'Mengikuti pilihanmu: harga dipatok Rp60.000.'), () => atur(25, 25, null, 'Mengikuti pilihanmu: kiriman dari daerah panen sudah datang.'), () => atur(25, 0, null, 'Mengikuti pilihanmu: harganya dibiarkan naik.')][e.detail]());
    segar();
  });

  /* ---------- harga rata-rata nasional cabai rawit, BPS ---------- */
  buat('harga-bps', isi => {
    const DATA = [['Januari', 57492], ['Awal Februari', 63138], ['Awal Maret', 71429]], ACUAN = 57000, H = 250, BAWAH = 34, ATAS = 26, MAKS = 75000;
    const persen = v => tulis((v / ACUAN - 1) * 100, 1) + '% di atas harga acuan';
    const bungkus = el('<div class="grafik"></div>'), tip = el('<div class="tip hidden" role="status"><b></b><span></span><span></span></div>'); isi.appendChild(bungkus); bungkus.appendChild(tip);
    let lebar = 0;
    const gambar = () => {
      const W = Math.min(620, bungkus.clientWidth); if(!W || W === lebar) return; lebar = W; bungkus.querySelectorAll('svg').forEach(e => e.remove());
      const s = S('svg', {width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: 'group', 'aria-label': 'Diagram batang harga cabai rawit'}); s.style.cssText = 'display:block;margin:0 auto'; bungkus.insertBefore(s, tip);
      const kanan = 84, slot = (W - kanan) / DATA.length, dasar = H - BAWAH, y = v => dasar - v / MAKS * (dasar - ATAS), t = (a, x) => S('text', {'text-anchor': 'middle', 'font-size': 14, fill: 'var(--ink)', ...a}, s, x);
      S('line', {x1: 0, x2: W - kanan, y1: dasar, y2: dasar, stroke: 'var(--line-2)', 'stroke-width': 1}, s);
      const lapis = DATA.map(([n, v], i) => { const m = slot * (i + .5), a = y(v), l = 12;
        const batang = S('path', {d: `M${m - l} ${dasar}V${a + 4}Q${m - l} ${a} ${m - l + 4} ${a}H${m + l - 4}Q${m + l} ${a} ${m + l} ${a + 4}V${dasar}Z`, fill: 'var(--w-h)'}, s);
        t({x: m, y: a - 9, 'font-weight': 700}, tulis(v)); const kata = n.split(' '); if(slot < 105 && kata[1]){ t({x: m, y: dasar + 16, 'font-size': 13}, kata[0]); t({x: m, y: dasar + 31, 'font-size': 13}, kata[1]); } else t({x: m, y: dasar + 19, 'font-size': 13}, n);
        return {n, v, m, a, batang}; });
      S('line', {x1: 0, x2: W, y1: y(ACUAN), y2: y(ACUAN), stroke: 'var(--muted)', 'stroke-width': 1.5, 'stroke-dasharray': '6 4'}, s);
      t({x: W, y: y(ACUAN) + 18, 'text-anchor': 'end', 'font-size': 13, fill: 'var(--muted)'}, 'Harga acuan'); t({x: W, y: y(ACUAN) + 34, 'text-anchor': 'end', 'font-size': 13, 'font-weight': 700, fill: 'var(--muted)'}, tulis(ACUAN));
      lapis.forEach(b => { const k = S('rect', {x: b.m - slot / 2, y: 0, width: slot, height: dasar, fill: 'transparent', tabindex: 0, role: 'img', 'aria-label': `${b.n} 2026: Rp${tulis(b.v)} per kg, ${persen(b.v)}`}, s); k.style.outline = 'none';
        const buka = () => { const [x, p, q] = tip.children; x.textContent = `Rp${tulis(b.v)} per kg`; p.textContent = `${b.n} 2026`; q.textContent = persen(b.v); tip.classList.remove('hidden'); const kiri = (bungkus.clientWidth - W) / 2, w = tip.offsetWidth, i = lapis.indexOf(b) < 2; tip.style.left = Math.max(0, Math.min(bungkus.clientWidth - w, kiri + (i ? b.m + 20 : b.m - 20 - w))) + 'px'; tip.style.top = dasar - tip.offsetHeight - 6 + 'px'; b.batang.style.filter = 'brightness(1.15)'; }, tutup = () => { tip.classList.add('hidden'); b.batang.style.filter = ''; };
        k.onpointerenter = k.onfocus = buka; k.onpointerleave = k.onblur = tutup; });
    };
    new ResizeObserver(gambar).observe(bungkus); gambar();
    isi.appendChild(el(`<details class="hasil"><summary>Lihat sebagai tabel</summary><table class="tabel" style="margin-top:0"><thead><tr><th>2026</th><th>Rupiah per kg</th><th>Dibanding harga acuan ${tulis(ACUAN)}</th></tr></thead><tbody>${DATA.map(([n, v]) => `<tr><td>${n}</td><td>${tulis(v)}</td><td>+${tulis((v / ACUAN - 1) * 100, 1)}%</td></tr>`).join('')}</tbody></table></details>`));
  });
})();
