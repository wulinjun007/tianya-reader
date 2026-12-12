'use strict';
const $=(s,base=document)=>base.querySelector(s), $$=(s,base=document)=>Array.from(base.querySelectorAll(s));
const page=document.body.dataset.page, storeKey='tianya-reader.v1';
const el=(tag,txt,cls='')=>{const n=document.createElement(tag);n.textContent=txt;n.className=cls;return n};
const link=(label,path)=>{const a=el('a',label);a.href=path;return a};
let timer;
function toast(t){
  const n=$('#toast'); n.textContent=t;n.classList.add('show');
  clearTimeout(timer);timer=setTimeout(()=>n.classList.remove('show'),2200);
}
function fromDisk(){
  try {const d=JSON.parse(localStorage.getItem(storeKey))||{};
    return {saved:Array.isArray(d.saved)?d.saved:[],notes:d.notes||{},days:Array.isArray(d.days)?d.days:[],last:d.last||''};
  }catch{return {saved:[],notes:{},days:[],last:''}}
}
let state=fromDisk();
function persist(){
  try{localStorage.setItem(storeKey,JSON.stringify(state));return true}
  catch{toast('浏览器无法保存，请先复制笔记');return false}
}
const articleEntries=indexData.filter(x=>x[0]==='经典导读');
const names=new Map(indexData.filter(x=>x[0]==='学习计划'||x[0]==='经典导读').map(x=>[x[2].replace('plan.html#','').replace('.html',''),x[1]]));
function sync(){
  $$('.bookmark').forEach(b=>{
    const id=b.dataset.save, saved=state.saved.includes(id);
    b.setAttribute('aria-pressed',String(saved)); b.setAttribute('aria-label',(saved?'取消收藏':'收藏')+'《'+names.get(id)+'》');b.title=saved?'取消收藏':'收藏导读';
  });
  $('.shelf i').hidden=!state.saved.length&&!Object.keys(state.notes).length;
  if(page==='saved'){
    $$('.card').forEach(c=>c.hidden=!state.saved.includes(c.dataset.id));
    $('#bookEmpty').hidden=state.saved.length>0;
    $('#planLink').firstChild.textContent='学习计划 · 已完成 '+state.days.length+' / 21 天 ';
    const out=$('#entries');out.replaceChildren();
    for(const [k,v] of Object.entries(state.notes)){
      if(!names.has(k)||!v.trim())continue;
      const item=el('div','','savednote'),a=link(names.get(k)+' ›',k.startsWith('day')?'plan.html#'+k:k+'.html#practice');
      a.className='textlink';item.append(a,el('p',v));out.append(item);
    }
    if(!out.children.length)out.append(el('div','在导读和每日练习中写下的笔记，会出现在这里。','empty'));
  }
  if(page==='plan'){
    const count=state.days.length;$('#count').textContent='已完成 '+count+' / 21 天';$('progress').value=count;
    $('#continue').textContent=count===21?'回顾第一天 ›':count?'继续学习 ›':'开始第一天 ›';
    $$('.complete').forEach(btn=>{
      const y=state.days.includes(+btn.dataset.day);btn.textContent=y?'✓ 已完成 · 撤销':'标为完成';btn.setAttribute('aria-pressed',String(y));$('.doneflag',btn.closest('details')).hidden=!y;
    });
  }
  if(page==='index'&&articleEntries.some(a=>a[2]===state.last+'.html')){
    $('#start').href=state.last+'.html';$('#start').firstChild.textContent='继续阅读 ';$('#start').title=names.get(state.last);
  }
}
if($('.reading')){state.last=page;persist()}
$$('.bookmark').forEach(b=>b.addEventListener('click',()=>{
  let id=b.dataset.save,del=state.saved.includes(id);
  state.saved=del?state.saved.filter(i=>i!==id):[id,...state.saved];
  if(persist())toast(del?'已取消收藏':'已加入我的收藏');sync();
}));
$$('[data-note]').forEach(t=>{
  const key=t.dataset.note;t.value=state.notes[key]||'';
  t.addEventListener('input',()=>{
    if(t.value.trim())state.notes[key]=t.value;else delete state.notes[key];
    $('small',t.parentNode).textContent=persist()?'已存到当前浏览器 · 可在「我的笔记」导出':'保存失败，请先复制笔记。';
    sync();
  })
});
$('#export')?.addEventListener('click',()=>{
  const lines=['# 天涯拾遗 · 学习记录','','已完成 '+state.days.length+' / 21 天','','## 21 天学习计划',''];
  for(let i=1;i<=21;i++)lines.push('- ['+(state.days.includes(i)?'x':' ')+'] '+names.get('day'+i));
  lines.push('','## 我的收藏','');
  for(const id of state.saved)if(names.has(id))lines.push('- '+names.get(id)+'  https://wulinjun007.github.io/tianya-reader/'+id+'.html');
  lines.push('','## 读书与练习笔记','');
  for(const [k,v] of Object.entries(state.notes))if(names.has(k))lines.push('### '+names.get(k),'',v,'');
  const objectUrl=URL.createObjectURL(new Blob([lines.join('\n')],{type:'text/plain;charset=utf-8'}));
  const a=link('导出',objectUrl);a.download='天涯拾遗-学习记录.txt';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(objectUrl),4000);
});
$('#share')?.addEventListener('click',async()=>{
  try{await navigator.clipboard.writeText(location.href);toast('文章链接已复制')}
  catch{window.prompt('复制文章链接',location.href)}
});
$$('.complete').forEach(btn=>btn.addEventListener('click',()=>{
  const d=+btn.dataset.day,undo=state.days.includes(d);state.days=undo?state.days.filter(x=>x!==d):[...state.days,d];
  if(persist())toast(undo?'已撤销完成标记':state.days.length===21?'21 天练习全部完成':'第 '+d+' 天已完成');sync();
}));
$('#continue')?.addEventListener('click',()=>{
  const day=$$('.complete').find(b=>!state.days.includes(+b.dataset.day));
  const id='day'+(day?.dataset.day||'1');
  if(location.hash==='#'+id)showDeepLink();else location.hash=id;
});
$('#menu').addEventListener('click',()=>$('#menu').setAttribute('aria-expanded',String($('#nav').classList.toggle('open'))));
function closeMenu(){$('#nav').classList.remove('open');$('#menu').setAttribute('aria-expanded','false')}
document.addEventListener('click',ev=>{if(!ev.target.closest('#menu'))closeMenu()});
const dialog=$('#searchDialog'),query=$('#query'),results=$('#results');
const normalize=q=>q.toLowerCase().replace(/\s+/g,'');
function search(){
  const q=normalize(query.value);
  const hits=q?indexData.map(a=>[a,normalize(a[1]).includes(q)?0:normalize(a.join(' ')).includes(q)?1:2]).filter(x=>x[1]<2).sort((a,b)=>a[1]-b[1]).map(x=>x[0]):indexData.filter(x=>['house.html','intern.html','models.html#m48','plan.html#day1','world.html#w-room','library.html#projects'].includes(x[2]));
  results.replaceChildren(el('small',q?hits.length?'找到 '+hits.length+' 条结果':'没有匹配的结果，请尝试“房价”“寒门”或“机会成本”。':'推荐阅读'));
  for(const [type,title,path] of hits){
    const a=link(title,path);a.prepend(el('span',type));
    a.addEventListener('click',()=>{
      dialog.close();
      if(a.pathname===location.pathname&&a.hash&&a.hash===location.hash)setTimeout(showDeepLink,0)
    });
    results.append(a);
  }
  dialog.scrollTop=0;
}
function openSearch(){closeMenu();query.value='';search();dialog.showModal();query.focus()}
$('#searchButton').addEventListener('click',openSearch);$('#closeSearch').addEventListener('click',()=>dialog.close());
dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});query.addEventListener('input',search);
query.addEventListener('keydown',e=>{if(e.key==='Enter')$('a',results)?.click()});
document.addEventListener('keydown',e=>{
  if(e.key==='Escape')closeMenu();
  if((e.key==='/'||((e.ctrlKey||e.metaKey)&&e.key==='k'))&&!dialog.open&&!e.target.matches('textarea,input')){e.preventDefault();openSearch()}
});
let category='全部',displayCount=20;
const filter=$('#filter'),items=$$('.item'),pills=$$('[data-group]');
function applyFilter(){
  if(!pills.length)return;
  const q=normalize(filter?.value||'');let n=0;
  for(const x of items){
    const ok=(category==='全部'||x.dataset.category===category)&&(!q||normalize(x.textContent).includes(q));
    if(ok)n++;
    x.hidden=!ok||(page==='library'&&n>displayCount);
  }
  pills.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.group===category)));
  if($('.empty'))$('.empty').hidden=n>0;
  const more=$('#more');if(more){more.hidden=n<=displayCount;more.textContent='查看更多 · 还有 '+Math.max(0,n-displayCount)+' 条'}
}
function reset(){category='全部';if(filter)filter.value='';displayCount=20;applyFilter()}
pills.forEach(b=>b.addEventListener('click',()=>{category=b.dataset.group;displayCount=20;applyFilter()}));
filter?.addEventListener('input',()=>{displayCount=20;applyFilter()});$('.reset')?.addEventListener('click',reset);
$('#more')?.addEventListener('click',()=>{displayCount+=30;applyFilter()});
function showDeepLink(){
  const id=location.hash.slice(1),target=document.getElementById(id);
  if(!target)return;
  if(target.classList.contains('item')&&target.hidden){
    reset();if(page==='library'){displayCount=Math.max(20,items.indexOf(target)+10);applyFilter()}
  }
  if(target.tagName==='DETAILS')target.open=true;
  requestAnimationFrame(()=>target.scrollIntoView({block:'start'}))
}
window.addEventListener('hashchange',showDeepLink);
window.addEventListener('pageshow',()=>{state=fromDisk();sync()});
window.addEventListener('storage',ev=>{if(ev.key===storeKey){state=fromDisk();sync()}});
sync();applyFilter();showDeepLink();
