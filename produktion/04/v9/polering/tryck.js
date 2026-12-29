  // Greppet dras åt i samma ögonblick som tummen trycker.
  for(let i=0;i<3;i++){
   S(92-i*1.6-press*2,3+26*i+press*(1-i),3+i*3)
   const pad='M14 -10Q23 -5 16 7Q13 12 3 12L-9 10Q-21 7 -17 -4Q-15 -12 -3 -12Z'
   S(-2,3);path(pad,'#31172849');R()
   path(pad,i===2?'#d57e67':'#e08a70')
   path('M-13 -6Q-8 -10 1 -7L0 4Q-12 6 -14 0Z','#f4ac8899')
   line('M7 -6L6 5','#9a4f4966',1.1)
   R()
  }
  const x=-96+49*tap,y=59+28*tap-8*Math.sin(tap*Math.PI)
  const base=-118+6*tap, end=x+15+press
  const pad='M-121 123Q-140 95 '+base+' 61Q'+(base+5)+' 47 '+(x-10)+' '+(y-14)+
    'Q'+(x+3)+' '+(y-21)+' '+(x+12)+' '+(y-10)+
    'Q'+(end+7)+' '+y+' '+(x+8)+' '+(y+12)+
    'Q'+(x-9)+' '+(y+24)+' -80 105Q-85 120 -92 127Z'
  S(2,4-2*press);path(pad,'#2c14254d');R()
  path(pad,'#ec9376')
  S(x,y,-14+22*tap,1+.07*press,1-.08*press)
  path('M-8 -7Q-2 -13 8 -8Q14 -1 8 7Q0 11 -8 6Z','#ffba92')
  line('M-17 1Q-19 6 -15 10','#ad5d4e',1.1)
  R()
  line('M-111 99Q-104 104 -98 102','#b0594d',1.4)
