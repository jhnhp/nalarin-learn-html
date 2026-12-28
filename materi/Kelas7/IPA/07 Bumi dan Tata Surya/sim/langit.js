/* Benda langit yang dipakai bersama oleh simulasi rotasi, musim, bulan, dan gerhana.
   Di bola Bumi: kutub utara di sumbu y, bujur 0° di sumbu x, bujur timur ke arah z negatif. Jadi memutar rotation.y ke arah positif
   sama dengan memutar Bumi dari barat ke timur. Peta permukaan (Blue Marble), lampu kota (Black Marble 2016), dan peta Bulan (CGI Moon Kit) dari NASA; awannya buatan. */
export async function langit(S, {pakaiBulan = false} = {}){
  const {T, dunia} = S, RAD = Math.PI / 180, letak = f => new URL(f, import.meta.url).href;
  const muat = (f, warna) => new T.TextureLoader().loadAsync(letak(f)).then(t => { if(warna) t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; t.wrapS = T.RepeatWrapping; return t; });
  const [petaSiang, petaMalam, petaAwan, petaBulan, arahBulan] = await Promise.all([muat('bumi.webp', true), muat('malam.webp'), muat('awan.webp'), ...(pakaiBulan ? [muat('bulan.webp', true), muat('bulan-arah.webp')] : [])]);
  const acak = (() => { let a = 20260; return () => (a = a * 16807 % 2147483647) / 2147483647; })();
  dunia.environment = null; dunia.background = new T.Color(0x050919);

  const surya = {value: new T.Vector3(1, 0, 0)};   // arah dari Bumi ke Matahari
  const TITIK = 'varying vec2 u; varying vec3 n, p; void main(){ u = uv; n = mat3(modelMatrix) * normal; vec4 w = modelMatrix * vec4(position, 1.); p = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }', AKHIR = '\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}';

  // bayangan Bulan di permukaan Bumi. bayang: pusat Bulan dan jari-jari Bumi di layar; w = 0 berarti tidak ada
  const TEDUH = `uniform vec4 bayang; float teduhBulan(vec3 p){ if(bayang.w <= 0.) return 1.; vec3 q = p - bayang.xyz; float s = -dot(q, surya); return s < 0. ? 1. : mix(.03, 1., smoothstep(.025, .545, length(q + surya * s) / bayang.w)); }`;
  /* Bumi: sisi siang dari peta permukaan, sisi malam dari peta lampu kota */
  function bumi(r = 1, {awan = true, rinci = 128} = {}){
    const g = new T.Group(), bayang = {value: new T.Vector4(0, 0, 0, 0)}; g.bayang = bayang.value; const bola = new T.Mesh(new T.SphereGeometry(r, rinci, rinci * .75), new T.ShaderMaterial({uniforms: {siang: {value: petaSiang}, malam: {value: petaMalam}, awan: {value: petaAwan}, surya, bayang}, vertexShader: TITIK, fragmentShader: `uniform sampler2D siang, malam, awan; uniform vec3 surya; varying vec2 u; varying vec3 n, p;${TEDUH}
      void main(){ vec3 N = normalize(n), V = normalize(cameraPosition - p), d = texture2D(siang, u).rgb; float c = dot(N, surya), air = smoothstep(.015, .09, d.b - d.r), teduh = 1. - .35 * texture2D(awan, u - vec2(.003, .0)).a;
        vec3 w = d * (1.75 * smoothstep(-.06, 1., c) * teduh + .012) * mix(vec3(1.), vec3(1.15, .82, .62), smoothstep(.30, .02, abs(c)) * .6);
        w += air * pow(max(0., dot(N, normalize(surya + V))), 70.) * .45 * smoothstep(0., .2, c);
        w += texture2D(malam, u).r * vec3(1., .70, .36) * 1.5 * smoothstep(.04, -.14, c) + d * vec3(.018, .03, .07) * smoothstep(.1, -.2, c);
        gl_FragColor = vec4(w * teduhBulan(p), 1.);${AKHIR}`})); g.add(bola); g.bola = bola;
    if(awan){ const a = new T.Mesh(new T.SphereGeometry(r * 1.012, rinci * .75, rinci * .5), new T.ShaderMaterial({transparent: true, depthWrite: false, uniforms: {awan: {value: petaAwan}, surya, bayang}, vertexShader: TITIK, fragmentShader: `uniform sampler2D awan; uniform vec3 surya; varying vec2 u; varying vec3 n, p;${TEDUH}
      void main(){ float c = dot(normalize(n), surya), t = smoothstep(-.08, .9, c); gl_FragColor = vec4(mix(vec3(1., .74, .55), vec3(1.), smoothstep(0., .35, c)) * (t * 1.25 + .015) * teduhBulan(p), texture2D(awan, u).a * (.18 + .62 * smoothstep(-.15, .15, c)));${AKHIR}`})); g.add(a); g.awan = a; }
    const udara = new T.Mesh(new T.SphereGeometry(r * 1.075, 96, 64), new T.ShaderMaterial({transparent: true, depthWrite: false, side: T.BackSide, blending: T.AdditiveBlending, uniforms: {surya}, vertexShader: TITIK, fragmentShader: `uniform vec3 surya; varying vec2 u; varying vec3 n, p;
      void main(){ vec3 N = normalize(n), V = normalize(cameraPosition - p); float t = pow(max(0., .16 - dot(N, V) * .95), 3.); gl_FragColor = vec4(vec3(.32, .60, 1.) * t * 2.6 * smoothstep(-.35, .6, dot(N, surya)), 1.);${AKHIR}`})); g.add(udara); g.udara = udara;
    return g;
  }
  const titik = (lintang, bujur, r = 1) => new T.Vector3(r * Math.cos(lintang * RAD) * Math.cos(bujur * RAD), r * Math.sin(lintang * RAD), -r * Math.cos(lintang * RAD) * Math.sin(bujur * RAD));
  // pipa halus mengikuti permukaan bola, misalnya garis bujur atau khatulistiwa
  const jalur = (P, warna, tebal = .006, o = {}) => new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(P, !!o.tutup), P.length * 2, tebal, 8, !!o.tutup), new T.MeshBasicMaterial({color: warna, transparent: true, opacity: o.pekat ?? .95, toneMapped: false}));
  const garisBujur = (b, warna, tebal, r = 1.006) => jalur(Array.from({length: 49}, (_, i) => titik(-86 + 172 * i / 48, b, r)), warna, tebal), garisLintang = (l, warna, tebal, r = 1.006, o) => jalur(Array.from({length: 72}, (_, i) => titik(l, i * 5, r)), warna, tebal, {tutup: true, ...o});
  // penanda kota: bola kecil di ujung tiang pendek
  function paku(lintang, bujur, warna, u = 1){ const g = new T.Group(), arah = titik(lintang, bujur), m = new T.MeshBasicMaterial({color: warna, toneMapped: false}), t = new T.Mesh(new T.CylinderGeometry(.006 * u, .006 * u, .09 * u, 10), m), b = new T.Mesh(new T.SphereGeometry(.024 * u, 20, 14), m); t.position.y = .045 * u; b.position.y = .10 * u; g.add(t, b); g.position.copy(arah); g.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), arah); return g; }

  const bintang = (n = 1500, r = 140) => new T.Points(new T.BufferGeometry().setFromPoints(Array.from({length: n}, () => new T.Vector3().setFromSphericalCoords(r, Math.acos(2 * acak() - 1), 2 * Math.PI * acak()))), new T.PointsMaterial({color: 0xcfd8ff, size: 1.5, sizeAttenuation: false, transparent: true, opacity: .75}));
  const pendar = (r, w, o) => { const s = new T.Sprite(new T.SpriteMaterial({map: S.kanvas(256, 256, (x, q) => { const g = x.createRadialGradient(q / 2, q / 2, 0, q / 2, q / 2, q / 2); g.addColorStop(0, `rgba(${w},1)`); g.addColorStop(.42, `rgba(${w},.34)`); g.addColorStop(1, `rgba(${w},0)`); x.fillStyle = g; x.fillRect(0, 0, q, q); }), blending: T.AdditiveBlending, transparent: true, opacity: o, depthWrite: false})); s.scale.setScalar(r); return s; };
  // Matahari: bola terang dengan butiran di permukaannya dan pendar di sekelilingnya
  function matahari(r = 1){
    const g = new T.Group(), t = S.kanvas(1024, 512, (x, w, h) => { x.fillStyle = '#ffd873'; x.fillRect(0, 0, w, h); for(let i = 0; i < 2600; i++){ x.fillStyle = i % 2 ? 'rgba(255,246,205,.22)' : 'rgba(255,150,40,.16)'; const q = 4 + 13 * acak(); x.beginPath(); x.ellipse(acak() * w, acak() * h, q * 1.4, q, acak() * 3, 0, 7); x.fill(); } });
    g.add(new T.Mesh(new T.SphereGeometry(r, 64, 48), new T.MeshBasicMaterial({map: t, toneMapped: false})), pendar(r * 5, '255,190,90', .8)); return g;
  }
  // panah kuning tanda cahaya Matahari, sejajar arah datangnya
  function panahCahaya(P, arah, panjang = .9, tebal = .02){
    const g = new T.Group(), m = new T.MeshBasicMaterial({color: 0xffcf5c, toneMapped: false}), q = new T.Quaternion().setFromUnitVectors(new T.Vector3(0, 1, 0), arah.clone().normalize());
    P.forEach(p => { const a = new T.Group(), b = new T.Mesh(new T.CylinderGeometry(tebal, tebal, panjang * .76, 12), m), u = new T.Mesh(new T.ConeGeometry(tebal * 3.5, panjang * .26, 20), m); b.position.y = -panjang * .13; u.position.y = panjang * .37; a.add(b, u); a.position.copy(p); a.quaternion.copy(q); g.add(a); }); return g;
  }
  /* Bulan: peta warna dan arah permukaannya dari NASA. Terangnya hampir rata sampai ke tepi, seperti Bulan yang sebenarnya.
     bumi (pusat dan jari-jari) dan payung (jari-jari umbra dan penumbra di jarak Bulan) hanya dipakai saat gerhana. */
  function bulan(r = .27, {rinci = 96, redup = .02} = {}){
    const u = {peta: {value: petaBulan}, arah: {value: arahBulan}, surya, redup: {value: redup}, bumi: {value: new T.Vector4(0, 0, 0, 0)}, payung: {value: new T.Vector2(1, 1)}};
    const m = new T.Mesh(new T.SphereGeometry(r, rinci, rinci * .75), new T.ShaderMaterial({uniforms: u, vertexShader: 'varying vec2 u; varying vec3 l, p; varying mat3 M; void main(){ u = uv; l = normalize(position); M = mat3(modelMatrix); vec4 w = modelMatrix * vec4(position, 1.); p = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }', fragmentShader: `uniform sampler2D peta, arah; uniform vec3 surya; uniform float redup; uniform vec4 bumi; uniform vec2 payung; varying vec2 u; varying vec3 l, p; varying mat3 M;
      void main(){ vec3 N = normalize(l), E = normalize(vec3(N.z, 0., -N.x) + 1e-5), U = cross(N, E), a = texture2D(arah, u).xyz * 2. - 1., n = normalize(M * (a.x * E + a.y * U + a.z * N)), V = normalize(cameraPosition - p), d = texture2D(peta, u).rgb;
        float c = max(0., dot(n, surya)), rata = smoothstep(-.02, .06, dot(normalize(M * N), surya)), v = max(.12, dot(normalize(M * N), V)), t = mix(c * 1.25, 1.9 * c / (c + v), .62) * rata; vec3 w = d * (t * 1.12 + redup * vec3(.7, .85, 1.3));
        if(bumi.w > 0.){ vec3 q = p - bumi.xyz; float s = -dot(q, surya), x = length(q + surya * s), k = s > 0. ? smoothstep(payung.x, payung.y, x) : 1., g = s > 0. ? smoothstep(payung.x * 1.02, payung.x * .97, x) : 0.; w = d * t * mix(vec3(.02), vec3(1.12), k) + d * g * mix(vec3(1.5, .46, .20), vec3(.86, .22, .10), smoothstep(payung.x, 0., x)) * max(0., dot(normalize(M * N), surya)); }
        gl_FragColor = vec4(w, 1.);${AKHIR}`})); m.seting = u; return m;
  }

  return {surya, bumi, titik, jalur, garisBujur, garisLintang, paku, bintang, pendar, matahari, panahCahaya, bulan, acak, RAD};
}
