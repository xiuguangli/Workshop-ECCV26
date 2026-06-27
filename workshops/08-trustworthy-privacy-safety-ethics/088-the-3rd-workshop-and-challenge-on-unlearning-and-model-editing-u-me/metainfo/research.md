# The 3rd Workshop and Challenge on Unlearning and Model Editing (U&ME) — ECCV 2026 Workshop Research

## 快速结论
U&ME 第三届关注 trained model 的高效编辑、遗忘、压缩与负责任部署，尤其是大规模生成模型；2026 年配套 Genμ 2.0 多模态身份遗忘挑战，包含 face、speech、concept 三个 track，要求模型遗忘指定身份/概念同时保留相近身份、属性、风格和生成质量。

## 基础信息
- ID：`088`
- Short name：`U&ME`
- Edition：`3`
- 官网：https://sites.google.com/view/u-and-me-workshop/
- 投稿入口：https://openreview.net/group?id=thecvf.com/ECCV/2026/Workshop/UandME
- 地点：Malmö, Sweden
- 时长：half-day

## 重要日期
- Submission：2026-07-09
- Notification：2026-08-05
- Camera-ready：2026-08-15
- Workshop：2026-09-09
- Deadline urgency：<2周（days_until=13）

## Tracks
- Full papers
- Non-archival papers
- Genμ 2.0 Challenge: Face
- Genμ 2.0 Challenge: Speech
- Genμ 2.0 Challenge: Concept

## Challenge 信息
### Genμ 2.0 Multimodal Identity Unlearning Challenge
- 平台：Official website + Google Forms; artifacts submitted by shareable drive/cloud link
- 截止：2026-07-10
- 任务：Forget a specified identity or concept in generative models while preserving nearby identities, attributes, styles, content and general generation quality.
- 输入：One of three tracks: face generator + target identity; TTS/voice-cloning model + target speaker; Stable Diffusion v1.4 + target visual concept.
- 输出：Unlearned weights/checkpoints/adapters, complete code, and testing instructions.
- 数据：Genμ 2.0; CelebA/FFHQ for face, LibriTTS/LibriTTS-R for speech, legacy Stable Diffusion concept benchmark for visual concepts
- 指标：ERB for face and speech identity tracks, ERR score for concept track
- Leaderboard/提交：https://iab-iitj.github.io/genmu2026/index.html#leaderboard

## 投稿信息
- Format：Full ECCV-format papers, up to 14 pages including figures/tables plus references; non-archival papers up to 4 pages excluding references.
- Review：OpenReview workshop review
- Publication：ECCV 2026 Workshop Proceedings for accepted full papers; non-archival papers not in proceedings
- Double blind：暂无公开确认
- Supplementary：暂无公开确认
- arXiv policy：暂无公开确认

## Speakers / Keynotes
- Yezhou Yang (Arizona State University)
- Fabio Galasso (Sapienza University of Rome)
- William Shen (University of Cambridge)

## 往届信息
- 2025: https://sites.google.com/view/u-and-me-workshop/iccv-2025
- 2024: https://sites.google.com/view/u-and-me-workshop/eccv-2024

## 参与可行性
- 难度：高
- 计算资源：多卡优先；concept track 可从 Stable Diffusion v1.4 单/多卡起步
- 技术栈：machine unlearning, diffusion models, face generation, TTS/voice cloning, reproducible ML engineering
- 数据可用性：公开数据/模型入口已列出，但 submission forms 部分 pending
- Baseline：是
- 建议团队：3-5 人
- 预估投入：2-4 周

## 学生行动清单
- 马上选择 face/speech/concept 单一 track；7月10日挑战截止非常近。
- 准备可复现实验 repo、环境、模型权重云盘链接和测试说明，这是提交硬要求。

## Gaps
- Challenge cash prize、daily limit、team limit 未公开。
- Google Forms for track submissions displayed as link pending at capture time。

## Sources
- eccv_official: <https://eccv.ecva.net/Conferences/2026/Workshops> — ECCV 2026 官方列表确认标题、半天时长与主联系人。
- official_workshop: <https://sites.google.com/view/u-and-me-workshop/> — 官网确认主题、日期、speakers、organizers、challenge news 和联系邮箱。
- official_cfp: <https://sites.google.com/view/u-and-me-workshop/call-for-papers> — CFP 页面确认 format、投稿截止、通知和 camera-ready。
- challenge_page: <https://iab-iitj.github.io/genmu2026/index.html> — Genμ 2.0 页面确认 challenge tracks、timeline、提交要求、metrics 和 leaderboard。
- openreview: <https://openreview.net/group?id=thecvf.com/ECCV/2026/Workshop/UandME> — OpenReview group 确认投稿入口。
