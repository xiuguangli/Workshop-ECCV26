# Event-Based Multimodal Vision: Imaging, Perception, and Understanding — ECCV 2026 Workshop Research

## 快速结论
EBMV 聚焦事件相机与多模态视觉，从 sensing systems、低层成像、中层感知到高层理解，涵盖 RGB/LiDAR/IMU/language 融合、event-guided reconstruction/depth/segmentation、event-based MLLM 与 robotics/autonomous driving 应用，并设置多条 CodaBench challenge。

## 基础信息
- ID：`082`
- Short name：`EBMV`
- Edition：`1`
- 官网：https://eventbasemultimodalvision.github.io/
- 投稿入口：https://openreview.net/group?id=thecvf.com/ECCV/2026/Workshop/EBMV
- 地点：Malmö, Sweden
- 时长：full-day

## 重要日期
- Submission：2026-07-20
- Notification：2026-08-05
- Camera-ready：2026-08-12
- Workshop：2026-09-08
- Deadline urgency：<1月（days_until=24）

## Tracks
- Full Paper Track (8-14 pages)
- Technical Report Track (4-6 pages)
- Seven event-based multimodal vision challenges

## Challenge 信息
### Low-Level Imaging Challenge: Event-Guided Brightness Adjustment with SEE 600K
- 平台：CodaBench
- 截止：2026-07-05
- 任务：Restore well-exposed, structurally faithful images under low light, over-exposure, mixed illumination and high contrast.
- 输入：RGB frames and event streams
- 输出：Brightness-adjusted/restored images
- 数据：SEE-600K
- 指标：overall benchmark score
- Leaderboard/提交：https://www.codabench.org/competitions/16195/#/results-tab

### Low-Level Imaging Challenge: Event-Guided High-frame-rate Video Reconstruction on EventAid and ERF-X170FPS
- 平台：CodaBench
- 截止：2026-07-05
- 任务：Recover high-frame-rate videos with accurate restoration of fast motion.
- 输入：Low-frame-rate RGB videos and event streams
- 输出：High-frame-rate video
- 数据：EventAid/ERF-X170FPS
- 指标：reconstruction quality metrics
- Leaderboard/提交：https://www.codabench.org/competitions/16375/#/results-tab

### Low-Level Imaging Challenge: Event-Guided Low-Light Video Depth Estimation on SDE
- 平台：CodaBench
- 截止：2026-07-05
- 任务：Recover accurate depth maps in low-light video scenes.
- 输入：RGB frames and event streams
- 输出：Depth maps
- 数据：SDE
- 指标：depth estimation metrics
- Leaderboard/提交：https://www.codabench.org/competitions/16281/#/results-tab

### Mid-Level Perception Challenge: Event-Guided Monocular Depth Estimation with CoSEC
- 平台：CodaBench
- 截止：2026-07-05
- 任务：Predict monocular depth in real-world scenes using event guidance.
- 输入：RGB frames and event streams
- 输出：Depth maps
- 数据：CoSEC Depth
- 指标：depth estimation metrics
- Leaderboard/提交：https://www.codabench.org/competitions/16218/#/results-tab

### Mid-Level Perception Challenge: Event-Guided Semantic Segmentation with CoSEC
- 平台：CodaBench
- 截止：2026-07-05
- 任务：Predict pixel-level semantic labels in real-world scenes using event guidance.
- 输入：RGB frames and event streams
- 输出：Semantic segmentation maps
- 数据：CoSEC Segmentation
- 指标：semantic segmentation metrics
- Leaderboard/提交：https://www.codabench.org/competitions/16261/#/results-tab

### High-Level Understanding Challenge: Event-Guided Spatial Reasoning with EventBench
- 平台：CodaBench
- 截止：2026-07-05
- 任务：Benchmark MLLM spatial reasoning on event-based vision.
- 输入：Event-based visual data/questions
- 输出：Object counting, distance and spatial relation answers
- 数据：EventBench Spatial
- 指标：spatial reasoning accuracy
- Leaderboard/提交：https://www.codabench.org/competitions/16303/

### High-Level Understanding Challenge: Event Stream Understanding with EventBench
- 平台：CodaBench
- 截止：2026-07-05
- 任务：Evaluate MLLMs for semantic comprehension, spatiotemporal reasoning and fine-grained recognition over event streams.
- 输入：Event streams and multimodal prompts
- 输出：Reasoning/recognition answers
- 数据：EventBench Stream
- 指标：event understanding accuracy
- Leaderboard/提交：https://www.codabench.org/competitions/16100/

## 投稿信息
- Format：Full Paper Track 8-14 pages; Technical Report Track 4-6 pages; ECCV 2026 template.
- Review：peer review by workshop program committee
- Publication：ECCV 2026 workshop program/proceedings depending on track
- Double blind：暂无公开确认
- Supplementary：暂无公开确认
- arXiv policy：暂无公开确认

## Speakers / Keynotes
- Kostas Daniilidis (University of Pennsylvania)
- Guillermo Gallego (Technical University of Berlin)
- Priyadarshini Panda (University of Southern California)
- Shintaro Shiba (The University of Tokyo)
- Federico Becattini (University of Siena)
- Liyuan Pan (Beijing Institute of Technology)
- Daniel Gehrig (University of Pennsylvania)
- Bo Mu (OmniVision Technologies)
- Min Liu (DVSense Technology)
- Jian Deng (AlpsenTek)

## 往届信息
- 暂无公开确认。

## 参与可行性
- 难度：高
- 计算资源：多卡优先；部分低层任务可单卡起步
- 技术栈：event cameras, multimodal fusion, restoration/depth/segmentation, MLLM evaluation
- 数据可用性：多个 CodaBench/HuggingFace/Cosec 入口；需逐赛道确认数据大小和格式
- Baseline：是
- 建议团队：3-5 人
- 预估投入：2-6 周

## 学生行动清单
- 先选一条赛道，不要同时铺开七个 challenge。
- 优先确认 CodaBench 赛道 deadline 和提交格式；低层成像赛道已有 SEE baseline。

## Gaps
- Challenge Results Announcement 写为 2026-07-05，早于 paper submission deadline，需后续复核是否仅指 challenge。
- 各 challenge 的奖项、daily limit、team size、许可证和精确指标需进入 CodaBench 页面逐项确认。

## Sources
- eccv_official: <https://eccv.ecva.net/Conferences/2026/Workshops> — ECCV 2026 官方列表确认标题、全天时长与主联系人。
- official_workshop: <https://eventbasemultimodalvision.github.io/> — 官网确认主题、重要日期、投稿 tracks、challenge、schedule、speakers 和组织者。
- openreview: <https://openreview.net/group?id=thecvf.com/ECCV/2026/Workshop/EBMV> — OpenReview group 确认投稿入口和 submission timeline。
