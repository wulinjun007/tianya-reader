from pathlib import Path
from html import escape as esc

def lesson_page(sources,library,stories,ext):
    r=sources['house']['url']
    other=next(x['url'] for x in library if '【完整版】2010年' in x['name'])
    def ln(base,start,end,title):
        return ext(base+f'?plain=1#L{start}-L{end}',title)
    def question(n,ask,options,right,analysis,links):
        choices=''.join(f'<button class="choice" data-right="{int(i==right)}" aria-pressed="false"><span>{chr(65+i)}</span>{x}</button>' for i,x in enumerate(options))
        return f'''<section class="quiz" id="test{n}"><span class="eyeline">练习 0{n} / 03</span><h2>{ask}</h2>
        <div role="group" aria-label="{ask}" class="choices">{choices}</div>
        <div class="response" aria-live="polite"><div hidden><b></b><p>{analysis}</p><div class="sourceLinks">{links}</div><button class="again textlink">重新判断</button></div></div></section>'''
    one=question(1,'“北上广至少五年不跌”是谁的判断？',['楼主 kkndme','回帖人 sunxishila','整理本的小标题'],1,
       '第 1650 行是发言人，第 1652 行才是判断。整理者在文件开头说明小标题由自己补写。把网页标题当作署名，会把网友的主张算给楼主。',
       ln(r,1648,1654,'看第 1650 行的署名')+ln(r,1,6,'看编者说明'))
    two=question(2,'同一段话出现在两层楼，可以算两次独立预测吗？',['可以，发言时间不同','只算一次，后面是嵌套引用','按出现的用户名数量计算'],1,
      '带楼层的转写本把原答复列在第 1112 楼。第 1121 楼先引了提问者，再嵌套楼主答复。文本中的时间、提问和回复一致。保留两条出处，统计时只算一个发言事件。',
      ln(other,4893,4907,'第 1112 楼')+ln(other,4971,4984,'第 1121 楼'))
    three=question(3,'2018 年有人留言谈到更高价格，能给预测判对吗？',['可以，价格更高就算命中','可以，读者留言能证明成交','还不能，时间和交易口径都不够'],2,
      '2010 年 9 月 7 日是带楼层转写本给出的日期。按日历推算，两至三年的端点是 2012 年 9 月和 2013 年 9 月。“冲击”没有说明挂牌、实际成交或均价，也没有明确写出单位。2018 年的评论晚于窗口，不能回填缺失记录。结论应为证据不足。',
      ln(other,4893,4911,'对照预测与后来的评论')+ln(r,4248,4254,'另一份文字版'))
    audit=[]
    for i,line in enumerate(Path('data/audit.tsv').read_text().splitlines(),1):
        title,q,ex,rel=line.split('\t')
        audit.append(f'<details class="lens" id="lens{i}"><summary><small>{i:02d}　{title}</small><strong>{q}</strong></summary><p>{ex}</p><a class="textlink" href="{rel}.html">对照阅读 · {stories[rel]["title"]} ›</a></details>')
    return f'''<div class="wrap lessonpage"><div class="mast"><div><div class="eyeline">查证练习　/　天涯房产版</div><h1>一篇长帖，<br>两个人的预测。</h1><p>一段话被转引两次，算几条证据？<br>先独立判断，再回到楼层核对。</p><a class="primary" href="#test1">开始三道题　↓</a></div><div class="editor-image" role="img" aria-label="日落时分的城市天际线，情境配图"></div></div>
    <div class="study"><div class="decknote">整理本标题以 kkndme 为主角，里面同时保留了其他网友的发言。下面的短句经过转述，原始定位随答案展开。答题过程仅在当前页面保留。</div>
    {one}
    <section class="figure"><div class="eyeline">版本对照</div><h2>重复出现的“五万关口”</h2>
    <div class="threads"><div><small>文字整理版 · 4250–4252 行</small><h3>kkndme</h3><p>在回应小区提问时，提到两到三年内可能冲击五万。</p></div>
    <div><small>带楼层转写版 · 1112 楼</small><h3>2010.09.07　12:27</h3><p>楼主答复前还保留了提问者的署名与发问时间。</p><div class="quotation"><small>1121 楼 · 再次出现</small><p>提问者的原话与楼主答复被放进另一条回复。</p></div></div></div></section>
    {two}
    <section class="figure when"><div class="eyeline">时间与证据</div><h2>把日期放回原来的位置</h2>
    <div class="timeline"><div><b>2010.09</b><small>发言</small></div><div><b>2012.09</b><small>两年</small></div><div><b>2013.09</b><small>三年</small></div><div><b>2018.03</b><small>网友评论</small></div></div>
    <p>按转写本标注时间推算。节点等距排布，时间跨度不等。现有材料没有给出期限内的同口径成交记录。</p></section>
    {three}
    <div class="reading-result"><strong id="attempt" role="status">已判断 0 / 3</strong><a class="textlink" href="house.html#practice">写下自己的判断 ›</a></div>
    <details class="lens"><summary><small>查证手记</small><strong>三份文件，证据强度有何不同？</strong></summary>
    <p>第一份为带部分网友回复的文字整理本。第二份从 PDF 转写，补出了楼层与日期。第三份以“楼主版”命名，本次按“华清嘉园”未找到匹配。转写遗漏或版次差异都可能造成空缺。文件名里的“完整版”也无法证明楼层齐全。</p>
    <p>前两份可以互查文本位置，仍可能共享同一个来源。原站快照、当期交易记录与第三方整理本承担的证明任务不同。署名可定位，预测是否兑现仍待查。</p>
    <div class="sourceLinks">{ext(r,'文字整理本')}{ext(other,'带楼层转写本')}{ext(next(x['url'] for x in library if '【楼主版】2010年' in x['name']),'楼主版')}{ext('https://www.w3.org/TR/prov-dm/','来源描述方法 · W3C PROV')}</div></details>
    <div class="nextplate"><div><small>换个角度</small><h3>如果让 AI 核对这段话呢？</h3></div><a class="primary" href="lab.html">看工作流 ›</a></div>
    <section id="audit"><h2>20 个追问，检查自己的判断</h2><p>每次挑一个最可能改变结论的问题。先说出一条会让你改口的证据，再回去读原文。</p>
    {''.join(audit)}
    <p class="credits">这些问题是编辑练习。{ext('https://www.behaviormodel.org/','福格行为模型')}{ext('https://www.ihi.org/library/tools/pareto-chart','帕累托图')}　<a class="textlink" href="models.html">查看 100 个模型 ›</a></p></section></div></div>'''
