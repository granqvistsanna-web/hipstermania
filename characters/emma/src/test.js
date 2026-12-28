/* A silent reaction, in seconds. Use EmmaTake.at(frame / fps) for offline rendering. */
const EmmaTake=(()=>{
  const duration=5.1;
  function track(t,keys){
    for(let i=1;i<keys.length;i++){
      const [a,v]=keys[i-1],[b,w]=keys[i];
      if(t<=b){const u=Math.max(0,(t-a)/(b-a));return v+(w-v)*u*u*(3-2*u)}
    }
    return keys[keys.length-1][1];
  }
  function at(t){
    const read=keys=>track(t,keys);
    const x=read([[0,.78],[.52,.78],[.61,-.95],[1.7,-.95],[1.83,-.1],[2.5,-.1],[2.64,-.83],[4.3,-.83],[4.43,.78]]);
    const tilt=read([[0,0],[.64,0],[.93,-6],[1.2,-4],[1.88,-4],[2.26,9],[2.65,7],[3.1,7],[3.44,2],[4.43,2],[4.94,0]]);
    const y=read([[0,0],[.58,0],[.68,-.5],[1.72,-.5],[1.86,.94],[2.45,.94],[2.65,-.48],[3.8,-.48],[4,0]]);
    const lids=read([[0,0],[1.27,0],[1.345,1],[1.39,1],[1.51,0],[3.9,0],[3.98,1],[4.02,1],[4.12,0]]);
    const slant=read([[0,0],[.8,0],[1.2,-.18],[1.8,-.18],[2.22,-.75],[3.6,-.75],[4.5,0]]);
    const asym=read([[0,0],[.6,0],[.9,.85],[1.75,.85],[2,.05],[4,.05],[4.7,0]]);
    const mouth=t<2.1?'flat':t<2.93?'o':t<3.19?'flat':t<3.75?'talk':'flat';
    const open=read([[0,0],[2.1,0],[2.25,.4],[2.8,.4],[2.93,0],[3.19,0],[3.3,.74],[3.39,.18],[3.5,.51],[3.75,0]]);
    return {x,y,lids,tilt,slant,asym,mouth,open};
  }
  return {at,duration};
})();
if(typeof module!=='undefined')module.exports=EmmaTake;
