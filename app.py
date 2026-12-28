import http.client
import ipaddress
import socket
import ssl
from html.parser import HTMLParser
from urllib.parse import urlsplit, urljoin

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from starlette.middleware.base import BaseHTTPMiddleware

app = FastAPI(title="StreamCatch", docs_url=None, redoc_url=None)

HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#0b1020">
<title>StreamCatch — Media Inspector</title>
<style>
:root{color-scheme:dark;--bg:#0b1020;--panel:#111a2e;--line:#25324b;--muted:#8b9ab5;--text:#edf3ff;--accent:#8b9cff;--cyan:#63d9d0;--good:#5ad6a0;--warn:#f0c36b;--danger:#ff8585}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 70% -10%,#1c2a50 0,transparent 42%),var(--bg);color:var(--text);font:15px/1.5 Inter,ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;min-height:100vh}
button,input{font:inherit}button{cursor:pointer}.layout{display:grid;grid-template-columns:248px 1fr;min-height:100vh}.sidebar{border-right:1px solid var(--line);padding:25px 18px;background:rgba(9,15,30,.72);display:flex;flex-direction:column;gap:26px}.brand{display:flex;align-items:center;gap:11px;padding:2px 8px}.brand-mark{width:34px;height:34px;border-radius:11px;background:linear-gradient(135deg,#8b9cff,#66d8ce);display:grid;place-items:center;color:#091224;font-weight:900;font-size:18px;box-shadow:0 8px 24px #7189ff35}.brand-name{font-size:17px;font-weight:750;letter-spacing:-.5px}.brand-sub{font-size:10px;color:var(--muted);letter-spacing:1.7px;text-transform:uppercase}.nav-label{font-size:10px;text-transform:uppercase;letter-spacing:1.7px;color:#667792;padding:0 10px 8px}.nav-item{display:flex;align-items:center;gap:10px;padding:10px 11px;border-radius:10px;color:#b4c0d5;font-size:13px}.nav-item.active{background:#1d2b49;color:#f2f5ff}.nav-icon{width:18px;text-align:center;color:#aab8ff}.sidebar-bottom{margin-top:auto}.privacy{border:1px solid var(--line);background:#101a2d;border-radius:13px;padding:13px;color:#9aabc5;font-size:11px}.privacy strong{display:block;color:#dce7fb;font-size:12px;margin-bottom:5px}.main{min-width:0;padding:32px clamp(20px,5vw,72px) 54px;max-width:1360px;width:100%;margin:0 auto}.topbar{display:flex;justify-content:space-between;align-items:center;margin-bottom:58px}.crumb{font-size:12px;color:var(--muted)}.status{display:flex;align-items:center;gap:8px;color:#9eb0c9;font-size:11px;border:1px solid var(--line);border-radius:30px;padding:7px 11px;background:#101a2b}.dot{width:7px;height:7px;background:var(--good);border-radius:50%;box-shadow:0 0 12px #5ad6a088}.hero{max-width:820px;margin:0 auto 36px;text-align:center}.eyebrow{font-size:11px;text-transform:uppercase;letter-spacing:2.1px;color:var(--cyan);font-weight:700}.hero h1{font-size:clamp(32px,5vw,52px);letter-spacing:-2px;line-height:1.08;margin:14px 0 15px}.hero p{color:#9aabc5;max-width:620px;margin:0 auto;font-size:14px}.search-card{max-width:860px;margin:0 auto;background:linear-gradient(145deg,#17233b,#101a2d);border:1px solid #30405e;border-radius:18px;padding:20px;box-shadow:0 24px 70px #02061166}.field-label{display:flex;justify-content:space-between;align-items:center;color:#d5dff0;font-size:12px;font-weight:650;margin:0 2px 9px}.field-label span:last-child{font-weight:400;color:#8292ae;font-size:10px}.input-row{display:flex;gap:10px;background:#0a1222;border:1px solid #31415f;border-radius:12px;padding:7px}.input-row:focus-within{border-color:#8b9cff;box-shadow:0 0 0 3px #8b9cff1a}.input-row input{min-width:0;flex:1;background:transparent;border:0;outline:0;color:var(--text);padding:11px 10px;font-size:13px}.input-row input::placeholder{color:#5f6f89}.primary{border:0;border-radius:9px;padding:0 19px;background:linear-gradient(135deg,#9aa8ff,#72d8d0);color:#0a1427;font-size:12px;font-weight:800;white-space:nowrap}.primary:disabled{opacity:.5;cursor:wait}.helper{display:flex;justify-content:space-between;gap:12px;margin-top:11px;color:#71819c;font-size:10px}.helper b{color:#9aabc5;font-weight:600}.notice{max-width:860px;margin:15px auto 0;color:#7687a3;font-size:10px;text-align:center}.result{max-width:860px;margin:25px auto 0;display:none}.result.show{display:block}.result-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}.result-title{font-size:13px;font-weight:700}.pill{font-size:10px;border:1px solid #275344;color:#8de0bb;background:#123329;border-radius:30px;padding:5px 9px}.result-grid{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(220px,.65fr);gap:14px}.preview,.details{border:1px solid var(--line);border-radius:15px;background:#101a2d;overflow:hidden}.preview-top,.details-top{padding:12px 15px;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;align-items:center;font-size:11px;color:#b9c6da}.preview-stage{background:#070c16;aspect-ratio:16/9;display:grid;place-items:center;position:relative;overflow:hidden}.preview-stage video,.preview-stage iframe{width:100%;height:100%;border:0;object-fit:contain;background:#05080f}.preview-stage iframe{position:absolute;inset:0}.empty-preview{text-align:center;color:#74839d;font-size:11px;padding:24px}.empty-preview .play{font-size:30px;color:#8b9cff;margin-bottom:8px}.details-body{padding:14px}.meta{display:flex;justify-content:space-between;gap:10px;padding:10px 0;border-bottom:1px solid #202c42;font-size:11px}.meta:last-of-type{border:0}.meta span:first-child{color:#8090aa}.meta span:last-child{color:#dce6f5;text-align:right;overflow-wrap:anywhere}.actions{display:grid;gap:8px;margin-top:17px}.action{border:1px solid #3a4b70;background:#192744;color:#e8eeff;border-radius:9px;padding:10px;font-size:11px;font-weight:700}.action.secondary{background:transparent;color:#9eacc4;border-color:#2b3851}.action:disabled{opacity:.42;cursor:not-allowed}.message{margin:12px 0 0;font-size:10px;color:#9aabc5;min-height:15px}.message.error{color:var(--danger)}.message.success{color:var(--good)}.owner-asset{display:none;margin-top:15px;padding:12px;border:1px solid #3a4b70;border-radius:11px;background:#0c1526}.owner-asset.show{display:block}.owner-asset strong{display:block;font-size:11px;margin-bottom:5px;color:#dbe5f7}.owner-asset p{font-size:10px;color:#8292ac;margin:0 0 9px}.owner-asset input{width:100%;background:#080f1d;border:1px solid #2c3b56;border-radius:8px;padding:10px;color:#eaf0ff;font-size:11px;outline:none}.owner-asset input:focus{border-color:#8b9cff}.owner-asset .action{width:100%;margin-top:8px}.bottom{max-width:860px;margin:24px auto 0;display:grid;grid-template-columns:repeat(3,1fr);gap:11px}.feature{border:1px solid #202d45;background:#0e1728b8;border-radius:12px;padding:14px}.feature-icon{font-size:17px;margin-bottom:8px}.feature strong{display:block;font-size:11px;margin-bottom:4px}.feature p{font-size:10px;color:#8292ac;margin:0}.footer{max-width:860px;margin:32px auto 0;border-top:1px solid #202b41;padding-top:16px;color:#64738d;font-size:10px;display:flex;justify-content:space-between;gap:12px}.history-list{display:grid;gap:5px}.history-entry{background:none;border:0;text-align:left;padding:9px 10px;color:#8191ac;border-radius:8px;font-size:10px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.history-entry:hover{background:#17233b;color:#dce6f5}.clear{background:none;border:0;color:#6f809b;font-size:10px;padding:5px 9px}
@media(max-width:820px){.layout{grid-template-columns:1fr}.sidebar{display:none}.main{padding-top:20px}.topbar{margin-bottom:42px}.result-grid{grid-template-columns:1fr}.bottom{grid-template-columns:1fr}.footer{flex-direction:column}.hero h1{letter-spacing:-1.2px}}
@media(max-width:520px){.main{padding-left:15px;padding-right:15px}.input-row{flex-direction:column}.input-row input{padding:12px 9px}.primary{padding:12px}.helper{flex-direction:column}.search-card{padding:14px}.topbar{margin-bottom:35px}.hero p{font-size:12px}}
</style>
</head>
<body>
<div class="layout">
<aside class="sidebar">
  <div class="brand"><div class="brand-mark">▶</div><div><div class="brand-name">StreamCatch</div><div class="brand-sub">Media workspace</div></div></div>
  <div><div class="nav-label">Workspace</div><div class="nav-item active"><span class="nav-icon">◈</span> Media inspector</div><div class="nav-item"><span class="nav-icon">▣</span> Supported players</div></div>
  <div><div class="nav-label">Recent sessions</div><div class="history-list" id="history"><div class="history-entry">No recent sessions</div></div><button class="clear" id="clearHistory" type="button">Clear history</button></div>
  <div class="sidebar-bottom"><div class="privacy"><strong>◉ Public embed lookup</strong>Only public Re:player page markup is checked for visible YouTube iframe links. Stream files are never fetched or proxied.</div></div>
</aside>
<main class="main">
  <div class="topbar"><div class="crumb">Workspace <span style="color:#43516b">/</span> Media inspector</div><div class="status"><span class="dot"></span> System operational</div></div>
  <section class="hero"><div class="eyebrow">Media inspector · 0.2</div><h1>Find your media.<br><span style="color:#9aa8ff">Keep it simple.</span></h1><p>Find publicly exposed YouTube embeds in Re:player pages, preview supported players, or inspect a direct video file supplied by its owner.</p></section>
  <section class="search-card">
    <div class="field-label"><label for="mediaUrl">VIDEO OR PLAYER URL</label><span>YOUTUBE · RE:PLAYER · MP4 · WEBM</span></div>
    <div class="input-row"><input id="mediaUrl" type="url" inputmode="url" autocomplete="url" placeholder="Paste a YouTube, Re:player, or direct video URL" aria-label="Video or player URL"><button class="primary" id="inspectBtn" type="button">Inspect media <span aria-hidden="true">↗</span></button></div>
    <div class="helper"><span>Supports <b>YouTube</b>, <b>Re:player PRO</b> and direct media files.</span><span>Preview runs in your browser</span></div>
  </section>
  <div class="notice">The resolver reads only public iframe and video metadata from Re:player HTML. It does not inspect hidden player data, fetch media streams, or bypass protected playback.</div>
  <section class="result" id="result" aria-live="polite">
    <div class="result-head"><div class="result-title">Detected media</div><span class="pill" id="typePill">DIRECT FILE</span></div>
    <div class="result-grid">
      <div class="preview"><div class="preview-top"><span>Media preview</span><span id="previewHost">—</span></div><div class="preview-stage" id="previewStage"><div class="empty-preview"><div class="play">▷</div>Paste a supported URL to preview it</div></div></div>
      <div class="details"><div class="details-top"><span>Media information</span><span style="color:#71829e">BROWSER</span></div><div class="details-body">
        <div class="meta"><span>Content</span><span id="fileName">—</span></div><div class="meta"><span>Type</span><span id="fileFormat">—</span></div><div class="meta"><span>Duration</span><span id="duration">—</span></div><div class="meta"><span>Resolution</span><span id="resolution">—</span></div><div class="meta"><span>Source</span><span id="sourceHost">—</span></div>
        <div class="actions"><button class="action" id="downloadBtn" type="button">↓ &nbsp; Download file</button><button class="action secondary" id="openBtn" type="button">Open source ↗</button></div>
        <div class="owner-asset" id="ownerAssetBox"><strong>Have an owner-provided download link?</strong><p>Paste the original MP4/WebM file URL supplied by the content owner. StreamCatch will download it directly in your browser when the source permits CORS.</p><input id="ownerAssetUrl" type="url" inputmode="url" placeholder="https://storage.example.com/original-video.mp4"><button class="action" id="useOwnerAssetBtn" type="button">Use authorized file URL</button></div>
        <div class="message" id="message">Media details appear after the preview loads.</div>
      </div></div>
    </div>
  </section>
  <section class="bottom">
    <div class="feature"><div class="feature-icon">◉</div><strong>Supported player preview</strong><p>Finds a YouTube embed only when the page publishes its iframe URL in readable HTML.</p></div>
    <div class="feature"><div class="feature-icon">⇩</div><strong>Owner-provided downloads</strong><p>Use a direct original file URL supplied by the content owner.</p></div>
    <div class="feature"><div class="feature-icon">◇</div><strong>No server-side proxy</strong><p>Only the allowlisted Re:player page HTML is checked for public embed references; media files are not fetched or stored.</p></div>
  </section>
  <div class="footer"><span>StreamCatch · MVP 0.3</span><span>Official embeds and direct authorized media files</span></div>
</main>
</div>
<script>
(function(){
const $=(id)=>document.getElementById(id);
const formats={mp4:'MP4',webm:'WebM',ogv:'OGV',ogg:'OGG',m4v:'M4V',mov:'MOV'};
let currentPageUrl='';
let currentDownloadUrl='';
let currentName='video';
let directMode=false;

function validateHttps(raw){
  let u;
  try{u=new URL(raw.trim())}catch(e){throw new Error('Enter a valid URL.')}
  if(u.protocol!=='https:')throw new Error('For safety, only HTTPS URLs are accepted.');
  if(u.username||u.password)throw new Error('URLs containing embedded credentials are not accepted.');
  const host=u.hostname.toLowerCase();
  if(!host||host==='localhost'||host.endsWith('.localhost')||host.endsWith('.local')||host.endsWith('.internal')||host.endsWith(':')||host.indexOf(':')!==-1||/^[0-9.]+$/.test(host))throw new Error('This host is not allowed. Use a public HTTPS hostname.');
  return u;
}
function youtubeId(u){
  const host=u.hostname.toLowerCase().replace(/^www\./,'').replace(/^m\./,'');
  if(!['youtube.com','youtube-nocookie.com','youtu.be'].includes(host))return null;
  let id='';
  if(host==='youtu.be')id=u.pathname.split('/').filter(Boolean)[0]||'';
  else if(u.pathname==='/watch')id=u.searchParams.get('v')||'';
  else{
    const m=u.pathname.match(/^\/(embed|shorts|live|v)\/([A-Za-z0-9_-]{11})(?:\/|$)/);
    if(m)id=m[2];
  }
  return /^[A-Za-z0-9_-]{11}$/.test(id)?id:null;
}
function classify(raw){
  const u=validateHttps(raw);
  const host=u.hostname.toLowerCase();
  const ytId=youtubeId(u);
  if(ytId)return{kind:'youtube',url:u.toString(),host:host,id:ytId,embed:'https://www.youtube-nocookie.com/embed/'+ytId+'?playsinline=1&rel=0',name:'YouTube video · '+ytId};
  if(host==='replayer.pro'||host.endsWith('.replayer.pro')){
    if(!u.pathname.startsWith('/e/'))throw new Error('Paste the Re:player embed page URL (for example, a link beginning with /e/).');
    return{kind:'replayer',url:u.toString(),host:host,embed:u.toString(),name:'Re:player embedded video'};
  }
  const ext=(u.pathname.split('.').pop()||'').toLowerCase();
  if(!formats[ext])throw new Error('This URL is not a supported player page or direct video file. Use YouTube, Re:player PRO, or an owner-provided MP4/WebM URL.');
  u.hash='';
  return{kind:'direct',url:u.toString(),host:host,ext:ext,name:decodeURIComponent(u.pathname.split('/').pop()||'video')};
}
function durationText(sec){if(!Number.isFinite(sec))return'—';const s=Math.floor(sec);return Math.floor(s/3600)+':'+String(Math.floor(s%3600/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}
function showMessage(t,k){$('message').textContent=t;$('message').className='message '+(k||'')}
function renderHistory(){
  let h=[];try{h=JSON.parse(localStorage.getItem('streamcatch-history')||'[]')}catch(e){}
  $('history').innerHTML='';
  if(!h.length){$('history').innerHTML='<div class="history-entry">No recent sessions</div>';return}
  h.forEach(x=>{const b=document.createElement('button');b.className='history-entry';b.type='button';b.textContent=x.name||x.url;b.title=x.url;b.addEventListener('click',()=>{$('mediaUrl').value=x.url;inspect()});$('history').appendChild(b)})
}
function saveHistory(url,name){
  try{let h=JSON.parse(localStorage.getItem('streamcatch-history')||'[]');h=[{url:url,name:name}].concat(h.filter(x=>x.url!==url)).slice(0,5);localStorage.setItem('streamcatch-history',JSON.stringify(h));renderHistory()}catch(e){}
}
function renderDirect(data){
  directMode=true;currentDownloadUrl=data.url;currentName=data.name;
  $('typePill').textContent='DIRECT FILE';$('fileName').textContent=data.name;$('fileFormat').textContent=formats[data.ext];$('duration').textContent='Loading…';$('resolution').textContent='Loading…';
  $('ownerAssetBox').classList.remove('show');$('downloadBtn').disabled=false;$('downloadBtn').textContent='↓  Download file';
  $('previewHost').textContent=data.host;$('sourceHost').textContent=data.host;$('previewStage').innerHTML='';
  const v=document.createElement('video');v.controls=true;v.preload='metadata';v.playsInline=true;v.src=data.url;
  v.addEventListener('loadedmetadata',()=>{$('duration').textContent=durationText(v.duration);$('resolution').textContent=v.videoWidth+' × '+v.videoHeight;showMessage('Preview ready. Download is available if the source permits browser access.','success')});
  v.addEventListener('error',()=>{$('duration').textContent='Unavailable';$('resolution').textContent='Unavailable';showMessage('Preview could not load. The host may restrict playback or the URL may not be a direct file.','error')});
  $('previewStage').appendChild(v);showMessage('Loading media metadata…','');
}
function renderPlayer(data){
  directMode=false;currentDownloadUrl='';currentName=data.name;
  $('typePill').textContent=data.kind==='youtube'?'YOUTUBE EMBED':'RE:PLAYER EMBED';
  $('fileName').textContent=data.name;$('fileFormat').textContent=data.kind==='youtube'?'Official YouTube player':'Re:player PRO page';
  $('duration').textContent='Not exposed by embedded page';$('resolution').textContent='Embedded player';
  $('previewHost').textContent=data.host;$('sourceHost').textContent=data.host;$('previewStage').innerHTML='';
  const frame=document.createElement('iframe');
  frame.src=data.embed;frame.title='Embedded video player';frame.loading='lazy';
  frame.referrerPolicy='strict-origin-when-cross-origin';
  frame.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
  frame.allowFullscreen=true;
  frame.setAttribute('sandbox','allow-scripts allow-same-origin allow-forms allow-presentation');
  $('previewStage').appendChild(frame);
  $('downloadBtn').disabled=true;$('downloadBtn').textContent='↓  Direct file URL required';
  $('ownerAssetBox').classList.add('show');
  const note=data.kind==='replayer'
    ?'Re:player page detected. If its owner has enabled Protect Video, StreamCatch will not attempt to extract or bypass the protected stream.'
    :'YouTube player loaded using the official embedded-player format. The embedded player does not expose a downloadable MP4 file.';
  showMessage(note,'');
}
let inspectToken=0;
async function resolvePublicYoutubeEmbed(data,token){
  showMessage('Checking publicly exposed YouTube iframe references…','');
  try{
    const response=await fetch('/api/resolve-replayer',{
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body:JSON.stringify({url:data.url})
    });
    const result=await response.json();
    if(token!==inspectToken)return;
    if(!response.ok)throw new Error(result.detail||'Could not inspect this Re:player page.');
    if(result.found){
      const watchUrl=result.youtube_url;
      renderPlayer({
        kind:'youtube',
        url:watchUrl,
        host:'youtube.com',
        id:result.video_id,
        embed:result.embed_url,
        name:result.title||('YouTube video · '+result.video_id)
      });
      currentPageUrl=watchUrl;
      $('sourceHost').textContent='youtube.com';
      $('fileFormat').textContent='Public YouTube embed reference';
      showMessage('Found a YouTube iframe URL published in the page HTML. Open source leads to the original YouTube video. This does not provide a downloadable media file.','success');
    }else{
      $('fileName').textContent='No public YouTube embed found';
      showMessage(result.message||'This page did not publish a readable YouTube iframe URL. StreamCatch will not inspect hidden player data; ask the publisher for the original YouTube link.','error');
    }
  }catch(error){
    if(token!==inspectToken)return;
    showMessage(error.message+' You can still open the Re:player page directly or ask its publisher for the original YouTube URL.','error');
  }
}
async function inspect(){
  let data;
  try{data=classify($('mediaUrl').value)}catch(e){alert(e.message);return}
  const token=++inspectToken;
  currentPageUrl=data.url;
  $('result').classList.add('show');
  if(data.kind==='direct')renderDirect(data);else renderPlayer(data);
  $('openBtn').onclick=()=>{if(currentPageUrl)window.open(currentPageUrl,'_blank','noopener,noreferrer')};
  saveHistory(data.url,data.name);
  $('result').scrollIntoView({behavior:'smooth',block:'start'});
  if(data.kind==='replayer')await resolvePublicYoutubeEmbed(data,token);
}
function useOwnerAsset(){
  let data;
  try{data=classify($('ownerAssetUrl').value)}catch(e){showMessage(e.message,'error');return}
  if(data.kind!=='direct'){showMessage('The owner-provided download link must point directly to an MP4, WebM, OGV, OGG, M4V or MOV file.','error');return}
  currentDownloadUrl=data.url;currentName=data.name;
  $('downloadBtn').disabled=false;$('downloadBtn').textContent='↓  Download owner-provided file';
  showMessage('Authorized file URL added. The download will come directly from its original host.','success');
}
async function download(){
  if(!currentDownloadUrl)return;
  const btn=$('downloadBtn');btn.disabled=true;btn.textContent='Preparing download…';showMessage('Requesting the file from its original host…','');
  const controller=new AbortController();const timer=setTimeout(()=>controller.abort(),45000);
  try{
    const r=await fetch(currentDownloadUrl,{mode:'cors',credentials:'omit',signal:controller.signal});
    if(!r.ok)throw new Error('The source returned HTTP '+r.status+'.');
    const type=(r.headers.get('content-type')||'').toLowerCase();
    if(type&&!(type.startsWith('video/')||type.startsWith('application/octet-stream')||type.startsWith('application/mp4')))throw new Error('The source did not return a video file.');
    const reader=r.body.getReader();const chunks=[];let total=0;
    while(true){const part=await reader.read();if(part.done)break;total+=part.value.byteLength;if(total>300*1024*1024){await reader.cancel();throw new Error('Browser download is limited to 300 MB. Use Open source for larger files.')}chunks.push(part.value)}
    const blob=new Blob(chunks,{type:type||'application/octet-stream'});const objectUrl=URL.createObjectURL(blob);const a=document.createElement('a');a.href=objectUrl;a.download=currentName||'video';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(objectUrl),60000);showMessage('Download started from the owner-provided source.','success');
  }catch(e){const reason=e.name==='AbortError'?'The request timed out.':e.message;showMessage(reason+' The source may block cross-origin downloads; ask the owner for a CORS-enabled download link or use Open source.','error')}
  finally{clearTimeout(timer);btn.disabled=false;btn.textContent=directMode?'↓  Download file':'↓  Download owner-provided file'}
}
$('inspectBtn').addEventListener('click',inspect);
$('mediaUrl').addEventListener('keydown',e=>{if(e.key==='Enter')inspect()});
$('useOwnerAssetBtn').addEventListener('click',useOwnerAsset);
$('downloadBtn').addEventListener('click',download);
$('clearHistory').addEventListener('click',()=>{localStorage.removeItem('streamcatch-history');renderHistory()});
renderHistory();
})();
</script>
</body>
</html>"""

class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
        response.headers["Content-Security-Policy"] = "default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; media-src https: blob:; img-src 'self' data: https:; connect-src 'self' https:; frame-src https://www.youtube-nocookie.com https://www.youtube.com https://replayer.pro https://*.replayer.pro; object-src 'none'; base-uri 'self'; frame-ancestors 'none'"
        return response

app.add_middleware(SecurityHeadersMiddleware)


class PublicYoutubeEmbedParser(HTMLParser):
    """Read only iframe/embed src values and standard video metadata from public HTML."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.candidates = []
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        values = {k.lower(): v for k, v in attrs if k and v is not None}
        if tag.lower() in ("iframe", "embed"):
            src = values.get("src") or values.get("data-src")
            if src:
                self.candidates.append(src)
        if tag.lower() == "meta":
            key = (values.get("property") or values.get("name") or "").lower()
            content = values.get("content")
            if content and key in ("og:video", "og:video:url", "twitter:player"):
                self.candidates.append(content)
            if content and key in ("og:title", "twitter:title") and not self.title:
                self.title = content.strip()[:240]
        if tag.lower() == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag.lower() == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title and not self.title:
            value = data.strip()
            if value:
                self.title = value[:240]


class PinnedHTTPSConnection(http.client.HTTPSConnection):
    """HTTPS connection pinned to an already-validated public IP address."""
    def __init__(self, host, ip_address, timeout=7):
        super().__init__(host=host, port=443, timeout=timeout, context=ssl.create_default_context())
        self._validated_ip = ip_address

    def connect(self):
        raw_socket = socket.create_connection((self._validated_ip, self.port), self.timeout)
        self.sock = self._context.wrap_socket(raw_socket, server_hostname=self.host)


def _public_ip_for_replayer(host):
    try:
        records = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
    except OSError:
        raise HTTPException(status_code=502, detail="The Re:player hostname could not be resolved.")
    addresses = []
    for record in records:
        ip_text = record[4][0]
        try:
            parsed_ip = ipaddress.ip_address(ip_text)
        except ValueError:
            continue
        if not parsed_ip.is_global:
            raise HTTPException(status_code=400, detail="The hostname resolved to a non-public network address; request blocked.")
        if ip_text not in addresses:
            addresses.append(ip_text)
    if not addresses:
        raise HTTPException(status_code=502, detail="No public IP address was available for the Re:player host.")
    return addresses[0]


def _youtube_id_from_public_embed(raw_url, page_url):
    candidate = urljoin(page_url, raw_url.strip())
    try:
        parsed = urlsplit(candidate)
    except ValueError:
        return None
    if parsed.scheme != "https" or parsed.username or parsed.password:
        return None
    host = (parsed.hostname or "").lower().removeprefix("www.")
    if host not in ("youtube.com", "youtube-nocookie.com"):
        return None
    import re
    match = re.match(r"^/(?:embed|v)/([A-Za-z0-9_-]{11})(?:/|$)", parsed.path)
    return match.group(1) if match else None


@app.post("/api/resolve-replayer")
async def resolve_replayer(payload: dict):
    raw_url = payload.get("url") if isinstance(payload, dict) else None
    if not isinstance(raw_url, str) or len(raw_url) > 2048:
        raise HTTPException(status_code=400, detail="A valid Re:player URL is required.")
    try:
        parsed = urlsplit(raw_url.strip())
        port = parsed.port
    except ValueError:
        raise HTTPException(status_code=400, detail="The URL is not valid.")
    host = (parsed.hostname or "").lower().rstrip(".")
    if (
        parsed.scheme != "https"
        or host not in ("replayer.pro", "www.replayer.pro")
        or port not in (None, 443)
        or parsed.username
        or parsed.password
        or not parsed.path.startswith("/e/")
    ):
        raise HTTPException(status_code=400, detail="Only public HTTPS pages under replayer.pro/e/ can be checked.")
    page_url = "https://" + host + parsed.path
    if parsed.query:
        page_url += "?" + parsed.query

    ip_address = _public_ip_for_replayer(host)
    connection = PinnedHTTPSConnection(host, ip_address, timeout=7)
    try:
        request_target = parsed.path or "/"
        if parsed.query:
            request_target += "?" + parsed.query
        connection.request(
            "GET",
            request_target,
            headers={
                "Host": host,
                "User-Agent": "StreamCatch-PublicEmbedResolver/0.3",
                "Accept": "text/html",
                "Accept-Encoding": "identity",
                "Connection": "close",
            },
        )
        response = connection.getresponse()
        if response.status != 200:
            raise HTTPException(status_code=502, detail="Re:player returned HTTP " + str(response.status) + ".")
        content_type = (response.getheader("Content-Type") or "").lower()
        if "text/html" not in content_type:
            raise HTTPException(status_code=502, detail="The Re:player URL did not return an HTML page.")
        body = response.read(1_500_001)
        if len(body) > 1_500_000:
            raise HTTPException(status_code=413, detail="The page is too large for public embed inspection.")
    except HTTPException:
        raise
    except (OSError, ssl.SSLError, http.client.HTTPException):
        raise HTTPException(status_code=502, detail="Could not retrieve the public Re:player page.")
    finally:
        connection.close()

    parser = PublicYoutubeEmbedParser()
    parser.feed(body.decode("utf-8", errors="replace"))
    video_id = None
    for candidate in parser.candidates:
        video_id = _youtube_id_from_public_embed(candidate, page_url)
        if video_id:
            break

    if not video_id:
        return {
            "found": False,
            "message": "No public YouTube iframe URL was found in the page's readable HTML. The publisher may not expose the original link; StreamCatch does not inspect hidden player data or protected streams.",
        }
    return {
        "found": True,
        "video_id": video_id,
        "youtube_url": "https://www.youtube.com/watch?v=" + video_id,
        "embed_url": "https://www.youtube-nocookie.com/embed/" + video_id + "?playsinline=1&rel=0",
        "title": parser.title or None,
        "method": "public_iframe_or_video_metadata",
    }


@app.get("/", response_class=HTMLResponse)
async def home():
    return HTMLResponse(HTML)

@app.get("/health")
async def health():
    return {"status": "ok", "service": "streamcatch", "version": "0.3"}
