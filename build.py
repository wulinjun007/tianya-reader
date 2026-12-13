"""Build the reading room from data, with no third-party dependencies."""
import json, os, re, math
from pathlib import Path
from html import escape as e
os.chdir(Path(__file__).parent)
def read(name):
    return json.loads(Path('data/'+name+'.json').read_text())
refs,world,library,plan,models=[read(n) for n in ('refs','world','library','plan','models')]
def keyed(seq):return {item['id']:item for item in seq}
A=keyed(refs)
W=keyed(world)
stories=[]
for raw in Path('data/readings.txt').read_text().strip().split('@')[1:]:
    meta,lead,*body,q,ans=raw.strip().splitlines()
    id,group,photo,title,deck,nums=meta.split('|')
    stories.append(dict(id=id,group=group,photo=int(photo),title=title,deck=deck,lead=lead,
        body=body,question=q[2:],answer=ans[2:],models=[int(n) for n in nums.split(',')],ref=A[id],world=W[id],mins=max(3,math.ceil(len(raw+str(W[id]))/380))))
assert len(stories)==len(A)==len(W)==13 and len(library)==161 and len(plan)==21 and [m['n'] for m in models]==list(range(1,101))
S=keyed(stories)
files=[('index','经典导读'),('check','查证练习'),('world','全球对读'),('models','思维模型'),('plan','学习计划'),('library','资料库'),('lab','AI 工作流')]
icons={
'search':'<circle cx="10.5" cy="10.5" r="7.5"/><path d="m16.5 16.5 5 5"/>',
'save':'<path d="M6 3h12a1 1 0 0 1 1 1v17l-7-4.65L5 21V4a1 1 0 0 1 1-1Z"/>',
'next':'<path d="m9 5 7 7-7 7"/>','prev':'<path d="m15 5-7 7 7 7"/>',
'arrow':'<path d="M3 12h17m-6-7 7 7-7 7"/>','close':'<path d="m5 5 14 14M5 19 19 5"/>',
'ext':'<path d="M5 19 19 5M6 5h13v13"/>','menu':'<path d="M3 7h18M3 16h18"/>',
'check':'<path d="m4 12 5 5 11-11"/>','share':'<path d="M5 10H3v11h18V10h-2m-7 4V2m-5 5 5-5 5 5"/>',
'download':'<path d="M4 16v5h16v-5M12 3v13m-5-5 5 5 5-5"/>'}
def ic(n):return f'<svg viewBox="0 0 24 24" class="icon {n}" aria-hidden="true">{icons[n]}</svg>'
def url(t):return 'models.html#m'+t.split('-')[1] if t.startswith('model-') else t+'.html'
def ext(path,txt):return f'<a class="out" href="{e(path)}" target="_blank" rel="noopener noreferrer">{e(txt)} {ic("ext")}</a>'
def save(id):return f'<button class="bookmark round" data-save="{id}" aria-label="收藏{e(S[id]["title"])}" aria-pressed="false">{ic("save")}</button>'
def picture(p):
    if p==12:return '<div class="cover lake" aria-hidden="true"></div>'
    return f'<div class="cover" aria-hidden="true"><div class="sprite" style="--x:{p%4};--y:{p//4}"></div></div>'
def page(name,title,content,section='',desc='在这里读天涯经典长帖，对照全球研究与文学作品，练习独立思考。'):
    full=title+' · 天涯拾遗'
    nav=''.join('<a '+('aria-current="page" ' if i==(section or name) else '')+'href="'+i+'.html'+('#stories' if i=='index' else '')+'">'+t+'</a>' for i,t in files)
    html=f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(full)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://wulinjun007.github.io/tianya-reader/assets/lake.webp">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/site.css"><link rel="stylesheet" href="assets/lessons.css"><script defer src="assets/search-index.js"></script><script defer src="assets/site.js"></script>{'<script defer src="assets/lessons.js"></script>' if name in ('lab','check') else ''}</head>
