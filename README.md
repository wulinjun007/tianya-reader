# 天涯拾遗 · 重读天涯

[进入阅读站](https://wulinjun007.github.io/tianya-reader/) · [全球对读](https://wulinjun007.github.io/tianya-reader/world.html) · [思维模型](https://wulinjun007.github.io/tianya-reader/models.html) · [21 天学习计划](https://wulinjun007.github.io/tianya-reader/plan.html) · [资料库](https://wulinjun007.github.io/tianya-reader/library.html)

这是一座中文阅读站，面向想学习长帖写作、证据判断与社会观察的读者。可从《寒门再难出贵子》开始，先读三页存档，再看看改变问题的一个细节。每篇导读都配有一份相关国际资料、一个练习和一种写法。

[查证练习](https://wulinjun007.github.io/tianya-reader/check.html) 将两个整理本中的署名、楼层和时间放在一起，答完三题后可以用 20 个问题复查。另有 [AI 工作流图鉴](https://wulinjun007.github.io/tianya-reader/lab.html)，包含 20 个项目的选择依据、三条交互路径、同题记录和可复制的试跑指令。页面演示不会发送材料或调用模型。官方示意图只在点击后向对应的第三方站点请求，外站可能记录该次访问。

## 材料和范围

- 13 篇本站撰写的导读。存档定位依据 1 份文字整理版、10 份 PDF 和 2 份压缩包内文，已核对开篇。第三方整理本不保证包含原论坛全部回帖，也不能证明叙述属实。
- 13 组全球对读，包括价格统计、代际流动、争论研究、叙事作品和地方民俗等。研究对象及适用范围见文章。
- 100 条思维方法按流传版目录编号，释义、例子和误区由本站重写。部分词条是练习提示或通俗说法。
- 161 条扩展目录按 [OpenXinsheng/tianya 的固定版本](https://github.com/OpenXinsheng/tianya/tree/ef6c5bd0108e86fa043abefdc47e3d429d6a5bf3) 的文件名整理，同题不同版本分别计数。没有将这批文件的正文放进本站。
- 文章链接、项目索引、文字存档和资料说明见站内资料库。题图和封面使用生成式图像，供场景示意。本站与天涯社区无隶属关系。

## 本地运行

直接打开首页即可阅读静态内容。为使多页共享浏览器中的收藏、进度和笔记，可在仓库目录运行下列命令，访问 [本地首页](http://127.0.0.1:8000/)。

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

网站无第三方脚本或统计服务。学习数据保存在当前浏览器同一来源的 localStorage 中，清理网站数据会丢失。可以从「我的收藏与笔记」导出文本副本，当前没有自动同步或导入功能。请勿在共用设备记录私人资料。

## 编辑与发布

用 Python 3.10 或以上运行 `python3 build.py`，即可从 `data/` 和模板重建 21 个页面及 `assets/search-index.js`，无需安装依赖。修改模板或资料后，需将生成的文件一同提交。GitHub Pages 从 main 分支根目录发布。

| 路径 | 内容 |
| --- | --- |
| data/readings.txt | 每篇从 @ 开始。# 为小标题，? 为问题，! 为参考作答 |
| data/refs.json | 存档题名、署名、固定链接和定位说明 |
| data/world.json | 原始资料、比较问题和适用范围 |
| data/models.json | 思维方法、情境和常见误用 |
| data/plan.json | 21 天练习与阅读目标 |
| data/library.json | 扩展目录和文件版本标识 |
| assets/site.css、assets/site.js | 响应式布局、浏览器搜索及本地学习记录 |
| data/audit.tsv、data/input.json | 20 条复查问题与四行虚构测试材料 |
| data/workflows.json | 项目源码版本、核验依据、编辑评分与试跑建议 |
| editorial/、assets/lessons.* | 扩展课程、同题记录与交互演示 |
