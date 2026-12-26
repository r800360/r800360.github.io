const doc=document.documentElement
const mode=matchMedia('(prefers-color-scheme: dark)')
let saved
try{saved=localStorage.getItem('rs:theme')}catch{}
function theme(){
 doc.dataset.theme=saved||(mode.matches?'dark':'light')
 const button=document.querySelector('.theme')
 if(button)button.title=button.ariaLabel='Use '+(doc.dataset.theme==='dark'?'light':'dark')+' mode'
}
theme()
mode.addEventListener('change',theme)
document.addEventListener('DOMContentLoaded',()=>{
 theme()
 document.querySelector('.theme').onclick=()=>{
  saved=doc.dataset.theme==='dark'?'light':'dark'
  try{localStorage.setItem('rs:theme',saved)}catch{}
  theme()
 }
 const $=s=>document.querySelector(s), search=$('#search')
 if(!search)return
 const list=[...document.querySelectorAll('.project')],cat=$('#area'),demo=$('#demo'),summary=$('#count')
 const params=new URLSearchParams(location.search)
 search.value=params.get('q')||''
 cat.value=params.get('area')||''
 demo.ariaPressed=String(params.has('live'))
 function filter(){
  const term=search.value.trim().toLowerCase()
  let n=0,m=0
  for (const item of list){
   const matches=(!cat.value||item.dataset.category===cat.value)&&(!term||term.split(/\s+/).every(w=>(item.textContent+' '+item.dataset.platforms).toLowerCase().includes(w)))&&(demo.ariaPressed!=='true'||item.querySelector('.good'))
   item.hidden=!matches
   if(matches){n++;m+=item.querySelectorAll('.host').length}
  }
  summary.textContent=n+' project'+(n===1?'':'s')+' · '+m+' deployment link'+(m===1?'':'s')
  $('#empty').hidden=n!==0
  $('#reset').hidden=!term&&!cat.value&&demo.ariaPressed!=='true'
  const p=new URLSearchParams()
  if(term)p.set('q',search.value)
  if(cat.value)p.set('area',cat.value)
  if(demo.ariaPressed==='true')p.set('live','1')
  history.replaceState(null,'',location.pathname+(p.size?'?'+p:'')+location.hash)
 }
 demo.onclick=()=>{demo.ariaPressed=String(demo.ariaPressed!=='true');filter()}
 search.oninput=cat.onchange=filter
 $('#reset').onclick=()=>{search.value='';cat.value='';demo.ariaPressed='false';filter();search.focus()}
 filter()
})
