from html import escape as e

def lab_page(projects,ext):
    links=[];cards=[]
    for i,p in enumerate(projects,1):
        h='https://github.com/'+p['repo'];sha=p['sha'];label=p['name']
        scores=p['scores'];tot=sum(scores)
        links.append(f'''<tr><td>{i:02d}</td><th scope="row"><a href="#flow{i}">{e(label)}</a></th><td><span class="barline" style="--score:{tot}%"></span><b>{tot}</b></td>{''.join('<td>'+str(n)+'</td>' for n in scores)}<td>{e(p["status"])}</td></tr>''')
        diagram=''.join(f'<li><span>{k:02d}</span>{e(a)}</li>' for k,a in enumerate(p['nodes'],1))
        facts=''.join(f'<div><dt>{a}</dt><dd>{e(str(p[b]))}</dd></div>' for a,b in [('本地入口','client'),('推理端','inference'),('模型分工','model'),('任务交接','handoff'),('数据位置','storage'),('中断与恢复','recovery')])
        src=''.join(ext(x['url'],x['label']) for x in p['evidence'])
        thumb=''
        if p['screen'].startswith('https://'):
            thumb=f'''<div class="media"><button class="textlink loadshot" data-img="{e(p['screen'])}">查看官方图示</button>{ext(p['screen'],'查看原图')}{ext(p['screenPage'],'图示出处')}<p>{e(p['screenSource'])}</p></div>'''
        cards.append(f'''<section class="project" id="flow{i}"><div class="projectTitle"><div class="eyeline">{i:02d}　/　{e(p["status"])}</div><small>{tot} 分</small></div>
        <h3>{e(label)}</h3><p class="lessonintro">{e(p['borrow'])}</p>
        <figure><ol class="diagram">{diagram}</ol><figcaption>机制示意 · 按样题安排的处理步骤，部分节点需要自行接线</figcaption></figure>
        <dl>{facts}</dl>
        <div class="provenance">{ext(h,p['repo'])}　{ext(h+'/tree/'+sha,'源码 '+sha[:9])}　{e(str(p["license"]))} · {p["stars"]:,} Stars</div><p class="proof">分项依评分表顺序　{' ｜ '.join(' + '.join(str(n) for n in group) for group in p['scoreParts'])}</p><div class="sourceLinks">{src}</div>{thumb}
        <div class="try"><small>试跑指令 · 交给能操作此项目或本地代码的客户端</small><p>{e(p['cmd'])}</p><button type="button" class="textlink copy-instruction">复制指令</button></div>
        <a class="toplink" href="#rank">返回排名 ↑</a></section>''')
    return f'''<div class="wrap lab"><div class="introLab"><div class="eyeline">阅读实验室　/　工作流图鉴</div><h1>一句话，谁说的？</h1><p>同一份论坛节选，20 种处理方法。<br>谁来复核？出错后从哪里继续？</p><div class="jump"><a href="#rank">看排名 ↓</a><a href="#runreport">看试跑记录 ↓</a><a href="#flow1">逐项图解 ↓</a><a href="data/input.json" download="input.json">下载虚构样题 ↗</a></div></div>
    <section id="player" class="player"><div class="projectTitle"><h2>跟着一条任务走</h2><small>交互示意 · 无真实调用</small></div>
    <div class="branch" role="group" aria-label="选择演示路径"><button data-branch="ok" aria-pressed="true">正常执行</button><button data-branch="timeout" aria-pressed="false">模型超时</button><button data-branch="reject" aria-pressed="false">人工退回</button></div>
    <ol class="flowline" aria-label="任务状态"></ol>
    <div class="scene" aria-live="polite"><div><small id="stepNo"></small><h3 id="stepTitle"></h3><p id="stepNote"></p></div><div class="paper"><div>档案 T-02</div><strong id="artifact"></strong><span id="runstate"></span></div></div>
    <div class="playback"><button id="restart">重新演示</button><button id="back">上一步</button><button class="primary" id="forward">下一步 →</button></div></section>
    <section id="rank"><h2>工作流排名</h2><p>按 2026 年 12 月 13 日的项目资料比较，点击项目名看交接细节、源文件与试跑指令。分数是针对这道题的编辑判断，不能视为模型准确率。</p>
    <details class="lens"><summary><strong>同题怎么打分，怎样算通过？</strong></summary><p>把 <a href="data/input.json" download="input.json">input.json</a> 放在独立工作目录。只有第 2 行 R17 和第 4 行 A01 是预测。每条保留行号、说话人、角色、地点、期限、主张、验证状态。日期、单位和交易结果缺失，必须记为待证。标题和提问者不得计入预测。输出两条记录至 card.json。</p>
    <p>先跑单模型，再按本地提取、远端复核、人工确认三步运行。复核超时要能保留提取文件，退回要能修订指定字段，检查相同输入的提取调用数和发布数均不增加。禁止把未决草稿当成已发布内容。</p>
    <p>GitHub 检索含“知识库 多智能体 工作流”、human-in-the-loop + workflow + agents + Ollama、fact checking + agent + workflow，也查了代码里的 interrupt、checkpointer 与 Human Input。合并仓库名，补查能交接、保存或人工复核的具体工具。只在选出的 20 项中排序，未穷尽 GitHub。只想找本地桌面入口可先看 <a href="#flow15">Cherry Studio</a>，想看节点与人工审核可先看 <a href="#flow2">Langflow</a>。</p>
    <p>适配 40 分看原文定位、结构化输出、人工审核和产物交付，协同 30 分看本地推理、远程推理与任务交接，恢复 20 分看追踪与续跑，维护和许可各 5 分。十分项依次为原生 10、官方示例或适配器 8、自行开发或手工 5、未见 0。维护按提交距检索日 90 天内 5 分、365 天内 3 分、其余 0 分。许可按宽松 5 分、AGPL 3 分、商用或品牌附加限制 2 分。总分相同时按 Star 数降序。可手动选模型不代表能动态路由，串联节点也不自动具备多智能体协作。</p>
    <p>实测通过限虚构样题的固定角色交接与恢复。实测受限指只完成部分步骤或环境预检。Sim 本机未检出可运行的服务，容器后台未连接，仅核对了入口和官方材料。官方演示可见仅表示项目展示过相关界面，样题路径依据下方源码与文档设计。源码按提交固定。试跑使用独立发行包，版本在测试记录中单列。界面图来自项目官方材料，点击时才向外站请求。图像版本不明时不能据此确认当前控件。本站不接收模型凭证。</p></details>
    <div class="rankTable" tabindex="0" role="region" aria-label="工作流评分表，可左右滚动"><table><thead><tr><th>序</th><th>项目</th><th>总分</th><th>适配 40</th><th>协同 30</th><th>恢复 20</th><th>维护 10</th><th>核验层级</th></tr></thead><tbody>{''.join(links)}</tbody></table></div>
    <div id="runreport"></div></section>
    <section id="projects-overview"><h2>逐项图解</h2><p>对照本地界面、实际推理位置和文件落点，判断一次失败后究竟要重做哪一步。英文名称保留工具原有写法。</p>{''.join(cards)}</section>
    <a class="textlink" href="check.html">回到真实的楼层练习 ›</a></div>'''
