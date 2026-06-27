# 3rd Workshop on Computer Vision for Ecology — ECCV 2026 Workshop Research

## 快速结论
CV4Ecology 第三届聚焦计算机视觉在生态数据采集、整理与分析中的应用，覆盖遥感、生物声学、图像/视频监测、公民科学、长尾识别、zero-shot 与鲁棒部署，并举办鱼类开集识别 Codabench 挑战赛。

## 基础信息
- ID：`080`
- Short name：`CV4Ecology`
- Edition：`3`
- 官网：https://cv4e-workshop.github.io/
- 投稿入口：https://openreview.net/group?id=thecvf.com/ECCV/2026/Workshop/CV4E
- 地点：Malmö, Sweden
- 时长：full-day

## 重要日期
- Submission：2026-07-10
- Notification：2026-07-17
- Camera-ready：暂无公开确认
- Workshop：2026-09-08
- Deadline urgency：<2周（days_until=14）

## Tracks
- Archival Track
- Non-archival Track
- Fish Species Recognition Challenge

## Challenge 信息
### Fish Species Recognition Challenge
- 平台：CodaBench
- 截止：2026-09-30
- 任务：Build an open-set fish species classifier from labelled training images and class descriptions.
- 输入：Labelled fish images, class descriptions, and unlabelled test images.
- 输出：Predicted fish species labels for known and unseen species.
- 数据：Fish Species Recognition Challenge dataset
- 指标：overall classification accuracy, seen-class accuracy, unseen-class accuracy
- Leaderboard/提交：https://www.codabench.org/competitions/16815

## 投稿信息
- Format：Archival paper track plus non-archival track; official page lists separate deadlines.
- Review：peer review / organizer review via OpenReview
- Publication：ECCV 2026 workshop proceedings for archival accepted papers
- Double blind：暂无公开确认
- Supplementary：暂无公开确认
- arXiv policy：暂无公开确认

## Speakers / Keynotes
- 暂无公开确认。

## 往届信息
- 2025: https://cv4e.netlify.app/
- 2024: https://cv4e.netlify.app/

## 参与可行性
- 难度：中等
- 计算资源：单卡到多卡
- 技术栈：open-set recognition, fine-grained recognition, vision-language models
- 数据可用性：Codabench challenge page; dataset details need platform check
- Baseline：暂无公开确认
- 建议团队：2-4 人
- 预估投入：4-8 周

## 学生行动清单
- 尽快打开 Codabench 16815 确认数据下载和提交格式。
- 先做 CLIP/ViT 细粒度分类基线，再加入 class descriptions 处理 unseen species。

## Gaps
- Workshop exact day on official page says To be announced despite header/OpenReview showing ECCV Sep 8-9 window.
- Challenge prize amount、baseline、daily submission limit、team size 和 dataset license 未公开。

## Sources
- eccv_official: <https://eccv.ecva.net/Conferences/2026/Workshops> — ECCV 2026 官方列表确认标题、时长与主联系人。
- official_workshop: <https://cv4e-workshop.github.io/> — 官网确认主题、日期、组织者、往届链接和 challenge。
- challenge_page: <https://cv4e-workshop.github.io/competition.html> — Competition 页面确认任务、时间线、Codabench 和评价方式。
- openreview: <https://openreview.net/group?id=thecvf.com/ECCV/2026/Workshop/CV4E> — OpenReview group 确认投稿入口；submission invitation 为 2026-07-11 12:00 UTC，等价于 AoE 7月10日。
