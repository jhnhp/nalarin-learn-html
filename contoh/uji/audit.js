// Pemeriksaan umum yang dijalankan di dalam halaman oleh cek.js. Hasilnya daftar masalah saja.
// .peta, .cerita, dan .saring memang digeser ke samping di HP; daerah ketuk .label3d diperbesar lewat ::after.
(() => {
  const o = [], W = innerWidth, q = s => [...document.querySelectorAll(s)];
  const nama = e => e.tagName.toLowerCase() + (e.className && e.className.baseVal === undefined ? '.' + String(e.className).trim().split(/\s+/).slice(0, 2).join('.') : '') + ' "' + (e.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 34) + '"';
  const tampak = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && !e.closest('.sr'); };
  if(document.documentElement.scrollWidth > W + 1) o.push('MELEBAR ' + document.documentElement.scrollWidth);
  q('main *').forEach(e => { if(!tampak(e)) return; const s = getComputedStyle(e); if(e.scrollWidth > e.clientWidth + 1 && /auto|scroll|hidden|clip/.test(s.overflowX) && e.clientWidth > 40 && !/^(INPUT|TEXTAREA)$/.test(e.tagName) && !e.matches('.peta,.cerita,.saring')) o.push(`geser ${e.scrollWidth}/${e.clientWidth} ${nama(e)}`); });
  q('img').forEach(i => { if(i.complete && !i.naturalWidth) o.push('gambar rusak ' + i.src); if(!i.hasAttribute('alt')) o.push('tanpa alt ' + i.src); });
  const id = {}; q('[id]').forEach(e => { id[e.id] = (id[e.id] || 0) + 1; }); Object.entries(id).filter(x => x[1] > 1).forEach(x => o.push('id ganda ' + x[0]));
  q('button,a[href],[role=button]').forEach(e => { if(tampak(e) && !(e.textContent.trim() || e.getAttribute('aria-label') || e.title)) o.push('tanpa nama ' + e.outerHTML.slice(0, 90)); });
  q('main button:not(.label3d)').forEach(e => { if(!tampak(e)) return; const r = e.getBoundingClientRect(); if(r.height < 30 || r.width < 30) o.push(`tombol kecil ${Math.round(r.width)}x${Math.round(r.height)} ${nama(e)}`); });
  // kontras teks terhadap latar di belakangnya
  const urai = c => { let m = c.match(/^rgba?\(([^)]+)\)/); if(m){ const v = m[1].split(/[ ,/]+/).map(Number); return [v[0], v[1], v[2], v[3] ?? 1]; } m = c.match(/^color\(srgb ([^)]+)\)/); if(m){ const v = m[1].split(/[ /]+/).map(Number); return [v[0] * 255, v[1] * 255, v[2] * 255, v[3] ?? 1]; } return null; };
  const tumpuk = (a, b) => [0, 1, 2].map(i => a[i] * a[3] + b[i] * (1 - a[3])).concat(1), lum = c => { const f = c.slice(0, 3).map(v => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * f[0] + .7152 * f[1] + .0722 * f[2]; };
  const latar = e => { const l = []; for(let x = e; x; x = x.parentElement){ const s = getComputedStyle(x), c = urai(s.backgroundColor); if(s.backgroundImage !== 'none' && !/^linear-gradient\((to|rgb|color|\d)/.test(s.backgroundImage)) return null; if(s.backgroundImage !== 'none') return null; if(c && c[3] > 0){ l.push(c); if(c[3] >= .999) break; } } let d = [255, 255, 255, 1]; for(const c of l.reverse()) d = tumpuk(c, d); return d; };
  const lihat = new Set();
  q('body *').forEach(e => { if(e.closest('svg') || e.closest('.katex-mathml') || !tampak(e) || ![...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return; let op = 1; for(let x = e; x; x = x.parentElement) op *= +getComputedStyle(x).opacity; if(op < .99) return;
    const s = getComputedStyle(e), c = urai(s.color), b = latar(e); if(!c || !b) return; const f = tumpuk(c, b), a = lum(f), d = lum(b), k = (Math.max(a, d) + .05) / (Math.min(a, d) + .05), besar = parseFloat(s.fontSize) >= 24 || parseFloat(s.fontSize) >= 18.6 && +s.fontWeight >= 700;
    if(k < (besar ? 3 : 4.5)){ const n = `kontras ${k.toFixed(2)} ${s.fontSize} ${nama(e)}`, kunci = e.className + s.color; if(!lihat.has(kunci)){ lihat.add(kunci); o.push(n); } }
    if(parseFloat(s.fontSize) < 12 && !e.closest('.katex')) { const kk = 'k' + e.className; if(!lihat.has(kk)){ lihat.add(kk); o.push(`huruf ${s.fontSize} ${nama(e)}`); } } });
  // tulisan di SVG: ukuran jadinya di layar
  q('main svg text').forEach(t => { if(!tampak(t)) return; const m = t.getScreenCTM(), u = parseFloat(getComputedStyle(t).fontSize) * Math.hypot(m.a, m.b); if(u < 11){ const kk = 's' + Math.round(u); if(!lihat.has(kk)){ lihat.add(kk); o.push(`huruf svg ${u.toFixed(1)}px "${t.textContent.slice(0, 24)}"`); } } });
  return o.length ? o : 'bersih';
})()
