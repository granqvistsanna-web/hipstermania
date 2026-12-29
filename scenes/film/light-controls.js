// Part of the offline inspector. Export and preview share the same defaults.
function setupLights(){
 document.title='Toalettkön · Ljusstudio'
 document.querySelector('small').textContent='Hipstermania   /   Manus 5   /   Ljusstudio'
 if(movie.emmaDrop){
  document.title='Toalettkön · Emma och Ingrid'
  document.querySelector('small').textContent='Hipstermania   /   Manus 5   /   Emma och Ingrid'
  const row=document.createElement('div')
  row.className='row'
  const button=document.createElement('button')
  button.id='height'
  button.textContent='Visa tidigare höjd'
  button.onclick=()=>{
   flags.originalHeight=!flags.originalHeight
   button.textContent=flags.originalHeight?'Visa kortare Emma':'Visa tidigare höjd'
   paint(f)
  }
  row.append(button)
  $('light-panel').prepend(row)
 }
 const panel=$('light-sliders')
 const controls={}
 flags.light={...filmLight.defaults}
 for(const [key,title,max] of [['amount','Ljusets styrka',100],['spill','Ljus från scenen',150],['screen','Ingrids mobil',150]]){
  const row=document.createElement('div')
  const label=document.createElement('label')
  const input=document.createElement('input'),value=document.createElement('output')
  label.htmlFor=input.id='light-'+key
  input.type='range';input.min=0;input.max=max;input.value=flags.light[key]
  value.htmlFor.add(input.id);value.value=input.value+' %'
  label.append(title,value);row.append(label,input);panel.append(row)
  input.oninput=()=>{
   flags.light[key]=Number(input.value)
   value.value=input.value+' %'
   paint(f)
  }
  controls[key]={input,value}
 }
 function compare(on){
  flags.original=on
  panel.disabled=on
  $('original').setAttribute('aria-pressed',String(on))
  $('original').textContent=on?'Nytt ljus':'Originalljus'
  paint(f)
 }
 $('original').onclick=()=>compare(!flags.original)
 $('reset-light').onclick=()=>{
  for(const [key,{input,value}] of Object.entries(controls)){
   input.value=flags.light[key]=filmLight.defaults[key]
   value.value=input.value+' %'
  }
  compare(false)
 }
}
setupLights()
