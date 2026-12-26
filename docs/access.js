/* The invitation selects a document. Firestore independently checks its reader and deadline. */
const $=id=>document.getElementById(id), form=$('access'), box=$('shared'), msg=$('message')
const url=new URL(location.href), id=url.searchParams.get('view')||location.hash.slice(1)
let code=url.searchParams.get('oobCode'), token='', timer, config
const origin='https://rohan-sachdeva-portfolio.web.app', path=origin+'/invited/'
const valid=/^[a-f0-9]{48}$/.test(id)
function clear(){
 clearTimeout(timer);box.replaceChildren();token='';$('leave').hidden=true
}
function showNote(text){msg.textContent=text}
function draw(parent,tag,text){
 const el=document.createElement(tag);el.textContent=text;parent.append(el);return el
}
function display(f){
 const {title,items}=JSON.parse(f.content.stringValue)
 const until=f.until.timestampValue
 $('leave').hidden=false
 showNote(until?'Available until '+new Date(until).toLocaleString()+'.':'Available until the owner revokes access.')
 box.replaceChildren()
 draw(box,'h2',title)
 for(const item of items){
  const el=draw(box,'section','')
  draw(el,'small',item.category)
  draw(el,'h3',item.title)
  draw(el,'p',item.summary)
  for(const l of item.links){
   if(!/^https:\/\/[a-z0-9.-]+\//i.test(l.url))continue
   const a=draw(el,'a',(l.label||l.host)+' · '+l.status+' ↗')
   a.href=l.url;a.rel='noopener noreferrer';a.target='_blank';el.append(document.createElement('br'))
  }
 }
 const delay=until?Math.min(45000,Math.max(5000,+new Date(until)-Date.now()+200)):45000
 timer=setTimeout(refresh,delay)
}
async function refresh(){
 clearTimeout(timer)
 if(!token||document.hidden)return
 const prior=token
 try{
  const res=await fetch('https://firestore.googleapis.com/v1/projects/rohan-sachdeva-portfolio/databases/(default)/documents/views/'+id,{headers:{Authorization:'Bearer '+token},cache:'no-store',referrerPolicy:'no-referrer'})
  if(!res.ok)throw Error()
  const data=await res.json()
  if(prior===token&&!document.hidden)display(data.fields)
 }catch{
  clear();form.hidden=false;showNote('Access could not be confirmed. Check your connection, the invited address and the view’s expiry.')
 }
}
async function auth(action,data){
 const r=await fetch('https://identitytoolkit.googleapis.com/v1/accounts:'+action+'?key='+config.apiKey,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data),referrerPolicy:'no-referrer'})
 if(!r.ok)throw Error()
 return r.json()
}
function instruction(){
 $('send').textContent=code?'Open selection':'Send sign-in link'
 showNote(code?'Confirm the email address you used to request this link.':'Enter the invited address. You’ll receive a one-time link by email.')
}
async function start(){
 if(!valid){showNote('Open the invitation from Rohan to view a selection.');return}
 if(location.origin!==origin){location.replace(path+location.search+location.hash);return}
 history.replaceState(null,'','/invited/#'+id)
 try{
  config=await (await fetch('/__/firebase/init.json',{cache:'no-store'})).json()
  if(config.projectId!=='rohan-sachdeva-portfolio')throw Error()
  form.hidden=false;instruction()
 }catch{showNote('Sign-in is unavailable. Please reload to try again.')}
}
form.onsubmit=async e=>{
 e.preventDefault();$('send').disabled=true
 const email=$('email').value.trim().toLowerCase()
 try{
  if(code){
   const result=await auth('signInWithEmailLink',{email,oobCode:code})
   code='';token=result.idToken;form.hidden=true;form.reset();instruction();await refresh()
  }else{
   await auth('sendOobCode',{requestType:'EMAIL_SIGNIN',email,canHandleCodeInApp:true,continueUrl:path+'?view='+id})
   showNote('Check your inbox and spam folder. Use the link in the message to finish signing in.')
  }
 }catch{code='';instruction();showNote('Sign-in did not complete. Check the address or request a new link later.')}
 finally{$('send').disabled=false}
}
$('leave').onclick=()=>{clear();form.hidden=false;form.reset();showNote('Signed out of this view.')}
addEventListener('pagehide',()=>{clear();form.hidden=!valid;form.reset()})
document.addEventListener('visibilitychange',()=>{if(document.hidden)box.replaceChildren();else if(token)refresh()})
start()
