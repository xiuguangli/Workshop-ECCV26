# Force-Grounded, Cross-View Articulated Manipulation — ECCV 2026 Workshop Research

## 快速结论
该 workshop 围绕 force-grounded、cross-view articulated manipulation，连接机器人操作、第一人称视觉和 robot learning 社区；公开挑战基于 Hoi! dataset，评估跨视角关节估计和从视频预测交互力。

## 基础信息
- ID：`089`
- Short name：`HOI`
- Edition：`1`
- 官网：https://timengelbracht.github.io/Hoi-Dataset-Website/workshop.html
- 投稿入口：https://openreview.net/group?id=thecvf.com/ECCV/2026/Workshop/HOI
- 地点：Malmö, Sweden
- 时长：half-day

## 重要日期
- Submission：2026-08-01
- Notification：2026-08-07
- Camera-ready：2026-08-15
- Workshop：2026-09-08
- Deadline urgency：>1月（days_until=36）

## Tracks
- Full-length papers
- Extended abstracts
- T1 Cross-View Articulation Estimation
- T2 Force Estimation

## Challenge 信息
### Hoi! Cross-View Articulation Estimation
- 平台：Official Hoi! challenge website
- 截止：2026-08-21
- 任务：Estimate parameters governing manipulation of articulated object parts across embodiment viewpoints.
- 输入：Any Hoi! video stream excluding depth or poses.
- 输出：Revolute/prismatic class, motion axis, and articulation limits.
- 数据：Hoi! dataset
- 指标：revolute/prismatic classification, motion axis estimation, articulation limits estimation
- Leaderboard/提交：https://timengelbracht.github.io/Hoi-Dataset-Website/workshop.html#challenge

### Hoi! Force Estimation
- 平台：Official Hoi! challenge website
- 截止：2026-08-21
- 任务：Estimate contact forces from video alone during articulated object interaction.
- 输入：Egocentric interaction video.
- 输出：Estimated interaction force over the demonstrated interaction.
- 数据：Hoi! dataset
- 指标：RMSE of estimated interaction force
- Leaderboard/提交：https://timengelbracht.github.io/Hoi-Dataset-Website/workshop.html#challenge

## 投稿信息
- Format：Full papers up to 8 content pages plus references; extended abstracts up to 4 content pages plus references; ECCV 2026 format.
- Review：double-blind review
- Publication：Accepted full-length papers included in workshop proceedings; extended abstracts non-archival
- Double blind：是
- Supplementary：暂无公开确认
- arXiv policy：暂无公开确认

## Speakers / Keynotes
- 暂无公开确认。

## 往届信息
- 暂无公开确认。

## 参与可行性
- 难度：高
- 计算资源：多卡优先；需要视频/3D/机器人操作建模
- 技术栈：robot learning, egocentric video, force/tactile sensing, articulated object estimation
- 数据可用性：Hoi! dataset public site; evaluation submission details still sparse
- Baseline：暂无公开确认
- 建议团队：3-5 人
- 预估投入：5-8 周

## 学生行动清单
- 先读 Hoi! paper 和数据网站，确认四种 embodiment 与 force/tactile stream 格式。
- 按 T1/T2 选一个赛道，优先建立可复现实验 pipeline；prize 需要开源代码。

## Gaps
- Challenge registration/evaluation server/leaderboard、cash prize amount、daily limit、team size、dataset license 未公开。
- Invited speakers names are still TBD.

## Sources
- eccv_official: <https://eccv.ecva.net/Conferences/2026/Workshops> — ECCV 2026 官方列表确认标题、半天时长与主联系人。
- official_workshop: <https://timengelbracht.github.io/Hoi-Dataset-Website/workshop.html> — 官网确认主题、日期、CFP、challenge、schedule、organizers 和 OpenReview。
- openreview: <https://openreview.net/group?id=thecvf.com/ECCV/2026/Workshop/HOI> — OpenReview group 和 submission invitation 确认投稿入口及截止时间。
