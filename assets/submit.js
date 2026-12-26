// Drafts stay in this tab until the reader chooses a destination.
(()=>{
'use strict'
const el=id=>document.getElementById('oxr-'+id)
const form=el('form')
const slug=document.querySelector('[data-ox-corrections]')?.dataset.oxCorrections
if(!form||!slug||!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug))return
const fields=[el('claim'),el('proposal'),el('source')]
const publicMode=()=>form.elements.channel.value==='public'
const button=el('send'),status=el('status')
let draft=null
function reset(){
  const pub=publicMode()
  draft=null
  status.textContent=''
  el('long').hidden=true
  el('public').hidden=!pub
  el('private').hidden=pub
  button.textContent=pub?'Review on GitHub ↗':'Send privately'
}
function prepare(){
  const [claim,change,reference]=fields.map(f=>f.value.trim())
  const body=['Article: https://oxresearch.org/research/'+slug+'/','','Passage or figure',claim,'','Proposed correction',change,'','Evidence',reference].join('\n')
  const url=new URL('https://github.com/joesherwood-ox/oxresearch/issues/new')
  url.searchParams.set('title','[Correction] '+slug)
  const short=url.toString()
  url.searchParams.set('body',body)
  return {short,body,url:url.toString()}
}
form.addEventListener('input',e=>{
  if(e.target===el('copy'))return
  e.target.setCustomValidity?.('')
  reset()
})
form.addEventListener('change',e=>{if(e.target.name==='channel')reset()})
el('copy-btn').onclick=async()=>{
  el('copy').select()
  try{await navigator.clipboard.writeText(el('copy').value);status.textContent='Copied. Paste it in the GitHub description before creating the report.'}
  catch{status.textContent='The text is selected. Use your device’s Copy command.'}
}
form.addEventListener('submit',async e=>{
  e.preventDefault()
  for(const field of fields){
    if(field.value.trim().length<field.minLength){
      field.setCustomValidity('Please add enough detail to identify the claim and source.')
      field.reportValidity()
      return
    }
  }
  if(publicMode()){
    const data=prepare()
    const long=data.url.length>1850
    if(long&&draft!==data.body){
      draft=data.body
      el('copy').value=data.body
      el('long').hidden=false
      button.textContent='Open GitHub ↗'
      status.textContent='This report is too long for a prefilled link. Copy it first, then open GitHub.'
      el('copy-btn').focus()
      return
    }
    const link=document.createElement('a')
    link.href=long?data.short:data.url
    link.target='_blank'
    link.rel='noopener noreferrer'
    link.textContent='Open the GitHub draft'
    status.replaceChildren('Finish on GitHub to submit. If a tab didn’t open, ',link,'.')
    link.click()
    return
  }
  const payload=new FormData(form)
  const inputs=[...form.elements]
  inputs.forEach(i=>i.disabled=true)
  button.textContent='Sending…'
  status.textContent=''
  try{
    const r=await fetch(form.action,{method:'POST',body:payload,credentials:'omit',headers:{Accept:'application/json'}})
    if(!r.ok||!(await r.json()).ok)throw Error()
    fields.forEach(i=>i.value='')
    status.textContent='Sent privately to the editors. Your report is outside the public review queue.'
  }catch{
    status.textContent='We could not confirm delivery. Your text is still here. You can also email contact@oxresearch.org.'
  }finally{
    inputs.forEach(i=>i.disabled=false)
    button.textContent='Send privately'
  }
})
el('channel').hidden=false
reset()
})()
