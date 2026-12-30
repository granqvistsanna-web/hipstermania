// Adapt the existing V11b studio in memory. All edits live in this directory.
const fs = require('node:fs')
const path = require('node:path')
const { createRequire } = require('node:module')
const root = path.resolve(__dirname, '../../../..')
const film = path.resolve(__dirname, '../../v10/helfilm')
const spel = path.resolve(__dirname, '../spel')
const work = path.resolve(process.env.TIKTOK_WORK || path.join(root, 'renders/tiktok11'))
const read = file => fs.readFileSync(file, 'utf8')
function change(src, a, b) {
  if (!src.includes(a)) throw Error('Missing V11b anchor ' + a)
  return src.replace(a, () => b)
}
function between(src, a, b, value) {
  const i = src.indexOf(a), j = src.indexOf(b, i + a.length)
  if (i < 0 || j < 0) throw Error('Missing V11b section ' + a)
  return src.slice(0, i) + value + src.slice(j)
}
function studio(width) {
  process.env.TAKE = 'film'
  const entry = path.join(spel, 'render.cjs')
  let src = read(entry)
  // Stop before V11b's CLI. Use its dialogue layer, props, retakes and queue mesh.
  const cli = src.indexOf("let source=fs.readFileSync(entry")
  if (cli < 0) throw Error('Unknown V11b renderer')
  src = src.slice(0, cli)
  src = change(src, "local('./duo/rigg.cjs')", "local('./rubberhose/gang/rigg.cjs')")
  src = change(src, 'const mod={exports:{}}', `
  studio=replace(studio,'preview?432:720;stage.height=preview?768:1280','${width};stage.height=${width*16/9}')
  studio=studio.replace(/const captions=require\\([^\\n]+/,'const captions=[]')
  studio=studio.replaceAll("stage.toDataURL('image/jpeg',.965).split(',')[1]","undefined")
  const mod={exports:{}}`)
  src += '\nreturn {setup:mod.exports.setup, rig}'
  return new Function('require','__dirname',src)(createRequire(entry),spel)
}
module.exports = {root, film, work, spel, studio, read, change, between}
