# Human–Scene Interaction (HSI): Towards Scene-Aware Motion, Communication, and Embodied Agents — ECCV 2026 Workshop Research

## 快速结论
HSI @ ECCV 2026 面向动画、机器人、数字人、语言学和内容创作中的 scene-aware human modelling，重点讨论场景条件下的人体动作/行为生成、视觉-语言-动作对齐、人-物/人-场景数据集与评测，并举办基于 MM-Conv 的场景感知指称手势生成挑战。

## 基础信息
- ID：`081`
- Short name：`HSI`
- Edition：`1`
- 官网：https://www.hsi-workshop.com/
- 投稿入口：暂无公开确认
- 地点：Malmö, Sweden
- 时长：half-day

## 重要日期
- Submission：2026-07-07
- Notification：2026-07-31
- Camera-ready：暂无公开确认
- Workshop：暂无公开确认
- Deadline urgency：<2周（days_until=11）

## Tracks
- Archival workshop papers
- MM-Conv Challenge

## Challenge 信息
### Scene-aware Referential Gesture Generation on MM-Conv
- 平台：Hugging Face / official challenge page
- 截止：2026-07-07
- 任务：Generate co-speech referential gestures that are communicatively appropriate and spatially grounded in a virtual 3D scene.
- 输入：Spoken utterance, conversational context, and virtual 3D scene.
- 输出：Motion/gesture sequence aligned with speech and target objects.
- 数据：MM-Conv
- 指标：FGD, diversity, spatial grounding accuracy
- Leaderboard/提交：https://www.hsi-workshop.com/challenge

## 投稿信息
- Format：Archival papers for ECCV Workshop proceedings; exact page limit not listed in captured page.
- Review：workshop peer review / organizer review
- Publication：ECCV Workshop proceedings for archival accepted papers
- Double blind：暂无公开确认
- Supplementary：暂无公开确认
- arXiv policy：暂无公开确认

## Speakers / Keynotes
- Umar Iqbal (暂无公开确认)
- Taku Komura (暂无公开确认)
- Zhengyi Luo (暂无公开确认)
- Gerard Pons-Moll (暂无公开确认)

## 往届信息
- 暂无公开确认。

## 参与可行性
- 难度：中等偏高
- 计算资源：单卡到多卡
- 技术栈：motion generation, gesture synthesis, 3D scene understanding, speech-language alignment
- 数据可用性：Hugging Face dataset page linked; baseline/evaluation code promised but exact release status needs check
- Baseline：暂无公开确认
- 建议团队：2-4 人
- 预估投入：2-4 周

## 学生行动清单
- 下载 MM-Conv/HuggingFace 数据并确认 skeleton/motion 格式。
- 优先复现 co-speech gesture baseline，再加入 3D scene grounding loss 或 post-processing。

## Gaps
- 未找到 OpenReview group 或稳定 submission URL。
- Workshop exact day 只写 September 2026；camera-ready、prize、leaderboard、daily limit、team limit 未公开。

## Sources
- eccv_official: <https://eccv.ecva.net/Conferences/2026/Workshops> — ECCV 2026 官方列表确认标题、半天时长与主联系人。
- official_workshop: <https://www.hsi-workshop.com/> — 官网确认主题、日期、speakers、组织者和 MM-Conv challenge。
- challenge_page: <https://www.hsi-workshop.com/challenge> — Challenge 页面确认任务定义、输入、评价指标和数据入口。