<body data-page="{name}"><a class="skip" href="#main">跳到正文</a>
<header class="bar"><div class="wrap top"><a class="brand" href="index.html"><img src="assets/mark.svg" width="31" height="31" alt="">天涯拾遗</a>
<nav id="nav" aria-label="主导航">{nav}</nav>
<div class="tools"><button id="searchButton" aria-label="站内搜索" title="站内搜索 ( / )">{ic('search')}</button>
<a href="saved.html" aria-label="我的收藏与笔记" title="我的收藏与笔记" class="shelf">{ic('save')}<i hidden></i></a>
<button id="menu" aria-label="导航菜单" aria-expanded="false" aria-controls="nav">{ic('menu')}</button></div></div></header>
<main id="main">{content}</main>
<footer><div class="wrap"><div><strong>天涯拾遗</strong> 独立阅读项目 · 与天涯社区无隶属关系</div><div><a href="library.html#about">资料说明</a><a href="saved.html">我的笔记</a><a target="_blank" rel="noopener" href="https://github.com/wulinjun007/tianya-reader">GitHub {ic("ext")}</a></div></div></footer>
<dialog id="searchDialog" aria-label="站内搜索"><div class="searchTop">{ic('search')}<input type="search" id="query" aria-label="搜索导读、全球资料、模型和篇名" placeholder="搜索导读、资料、模型和篇名" autocomplete="off"><button class="round" aria-label="关闭搜索" id="closeSearch">{ic('close')}</button></div><div id="results" aria-live="polite"></div></dialog><div id="toast" role="status"></div></body></html>'''
    Path(name+'.html').write_text(html)
def filters(groups):
    return '<div class="filters" aria-label="按主题筛选">'+''.join(f'<button data-group="{g}" aria-pressed="{str(i==0).lower()}">{g}</button>' for i,g in enumerate(['全部']+list(dict.fromkeys(groups))))+'</div>'
def header(title,blurb):return f'<div class="heading"><h1>{title}</h1><p>{blurb}</p></div>'
def card(s):
    id=s['id']
    return f'''<article class="card item" data-category="{s['group']}" data-id="{id}"><a href="{id}.html">{picture(s["photo"])}
    <div class="caption"><div class="meta"><b>{s['group']}</b><span>{s['mins']} 分钟</span></div><h3>{s['title']}</h3><p>{s["deck"]}</p></div></a>{save(id)}</article>'''
def notes(k,label):
    return f'<div class="notes"><label for="note-{k}">{label}</label><textarea rows="4" id="note-{k}" data-note="{k}" placeholder="写下一个观察、一条证据，或一个还没想明白的问题。"></textarea><small>仅保存在当前浏览器，可在「我的笔记」中导出。</small></div>'
def model(n):return f'<a href="models.html#m{n}">{e(models[n-1]["name"])} {ic("next")}</a>'
def world_detail(w):
    return f'''<div class="global"><div class="kicker">{e(w["region"])} · {e(w["org"])}</div><h3>{e(w["title"])}</h3>
    <p>{e(w["description"])}</p><p><b>对照着读</b>　{e(w["compare"])}</p><p><b>适用边界</b>　{e(w["limit"])}</p>{ext(w["url"],'查看原始资料'+('（PDF）' if w['url'].endswith('.pdf') else ''))}</div>'''
hero=f'''<section class="hero"><div><h1>重读天涯</h1><p>从 13 篇经典长帖出发，读懂观点背后的思路。</p>
<div class="cta"><a class="primary" id="start" href="house.html">开始阅读 {ic("arrow")}</a><a href="plan.html" class="textlink">21 天学习计划 {ic("next")}</a></div></div></section>'''
page('index','重读天涯',hero+f'''<div class="wrap home" id="stories"><a class="featurelink" href="check.html"><svg viewBox="0 0 78 36" aria-hidden="true"><path d="M30 27H14l-8 6 1-9C-6 5 8 1 19 1h11c18 0 19 26 0 26" fill="#d7e9ff"/><path d="M46 30h13l8 5-1-8c11-18-3-22-13-22h-8c-18 0-18 25 1 25" fill="#1d69b4"/><path d="M43 15h14m-14 5h9" stroke="white" stroke-width="2.5" stroke-linecap="round"/></svg><em>查证练习</em><strong>“北上广五年不跌”，真是楼主说的吗？</strong><span class="textlink">回到原文找答案　›</span></a><div class="sectiontop"><h2>经典导读</h2>{filters(s["group"] for s in stories)}</div>
<div class="cards">{''.join(map(card,stories))}</div>
<div class="endlink"><h2>想找更多长帖？</h2><a class="textlink" href="library.html">浏览 161 条存档目录 {ic("next")}</a></div></div>''')
for idx,s in enumerate(stories):
    id=s['id']; r=A[id]; w=W[id]; nxt=stories[(idx+1)%len(stories)]
    body=''.join(f'<h2>{e(t[2:])}</h2>' if t.startswith('# ') else f'<p>{e(t)}</p>' for t in s['body'])
    alt=next((i['url'] for i in library if i['name'].find(dict(house='【楼主版】2010',dapeng='大鹏金翅明王合集',career='社会不教',debate='周公子',narrator='我只是',phone='他手机',room='客房——',history='英雄末路',plant='灵宠',moon='小月月').get(id,'XXXX'))!=-1),None)
    headline = e(s['title']).replace('，','，<span class="clause">',1) + ('</span>' if '，' in s['title'] else '')
    page(id,s['title'],f'''<article class="reading narrow"><div class="readingtop"><a class="textlink" href="index.html#stories">{ic('prev')} 经典导读</a><div>{save(id)}<button class="round" id="share" aria-label="复制文章链接">{ic("share")}</button></div></div>
    <div class="meta"><b>{s['group']}</b><span>约 {s['mins']} 分钟</span></div>
    <h1>{headline}</h1><p class="lead">{s["lead"]}</p>
    <div class="source"><div>{picture(s["photo"])}</div><div><small>本篇选读 · {e(r['by'])}</small><h3>《{e(r["title"])}》</h3><p>{e(r["locator"])}</p>
    <div class="sourceLinks">{ext(r['url'],'打开存档'+('（RAR）' if '.rar' in r['url'] else ''))}{ext(alt,'另一个文字版') if alt else ''}</div></div></div>
    <details class="version"><summary>版本与定位说明</summary><p>{e(r['note'])} 这是第三方整理本，未核定全部楼层。下文是本站导读，练习场景为举例。</p></details>
    <div class="prose">{body}<h2 id="world">全球对读</h2>{world_detail(w)}
{'<a class="textlink" href="check.html">回到楼层核对两条预测 ›</a>' if id=='house' else ''}
    <h2 id="practice">试着写一写</h2><p>{s["question"]}</p>
    <details class="answer"><summary>看一种写法</summary><p>{s["answer"]}</p></details>
    {notes(id,'我的读书笔记')}</div><div class="related"><strong>相关思维模型</strong><div>{''.join(map(model,s["models"]))}</div></div>
    <a class="upnext" href="{nxt["id"]}.html"><div><small>下一篇</small><h3>{nxt["title"]}</h3></div>{ic("arrow")}</a></article>''','index',s['lead'])
def searchbar(t):
    return f'<div class="localSearch">{ic("search")}<input id="filter" type="search" placeholder="{t}" aria-label="{t}"></div>'
empty='<div class="empty" hidden><h3>没有匹配的结果</h3><button class="textlink reset">清空筛选</button></div>'
def row(s):
    id=s['id']
    return f'''<details class="row item" id="w-{id}" data-category="{s["group"]}"><summary>{picture(s["photo"])}<div><small>{e(s["deck"])}　×　{e(W[id]["region"])}</small><h3>{e(W[id]["title"])}</h3></div>{ic('next')}</summary>
    <div class="expand">{world_detail(W[id])}<a class="textlink" href="{id}.html">读本站导读 {ic("next")}</a></div></details>'''
page("world","全球对读",'<div class="wrap sub">'+header('全球对读','一篇天涯帖，一份来自别处的资料。展开任意一组，看看相似的问题有哪些不同的问法。')+filters(s['group'] for s in stories)+'<div class="rows">'+''.join(row(s) for s in stories)+'</div></div>')
def modelrow(m):
    n=m['n']
    related=''.join(f'<a href="{s["id"]}.html">{s["title"]} {ic("next")}</a>' for s in stories if n in s["models"])
    return f'''<details class="row item concept" data-category="{m['group']}" id="m{n}"><summary><span class="num">{n:02d}</span><h3>{e(m["name"])}</h3><small>{m['group']}</small>{ic("next")}</summary>
    <div class="expand"><p>{e(m["meaning"])}</p><p><b>试一试</b>　{e(m['example'])}</p><p><b>容易误用的地方</b>　{e(m['pitfall'])}</p>
    <div class="sourceLinks">{ext(m['url'],m['source'] or '相关资料') if m['url'] else ''}{related}</div></div></details>'''
page("models","思维模型",'<div class="wrap sub">'+header('100 个思维模型','从一句话到一个练习，学会判断什么时候能用，什么时候该停下来。')+searchbar("搜索名称、情境或误区")+filters(m['group'] for m in models)+
    '''<p class="caution">沿用《万物皆模型》流传目录，本站重写释义与练习。部分名称是通俗比喻，不能当作经验证实的定律。<a href="library.html#screens">了解来历</a></p>'''+empty+'<div class="rows">'+''.join(map(modelrow,models))+'</div></div>')
weeks=['读懂一场房价争论','看见起跑线的差别','把九个模型用一遍','拆解利益与流动','给故事换一种写法','复盘一次旧预测','写下自己的选择']
def lesson(d):
    n=d['day']; t=d['target']
    refs=''.join(map(model,{7:[1,2,4],8:[6,7,48],9:[13,25,56]}.get(n,[int(t.split('-')[1])] if '-' in t else []))) if t.startswith('model-') else f'<a href="{t}.html">{S[t]["title"]} {ic("next")}</a>'
    return f'''<details class="row lesson" id="day{n}"><summary><span class="num">{n:02d}</span><h3>{d['title']}</h3><span class="doneflag" hidden>已完成</span>{ic("next")}</summary>
    <div class="expand"><p>{d['task']}</p><div class="sourceLinks">{refs}</div><p><b>今天留下</b>　{d['output']}</p>
    {notes('day'+str(n),'第 '+str(n)+' 天的练习')}<button class="primary complete" aria-pressed="false" data-day="{n}">标为完成</button></div></details>'''
page('plan','21 天学习计划','<div class="wrap sub plan">'+header("21 天学习计划","每天读一段，写一点。用三周时间，从第一次提问走到一份自己的决策复盘。")+
    '''<div class="progress"><div><strong id="count">已完成 0 / 21 天</strong><button class="textlink" id="continue">继续学习</button></div><progress value="0" max="21" aria-label="学习进度"></progress><small>进度和笔记存于本浏览器。可到 <a href="saved.html">我的笔记</a> 导出。</small></div>'''+
    ''.join(f'<section><h2>{t}</h2><div class="rows">'+''.join(lesson(d) for d in plan[i*3:i*3+3])+'</div></section>' for i,t in enumerate(weeks))+'</div>')
page('saved','我的收藏与笔记','<div class="wrap sub">'+header('我的收藏与笔记','记录只保存在这台设备的当前浏览器里。清除网站数据或结束隐私会话前，请导出一份副本。')+f'''
    <a class="textlink" href="plan.html" id="planLink">查看学习计划 {ic("next")}</a>
    <h2 class="shelfhead">收藏的导读</h2><div id="bookEmpty" class="empty" hidden>阅读时轻点书签，就能把文章留在这里。<a href="index.html#stories">浏览导读</a></div>
    <div class="cards">{''.join(map(card,stories))}</div><div class="sectiontop"><h2>我的笔记</h2><button class="textlink" id="export">导出学习记录 {ic("download")}</button></div>
    <div id="entries"></div></div>''')
projects=[
('kkndmetianya/kkndme_tianya','读房价长帖','整理者补了小标题，也收入部分网友的回复。用原帖编号 252774 辨认同题版本。'),
('als3453/Collection_TianYa','核 PDF 页码','本辑十篇导读使用这里的 PDF。页码以文件为准，转抄时的楼层和署名需要另核。'),
('gaoshilei/tianya-bak','找板块旧档','《宜昌鬼事》和《我当道士那些年》在莲蓬鬼话相关目录里。压缩文件一般无法直接预览。'),
('OpenXinsheng/tianya','检索长帖','本站 161 条题名来自此仓库。仓库从 PDF 转换文字，遇到错字或漏行再回看页面图像。'),
('jiji262/tianya-docs','核对别名','综合目录适合寻找别名和系列名。部分内容指向外部存储，未逐篇校读。'),
('LaryTesla/tianya-kkndme','比对楼主版','项目以楼主回复为主。遇到突然转折，回到带有提问的版本找上一层。'),
('CyberCommy/tianya','按旧版块追溯','另一条社区存档线索。先找板块和旧帖名，再与单篇整理版交叉核对。'),
('exposir/supernatural_tianya','比较单帖整理','保留原帖地址的民俗故事样本，可以练习区分回帖与故事正文。'),
('ruanxiaoer888/TianyaDivinePosts','寻找相近篇名','按项目展示的目录查找具体题名。重名文件和号称完整版的文件都需要比对首尾。')]
def libitem(x,i):
    return f'<div class="item libitem" id="l{i}" data-category="{x["group"]}">{ext(x["url"],x["name"])}<small>{x["group"]}</small></div>'
about=f'''<section id="about" class="info"><h2>这批帖子从哪里来？</h2>
<p>天涯社区于 1999 年在海南创办。长帖往往由楼主、回帖人和后来整理的人共同塑造。2023 年社区暂停访问，2026 年 6 月公告提出先开放部分精华帖浏览。不能由此推定旧站每一层回帖都已恢复。</p>
<div class="sourceLinks">{ext('https://static.nfnews.com/content/202606/04/c12496096.html','南方+ · 创始人采访')}{ext('https://www.tianya.net/','天涯社区')}{ext('https://m.jiemian.com/article/14511572.html','重启公告报道')}</div>
<h3>如何找到更早的版本</h3>
<p>先用题名里最特别的几个字和作者网名检索。记录旧网址、版块、帖号与楼层。拿房价帖为例，保留 post-house-252774-1.shtml 中的数字，换一个标题仍可追踪同一条线索。</p>
<p>用网页时光机查看旧网址的快照，核对网页标题、日期和正文。能看到第一页不代表后面也保存了。把没有捕获的页码留空，再拿截取版、带回帖版和只看楼主版比较。</p><div class="sourceLinks">{ext('https://web.archive.org/web/*/http://bbs.tianya.cn/post-house-252774-1.shtml','尝试查找旧快照')}{ext('https://help.archive.org/help/using-the-wayback-machine/','Internet Archive 使用说明')}</div>
<h3 id="screens">截图、转述与模型目录</h3>
<p>收到一张截图，先看昵称、时间和上下楼是否在画面内。用 OCR 识别后，逐字核对否定词、数字和人名，再用两处不连续的短语找对应段落。只找到转发时，写成“据转发者整理”。不要据此确认原作者或首发时间。</p>
<p>“突破原有圈层”可以改写成两个练习，自己拆一次难题，再请有经验的人示范一次，比较两人先问的问题。“黑色生命力”则是一种流传的比喻。两者都缺少完整原帖上下文，不能据此断言挫折一定带来成长。</p>
<p>本网站的 100 项目录取自流传版《万物皆模型》。另一份以天涯名义流传的百条清单用词和排序不同，未混入。本站为每项重新编写解释、误区和应用场景。模型页给出的外链用于理解概念，不为整份清单背书。</p>
{ext("https://tool.lu/deck/Gd/detail","目录参考 · Tool.lu")}
<h3>怎样使用这座资料库</h3>
<p>文章内标注的页码对应固定版本。外链归原作者和整理者所有，部分大文件需在原站查看。图像为 AI 创作的情境配图，不是历史照片。站内不收集姓名，也不会把笔记上传至仓库。请勿在共用设备记录私人资料。</p></section>'''
page('library','资料库','<div class="wrap sub">'+header('资料库','161 个存档文件，按原目录保留不同版本。点击题名可前往 GitHub 查看第三方整理本。')+
    '<div class="jump"><a href="#projects">GitHub 项目 ↓</a><a href="#about">查找旧帖的方法 ↓</a></div>'+
    searchbar('搜索存档题名，如“天津刑警”')+filters(x['group'] for x in library)+
    '<p class="caution">按文件名归类，未逐篇核实。题名保留原有观点和用词，涉及投资或健康的旧帖仅供历史阅读。</p>'+empty+
    '<div id="libraryList">'+''.join(libitem(x,i) for i,x in enumerate(library))+'</div><button class="more" id="more">查看更多</button>'+
    '<section id="projects"><h2>GitHub 项目</h2><div class="projects">'+''.join(f'<div><b>{a}</b>{ext("https://github.com/"+u,u)}<p>{v}</p></div>' for u,a,v in projects)+'</div></section>'+about+'</div>')
entries=[]
def entry(group,title,link,extra):
    entries.append([group,title,link,extra])
for s in stories:
    entry('经典导读',s['title'],url(s['id']),' '.join([s['group'],s['ref']['title'],s['ref']['by'],s['deck'],s['lead'],*s['body']]))
for w in world:entry('全球对读',w['title'],'world.html#w-'+w['id'],' '.join([w['region'],w['org'],w['description'],w['compare']]))
for m in models:entry('思维模型',m['name'],'models.html#m'+str(m['n']),m['group']+m['meaning']+m['example']+m['pitfall'])
for d in plan:entry('学习计划',f'第 {d["day"]} 天 · '+d['title'],'plan.html#day'+str(d['day']),d['task'])
for i,x in enumerate(library):entry('存档目录',x['name'],'library.html#l'+str(i),x['group'])
for u,a,v in projects:entry('GitHub 项目',u,'library.html#projects',a+v)
entry('资料说明','查找旧帖、截图 OCR 与思维模型','library.html#about','天涯社区 1999 网页时光机 黑色生命力 圈层')
from editorial.lab import lab_page
from editorial.lesson import lesson_page
from editorial.results import trial_log
flows=read('workflows')
lenses=Path('data/audit.tsv').read_text().splitlines()
assert len(lenses)==20 and len(set(p['repo'] for p in flows))==20
page('check','查证练习',lesson_page(A,library,S,ext),desc='用三个问题核对论坛发言人、引文和时间窗口。')
page('lab','AI 工作流图鉴',lab_page(flows,ext).replace('<div id="runreport"></div>',trial_log()),desc='用两条虚构预测比较 20 个工作流项目，演示任务交接和恢复。')
entry('查证练习','北上广至少五年不跌，是谁的判断？','check.html#test1','房价 kkndme sunxishila 查证 署名 转述 五万 预测')
entry('AI 工作流','模型超时和人工退回','lab.html#player','智能体 路由 故障 演示 重试')
entry('AI 工作流','同题试跑记录','lab.html#runreport','本地模型 远端 审查 复核 断点 试跑 Ollama')
for n,row in enumerate(lenses,1):
    title,ask,example,_=row.split(chr(9))
    entry('查证练习',title+' · '+ask,'check.html#lens'+str(n),example)
for n,p in enumerate(flows,1):entry('AI 工作流',p['name'],'lab.html#flow'+str(n),p['repo']+' '+p['borrow'])
Path('assets/search-index.js').write_text('const indexData='+json.dumps(entries,ensure_ascii=False)+';\n')
