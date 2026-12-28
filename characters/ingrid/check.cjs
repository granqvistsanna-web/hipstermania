const assert=require("node:assert/strict"),E=require('./src/ingrid.js'),demo=require('./src/test.js');
const fs=require('node:fs');
const variants=new Set();
for (const [k,p] of Object.entries(E.presets)) {
 const xml=E.svg(p);assert.ok(!variants.has(xml));variants.add(xml);
 assert.deepEqual(E.normalize(p),p);
}
for (const m of Object.keys(E.names)) for(const a of [0,.5,1]) {
 const p=E.normalize({mouth:m,open:a});
 assert(!/NaN|undefined|Infinity/.test(E.svg(p)));
}
const frames=Array.from({length:124},(_,i)=>E.svg(demo.at(i/24)));
assert(new Set(frames).size>=50);
for(let f=123;f>=0;f--)assert.equal(frames[f],E.svg(demo.at(f/24)));
assert.equal(E.svg(demo.at(0)),E.svg(demo.at(demo.duration)));
assert(E.svg({lids:1}).includes('ry="0"'));
assert.equal(E.normalize({tilt:70}).tilt,23);
for (const script of fs.readFileSync("dist/index.html","utf8").matchAll(/<script>([\s\S]*?)<\/script>/g))new Function(script[1]);
console.log("OK",variants.size,"poses,",new Set(frames).size,"distinct images over 124 frames");
