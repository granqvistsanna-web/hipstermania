from pathlib import Path
p=Path('kod/rollspel.js')
s=p.read_text()
p.write_text('// 7D i manus 13. Börja med samma ögonspel som i 7C.\nmodule.exports=(eyes,blinks)=>{'+s.split('const planning=()=>{')[1].split(';eval(')[0])
p=Path('kod/atelje.cjs')
p.write_text(p.read_text().replace("if(process.argv.includes('rollspel'))eval(fs.readFileSync('rollspel.js','utf8'))\n",""))
p=Path('kod/spel.js')
p.write_text(p.read_text().replace("  if(!n)continue","  if(process.env.KUR && a===2939)require('./rollspel.js')(eyes,blinks)\n  if(!n)continue"))
p=Path('kod/vader.py')
s=p.read_text().replace("  if i==14:k+=20","  if i==14:k+=20\n  if b5 and i in (15,16):k=3281 if i==15 else 3392")
s=s.replace(" shutil.copyfile('B2/Kostymbyxorna-B2.srt',dest/f'Kostymbyxorna-{version}.srt')",""" if b5:
  from rollspel import subtitles
  subtitles()
 else:shutil.copyfile('B2/Kostymbyxorna-B2.srt',dest/f'Kostymbyxorna-{version}.srt')""")
p.write_text(s)
p=Path('kod/kollb4.py')
s=p.read_text().replace("samples=[2964,3041,3150,3190]","samples=[2964,3041,3281,3392] if b5 else [2964,3041,3150,3190]").replace("3272","f+intro-1")
i=s.index('assert len(set(tuple(positions')
p.write_text(s[:i]+'''if b5:
 assert len(lines)==40 and len(srt)==71 and f+intro==3476
 assert all(positions[str(k)][j][7]==0 for k in range(3302,3319) for j in (0,1))
 assert positions['3392'][0][2]>1.8 and positions['3455'][0][2]<0
 assert [a+intro for a,b,n,r,t in track if n==15 and t]==[3107,3153,3186,3233,3268,3319,3347]
else:
'''+''.join(' '+x+'\n' for x in s[i:].splitlines()))
