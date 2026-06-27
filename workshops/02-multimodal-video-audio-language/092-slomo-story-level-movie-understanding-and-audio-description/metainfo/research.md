# SLoMO: Story-Level Movie Understanding and Audio Description — ECCV 2026 Workshop Research

## 快速结论
SLoMO 是 ECCV 2026 的第二届 Story-Level Movie Understanding & Audio Description workshop，聚焦电影/剧集级长视频叙事理解和无障碍音频描述；官网确认 2026-09-08 下午在 Malmö 举办，并设置 MovieQA 与 Audio Description Generation 两条比赛赛道。

## 基础信息
- ID：`092`
- Short name：`SLoMO`
- Edition：`2`
- 官网：https://slomo-workshop.github.io/eccv2026/
- 投稿入口：暂无公开确认
- 地点：Malmö, Sweden
- 时长：half-day

## 重要日期
- Submission：2026-08-25
- Notification：2026-09-01
- Camera-ready：暂无公开确认
- Workshop：2026-09-08
- Deadline urgency：>1月（days_until=60)

## Tracks
- Movie Question Answering Track
- Audio Description Generation Track

## Challenge 信息
### SLoMO Movie Question Answering Track
- 平台：Official SLoMO competition server / leaderboard
- 截止：2026-08-25
- 任务：Answer questions that require understanding full story arcs in short films/movies.
- 输入：Full short-film/movie videos and question prompts.
- 输出：Text answers to movie-level questions.
- 数据：Short-Films 20K (SF20K)
- 指标：LLM-QA-Eval correctness percentage using GPT-4.1-nano judge
- Leaderboard/提交：https://slomo-workshop.github.io/eccv2026/

### SLoMO Audio Description Generation Track
- 平台：Official SLoMO competition server / leaderboard
- 截止：2026-08-25
- 任务：Generate coherent, story-aware audio descriptions for visually impaired audiences.
- 输入：Movie clips / short films with visual and narrative context.
- 输出：Textual audio descriptions aligned with the video and narrative context.
- 数据：Condensed Movie Dataset for Audio Description (CMD-AD) + SF20K zero-shot split
- 指标：AD score, ADQA using Gemini 3.0 Flash, CIDEr, AD Duration Check as qualifying criterion
- Leaderboard/提交：https://slomo-workshop.github.io/eccv2026/

## 投稿信息
- Format：No separate paper CFP confirmed on the public page; public information emphasizes invited talks and competition tracks.
- Review：暂无公开确认
- Publication：暂无公开确认
- Double blind：暂无公开确认
- Supplementary：暂无公开确认
- arXiv policy：暂无公开确认

## Speakers / Keynotes
- Bernard Ghanem — KAUST
- Anna Rohrbach — TU Darmstadt / hessian.AI
- Fabian Caba Heilbron — Adobe Research
- Piotr Mirowski — Google DeepMind

## 往届信息
- 2025: https://slomo-workshop.github.io/iccv2025/

## 参与可行性
- 难度：高
- 计算资源：多卡 GPU / 长上下文视频理解推理资源；轻量方案可用抽帧+VLM/LLM pipeline 起步
- 技术栈：long-form video understanding, video-language models, LLM/VLM evaluation, audio description generation, retrieval and temporal grounding
- 数据可用性：SF20K 已公开在 Hugging Face；CMD-AD 获取方式和许可证需按官网后续说明复核。
- Baseline：暂无公开确认
- 建议团队：2-4 人
- 预估投入：4-8 周

## 学生行动清单
- 优先下载/浏览 SF20K，确认视频长度和 QA 格式是否适合现有 VLM pipeline。
- 在 2026-06-29 public test 发布后尽快跑一版 MovieQA 或 AD baseline。
- 2026-08-01 private test 发布后冻结评测流程，2026-08-25 前提交排行榜结果。

## Gaps
- 未找到独立论文 CFP / OpenReview 投稿入口；当前公开信息以 invited talks 与 competition 为主。
- 比赛注册入口、daily submission limit、team size、奖金和部分数据许可证未公开确认。

## Sources
- eccv_official：<https://eccv.ecva.net/Conferences/2026/Workshops> — ECCV 2026 官方列表确认标题、半天时长与主联系人。
- official_workshop：<https://slomo-workshop.github.io/eccv2026/> — 官网确认主题、日期、地点、invited speakers、schedule、competition tracks、数据集和比赛时间线。
- dataset_page：<https://huggingface.co/datasets/rghermi/sf20k> — SF20K 数据集页面提供公开数据入口。
