#!/usr/bin/env python3
"""Build game-html.ts: inline mGBA WASM core + Minicraft ROM into one HTML."""
import base64, json
from pathlib import Path

HERE = Path(__file__).parent

core_js = (HERE / "core2" / "gbajs2.bundle.js").read_text()
bios_b64 = base64.b64encode((HERE / "core" / "bios.bin").read_bytes()).decode()
rom_b64 = base64.b64encode((HERE / "minicraft.gba").read_bytes()).decode()

HTML = r"""<!DOCTYPE html>
<html lang="zh"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">
<title>SngxGBA</title>
<style>
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
body{margin:0;background:linear-gradient(180deg,#101736,#1b2450 55%,#141b3d);color:#fff;
 font-family:-apple-system,system-ui,sans-serif;min-height:100vh;padding:calc(64px + env(safe-area-inset-top)) 12px calc(14px + env(safe-area-inset-bottom));
 user-select:none;-webkit-user-select:none;touch-action:none}
h1{font-size:20px;text-align:center;margin:4px 0 10px;letter-spacing:1px}
h1 span{color:#5b8cff}
.screen{background:#000;border:6px solid #232a4d;border-radius:14px;overflow:hidden;max-width:520px;margin:0 auto}
canvas{display:block;width:100%;aspect-ratio:3/2;image-rendering:pixelated;background:#000}
.chips{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:12px auto 4px;max-width:520px}
.chip{border:2px solid #46508a;background:#232a4d;color:#dbe4ff;border-radius:999px;padding:8px 14px;font-size:14px}
.chip.on{background:#e94560;border-color:#e94560;color:#fff;font-weight:700}
.pad{display:flex;justify-content:space-between;align-items:center;max-width:520px;margin:14px auto 0;padding:0 2px}
.dpad{display:grid;grid-template-columns:repeat(3,58px);grid-template-rows:repeat(3,58px)}
.dpad button,.ab button,.sys button,.lr button{border:0;color:#fff;background:#2c3560;border-radius:16px;font-size:20px}
.dpad button:active,.ab button:active,.sys button:active,.lr button:active{background:#46508a}
.ab{position:relative;width:170px;height:150px}
.ab button{position:absolute;width:72px;height:72px;border-radius:50%;font-weight:800;font-size:24px}
#B{left:0;bottom:0;background:#7a5af8}#A{right:0;top:0;background:#e94560}
.lr{display:flex;justify-content:space-between;max-width:520px;margin:10px auto 0;padding:0 2px}
.lr button{width:110px;height:44px;font-weight:800}
.sys{display:flex;gap:10px;justify-content:center;margin-top:14px}
.sys button{padding:12px 22px;font-size:14px;font-weight:700;border-radius:999px}
#err{color:#ffb3c0;text-align:center;font-size:13px;min-height:18px;margin-top:8px;white-space:pre-wrap}
footer{text-align:center;color:#93a3d9;font-size:12px;margin-top:12px;line-height:1.7}
</style></head><body>
<h1>GBA <span>SngxGBA v0.3.5</span></h1>
<div class="screen"><canvas id="canvas" width="240" height="160"></canvas></div>
<div class="chips">
  <button class="chip on" id="builtin">Minicraft（内置）</button>
  <button class="chip" id="loadBtn">载入自己的游戏 (.gba/.zip)</button>
  <input type="file" id="file" style="display:none">
</div>
<div class="lr"><button data-k="L">L</button><button data-k="R">R</button></div>
<div class="pad">
  <div class="dpad">
    <span></span><button data-k="Up">▲</button><span></span>
    <button data-k="Left">◀</button><span></span><button data-k="Right">▶</button>
    <span></span><button data-k="Down">▼</button><span></span>
  </div>
  <div class="ab"><button id="B" data-k="B">B</button><button id="A" data-k="A">A</button></div>
</div>
<div class="sys">
  <button data-k="Select">SELECT</button>
  <button data-k="Start">START</button>
  <button id="reset">复位</button>
</div>
<div id="err">启动中…</div>
<footer>少年歌行 · gbajs2 模拟器+ 开源自制游戏<br>Minicraft for GBA © Vulcalien（GPL-3.0）</footer>
<script>__CORE_JS__</script>
<script>
var SAVE = __YUEHUA_SAVE_JSON__;
try { localStorage.setItem('__probe','1'); localStorage.removeItem('__probe'); }
catch(e){ var mem={}; Object.defineProperty(window,'localStorage',{value:{
  getItem:function(k){return k in mem?mem[k]:null}, setItem:function(k,v){mem[k]=String(v)},
  removeItem:function(k){delete mem[k]}, clear:function(){mem={}}, key:function(i){return Object.keys(mem)[i]||null},
  get length(){return Object.keys(mem).length}}}); }
window.__EXPORT_SAVE__ = function(){ return JSON.stringify({}); };
function b64bytes(b64){ var bin=atob(b64), u=new Uint8Array(bin.length);
  for(var i=0;i<bin.length;i++) u[i]=bin.charCodeAt(i); return u; }
var errEl=document.getElementById('err');
window.addEventListener('error',function(e){ errEl.textContent='错误: '+(e.message||e.error); });
var gba=null, currentRom=null, currentName='minicraft.gba';
var audioBoundCtx=null, audioRetries=0, audioRetryTimer=null;
var KEYBIT={A:0,B:1,Select:2,Start:3,Right:4,Left:5,Up:6,Down:7,R:8,L:9};
function startRom(bytes,name){
  currentRom=bytes; currentName=name;
  try{
    if(gba) gba.pause();
    gba=new GameBoyAdvance();
    gba.keypad.eatInput=true;
    gba.setCanvas(document.getElementById('canvas'));
    gba.setBios(b64bytes("__BIOS_B64__").buffer);
    var ok=gba.setRom(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength));
    if(!ok){ errEl.textContent='载入失败：不是有效的 GBA 游戏文件'; return; }
    gba.runStable();
    unlockAudio(false); // 尽早绑定状态监听，打断发生时能自动恢复
    errEl.textContent='已载入 '+name;
  }catch(e){ errEl.textContent='载入失败: '+e.message; }
}
try{ startRom(b64bytes("__ROM_B64__"),'minicraft.gba'); }
catch(e){ errEl.textContent='核心启动失败: '+e.message; }
document.getElementById('builtin').onclick=function(){ startRom(b64bytes("__ROM_B64__"),'minicraft.gba'); };
document.getElementById('reset').onclick=function(){ if(currentRom) startRom(currentRom,currentName); };
function extractRom(bytes){
  if(!(bytes[0]===0x50&&bytes[1]===0x4b)) return Promise.resolve(bytes);
  var dv=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength), eocd=-1;
  for(var i=bytes.length-22;i>=0;i--){ if(dv.getUint32(i,true)===0x06054b50){eocd=i;break;} }
  if(eocd<0) return Promise.reject(new Error('zip 损坏'));
  var count=dv.getUint16(eocd+10,true), off=dv.getUint32(eocd+16,true), entries=[];
  for(var n=0;n<count;n++){
    var nl=dv.getUint16(off+28,true), xl=dv.getUint16(off+30,true), cl=dv.getUint16(off+32,true);
    var name=new TextDecoder().decode(bytes.subarray(off+46,off+46+nl));
    entries.push({name:name,method:dv.getUint16(off+10,true),
      csize:dv.getUint32(off+20,true),lho:dv.getUint32(off+42,true)});
    off+=46+nl+xl+cl;
  }
  var ent=entries.filter(function(e){return /\.gba$/i.test(e.name);})[0]||entries[0];
  if(!ent) return Promise.reject(new Error('zip 里没有游戏文件'));
  var nl2=dv.getUint16(ent.lho+26,true), xl2=dv.getUint16(ent.lho+28,true);
  var start=ent.lho+30+nl2+xl2, comp=bytes.subarray(start,start+ent.csize);
  if(ent.method===0) return Promise.resolve(comp);
  var ds=new DecompressionStream('deflate-raw');
  return new Response(new Blob([comp]).stream().pipeThrough(ds)).arrayBuffer()
    .then(function(ab){ return new Uint8Array(ab); });
}
var fileInput=document.getElementById('file');
document.getElementById('loadBtn').onclick=function(){ fileInput.click(); };
fileInput.onchange=function(){
  var f=fileInput.files[0]; if(!f) return;
  var reader=new FileReader();
  reader.onload=function(){
    extractRom(new Uint8Array(reader.result)).then(function(bytes){
      startRom(bytes,f.name.replace(/\.zip$/i,'.gba'));
      document.getElementById('builtin').classList.remove('on');
    }).catch(function(e){ errEl.textContent='载入失败: '+e.message; });
  };
  reader.readAsArrayBuffer(f);
};
function showAudioState(ctx){ errEl.textContent='音频状态: '+ctx.state; }
function unlockAudio(fromGesture){ try{
  if(!(gba&&gba.audio&&gba.audio.context)) return;
  var ctx=gba.audio.context;
  if(fromGesture) audioRetries=0;
  if(audioBoundCtx!==ctx){
    audioBoundCtx=ctx; audioRetries=0;
    ctx.onstatechange=function(){
      showAudioState(ctx);
      if(ctx.state==='running'){ audioRetries=0; return; }
      // iOS 来电等打断会把上下文置为 interrupted（不只是 suspended）：
      // 状态一变就自动重试恢复，不必等用户再点按键；限次重试防死循环，
      // 回到前台/任意点按会重置次数再试。
      if(audioRetryTimer||audioRetries>=5) return;
      audioRetryTimer=setTimeout(function(){
        audioRetryTimer=null; audioRetries++; unlockAudio(false);
      },300);
    };
  }
  if(ctx.state!=='running'){
    var pr=ctx.resume();
    if(pr&&pr.then) pr.then(function(){ showAudioState(ctx); }).catch(function(){ showAudioState(ctx); });
    // 核心只在游戏开启声音那一刻接输出，启动时没接上之后不会补接；
    // 只在未运行（刚解锁/刚从打断恢复）时重连，正常游玩点按不再反复断连防爆音。
    try{ gba.audio.jsAudio.disconnect(ctx.destination); }catch(e){}
    try{ gba.audio.jsAudio.connect(ctx.destination); }catch(e){}
  }
  showAudioState(ctx);
}catch(e){} }
window.addEventListener('pointerdown',function(){ unlockAudio(true); });
window.addEventListener('touchstart',function(){ unlockAudio(true); });
document.addEventListener('visibilitychange',function(){ if(!document.hidden) unlockAudio(true); });
window.addEventListener('pageshow',function(){ unlockAudio(true); });
window.addEventListener('focus',function(){ unlockAudio(true); });
document.querySelectorAll('[data-k]').forEach(function(btn){
  var bit=1<<KEYBIT[btn.getAttribute('data-k')];
  function down(e){ e.preventDefault();
    if(e.pointerId!==undefined&&btn.setPointerCapture) try{btn.setPointerCapture(e.pointerId);}catch(_){}
    if(gba) gba.keypad.keyboardDown&=~bit; }
  function up(e){ e.preventDefault(); if(gba) gba.keypad.keyboardDown|=bit; }
  btn.addEventListener('pointerdown',down);
  btn.addEventListener('pointerup',up);
  btn.addEventListener('pointercancel',up);
});
</script></body></html>
"""

html = (HTML.replace("__CORE_JS__", core_js)
            .replace("__BIOS_B64__", bios_b64)
            .replace("__ROM_B64__", rom_b64))

out = "export const GAME_HTML = " + json.dumps(html) + "\n"
(HERE / "game-html.ts").write_text(out)
print("html bytes", len(html))
