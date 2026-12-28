/* Ingrid hears Emma, glances up, pauses, and answers. All times in seconds. */
const IngridTake=(()=>{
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
    const x=read([[0,-.75],[.56,-.75],[.69,.55],[1.14,.55],[1.24,.86],[1.83,.86],[1.98,-.86],[3.58,-.86],[3.73,-.51],[4.58,-.51],[4.73,-.75]]);
    const y=read([[0,0],[.5,0],[.69,-.86],[1.01,-.86],[1.35,-.3],[1.85,-.3],[2.12,.18],[3.92,.18],[4.22,0]]);
    const tilt=read([[0,0],[.8,0],[1.4,4],[1.82,3.8],[2.15,3.8],[2.8,-5.7],[3.05,-5],[3.9,-5],[4.3,-1.7],[4.83,0]]);
    const lids=read([[0,0],[1.64,0],[1.79,1],[1.98,1],[2.22,.06],[3.8,.06],[4.15,.21],[4.68,0]]);
    const slant=read([[0,0],[.7,0],[1.3,-.17],[2.15,-.17],[2.55,.18],[3.4,.18],[4.3,0]]);
    const asym=read([[0,0],[.5,0],[.8,-.4],[2.07,-.4],[2.41,-.95],[3.67,-.95],[4.2,0]]);
    const sway=read([[0,0],[.8,0],[1.27,-.55],[1.6,.21],[1.94,0],[2.25,0],[2.66,.86],[3.1,-.28],[3.45,0],[4,0],[4.25,-.36],[4.52,.13],[4.86,0]]);
    const mouth=t<2.82?'flat':t<3.12?'talk':t<3.25?'o':t<3.64?'talk':t<3.92?'flat':t<4.64?'smile':'flat';
    const open=read([[0,0],[2.82,0],[2.94,.55],[3.12,.16],[3.19,.25],[3.25,.04],[3.44,.68],[3.61,0]]);
    return {x,y,lids,tilt,slant,asym,mouth,open,sway};
  }
  return {at,duration};
})();
if(typeof module!=='undefined')module.exports=IngridTake;
