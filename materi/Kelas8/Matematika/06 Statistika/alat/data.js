/* Alat bab Statistika: jungkat, gaji, rentang, potong, laga.
   Bendanya render Blender, adegannya di contoh/blender/adegan_kelas8.py. Titik, sumbu, dan angkanya digambar kode. */
(() => {
  const {el, tulis, buat, lapor, misi, bidang, geser, segmen} = Alat;
  const GAMBAR = document.currentScript.src.replace(/alat\/[^/]*$/, 'gambar/');
  const potong = (nama, W, H, sx, sy, sw, sh, x, y, w, a = '') => `<svg x="${x}" y="${y}" width="${w}" height="${w * sh / sw}" viewBox="${sx} ${sy} ${sw} ${sh}" ${a}><image href="${GAMBAR}${nama}.webp" width="${W}" height="${H}"/></svg>`;
  const teks = (x, y, t, a = '') => `<text x="${x}" y="${y}" font-size="14" font-weight="600" text-anchor="middle" fill="var(--ink)" ${a}>${t}</text>`;
  const kabar = isi => { const k = el('<div class="kabar" aria-live="polite"></div>'); isi.appendChild(k); return (t, jenis = '') => { k.className = 'kabar ' + jenis; k.innerHTML = t; }; };
  const kendali = isi => { const k = el('<div class="geser"></div>'); isi.appendChild(k); return k; };
  // bagian SVG yang bisa ditekan dengan jari atau papan ketik
  const tekan = (s, fn) => s.querySelectorAll('[data-t]').forEach(g => { g.setAttribute('role', 'button'); g.setAttribute('tabindex', 0); g.style.cursor = 'pointer'; g.onclick = () => fn(g.dataset.t); g.onkeydown = e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); fn(g.dataset.t, true); } }; });

  const urut = d => [...d].sort((a, b) => a - b), jumlah = d => d.reduce((a, b) => a + b, 0), mean = d => jumlah(d) / d.length, median = d => { const u = urut(d), n = u.length; return n % 2 ? u[(n - 1) / 2] : (u[n / 2 - 1] + u[n / 2]) / 2; };
  const angka = v => { const b = Math.round(v * 100) / 100; return tulis(b, Number.isInteger(b) ? 0 : Number.isInteger(Math.round(b * 1000) / 100) ? 1 : 2); };

  /* ---------- 1. mean sebagai titik seimbang ---------- */
  buat('jungkat', isi => {
    let d = [2, 3, 5, 10]; const X = v => 40 + 28 * v, Y = 176, s = bidang(isi, 250, 'Papan jungkat-jungkit bernomor 0 sampai 10. Tekan angkanya untuk menambah beban, tekan beban untuk mengambilnya.');
    const k = kendali(isi), g = geser(k, 'Letak tumpuan', [0, 10, .1, 7], v => tulis(v, 1), () => segar()), kata = kabar(isi);
    const segar = fokus => { const f = g.v, m = d.length ? mean(d) : f, beda = Math.abs(m - f) < .051 ? 0 : m - f, sudut = Math.max(-6, Math.min(6, beda * 2.4)), tumpuk = {};
      s.innerHTML = `<path d="M0 224H360" stroke="var(--line-2)" stroke-width="2"/>` + potong('jungkat', 360, 120, 32, 54, 56, 52, X(f) - 27, Y + 4, 54) + `<g transform="rotate(${sudut} ${X(f)} ${Y + 6})">` + potong('jungkat', 360, 120, 14, 12, 332, 14, 14, Y - 6, 332)
        + d.map((v, i) => { const n = tumpuk[v] = (tumpuk[v] || 0) + 1; return `<g data-t="b${i}" aria-label="Beban di ${v}">${potong('jungkat', 360, 120, 165, 64, 30, 30, X(v) - 13, Y - 5 - 25 * n, 26)}</g>`; }).join('') + Array.from({length: 11}, (_, v) => `<g data-t="t${v}" aria-label="Tambah beban di ${v}"><rect x="${X(v) - 14}" y="${Y - 6}" width="28" height="40" fill="transparent"/>${teks(X(v), Y + 25, v, 'style="font-size:15px;font-weight:700"')}</g>`).join('') + '</g>';
      tekan(s, (t, ketik) => { const v = +t.slice(1); if(t[0] === 'b') d.splice(v, 1); else if(d.filter(x => x === v).length < 6) d.push(v); segar(ketik && t); });
      kata(!d.length ? 'Papannya kosong. Tekan sebuah angka untuk menaruh beban.' : beda ? `Data: ${urut(d).join(', ')}. Papannya miring ke ${beda > 0 ? 'kanan' : 'kiri'}, jadi geser tumpuannya ke ${beda > 0 ? 'kanan' : 'kiri'}.` : `<b>Seimbang di ${tulis(f, 1)}.</b> Mean = (${urut(d).join(' + ')}) : ${d.length} = ${angka(m)}.`, d.length && !beda ? 'ok' : ''); lapor(isi, {pas: d.length > 0 && !beda, n: d.length, awal: urut(d).join() === '2,3,5,10'}); if(fokus) (s.querySelector(`[data-t="${fokus}"]`) || s.querySelector('[data-t]')).focus(); };
    segar();
  });
  misi('jungkat', {awal: k => k.pas && k.awal, tambah: k => k.pas && k.n >= 5});

  /* ---------- 3. satu gaji digeser; mean ikut, median bertahan ---------- */
  buat('gaji', isi => {
    const D = [3, 4, 4, 5, 6, 7], X = v => 20 + v * 5.2, s = bidang(isi, 196, 'Gaji tujuh orang pada garis bilangan, beserta mean dan mediannya'), k = kendali(isi), g = geser(k, 'Gaji orang ketujuh', [5, 60, 1, 8], v => v + ' juta', () => segar()), kata = kabar(isi);
    const segar = () => { const x = g.v, d = [...D, x], m = mean(d), q = median(d), t = {}; let o = `<path d="M14 120H350" stroke="var(--ink)" stroke-width="2"/>`;
      for(let v = 0; v <= 60; v += 10) o += `<path d="M${X(v)} 115v10" stroke="var(--ink)" stroke-width="1.6"/>` + teks(X(v), 142, v, 'style="font-size:13px;fill:var(--muted)"');
      d.forEach((v, i) => { const n = t[v] = (t[v] || 0) + 1; o += `<circle cx="${X(v)}" cy="${117 - 9 * n}" r="4.6" fill="${i === 6 ? 'var(--w-j)' : 'var(--w-d)'}"/>`; });
      o += `<path d="M${X(m)} 122l-8 15h16z" fill="var(--w-r)" stroke="var(--surface)" stroke-width="1.5"/>` + teks(Math.max(56, Math.min(300, X(m))), 172, `mean ${angka(m)}`, 'style="fill:var(--w-r);font-weight:800"') + `<path d="M${X(q)} 118V48" stroke="var(--w-s)" stroke-width="2.4" stroke-dasharray="5 4"/>` + teks(X(q) + 6, 42, `median ${angka(q)}`, 'style="fill:var(--w-s);font-weight:800;text-anchor:start"') + teks(Math.min(330, X(x) + (x < 14 ? 26 : 0)), 92, x, 'style="fill:var(--w-j);font-weight:800"');
      s.innerHTML = o; const lewat = D.filter(v => v < m).length; kata(`Mean ${angka(m)} juta, median ${angka(q)} juta. ${m === q ? 'Keduanya sama.' : lewat === 6 ? '<b>Enam dari tujuh orang gajinya di bawah mean.</b> Mean tidak lagi menggambarkan mereka.' : `${lewat} orang gajinya di bawah mean.`}`, lewat === 6 ? 'ok' : ''); lapor(isi, {sama: m === q, lewat: lewat === 6}); };
    segar();
  });
  misi('gaji', {sama: k => k.sama, lewat: k => k.lewat});

  /* ---------- 4. mean tetap 50, sebarannya diatur ---------- */
  buat('rentang', isi => {
    const POLA = [-2, -1, 0, 0, 1, 2], TETAP = [44, 47, 50, 50, 53, 56], X = v => 30 + v * 3, s = bidang(isi, 196, 'Dua kelompok nilai dengan mean yang sama, kelompok B bisa dilebarkan'), k = kendali(isi), g = geser(k, 'Sebaran kelompok B', [0, 24, 1, 12], v => v, () => segar()), kata = kabar(isi);
    const baris = (d, y, w, n) => { const a = Math.min(...d), b = Math.max(...d), t = {}; return teks(14, y + 5, n, `style="fill:${w};font-weight:800;font-size:16px"`) + `<path d="M${X(0)} ${y}H${X(100)}" stroke="var(--line-2)" stroke-width="2"/>` + d.map(v => { const m = t[v] = (t[v] || 0) + 1; return `<circle cx="${X(v)}" cy="${y - 13 * (m - 1)}" r="6.4" fill="${w}" stroke="var(--surface)" stroke-width="1.4"/>`; }).join('') + `<path d="M${X(a)} ${y + 18}H${X(b)}M${X(a)} ${y + 13}v10M${X(b)} ${y + 13}v10" stroke="${w}" stroke-width="2.4"/>` + teks(X(50) + 8, y + 37, `jangkauan ${b - a}`, `style="fill:${w};text-anchor:start"`); };
    const segar = () => { const d = POLA.map(p => 50 + p * g.v), r = Math.max(...d) - Math.min(...d); let o = `<path d="M${X(50)} 8V160" stroke="var(--w-r)" stroke-width="2" stroke-dasharray="5 4"/>` + teks(X(50) + 8, 18, 'mean 50', 'style="fill:var(--w-r);text-anchor:start;font-weight:800"') + baris(TETAP, 46, 'var(--w-d)', 'A') + baris(d, 124, 'var(--w-j)', 'B'); for(let v = 0; v <= 100; v += 25) o += teks(X(v), 186, v, 'style="font-size:13px;fill:var(--muted)"');
      s.innerHTML = o; kata(`B: ${d.join(', ')}. Mean-nya tetap 50, jangkauannya ${Math.max(...d)} − ${Math.min(...d)} = <b>${r}</b>. ${r === 0 ? 'Semua nilainya sama, jadi tidak menyebar.' : r === 12 ? 'Sebarannya sama dengan A.' : r > 12 ? 'Lebih menyebar dari A.' : 'Lebih rapat dari A.'}`, r === 0 || r === 12 ? 'ok' : ''); lapor(isi, {r}); };
    segar();
  });
  misi('rentang', {sama: k => k.r === 12, nol: k => k.r === 0, lebar: k => k.r === 80});

  /* ---------- 5. tiga potongan yang membagi data menjadi empat ---------- */
  buat('potong', isi => {
    const DATA = [[2, 5, 6, 8, 11, 12, 15, 19], [3, 4, 8, 9, 13, 16, 20]]; let p = 0, beku = false;
    const tandai = segmen(isi, 'Pilih data', ['8 data', '7 data'], i => { p = i; beku = true; [.5, 1.5, 2.5].forEach((v, j) => { G[j].v = v; }); beku = false; segar(); }), s = bidang(isi, 128, 'Data terurut dalam kotak, dengan tiga potongan'); s.style.marginTop = '12px'; const k = kendali(isi), W = ['var(--w-d)', 'var(--w-r)', 'var(--w-j)'], G = ['Q1', 'Q2', 'Q3'].map((n, i) => geser(k, `Letak ${n}`, [0, 7, .5, i + .5], v => Number.isInteger(v) ? `data ke-${v + 1}` : `antara ke-${v + .5} dan ${v + 1.5}`, () => segar())), kata = kabar(isi);
    const segar = () => { if(beku) return; const d = DATA[p], n = d.length, h = n / 2, bawah = Math.floor(h), L = 42, x0 = 180 - n * L / 2, C = i => x0 + (i + .5) * L, benar = [(bawah - 1) / 2, (n - 1) / 2, n - 1 - (bawah - 1) / 2], v = G.map(g => Math.min(n - 1, g.v)), nilai = i => Number.isInteger(i) ? d[i] : (d[i - .5] + d[i + .5]) / 2, tepat = v.map((x, i) => x === benar[i]);
      s.innerHTML = d.map((x, i) => `<rect x="${C(i) - 19}" y="52" width="38" height="40" rx="9" fill="var(--surface-2)" stroke="var(--line-2)" stroke-width="1.5"/>` + teks(C(i), 78, x, 'style="font-size:17px;font-weight:800"')).join('') + v.map((x, i) => `<path d="M${C(x)} ${i === 1 ? 32 : 36}V${Number.isInteger(x) ? 50 : 100}" stroke="${W[i]}" stroke-width="3.4" stroke-linecap="round"/>` + (Number.isInteger(x) ? `<rect x="${C(x) - 19}" y="52" width="38" height="40" rx="9" fill="none" stroke="${W[i]}" stroke-width="3"/>` : '') + teks(C(x), i === 1 ? 24 : 28, 'Q' + (i + 1), `style="fill:${W[i]};font-weight:800;font-size:15px"`)).join('');
      kata(tepat.every(Boolean) ? `<b>Tepat.</b> Q1 = ${angka(nilai(v[0]))}, Q2 = ${angka(nilai(v[1]))}, Q3 = ${angka(nilai(v[2]))}. Jangkauan antarkuartilnya ${angka(nilai(v[2]))} − ${angka(nilai(v[0]))} = ${angka(nilai(v[2]) - nilai(v[0]))}.` : !tepat[1] ? 'Mulai dari Q2. Banyak data di kiri dan kanannya harus sama.' : !tepat[0] ? 'Q2 sudah tepat. Sekarang potong separuh kiri menjadi dua sama banyak.' : 'Q1 dan Q2 sudah tepat. Potong separuh kanan menjadi dua sama banyak.', tepat.every(Boolean) ? 'ok' : ''); lapor(isi, {p, ok: tepat.every(Boolean)}); };
    tandai(0); segar();
  });
  misi('potong', {genap: k => k.p === 0 && k.ok, ganjil: k => k.p === 1 && k.ok});

  /* ---------- 7. dua pemain, mean sama; berapa kali mencapai target ---------- */
  buat('laga', isi => {
    const A = [8, 10, 9, 11, 12, 10], C = [2, 13, 10, 5, 20, 10], X = i => 58 + i * 52, s = bidang(isi, 226, 'Poin dua pemain dalam enam pertandingan'), k = kendali(isi), g = geser(k, 'Target poin', [1, 20, 1, 10], v => v, () => segar()), kata = kabar(isi);
    const baris = (d, y, w, n, t) => teks(20, y - 28, n, `style="fill:${w};font-size:20px;font-weight:800"`) + d.map((v, i) => { const u = 12 + v * 1.25, ya = v >= t; return potong('basket', 60, 60, 0, 0, 60, 60, X(i) - u / 2 + 6, y - 28 - u / 2, u, ya ? '' : 'opacity=".28"') + teks(X(i) + 6, y + 10, v, `style="font-size:16px;font-weight:800;${ya ? '' : 'fill:var(--muted)'}"`); }).join('');
    const segar = () => { const t = g.v, a = A.filter(v => v >= t).length, c = C.filter(v => v >= t).length;
      s.innerHTML = baris(A, 82, 'var(--w-d)', 'P', t) + `<path d="M10 108H350" stroke="var(--line-2)" stroke-width="1.6"/>` + baris(C, 184, 'var(--w-j)', 'Q', t) + teks(180, 218, 'Mean P = mean Q = 10', 'style="fill:var(--muted);font-size:14px"');
      kata(`Poin paling sedikit ${t}: <b>P ${a} kali</b>, <b>Q ${c} kali</b>. ${a === 6 && c < 6 ? 'P selalu mencapainya, sedangkan Q tidak.' : a === 0 && c ? 'Hanya Q yang pernah mencapainya.' : a === c ? 'Pada target ini keduanya sama.' : `${a > c ? 'P' : 'Q'} lebih sering mencapainya.`}`, (a === 6 && c < 6) || (a === 0 && c) ? 'ok' : ''); lapor(isi, {aman: a === 6 && c < 6, nekat: a === 0 && c > 0}); };
    segar();
  });
  misi('laga', {aman: k => k.aman, nekat: k => k.nekat});
})();
