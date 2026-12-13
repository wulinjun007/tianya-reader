'use strict';
(()=>{
 const find=(q,node=document)=>node.querySelector(q), all=(q,node=document)=>Array.from(node.querySelectorAll(q));
 const report=()=>{let answered=all('.quiz .choice[aria-pressed=true]');find('#attempt').textContent='已判断 '+answered.length+' / 3'+(answered.length?'　·　答对 '+answered.filter(x=>x.dataset.right==='1').length+' 题':'')};
 all('.quiz').forEach(section=>{
   const response=find('.response>div',section),buttons=all('.choice',section);
   buttons.forEach(btn=>btn.onclick=()=>{
     const correct=btn.dataset.right==='1';
     buttons.forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));
     find('b',response).textContent=(correct?'判断正确。':'回到原文再看看。')+' 依据指向 '+find('span',buttons.find(b=>b.dataset.right==='1')).textContent+' 项。';
     response.hidden=false;report();
   });
   find('.again',section).onclick=()=>{buttons.forEach(b=>b.setAttribute('aria-pressed','false'));response.hidden=true;buttons[0].focus();report()};
 });
 if(!find('#player'))return;
 const read=['读入','保留来源','登记 4 行虚构材料的编号。第 1 行是整理标题，不能给它分配作者。','input.json','尚未调用模型'];
 const draft=['提取','本地提取两条判断','只取第 2 行 R17 和第 4 行 A01。第 3 行在提问，跳过。保存原始提取结果和输入摘要。','draft-v1.json','本地提取 1 次'];
 const review=['复核','远端核对文字力度','只发脱敏行与候选卡。复核发言人、地点、时间范围和主张。两条均缺成交证据。','review-v1.json','等待编辑确认'];
 const done=['签收','编辑确认，保留“待证”','把输入版本、修订与签收人绑定。签收的是归属和措辞，预测是否兑现仍待查。相同版本再次提交只返回已有结果。','card.json','演示签收 1 次'];
 const paths={
 ok:[read,draft,review,done],
 timeout:[read,draft,['超时','远端没有按时回应','把任务记为等待复核，保留草稿。先用任务编号查远端结果，状态不明时暂停，不盲目重发。','draft-v1.json','草稿保留 · 签收 0 次'],['恢复','只继续复核','此分支设定为确认远端未完成后重试，复用草稿。遇到不支持幂等的服务，需要人工核对费用与回执。','review-v1.json','本地仍为 1 次'],done],
 reject:[read,draft,['退回','编辑发现原意被改写','模拟候选稿把“冲击”改成“达到”。锁住其余字段，只退回第 4 行的判断，保留退回理由。','review-v1.json','第 4 行待修 · 签收 0 次'],['修订','重新校对一个字段','对照第 4 行恢复原动词。保存新版本，比较差异，交回编辑。第一次复核和旧稿仍可追溯。','review-v2.json','提取 1 次 · 新增修订 1 次'],done]};
 let branch='ok',current=0;
 function draw(){
  const steps=paths[branch],s=steps[current];
  all('[data-branch]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.branch===branch)));
  find('.flowline').replaceChildren(...steps.map((row,n)=>{
   const li=document.createElement('li');li.textContent=row[0];li.className=n<current?'past':n===current?'now':'';
   if(n===current)li.setAttribute('aria-current','step');return li;
  }));
  find('#stepNo').textContent='第 '+(current+1)+' 步，共 '+steps.length+' 步';
  ['#stepTitle','#stepNote','#artifact','#runstate'].forEach((id,n)=>find(id).textContent=s[n+1]);
  find('#back').disabled=current===0;find('#forward').disabled=current===steps.length-1;
  find('#forward').textContent=current===steps.length-1?'已完成':'下一步 →';
 }
 all('[data-branch]').forEach(b=>b.onclick=()=>{branch=b.dataset.branch;current=0;draw()});
 find('#back').onclick=()=>{current--;draw()};find('#forward').onclick=()=>{current++;draw()};find('#restart').onclick=()=>{current=0;draw()};draw();
 all('.copy-instruction').forEach(b=>b.onclick=async()=>{
   const value=find('p',b.parentNode).textContent;try{await navigator.clipboard.writeText(value);b.textContent='指令已复制';setTimeout(()=>b.textContent='复制指令',2000)}catch{window.prompt('复制指令',value)}
 });
 all('.loadshot').forEach(b=>b.onclick=()=>{
  const media=b.parentNode,prev=find('img',media);
  if(prev){prev.remove();b.textContent='查看官方图示';return}
  const img=document.createElement('img');img.alt='项目官方图示';img.referrerPolicy='no-referrer';img.src=b.dataset.img;
  img.onerror=()=>{img.remove();b.textContent='图片暂不可用，可重试或打开来源站'};b.textContent='收起图示';media.appendChild(img)
 });
})();
