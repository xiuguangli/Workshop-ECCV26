# Event-Based Multimodal Vision: Imaging, Perception, and Understanding 的内容解读

## 这是什么 workshop
`Event-Based Multimodal Vision: Imaging, Perception, and Understanding` 是 ECCV 2026 官方 workshop 名单中的 `full-day` 专题活动。当前研究记录优先采用 workshop 官网，其次使用 OpenReview 与 ECCV 官方列表交叉核验。

## 我对它主题的理解
EBMV 聚焦事件相机与多模态视觉，从 sensing systems、低层成像、中层感知到高层理解，涵盖 RGB/LiDAR/IMU/language 融合、event-guided reconstruction/depth/segmentation、event-based MLLM 与 robotics/autonomous driving 应用，并设置多条 CodaBench challenge。

## Tracks 与参赛/投稿价值
本 workshop 确认包含 challenge：Low-Level Imaging Challenge: Event-Guided Brightness Adjustment with SEE 600K；Low-Level Imaging Challenge: Event-Guided High-frame-rate Video Reconstruction on EventAid and ERF-X170FPS；Low-Level Imaging Challenge: Event-Guided Low-Light Video Depth Estimation on SDE；Mid-Level Perception Challenge: Event-Guided Monocular Depth Estimation with CoSEC；Mid-Level Perception Challenge: Event-Guided Semantic Segmentation with CoSEC；High-Level Understanding Challenge: Event-Guided Spatial Reasoning with EventBench；High-Level Understanding Challenge: Event Stream Understanding with EventBench。 从学生行动角度看，最值得优先关注的是：是否存在明确 challenge deadline、是否已有公开数据和 baseline、以及论文投稿是否能和 challenge 结果联动。结构化细节已写入 `metainfo/research.json`。

## 为什么这里还要补论文
截至 2026-06-26，很多 ECCV 2026 workshop 的 accepted papers 还没有统一公开。为了让这个目录现在就具备可读性和可用性，我保留了与 workshop 主题高度相关、并且能够公开下载的代表性论文。这些论文不默认等同于官方收录论文，但足以帮助快速建立研究背景。

## 目前优先阅读什么
- 先看 `metainfo/research.json` 里的 dates、tracks、challenge_details 和 participation_feasibility。
- 再看 `metainfo/papers/index.json` 和 `metainfo/papers/README.md` 了解补充论文。
- 推荐优先打开的代表性论文：EventVL: Understand Event Streams via Multimodal Large Language Model。

## 仍需复核
Challenge Results Announcement 写为 2026-07-05，早于 paper submission deadline，需后续复核是否仅指 challenge。；各 challenge 的奖项、daily limit、team size、许可证和精确指标需进入 CodaBench 页面逐项确认。
