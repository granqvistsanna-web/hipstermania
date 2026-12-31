import re,sys,subprocess
for p in sys.argv[1:]:
 t=subprocess.run(['ffmpeg','-i',p,'-af','silencedetect=n=-41dB:d=0.20','-f','null','-'],capture_output=True,text=True).stderr
 prev=0
 print(p)
 for a,b in re.findall(r'silence_start: ([0-9.]+).*?silence_end: ([0-9.]+)',t,re.S):
  if float(a)>prev+.05:print('%.3f-%.3f (%.2f)'%(prev,float(a),float(a)-prev))
  prev=float(b)
 print('end',prev)
