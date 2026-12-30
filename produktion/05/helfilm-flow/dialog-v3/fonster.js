// Torr fond i riggens koordinater. Allt i rummet ligger bakom regnet på glaset.
function pendant3(x,y,s){
 save(x,y,0,s)
 glow(0,0,222,'#f49a4477')
 glow(0,2,130,'#ffb4578f')
 glow(0,2,63,'#ffcc6eb0')
 line('M0 -240V-39','#18151d',2.45)
 fill('M-3 -38V-44Q0 -46 3 -44V-38Z','#201b1c')
 fill('M-10 -10V-32Q-10 -39 0 -39Q10 -39 10 -32V-10Z',grad(-10,0,10,0,'#383031','#16151b','#0e1016','#262028'))
 line('M-9 -14H9','#110f16',1)
 oval(0,-10,10,1.8,'#39241c')
 oval(0,-10,7,1,'#f3a45e')
 const glass='M-6 -10Q-6 -5 -10 -1C-18 7 -13 22 0 22C13 22 18 7 10 -1Q6 -5 6 -10Z'
 fill(glass,grad(0,-10,0,22,'#f9b250a3','#fff1acbd','#efab6573'))
 line(glass,'#ffdb8ece',.84)
 line('M-11 7Q-11 3 -8 1','#fff4c2b8',1.45)
 line('M-2 -10V-4L-4 3M2 -10V-4L4 3','#cc8043',.84)
 glow(0,7,31,'#ffdb6c')
 glow(0,7,16,'#fff7c0')
 line('M-4 2L-3 13M0 1V14M4 2L3 13','#fffde1',1.85)
 restore()
}
function coleus3(x,y,s){
 save(x,y,0,s)
 oval(0,1.6,26,2.1,'#1b1524aa')
 const stem='#472332'
 const branch=(d,w)=>{line(d,stem,w);line(d,'#a6444e65',w*.45)}
 branch('M0 -27Q-3 -53 -4 -69L0 -90M-4 -64L-18 -74L-21 -81M-1 -48L17 -58L24 -75M-1 -52L-20 -56L-29 -63M1 -34L23 -45L33 -54',2.5)
 branch('M-11 -29L-16 -46L-27 -50M9 -30L8 -53L13 -69M-2 -76L12 -82M-1 -38L-14 -53M-1 -41L21 -39L30 -33',1.8)
 // Motstående blad med tandade kanter och hallonrött centrum.
 const edge='M0 0 Q1 -6 5 -6L5 -8L9 -7L9 -9L13 -7L14 -8L17 -6L18 -7L20 -4L21 -5L26 0L21 3L21 4L18 4L18 6L14 6L14 8L10 7L9 8L6 6L5 7Q1 6 0 0Z'
 const heart='M0 0L5 -2L5 -4L10 -2L9 -5L15 -2L14 -4L21 0L14 2L16 3L10 3L7 5L6 2Z'
 const shades=[['#411f30','#932449'],['#622039','#d12858'],['#521e39','#b31c51'],['#762438','#e63962']]
 function leaf(x,y,a,k,r,h=1){
  save(x,y,a,k,k*h)
  fill(edge,shades[r][0]);fill(heart,shades[r][1])
  line('M1 0Q8 -.6 20 0M5 0L9 -3M9 0L14 2','#ff8a8b8c',.66)
  restore()
 }
 leaf(-21,-80,192,.87,0,.68);leaf(-21,-80,-30,.67,2)
 leaf(-16,-73,155,.92,1);leaf(-16,-73,14,.8,0)
 leaf(0,-89,-152,.92,3,.65);leaf(0,-89,-18,.92,1,.78)
 leaf(12,-82,8,.78,0);leaf(-2,-75,185,.88,2);leaf(-2,-75,28,.96,1)
 leaf(24,-74,-33,.73,3);leaf(24,-74,9,.76,0)
 leaf(15,-63,-158,.78,0);leaf(17,-58,-13,1.04,2)
 leaf(-29,-63,-161,.74,2);leaf(-29,-63,155,.8,1)
 leaf(-20,-56,171,.96,0);leaf(-20,-56,-42,.86,3)
 leaf(33,-54,-16,.62,1);leaf(33,-54,36,.7,0)
 leaf(8,-53,-145,.86,1);leaf(8,-53,18,1,3)
 leaf(-14,-49,151,1.01,2);leaf(-4,-49,-8,.78,0)
 // Oglaserad terrakotta med fat och tjock kant.
 const clay=grad(-21,0,21,0,'#ae5941','#96452f','#663333','#48212b')
 fill('M-18 -30L-14 -2Q0 1 14 -2L18 -30Z',clay)
 fill('M-18 -5H18L17 -1Q0 2 -17 -1Z',clay)
 line('M-18 -5Q-4 -3 17 -5','#d88257',1)
 fill('M-21 -34Q0 -31 21 -34L20 -24Q0 -21 -20 -24Z',clay)
 oval(0,-34,21,2.2,'#492532')
 line('M-21 -34Q-12 -31 17 -33','#d87950',1.2)
 leaf(21,-39,-18,.84,0);leaf(30,-33,64,.78,1)
 leaf(-16,-42,158,.8,1);leaf(-15,-42,52,.71,0)
 leaf(-2,-41,205,.85,0);leaf(-2,-41,27,.88,2)
 restore()
}
