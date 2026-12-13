"""Results of the sealed T-02 exercise, kept separate from the player."""
def trial_log():
    rows=[('本地单模型','5.565','—','—','本地 14'),
          ('Haystack 3.6.0','6.657','10.907','12 → 12','本地 14'),
          ('Langflow · lfx 1.14.0','64.562','10.612','12 → 13','本地 14'),
          ('n8n-workflow 3.5.3','32.784','11.265','11 → 11','复核 11，未通过'),
          ('LangGraph 1.3.3','5.716','14.420','12 → 14','复核 14'),
          ('LlamaIndex Workflows 2.26.1','8.607','21.644','11 → 11','本地 14')]
    data=''.join('<tr>'+''.join('<td>'+v+'</td>' for v in row)+'</tr>' for row in rows)
    return f'''<section id="runreport" class="testlog"><div class="eyeline">同题记录　/　T-02</div><h3>再请一个模型，改对了什么？</h3>
    <p>六次本地提取都找对了两个人。原始结果每次得 12 / 14，扣分都在判断里重复了地点或期限。把相同前缀清掉，单模型已经得到 14 / 14。五次远端复核均未提高这个分数，四次还把提问者用的“松园这个小区”带进了楼主的记录。</p>
    <div class="rankTable" tabindex="0" role="region" aria-label="实测耗时与字段符合数，可左右滚动"><table><thead><tr><th>测试版本</th><th>本地秒</th><th>复核秒</th><th>复核原始 → 整理后</th><th>最终选用</th></tr></thead><tbody>{data}</tbody></table></div>
    <p>本机 Ollama 运行 qwen3:4b，远端使用 Codex CLI 请求 gpt-6-luna。每组一次，秒数只计成功调用。两个步骤预先分工，未测试自主分派。耗时包含设备排队和服务等待，不能用来给框架排速度。</p>
    <p><b>一次值得保留的失败</b>　n8n 核心库把结果准确地传到了下一步，但模拟批准后写下了只有 11 项符合的复核稿。单独给写入前增加一道样题检查再回放，程序挡住了这份稿件，选取整理后的本地稿，签收一次，重提一次被拦下。</p>
    <details><summary>这些分数能说明什么？</summary>
    <p>按 2 条 × 7 字段逐字比较。看到早期结果后才加入统一规则，依次去掉判断开头已在本行出现的地点、期限和“将”。除 n8n 的交接试验外，先比复核稿，再比本地稿，选与参考答案完全匹配的一份。人工改写 0 处。新材料没有预填的答案，需要编辑判断。单题结果不能外推整体能力。</p>
    <p>Langflow 跑了两个 lfx 图，由文件交接。n8n 测了 Workflow 与 WorkflowDataProxy，模型通过外部脚本调用。两者均未启动完整编辑器，未验证内置审批和持久恢复。Haystack 保存并恢复管线快照，LlamaIndex Workflows 重载上下文。首次远端型号请求被拒，LangGraph 更换型号后从断点恢复。另做两类故障演练，在请求发送前注入本机等待超时，故意改坏候选副本的署名来触发退回。Haystack、LangGraph 与 LlamaIndex 的离线重放还拦下了 6 种字段改动与 3 次交接文件篡改。真人审核、远端已执行却丢失回包以及并发重试都未验证。</p>
    <p>保留原文、草稿、父版本摘要和下一步。只在署名冲突、缺失来源或语气被改写时升级复核。这个策略仍需用未见过的帖子验证。</p></details></section>'''
