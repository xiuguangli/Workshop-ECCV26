# Visual Object Tracking and Segmentation Challenge VOTS2026 Workshop — ECCV 2026 Workshop Research

## 快速结论
VOTS2026 是 ECCV 2026 的视觉目标跟踪与分割挑战 workshop，官方确认包含 VOTS、VOTSt、VOTSp、VOTSr 四个子挑战；赛程已进入最后阶段，结果提交延期到 2026-06-28，获奖者 2026-07-13 公布，workshop 安排在 2026-09-09 下午。

## 基础信息
- ID：`091`
- Short name：`VOTS2026`
- Edition：`暂无公开确认`
- 官网：https://www.votchallenge.net/vots2026/
- 投稿入口：https://www.votchallenge.net/vots2026/participation.html
- 地点：Malmö, Sweden
- 时长：half-day

## 重要日期
- Submission：2026-06-28
- Notification：2026-07-13
- Camera-ready：暂无公开确认
- Workshop：2026-09-09
- Deadline urgency：<2周（days_until=2)

## Tracks
- VOTS2026 Challenge
- VOTSt2026 Challenge
- VOTSp2026 Challenge
- VOTSr2026 Challenge

## Challenge 信息
### VOTS2026 Challenge
- 平台：VOT challenge toolkit + AIHub evaluation server
- 截止：2026-06-28
- 任务：Track and segment one or more visual objects initialized by segmentation masks in the first frame.
- 输入：Video sequence plus one or more first-frame segmentation masks.
- 输出：Segmentation masks for the initialized target objects in subsequent frames.
- 数据：VOTS2026 dataset
- 指标：暂无公开确认
- Leaderboard/提交：https://www.votchallenge.net/vots2026/leaderboards.html

### VOTSt2026 Challenge
- 平台：VOT challenge toolkit + AIHub evaluation server
- 截止：2026-06-28
- 任务：Track general objects that undergo topological transformations.
- 输入：Video sequence with target initialization, including transformative object cases.
- 输出：Target segmentation/tracking results over time.
- 数据：VOTSt2026 / VOST-related transformative tracking data
- 指标：暂无公开确认
- Leaderboard/提交：https://www.votchallenge.net/vots2026/leaderboards.html

### VOTSp2026 Challenge
- 平台：VOT challenge toolkit + AIHub evaluation server
- 截止：2026-06-28
- 任务：Point tracking challenge for tracking dense or sparse points through video.
- 输入：Video sequence and point initialization/query information.
- 输出：Tracked point trajectories or point locations over subsequent frames.
- 数据：VOTSp2026 point-tracking dataset
- 指标：暂无公开确认
- Leaderboard/提交：https://www.votchallenge.net/vots2026/leaderboards.html

### VOTSr2026 Challenge
- 平台：VOT challenge toolkit + AIHub evaluation server
- 截止：2026-06-28
- 任务：Referral tracking / tracking-by-description, where targets are specified by natural-language descriptions.
- 输入：Video sequence plus referring expression or textual description for the target object.
- 输出：Tracked target masks/locations matching the description.
- 数据：VOTSr2026 referral tracking data / Referring Everything related resources
- 指标：暂无公开确认
- Leaderboard/提交：https://www.votchallenge.net/vots2026/leaderboards.html

## 投稿信息
- Format：Challenge result submissions through VOTS toolkit / AIHub servers; no separate paper CFP was confirmed on the public VOTS2026 pages.
- Review：challenge evaluation and organizer analysis
- Publication：VOTS2026 results paper / workshop report for qualifying trackers
- Double blind：暂无公开确认
- Supplementary：暂无公开确认
- arXiv policy：暂无公开确认

## Speakers / Keynotes
- 暂无公开确认。

## 往届信息
- 2025: https://www.votchallenge.net/vots2025/

## 参与可行性
- 难度：高
- 计算资源：多卡 GPU 更稳妥；轻量 tracker 可单卡完成实验但需要多次 server 验证
- 技术栈：visual object tracking, video object segmentation, point tracking, language-conditioned tracking, VOTS toolkit integration
- 数据可用性：公开开发集 + server-side hidden competition set；通过 VOTS toolkit 和 AIHub evaluation server 提交。
- Baseline：是
- 建议团队：2-4 人
- 预估投入：1-3 周冲刺验证；若从零开发强方法通常需要 1-2 个月

## 学生行动清单
- 立即确认是否赶得上 2026-06-28 结果提交截止。
- 安装最新版 VOTS toolkit 并跑通一个 baseline / existing tracker。
- 按目标子挑战分别完成 Google Form 注册和 AIHub server 提交。
- 若目标 co-authorship，提前准备可公开或会后公开的代码仓库。

## Gaps
- Cash prize、daily submission limit、team size、dataset license 和各指标数值未在公开页面明确确认。
- Keynote / panel 信息未在 VOTS2026 公共页面明确确认。

## Sources
- eccv_official：<https://eccv.ecva.net/Conferences/2026/Workshops> — ECCV 2026 官方列表确认标题、半天时长与主联系人。
- official_workshop：<https://www.votchallenge.net/vots2026/> — 官网确认 VOTS2026 日期、地点、四个子挑战和延期提交截止。
- challenge_page：<https://www.votchallenge.net/vots2026/challenges.html> — Challenges 页面确认 VOTS、VOTSt、VOTSp、VOTSr 的任务方向、评测服务器和注册入口。
- participation_page：<https://www.votchallenge.net/vots2026/participation.html> — Participation 页面确认工具链、提交流程、隐藏排行榜、co-authorship 与代码公开规则。
