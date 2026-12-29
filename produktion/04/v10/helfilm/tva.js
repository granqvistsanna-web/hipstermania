  if(soft){
   const n=window.dub?.local||0
   const h=ease(64,84,n)-ease(113,131,n)
   const x=b.x+83+18*h,y=b.y+155-170*h
   sleeve(b,1,[x,y],-1)
   S(x,y,b.handAxis||0)
   path('M-10 -6L-8 -8L4 -9L8 3L-9 7Z','skin');R()
   S(x,y,-4+14*h,1,1)
   // Två utsträckta fingrar, tumme över de två böjda.
   const skin=d=>path(d,'skin')
   const fold=d=>line(d,'#a13e3788',1.25)
   const a=10+24*h
   S(-6,-18,-10*h);line('M0 5V-'+a,'skin',9.5);R()
   S(4,-17,9*h);line('M0 5V-'+(a-3),'skin',9);R()
   skin('M-8 5L-13 -6L-13 -18Q-12 -26 -4 -21L7 -20Q17 -19 16 -11L13 -1L8 6Z')
   for(const z of [0,1]){
    S(8+5*z,-16+6*z,-19)
    skin('M-2 -3Q8 -5 7 3L6 8Q1 13 -2 7Z')
    fold('M-2 -1L-2 6Q1 11 5 8');R()
   }
   line('M-10 -5Q-16 -23 -6 -16L3 -11','skin',8)
   fold('M-11 -16Q-8 -19 3 -12Q6 -8 2 -7L-5 -9')
   R()
  }
