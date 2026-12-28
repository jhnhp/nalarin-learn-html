/* node potret.js <tugas.json> : menjalankan daftar tugas di satu Edge tanpa jendela, beberapa tab sekaligus.
   tugas: [{url, png, w, h, tema, hp, skala, penuh, tunggu (ms), siap (ungkapan JS), js (dijalankan lalu hasilnya dicetak), klip:[x,y,w,h]}] */
const {spawn} = require('child_process'), fs = require('fs'), os = require('os'), path = require('path');
const tugas = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')), SEREMPAK = +(process.argv[3] || 6);
const port = 9500 + Math.floor(Math.random() * 400), profil = fs.mkdtempSync(path.join(os.tmpdir(), 'potret-'));
// peramban berbasis Chromium yang ada di komputer ini; atau tentukan sendiri lewat variabel PERAMBAN
const PERAMBAN = process.env.PERAMBAN || ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Google/Chrome/Application/chrome.exe', '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find(f => fs.existsSync(f));
if(!PERAMBAN){ console.log('Peramban tidak ditemukan. Isi variabel PERAMBAN dengan letak Edge, Chrome, atau Chromium.'); process.exit(1); }
const TANPA_GPU = process.env.TANPA_GPU || process.platform === 'linux';   // WebGL digambar oleh CPU
const edge = spawn(PERAMBAN, ['--headless=new', '--no-first-run', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', ...(process.platform === 'linux' ? ['--no-sandbox'] : []), ...(TANPA_GPU ? ['--use-angle=swiftshader'] : process.platform === 'win32' ? ['--use-angle=d3d11'] : []), '--allow-file-access-from-files=false', `--remote-debugging-port=${port}`, `--user-data-dir=${profil}`, '--window-size=1400,1000', 'about:blank'], {stdio: 'ignore'});
const tidur = ms => new Promise(r => setTimeout(r, ms));
async function buka(){
  const t = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, {method: 'PUT'})).json();
  const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise((r, x) => { ws.onopen = r; ws.onerror = x; });
  let n = 0; const tunggu = {}, catatan = [];
  ws.onmessage = e => { const d = JSON.parse(e.data);
    if(d.id && tunggu[d.id]){ tunggu[d.id](d.error ? {galat: d.error} : d.result); delete tunggu[d.id]; }
    else if(d.method === 'Runtime.exceptionThrown') catatan.push('GALAT ' + (d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text).slice(0, 400));
    else if(d.method === 'Runtime.consoleAPICalled' && /error|warning/.test(d.params.type)) catatan.push(d.params.type + ' ' + d.params.args.map(a => a.value ?? a.description ?? '').join(' ').slice(0, 300));
    else if(d.method === 'Network.loadingFailed' && !d.params.canceled) catatan.push('gagal muat ' + d.params.errorText + ' ' + (alamat[d.params.requestId] || ''));
    else if(d.method === 'Network.requestWillBeSent') alamat[d.params.requestId] = d.params.request.url.slice(0, 140);
    else if(d.method === 'Network.responseReceived' && d.params.response.status >= 400) catatan.push(d.params.response.status + ' ' + d.params.response.url.slice(0, 140));
  };
  const alamat = {};
  const kirim = (method, params = {}) => new Promise(r => { tunggu[++n] = r; ws.send(JSON.stringify({id: n, method, params})); });
  const js = x => kirim('Runtime.evaluate', {expression: x, awaitPromise: true, returnByValue: true, userGesture: true}).then(r => r.galat ? 'GALAT ' + JSON.stringify(r.galat) : r.exceptionDetails ? 'GALAT ' + (r.exceptionDetails.exception?.description || r.exceptionDetails.text).slice(0, 500) : r.result.value);
  await kirim('Page.enable'); await kirim('Runtime.enable'); await kirim('Network.enable'); await kirim('Page.bringToFront');
  return {kirim, js, catatan, tutup: () => kirim('Page.close')};
}
async function kerjakan(t){
  const mulai = Date.now(), T = await buka(), w = t.w || (t.hp ? 390 : 1280), h = t.h || (t.hp ? 800 : 900);
  await T.kirim('Emulation.setDeviceMetricsOverride', {width: w, height: h, deviceScaleFactor: t.dpr || 1, mobile: !!t.hp});
  if(t.hp) await T.kirim('Emulation.setTouchEmulationEnabled', {enabled: true});
  if(t.tema) await T.kirim('Page.addScriptToEvaluateOnNewDocument', {source: `{const ambil=Storage.prototype.getItem;Storage.prototype.getItem=function(k){return k==='nalarin:theme'?'${t.tema}':ambil.call(this,k)}}`});   // tab lain memakai tema lain, jadi tidak disimpan
  if(t.awal) await T.kirim('Page.addScriptToEvaluateOnNewDocument', {source: t.awal});
  await T.kirim('Page.navigate', {url: t.url});
  for(let i = 0; i < 100; i++){ await tidur(100); if(await T.js('document.readyState') === 'complete') break; }
  await T.js('document.fonts.ready.then(() => 1)');
  if(t.siap) for(let i = 0; i < 200 && !(await T.js(`!!(${t.siap})`) === true); i++) await tidur(100);
  await tidur(t.tunggu ?? 300);
  const o = [];
  if(t.js) o.push(await T.js(t.js));
  if(t.js2){ await tidur(t.jeda ?? 300); o.push(await T.js(t.js2)); }
  if(t.png){
    await tidur(t.sebelum ?? 100);
    const ukuran = await T.js('[document.documentElement.scrollWidth, document.documentElement.scrollHeight]');
    const klip = t.klip || (t.penuh ? [0, 0, w, Math.min(ukuran[1], t.maks || 16000)] : [0, 0, w, h]);
    const jpg = /\.jpe?g$/.test(t.png);
    const r = await T.kirim('Page.captureScreenshot', {format: jpg ? 'jpeg' : 'png', ...(jpg ? {quality: t.mutu || 88} : {}), captureBeyondViewport: !!(t.penuh || t.klip), clip: {x: klip[0], y: klip[1], width: klip[2], height: klip[3], scale: t.skala || 1}});
    if(r.data) fs.writeFileSync(t.png, Buffer.from(r.data, 'base64')); else o.push('potret gagal ' + JSON.stringify(r).slice(0, 200));
    if(ukuran[0] > w + 1) o.push(`MELEBAR ${ukuran[0]} > ${w}`);
  }
  const c = [...new Set(T.catatan)].slice(0, 12);
  console.log(`# ${t.nama || path.basename(t.png || t.url)} (${((Date.now() - mulai) / 1000).toFixed(1)} dtk)` + (c.length ? '\n  ' + c.join('\n  ') : '') + o.filter(x => x !== undefined).map(x => '\n  ' + (typeof x === 'string' ? x : JSON.stringify(x))).join(''));
  await Promise.race([T.tutup(), tidur(500)]);
}
(async () => {
  for(let i = 0; i < 60; i++){ await tidur(200); try{ await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; }catch(e){} }
  const antre = [...tugas];
  await Promise.all(Array.from({length: Math.min(SEREMPAK, antre.length)}, async () => { while(antre.length){ const t = antre.shift(); try{ await Promise.race([kerjakan(t), tidur(t.batas || 60000).then(() => { throw new Error('lewat batas waktu'); })]); }catch(e){ console.log('# ' + (t.nama || t.url) + ' GAGAL ' + e.message); } } }));
  edge.kill(); await tidur(700); try{ fs.rmSync(profil, {recursive: true, force: true}); }catch(e){} process.exit(0);
})();
