// Bildnummer på den gemensamma animationsklockan, även i den korta klippningen.
window.kontinuitet=(()=>{
 const las=f=>f>=2305&&f<2324
 function bild(f,u){
  const n=window.regi
  if(las(f))return [8200,433,192,333]
  if(f>=2324&&f<2360)return [2305,355,346,430]
  if(f>=2762&&f<2875&&!(n>=3460&&n<3520))return [2762,339,346,435]
  if(n>=4304&&n<4365)return [8105,287,455,356]
  if(u>=78&&u<165||u>=581&&u<611)return [u<165?78:581,322,428,352]
  if(u>=165&&u<235)return [165,341,458,358]
  if(f>=3614&&f<3657)return [3614,181,279,352]
  if(f>=3710&&f<3764)return [3710,349,436,451]
  if(f>=3764&&f<3787&&u<0)return [3764,471,261,356]
  if(u>=23&&u<78)return [23,397,407,454]
  if(u>=263&&u<336)return [3876,475,252,354]
  if(u>=397&&u<478||u>=611)return [u<478?397:611,295-10*ease(398,424,u),550,568]
  if(f>=4178&&f<4253)return [4178,362,363,458]
 }
 // Texten ligger i det fria utrymmet mellan skylt och huvuden eller
 // ovanför kedjorna, även vid två rader och delade repliker.
 function textrad(id){
  if([288,503,614,940,1510,1648,2009,2762,4178,8110,8104].includes(id))return 432
  if([3018,23,360].includes(id))return 545
  if([78,165,581,3710,397,611,8105].includes(id))return 222
  if(id===3764)return 260
  if(id===3614)return 518
 }
 return {bild,textrad,las}
})()
