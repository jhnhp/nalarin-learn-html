/* Kerangka bersama keempat simulasi 3D: panggung, kamera, label, kendali, dan pesan bila gagal dimuat.
   Three.js diambil dari jsDelivr saat halaman dibuka. Pakai: Sim(async S => { … }). */
(() => {
  const $1 = s => document.querySelector(s), panggung = $1('#panggung'), wadah = $1('#kendali'), catatan = $1('#catatan');
  const tenang = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const el = html => { const t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstElementChild; };

  window.Sim = async buat => {
    const muat = $1('.muat');
    try{
      const T = await import('three'), [{OrbitControls}, {RoomEnvironment}, {RoundedBoxGeometry}] = await Promise.all([import('three/addons/controls/OrbitControls.js'), import('three/addons/environments/RoomEnvironment.js'), import('three/addons/geometries/RoundedBoxGeometry.js')]);
      const kv = document.createElement('canvas'); kv.tabIndex = 0; kv.setAttribute('role', 'img'); panggung.prepend(kv);
      const R = new T.WebGLRenderer({canvas: kv, antialias: true, powerPreference: 'high-performance'});
      R.setPixelRatio(Math.min(devicePixelRatio, 2)); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFShadowMap; R.toneMapping = T.NeutralToneMapping; R.toneMappingExposure = 1;
      const dunia = new T.Scene(), kamera = new T.PerspectiveCamera(35, 1, .02, 900), kontrol = new OrbitControls(kamera, kv);
      Object.assign(kontrol, {enableDamping: !tenang, dampingFactor: .09, enablePan: false, rotateSpeed: .75});
      const lingkungan = new T.PMREMGenerator(R).fromScene(new RoomEnvironment(), .04).texture; dunia.environment = lingkungan;

      /* ---------- menggambar hanya bila ada yang berubah ---------- */
      let perlu = false, id = 0, lalu = 0; const gerak = new Set(), sesudah = [], label = [], ubahUkuran = [];
      const minta = () => { perlu = true; if(!id) id = requestAnimationFrame(putar); };
      function putar(t){
        id = 0; const dt = Math.min(.05, (t - lalu) / 1000 || .016); lalu = t; perlu = false;
        gerak.forEach(f => { if(f(dt, t) === false) gerak.delete(f); });
        if(kontrol.enabled) kontrol.update(dt);
        gambar(); if((gerak.size || perlu) && !id && !document.hidden) id = requestAnimationFrame(putar);
      }
      const p = new T.Vector3();
      function gambar(){
        const w = panggung.clientWidth, h = panggung.clientHeight; if(!w || !h) return;
        R.setViewport(0, 0, w, h); R.setScissorTest(false); R.autoClear = true; R.render(dunia, kamera); sesudah.forEach(f => f(w, h));
        for(const l of label){
          if(!l.tampil){ l.el.hidden = true; continue; }
          p.copy(typeof l.di === 'function' ? l.di() : l.di).project(kamera); const luar = p.z > 1 || Math.abs(p.x) > 1.15 || Math.abs(p.y) > 1.15; l.el.hidden = luar; if(luar) continue;
          const lw = l.el.offsetWidth / 2 + 6, lh = l.el.offsetHeight / 2 + 6, x = (p.x + 1) / 2 * w + (l.dx || 0), y = (1 - p.y) / 2 * h + (l.dy || 0);
          l.el.style.transform = `translate(-50%,-50%) translate(${Math.min(w - lw, Math.max(lw, x)).toFixed(1)}px,${Math.min(h - lh, Math.max(lh, y)).toFixed(1)}px)`;
        }
      }
      kontrol.addEventListener('change', minta); document.addEventListener('visibilitychange', () => { if(!document.hidden){ lalu = performance.now(); minta(); } });
      new ResizeObserver(() => { const w = panggung.clientWidth, h = panggung.clientHeight; if(!w || !h) return; R.setSize(w, h, false); kamera.aspect = w / h; ubahUkuran.forEach(f => f(w, h)); kamera.updateProjectionMatrix(); gambar(); }).observe(panggung);

      /* ---------- kamera: terbang, tombol panah, petunjuk memutar ---------- */
      let terbangKini = null;
      const halus = q => q * q * (3 - 2 * q);
      const tween = (ms, fn, lalu) => { if(tenang || ms <= 0){ fn(1); lalu && lalu(); minta(); return () => {}; } let q = 0; const f = dt => { q = Math.min(1, q + dt * 1000 / ms); fn(halus(q)); if(q === 1){ lalu && lalu(); return false; } }; gerak.add(f); minta(); return () => gerak.delete(f); };
      const terbang = (pos, sasar, ms = 1100) => { if(terbangKini) terbangKini(); const a = kamera.position.clone(), b = kontrol.target.clone(), c = new T.Vector3(...pos), d = new T.Vector3(...sasar), batas = [kontrol.minDistance, kontrol.maxDistance]; kontrol.minDistance = 0; kontrol.maxDistance = Infinity;
        terbangKini = tween(ms, q => { kamera.position.lerpVectors(a, c, q); kontrol.target.lerpVectors(b, d, q); kontrol.update(); }, () => { [kontrol.minDistance, kontrol.maxDistance] = batas; terbangKini = null; }); };
      const petunjuk = el('<div class="petunjuk3d"></div>'); petunjuk.textContent = matchMedia('(pointer: coarse)').matches ? 'Geser untuk memutar, cubit untuk memperbesar' : 'Seret untuk memutar, gulir untuk memperbesar'; panggung.append(petunjuk);
      const hilang = () => { petunjuk.style.opacity = 0; }; kontrol.addEventListener('start', () => { hilang(); if(terbangKini){ terbangKini(); terbangKini = null; } });
      kv.addEventListener('keydown', e => { const k = {ArrowLeft: [-.12, 0], ArrowRight: [.12, 0], ArrowUp: [0, -.08], ArrowDown: [0, .08], '+': 'dekat', '=': 'dekat', '-': 'jauh'}[e.key]; if(!k) return; e.preventDefault(); hilang(); const s = new T.Spherical().setFromVector3(kamera.position.clone().sub(kontrol.target));
        if(typeof k === 'string') s.radius = Math.min(kontrol.maxDistance, Math.max(kontrol.minDistance, s.radius * (k === 'dekat' ? .9 : 1.1))); else { s.theta += k[0]; s.phi = Math.min(kontrol.maxPolarAngle, Math.max(Math.max(.05, kontrol.minPolarAngle), s.phi + k[1])); } kamera.position.copy(kontrol.target).add(new T.Vector3().setFromSpherical(s)); minta(); });

      /* ---------- kendali di panel ---------- */
      const S = {T, R, dunia, kamera, kontrol, lingkungan, panggung, kv, minta, gambar, gerak, sesudah, ubahUkuran, tween, terbang, halus, tenang, el, catatan, RoundedBoxGeometry,
        label(teks, di, o = {}){ if(Array.isArray(di)) di = new T.Vector3(...di); const e = el(`<${o.tekan ? 'button type="button"' : 'div'} class="label3d${o.tekan ? ' tekan' : ''}"></${o.tekan ? 'button' : 'div'}>`); e.textContent = teks; if(o.tekan) e.onclick = o.tekan; panggung.append(e); const l = {el: e, di, tampil: o.tampil ?? true, dx: o.dx, dy: o.dy, teks: t => { if(e.textContent !== t) e.textContent = t; }}; label.push(l); return l; },
        tambah(html, ke = wadah){ const e = typeof html === 'string' ? el(html) : html; ke.append(e); return e; },
        geser({nama, min, max, step = 1, nilai, tulis = v => v, ubah, ke}){ const l = S.tambah(`<div class="geser"><label><span></span><output></output><input type="range" min="${min}" max="${max}" step="${step}"></label></div>`, ke), i = l.querySelector('input'), o = l.querySelector('output'); l.querySelector('span').textContent = nama;
          const s = {el: l, i, get nilai(){ return +i.value; }, set(v, diam){ i.value = v; o.textContent = tulis(+i.value); if(!diam){ ubah(+i.value); minta(); } }}; i.oninput = () => s.set(i.value); s.set(nilai, true); return s; },
        segmen({nama, pilihan, nilai, ubah, ke}){ const b = S.tambah(`<div><p style="margin:0 0 7px;font-size:15px;font-weight:600"></p><div class="segmen" role="group"></div></div>`, ke), g = b.querySelector('.segmen'); b.firstElementChild.textContent = nama; g.setAttribute('aria-label', nama); const s = {el: b, nilai, set(v, diam){ s.nilai = v; [...g.children].forEach(x => x.setAttribute('aria-pressed', x.dataset.v === String(v))); if(!diam){ ubah(v); minta(); } }};
          pilihan.forEach(([v, t]) => { const x = el('<button type="button"></button>'); x.dataset.v = v; x.textContent = t; x.onclick = () => s.set(v); g.append(x); }); s.set(nilai, true); return s; },
        tombol(teks, fn, ke, kelas = 'btn sm'){ const b = S.tambah(`<button type="button" class="${kelas}"></button>`, ke); b.textContent = teks; b.onclick = () => { fn(b); minta(); }; return b; },
        centang({nama, nilai, ubah, ke}){ const l = S.tambah('<label style="display:flex;gap:10px;align-items:center;font-size:15px;font-weight:600;cursor:pointer"><input type="checkbox" style="width:20px;height:20px;accent-color:var(--t)"><span></span></label>', ke), i = l.querySelector('input'); l.lastElementChild.textContent = nama; i.checked = nilai; const s = {i, get nilai(){ return i.checked; }, set(v, diam){ i.checked = v; if(!diam){ ubah(v); minta(); } }}; i.onchange = () => { ubah(i.checked); minta(); }; return s; },
        /* ---------- bentuk dan bahan ---------- */
        jala(g, m, pos, o = {}){ const x = new T.Mesh(g, m); if(pos) x.position.set(...pos); x.castShadow = o.bayang ?? true; x.receiveShadow = o.terima ?? true; (o.ke || dunia).add(x); return x; },
        bubut(titik, seg = 64){ return new T.LatheGeometry(titik.map(([r, y]) => new T.Vector2(r, y)), seg); },
        kotak(w, h, d, r = .02, seg = 4){ return new RoundedBoxGeometry(w, h, d, seg, Math.min(r, w / 2.01, h / 2.01, d / 2.01)); },
        kaca(o = {}){ return new T.MeshPhysicalMaterial({color: 0xffffff, transparent: true, opacity: .16, roughness: .02, metalness: 0, clearcoat: 1, clearcoatRoughness: .02, specularIntensity: 1, envMapIntensity: 1.6, side: T.DoubleSide, depthWrite: false, ...o}); },
        kanvas(w, h, fn, warna = true){ const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); fn(x, w, h); const t = new T.CanvasTexture(c); t.anisotropy = 8; if(warna) t.colorSpace = T.SRGBColorSpace; t.lukis = f => { f(x, w, h); t.needsUpdate = true; }; return t; },
        // serat kayu: garis panjang bergelombang di atas warna dasar
        kayu(a = '#b07a48', b = '#6f4526', papan = 5, w = 1024, h = 1024){ let n = 7; const acak = () => (n = (n * 16807) % 2147483647) / 2147483647; return S.kanvas(w, h, x => { const t = h / papan; for(let k = 0; k < papan; k++){ x.save(); x.beginPath(); x.rect(0, k * t, w, t); x.clip(); x.fillStyle = a; x.fillRect(0, k * t, w, t); x.fillStyle = b; x.globalAlpha = .10 + .18 * acak(); x.fillRect(0, k * t, w, t);
          for(let i = 0; i < 150; i++){ const y = k * t + acak() * t, l = .3 + acak() * 2.4, f = acak() * 6.3, g = 2 + acak() * 9; x.globalAlpha = .05 + acak() * .20; x.strokeStyle = acak() < .75 ? b : '#e2b27c'; x.lineWidth = l; x.beginPath(); for(let q = 0; q <= w; q += 32) x.lineTo(q, y + Math.sin(q / w * 6.283 * (1 + (i % 3)) + f) * g); x.stroke(); }
          x.globalAlpha = .55; x.fillStyle = '#2f1b0e'; x.fillRect(0, (k + 1) * t - 2.5, w, 2.5); x.restore(); } }); },
        cahaya(pos, kuat, luas, warna = 0xfff1dd){ const l = new T.DirectionalLight(warna, kuat); l.position.set(...pos); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); Object.assign(l.shadow.camera, {left: -luas, right: luas, top: luas, bottom: -luas, near: .1, far: 200}); l.shadow.bias = -.0004; l.shadow.normalBias = .02; l.shadow.radius = 5; dunia.add(l, l.target); return l; },
      };
      S.ulang = fn => { $1('#ulang').onclick = () => { fn(); minta(); }; };
      window.simulasi = S; await buat(S); muat.remove(); R.compile(dunia, kamera); minta(); setTimeout(hilang, 9000); document.documentElement.dataset.siap = '1';
    }catch(e){
      console.error(e); muat.innerHTML = '<p>Simulasi 3D tidak bisa dimuat. Periksa sambungan internetmu, lalu muat ulang halaman ini.<br>Hasil percobaannya tetap bisa dibaca di pelajaran.</p>';
    }
  };
})();
