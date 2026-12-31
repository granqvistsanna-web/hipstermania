from pathlib import Path
import subprocess as sp
D=Path(__file__).resolve().parent
S=D/'bilder'
S.mkdir(exist_ok=True)
views=[
(120,'Toalettkön'),(284,'Emmas grepp om kassen'),(539,'Ingrid tar emot sin burk'),(587,'Burkarna öppnas'),
(878,'Emma och Ingrid'),(1772,'Mobilen'),(2122,'Socialliberal'),(2640,'Båsdörrarna'),
(2766,'Låset under handtaget'),(2779,'Den första knackningen'),(2938,'Ingrid bankar'),(3224,'Sista försöket'),
(3743,'Tjejen i basker'),(4293,'Tjejen i keps'),(4447,'Kortet vid handtaget'),(4540,'Killarna i kön'),
(4709,'Emma lyssnar'),(4772,'Dörren ger efter'),(4804,'Vi sparkar in den'),(4846,'Två steg bakåt'),
(4875,'Ett…'),(4910,'Två…'),(4925,'Vakten bryter in'),(5205,'Motbilden')]
s='''<!doctype html><html lang="sv"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Toalettkön · 04</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;padding:4vw;max-width:1600px;font:16px system-ui;color:#f8eadd;background:#1a161e}small,time{color:#edb17b;font:13px monospace;letter-spacing:.05em}h1{font-size:clamp(38px,6vw,80px);margin:8px 0 24px;letter-spacing:-.05em}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));gap:26px 18px}button{background:none;color:inherit;border:0;text-align:left;padding:0;cursor:pointer;font:inherit}img,video{display:block;width:100%;margin-bottom:10px}button:hover img{outline:2px solid #edb17b}time{float:right}dialog{border:none;background:#241e27;color:inherit;width:min(93vw,1280px)}dialog::backdrop{background:#09070be8}dialog button{float:right}video{max-height:76vh}a{color:inherit}nav{margin-bottom:28px}
</style><small>HIPSTERMANIA &nbsp; / &nbsp; 04 &nbsp; / &nbsp; ARBETSKOPIA</small><h1>Toalettkön</h1><nav>Välj en bild för att spela från scenen. &nbsp; <a href="Toalettkon-04.mp4">Hela filmen</a> &nbsp; <a href="Dorren-04.mp4">Dörrscenen</a></nav><main>'''
for i,(n,title) in enumerate(views,1):
 f=f'bilder/{i:02}.jpg'
 sp.run(['ffmpeg','-v','error','-y','-ss',str(n/24),'-i',str(D/'Toalettkon-04.mp4'),'-frames:v','1','-vf','scale=960:540','-q:v','2',str(D/f)],check=True)
 s+=f'<button onclick="playAt({n},this)"><img src="{f}" alt=""><time>{n//1440:02}:{n//24%60:02}</time><small>{i:02}</small> &nbsp; <b>{title}</b></button>'
s+='''</main><dialog><video controls playsinline preload="metadata" src="Toalettkon-04.mp4"></video><button onclick="d.close()">Stäng ×</button><b id="name"></b></dialog><script>
const d=document.querySelector('dialog'),v=document.querySelector('video')
function playAt(n,b){d.showModal();document.getElementById('name').textContent=b.querySelector('b').textContent;v.currentTime=Math.max(0,n/24-.7);v.play()}
d.onclose=()=>v.pause()
</script></html>'''
(D/'Scenbilder.html').write_text(s)
