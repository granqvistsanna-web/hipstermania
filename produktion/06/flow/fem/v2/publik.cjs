const sharp=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp')
const fs=require('fs');process.chdir(__dirname)
const out=process.argv[2];fs.mkdirSync(out,{recursive:true})
let seed=1114, r=()=>((seed=seed*16807%2147483647)/2147483647)
let many=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('')
let defs=`<defs>
<linearGradient id="oak" x2="0" y2="1"><stop stop-color="#61322b"/><stop offset=".23" stop-color="#87432e"/><stop offset="1" stop-color="#301825"/></linearGradient>
<radialGradient id="light"><stop stop-color="#ffac46" stop-opacity=".85"/><stop offset="1" stop-color="#fb722b" stop-opacity="0"/></radialGradient>
<linearGradient id="glass"><stop stop-color="#fae6af" stop-opacity=".44"/><stop offset=".13" stop-color="#eb9f78" stop-opacity=".22"/><stop offset=".8" stop-color="#592b34" stop-opacity=".35"/><stop offset="1" stop-color="#f8d7a4" stop-opacity=".55"/></linearGradient>
<linearGradient id="amber" x2=".95" y2=".24"><stop stop-color="#953b1e"/><stop offset=".17" stop-color="#d76722"/><stop offset=".72" stop-color="#e89c28"/><stop offset="1" stop-color="#ab5222"/></linearGradient>
<linearGradient id="steel"><stop stop-color="#645355"/><stop offset=".36" stop-color="#dcc1a1"/><stop offset=".47" stop-color="#b4977c"/><stop offset="1" stop-color="#655053"/></linearGradient>
<radialGradient id="shade"><stop stop-color="#1b0e1b" stop-opacity=".9"/><stop offset="1" stop-color="#1b0e1b" stop-opacity="0"/></radialGradient>
</defs>`
const svg=(s,w=1080,h=1920)=>Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="${2*w}" height="${2*h}" viewBox="0 0 ${w} ${h}" font-family="Helvetica">${defs}${s}</svg>`)
function glow(x,y,w,h,opacity=1,fill='url(#light)'){return `<ellipse cx="${x}" cy="${y}" rx="${w}" ry="${h}" opacity="${opacity}" fill="${fill}"/>`}
const dark=(x,y,w,h,o=1)=>glow(x,y,w,h,o,'url(#shade)')
function lamp(x,y,z){return `<g transform="translate(${x} ${y}) scale(${z})"><path d="M0 -450V-63" stroke="#1b0d1a" stroke-width="6"/><path d="M-65 25A69 69 0 1 1 65 25Z" fill="#261523"/><path d="M-54-25Q-20-83 42-38L32-10Q-8-26-54-6" fill="#582426"/><path d="M-56-20Q-39-45-24-45L-35-12L-48-8Z" fill="#ed9043"/><path d="M-52 17Q-5 5 54 17" stroke="#a64728" stroke-width="6" fill="none"/><ellipse cy="26" rx="65" ry="12" fill="#ffc469"/><ellipse cy="28" rx="41" ry="9" fill="#fff3cd"/>${glow(0,40,161,90,.52)}${glow(0,152,229,184,.35)}</g>`}
let room=`<rect width="1080" height="1920" fill="#321524"/>${glow(383,339,590,695,.65)}
${many(6,y=>many(7,x=>`<rect x="${x*155-(y%2?70:0)}" y="${621+y*71}" width="151" height="67" rx="2" fill="#dca466" opacity="${.52+r()*.13}"/>`))}
<path d="M0 924H1080V1210H0Z" fill="#221622"/><path d="M0 979H1080V1220H0Z" fill="#532032"/><path d="M0 979H1080" stroke="#8f3731" stroke-width="10"/>
<g transform="translate(37 281) rotate(-3)"><rect width="205" height="290" fill="#21131d"/><rect x="9" y="9" width="187" height="272" fill="#ce824e"/><text x="21" y="55" font-size="33" font-weight="900" fill="#3c1826">LOU REED</text><path d="M22 79H182V259H22Z" fill="#46182a"/><circle cx="102" cy="170" r="67" fill="#b3502c"/><circle cx="102" cy="170" r="17" fill="#451521"/></g>
<rect x="892" width="188" height="950" fill="#1e1222"/><rect x="913" width="167" height="910" fill="#27304b"/>${many(14,i=>glow(910+170*r(),190+620*r(),9+r()*12,12+r()*8,.6,r()>.5?'#edbb77':'#81a3ab'))}
<path d="M910 522H1080M1003 0V939" stroke="#191527" stroke-width="17"/>
${lamp(72,113,.91)}${lamp(342,182,1.05)}${lamp(573,236,1.24)}${glow(506,605,500,630,.32)}`
let table=`<path d="M0 1185H1080V1920H0Z" fill="url(#oak)"/><path d="M0 1187H1080" stroke="#ba784c" stroke-width="4"/>${glow(458,1354,670,239,.36)}
${many(1240,i=>`<path d="M${-500+r()*1580} ${1187+r()*735}l${18+r()*520} -2" stroke="${r()>.6?'#e4955f':'#331828'}" opacity="${r()*.136}" stroke-width="${r()*3+.4}"/>`)}
${[1373,1598,1874].map(y=>`<path d="M0 ${y}L1080 ${y-3}" stroke="#3b1921" stroke-width="5" opacity=".69"/><path d="M0 ${y+4}l1080 -3" stroke="#bd7652" stroke-width="2" opacity=".52"/>`).join('')}`
// Narrow foot, uneven collar of foam and broken reflections on the near wall.
function lager(x,y,z,d,k){
 let w=51-d*.055
 return `${dark(x+14,y+3,124,27)}${dark(x+11,y+2,74,15)}
 <g transform="translate(${x} ${y}) scale(${z})">
 <ellipse cy="-3" rx="48" ry="11" fill="#52242a"/><path d="M-56-200Q0-215 56-200L46-5Q0 14-46-5Z" fill="url(#glass)" stroke="#efc799" stroke-width="2.4"/>
 <path d="M-${w} -${d}Q0 -${d+10} ${w} -${d}L41 -17Q1 -2-41 -17Z" fill="url(#amber)"/>
 <path d="M-41 -18Q-1 -5 41-18L42-36Q10-27-43-42Z" opacity=".24" fill="#ffd658"/>
 <path d="M-${w} -${d}q47-11 ${w*2} 0v11q-7 6-14 3t-17 1t-25 0q-10 5-16 1l-6-3-5 1Z" fill="#f3d09a"/>
 <ellipse cy="-${d}" rx="${w}" ry="7" fill="#fff1cd"/><path d="M-39-${d}q19-6 58-2l-14 4q-18-3-44-2" fill="#f5dbb1"/>
 ${many(35,()=>`<circle cx="${r()*78-39}" cy="-${21+r()*(d-38)}" r="${.35+r()*1.14}" fill="#ffdd86" opacity="${.24+.52*r()}"/>`)}
 <path d="M-52-197L-43-13L-33-12L-38-196Z" fill="#ffe5ab" opacity=".25"/><path d="M43-193L37-14L42-16L51-196" fill="#773328" opacity=".29"/>
 <path d="M-47 -192l2 36m1 18l3 68M47 -172l-3 49M-36 -9q22 8 44 5" stroke="#ffeabe" fill="none" stroke-width="3.1" opacity=".72"/>
 <ellipse cy="-200" rx="56" ry="7.5" stroke="#f8deb4" stroke-width="2.5" fill="none"/>
 <path d="M-54-201q24-9 71-5M21-193l25-3" stroke="#fff5da" stroke-width="3" fill="none"/>
 ${many(16,()=>`<ellipse cx="${r()*84-42}" cy="-${35+r()*143}" rx="1.5" ry="2.3" fill="#fff0c3" opacity=".31"/>`)}</g>`
}
function back(white){
 let c=white?'#ead9bd':'#292736', end=white?'#d8c8af':'#1e1b2a'
 return `<rect x="-53" y="-108" width="106" height="216" rx="15" fill="${c}" stroke="url(#steel)" stroke-width="3"/>
 <path d="M-52-75V-93Q-52-107-38-107H38Q52-107 52-93V-75ZM-52 77V93Q-52 107-38 107H38Q52 107 52 93V77Z" fill="${end}"/>
 <circle cx="-34" cy="-91" r="8" fill="#121121" stroke="#9d8b7b" stroke-width="1.4"/><circle cx="-34" cy="-91" r="4.3" fill="#26263c"/><circle cx="-36" cy="-94" r="1.6" fill="#8ca7bb"/><circle cx="-14" cy="-91" r="3.9" fill="#ffe1a0"/>
 <path d="M-51-75H51M-51 77H51" stroke="#765964" stroke-width="1" opacity=".42"/>
 <path d="M-54 -53v16m0 9v9m0 8v9" stroke="#a18b77" stroke-width="2.2"/>`
}
function resting(x,y,angle,white){
 let rim=white?'#ad8e71':'#50404a'
 let face=`<rect x="-53" y="-108" width="106" height="216" rx="15" fill="#e9dcc4" stroke="#fff2d6" stroke-width="2"/><rect x="-48" y="-84" width="96" height="168" rx="1" fill="#211d2b"/><path d="M-47 -82H21L-47 41Z" fill="#4a3d48"/><path d="M-47 57L30-82H45L-43 83H-47" fill="#6c5660" opacity=".42"/><rect x="-13" y="-97" width="26" height="4" rx="2" fill="#57404a"/><circle cx="-22" cy="-95" r="2" fill="#443843"/><circle cy="96" r="9" fill="none" stroke="#a68f78" stroke-width="2"/>`
 return `${dark(x+15,y+11,170,54,.9)}<g transform="translate(${x} ${y}) scale(1 .42) rotate(${angle})"><rect x="-59" y="-120" width="118" height="237" rx="18" transform="translate(${18*Math.sin(angle*.017453)} ${18*Math.cos(angle*.017453)})" opacity=".39" fill="#220f1c"/>${many(12,i=>`<rect x="-54" y="-109" width="108" height="218" rx="16" transform="translate(${(12-i)*Math.sin(angle*.017453)*2} ${(12-i)*Math.cos(angle*.017453)*2})" fill="${i<2?'#36202b':rim}"/>`)}${white?face:back(false)}</g>`
}
;(async()=>{
let save=async(n,s,w=1080,h=1920,b=0)=>{let a=sharp(svg(s,w,h)).resize(w,h);if(b)a=a.blur(b);await a.png().toFile(out+'/'+n+'.png')}
await save('room',room,1080,1920,5)
await save('table',table)
await save('still',lager(126,1566,1.07,164)+lager(937,1586,1.12,137)+resting(378,1436,58,true))
await save('down',resting(702,1464,-46,false))
await save('held','<g transform="translate(125 150) rotate(-7)">'+back(false)+'</g>',250,300)
})()
