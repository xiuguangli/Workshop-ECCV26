# Recovering 6D Object Pose — ECCV 2026 Workshop Research

## 快速结论
R6D 2026 是第 11 届 Recovering 6D Object Pose workshop，2026 主题转向 monocular 3D object grounding，并与 BOP Challenge 2026 / BOP-Refer benchmark 联动。官网确认 workshop 时间为 2026-09-08 08:00-12:00 CEST，论文截止 2026-07-24，通知 2026-08-07，camera-ready 2026-08-14，BOP Challenge 最终提交截止 2026-11-27。

## 基础信息
- ID：`069`
- Short name：`R6D`
- Edition：`11`
- 官网：https://cmp.felk.cvut.cz/sixd/workshop_2026/
- 投稿入口：暂无公开确认
- 地点：Malmö, Sweden
- 时长：half-day

## 重要日期
- Submission：2026-07-24
- Notification：2026-08-07
- Camera-ready：2026-08-14
- Workshop：2026-09-08
- Deadline urgency：<1月（days_until=28）

## Tracks
- Workshop paper track
- BOP Challenge 2026

## Challenge 信息
### BOP Challenge 2026
- 平台：BOP evaluation infrastructure / TBA
- 截止：2026-11-27
- 任务：Given an image with known camera intrinsics and a text query referring to visible object(s), predict 3D or 2D bounding boxes of the referred objects.
- 数据：BOP-Refer；下载：暂无公开确认
- 指标：AP
- Leaderboard/提交：暂无公开确认

## 投稿信息
- Format：7-14 pages, following ECCV submission policies with workshop page-limit exception
- Review：workshop paper review; challenge has separate BOP evaluation
- Publication：ECCV workshop proceedings for accepted workshop papers
- Double blind：None
- Supplementary：None
- arXiv policy：None

## Speakers / Keynotes
- 暂无公开确认。

## 往届信息
- 2015: ICCV
- 2016: ECCV
- 2017: ICCV
- 2018: ECCV
- 2019: ICCV
- 2020: ECCV
- 2022: ECCV
- 2023: ICCV
- 2024: ECCV
- 2025: ICCV

## 参与可行性
- 难度：高
- 计算资源：多卡/集群优先
- 技术栈：6D pose estimation, 3D object detection, vision-language grounding, benchmark submission
- 数据可用性：BOP-Refer 将发布，当前仍 TBA
- Baseline：None
- 建议团队：3-5 人
- 预估投入：6-10 周

## 学生行动清单
- 如果投 workshop paper，7月24日前提交 7-14 页论文；OpenReview 入口官网仍标 TBA，需要持续复核。
- 如果参加 BOP Challenge，重点关注 BOP-Refer 发布、评测服务器、baseline 和 leaderboard；最终提交截止为 11月27日。
- 先复现 2D grounding 与 monocular 3D grounding 基线，再考虑引入 VLM + geometry refinement。

## Gaps
- Workshop paper OpenReview URL 在官网仍标 TBA，本轮未验证到可用 group。
- BOP Challenge 2026 opening、registration、evaluation server、leaderboard、daily limit、team limit、dataset download 和 prize 信息尚未公开。
- Invited speakers 名单仍为 TBA。

## Sources
- eccv_official: <https://eccv.ecva.net/Conferences/2026/Workshops> — ECCV 2026 官方 workshop 列表确认标题、半天时长与联系人。
- official_workshop: <https://cmp.felk.cvut.cz/sixd/workshop_2026/> — 官网确认 R6D 2026 主题、BOP Challenge 2026、日期、CFP、program 和组织者。
- challenge_platform: <https://bop.felk.cvut.cz/> — BOP benchmark/challenge 主页；2026 workshop 页面指向 BOP challenge 体系。
