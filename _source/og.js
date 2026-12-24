// Draws assets/og-image.png from the calendar in index.html. Needs the npm package @napi-rs/canvas.
// node _source/og.js SITE_DIR assets/og-image.png
const {createCanvas,GlobalFonts,Path2D}=require('@napi-rs/canvas');const fs=require('fs');
console.log(GlobalFonts.registerFromPath(__dirname+'/../assets/fonts/archivo.woff2','Archivo')&&'font ok');
const S=2,c=createCanvas(1200*S,630*S),x=c.getContext('2d');x.scale(S,S);
x.fillStyle='#2036d6';x.fillRect(0,0,1200,630);x.fillStyle='#fff';
x.font='700 92px Archivo';x.fillText('Carlos Rossi',64,142);
x.font='500 35px Archivo';x.fillText('AI engineer and full-stack developer',64,200);
x.fillStyle='#dfe4ff';x.font='500 27px Archivo';x.fillText('AI products built end to end and kept running in production',64,246);
const svg=fs.readFileSync(process.argv[2]+'/index.html','utf8').match(/<svg.*?<\/svg>/s)[0];
const v={velora:'#ffd43b',mapp:'#ff8a66',readers:'#7be3bd',game:'#c9a5ff',other:'#aab4ff'};
const w=+svg.match(/viewBox="0 0 (\d+)/)[1],k=1072/w;
for(const m of svg.matchAll(/<rect x="(\d+)" y="(\d+)" width="20" height="20" rx="4" fill="(.*?)"/g)){const f=m[3].startsWith('var')?v[m[3].slice(6,-1)]:'rgba(255,255,255,.13)';
x.fillStyle=f;x.beginPath();x.roundRect(64+m[1]*k,300+(m[2]-26)*k,20*k,20*k,4*k);x.fill()}
x.fillStyle='#fff';x.font='600 26px Archivo';x.fillText('cv.somosvelora.com',64,572);
fs.writeFileSync(process.argv[3],c.toBuffer('image/png'));
