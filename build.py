import base64, json
from pathlib import Path
HERE=Path(__file__).parent
wasm=base64.b64encode((HERE/'SkyEmu-zh.wasm').read_bytes()).decode()
rom=base64.b64encode((HERE/'minicraft.gba').read_bytes()).decode()
js=(HERE/'SkyEmu.js').read_text().replace('</script','<\\/script')
html=f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<style>
body{{margin:0;background:#101736;color:#dfe7ff;font-family:-apple-system,sans-serif;text-align:center;padding-top:calc(64px + env(safe-area-inset-top))}}
h1{{font-size:20px;margin:8px}} h1 span{{color:#5b8cff}}
#canvas{{width:100%;height:calc(100dvh - 210px);display:block;background:#000;touch-action:none}}
#status{{font-size:13px;color:#ffb3c1;min-height:18px;padding:4px}}
.chips{{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:6px}}
.chip{{background:#1d2a5e;color:#dfe7ff;border:1px solid #5b8cff;border-radius:999px;padding:8px 16px;font-size:15px}}
.cheat{{background:#ffcf3f;color:#5a3b00;border-color:#ffe08a;font-weight:700}}
.foot{{color:#8fa3d9;font-size:12px;padding:8px}}
.labels span{{position:absolute;color:#fff;font-weight:700;font-size:18px;text-shadow:0 0 6px #5b8cff;pointer-events:none}}
</style></head><body>
<h1>GBA <span>SngxGBA v1.2.4</span></h1>
<div class="chips">
<button class="chip" id="builtin">Minicraft（内置）</button>
<button class="chip" id="loadBtn">载入自己的游戏</button>
<button class="chip cheat" id="cheatBtn">🔑 金手指</button>
</div>
<input type="file" id="fileInput" style="display:none">
<div style="position:relative"><canvas id="canvas" oncontextmenu="event.preventDefault()" tabindex="-1"></canvas>
</div>
<div id="cheatPanel" style="display:none;background:#1d2a5e;border-radius:12px;padding:10px;margin:6px">
<div style="font-weight:700;color:#ffcf3f">🔑 金手指（粘贴代码，一行一条）</div>
<textarea id="cheatText" rows="5" style="width:96%;font-size:16px;border-radius:8px" placeholder="XXXXXXXX YYYYYYYY"></textarea>
<button class="chip cheat" id="injectBtn">注入到游戏</button>
<div style="font-size:12px;color:#8fa3d9">先在菜单「Action Replay 代码」点＋新建打开输入框，再点注入</div>
</div>
<div id="status">模拟器加载中…</div>
<div class="foot">少年歌行 · SkyEmu 核心 · 离线运行无需 Pro · 菜单内含金手指/存档/倒带</div>
<script>
function b64bytes(s){{var bin=atob(s),b=new Uint8Array(bin.length);for(var i=0;i<bin.length;i++)b[i]=bin.charCodeAt(i);return b;}}
try{{ localStorage.getItem('__t'); }}catch(e){{
  var __mem={{}};
  Object.defineProperty(window,'localStorage',{{value:{{
    getItem:function(k){{return k in __mem?__mem[k]:null;}},
    setItem:function(k,v){{__mem[k]=String(v);}},
    removeItem:function(k){{delete __mem[k];}},
    clear:function(){{__mem={{}};}},
    key:function(i){{return Object.keys(__mem)[i]||null;}},
    get length(){{return Object.keys(__mem).length;}}
  }}}});
}}
var Module={{
  canvas: document.getElementById('canvas'),
  wasmBinary: b64bytes("{wasm}"),
  print:function(t){{console.log(t);}},
  printErr:function(t){{console.error(t);}},
  setStatus:function(t){{ if(t) document.getElementById('status').textContent=t; }},
  monitorRunDependencies:function(){{}}
}};
var ROM_B64="{rom}";
window.__EXPORT_SAVE__=function(){{return '{{}}';}};
</script>
<script>{js}</script>
<script>
function dropFile(file){{
  var dt=new DataTransfer(); dt.items.add(file);
  ['dragenter','dragover','drop'].forEach(function(type){{
    var ev=new DragEvent(type,{{bubbles:true,cancelable:true}});
    Object.defineProperty(ev,'dataTransfer',{{value:dt}});
    document.getElementById('canvas').dispatchEvent(ev);
    document.dispatchEvent(ev);
  }});
  document.getElementById('status').textContent='已载入 '+file.name;
}}
document.getElementById('loadBtn').onclick=function(){{document.getElementById('fileInput').click();}};
document.getElementById('fileInput').onchange=function(e){{ if(e.target.files[0]) dropFile(e.target.files[0]); }};
document.getElementById('builtin').onclick=function(){{
  var bytes=b64bytes(ROM_B64);
  dropFile(new File([bytes],'minicraft.gba'));
}};
document.getElementById('cheatBtn').onclick=function(){{
  var p=document.getElementById('cheatPanel');
  p.style.display=p.style.display==='none'?'block':'none';
  var c=document.getElementById('canvas'), r=c.getBoundingClientRect();
  var x=r.left+24, y=r.top+24;
  var touch=new Touch({{identifier:1,target:c,clientX:x,clientY:y,pageX:x,pageY:y}});
  ['touchstart','touchend'].forEach(function(type){{
    c.dispatchEvent(new TouchEvent(type,{{bubbles:true,cancelable:true,touches:type==='touchstart'?[touch]:[],changedTouches:[touch]}}));
  }});
  ['pointerdown','pointerup'].forEach(function(type){{
    c.dispatchEvent(new PointerEvent(type,{{bubbles:true,clientX:x,clientY:y,pointerId:1,pointerType:'touch'}}));
  }});
  document.getElementById('status').textContent='菜单已打开，向下滚动到「金手指代码」区，点＋新建输入代码';
}};
document.getElementById('injectBtn').onclick=function(){{
  var text=document.getElementById('cheatText').value.toUpperCase();
  var c=document.getElementById('canvas'); c.focus();
  text.split('').forEach(function(ch,i){{
    setTimeout(function(){{
      c.dispatchEvent(new KeyboardEvent('keydown',{{key:ch,bubbles:true}}));
      c.dispatchEvent(new KeyboardEvent('keypress',{{key:ch,charCode:ch.charCodeAt(0),bubbles:true}}));
      c.dispatchEvent(new KeyboardEvent('keyup',{{key:ch,bubbles:true}}));
    }},i*30);
  }});
  document.getElementById('status').textContent='正在注入 '+text.length+' 个字符…';
}};
</script>
</body></html>"""
out="export const GAME_HTML = "+json.dumps(html,ensure_ascii=False)+"\n"
(HERE/'game-html.ts').write_text(out)
print('html bytes',len(html))
