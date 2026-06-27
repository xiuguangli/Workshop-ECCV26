# Human Motion in Real-World and Clinical Setting – Benchmark and Challenge on Parkinsonian Gait 的内容解读

## 这是什么 workshop
`Human Motion in Real-World and Clinical Setting – Benchmark and Challenge on Parkinsonian Gait` 是 ECCV 2026 官方 workshop 名单中的 `half-day` 专题活动。当前研究记录优先采用 workshop 官网，其次使用 OpenReview 与 ECCV 官方列表交叉核验。

## 我对它主题的理解
MoCha 聚焦真实世界与临床场景中的人体运动理解，核心 benchmark/challenge 基于 CARE-PD 多站点匿名 SMPL 步态网格，要求模型从运动序列预测 Parkinsonian gait severity / UPDRS-III，并在额外未见临床站点上泛化。

## Tracks 与参赛/投稿价值
本 workshop 确认包含 challenge：Parkinsonian Gait Benchmark and Challenge。 从学生行动角度看，最值得优先关注的是：是否存在明确 challenge deadline、是否已有公开数据和 baseline、以及论文投稿是否能和 challenge 结果联动。结构化细节已写入 `metainfo/research.json`。

## 为什么这里还要补论文
截至 2026-06-26，很多 ECCV 2026 workshop 的 accepted papers 还没有统一公开。为了让这个目录现在就具备可读性和可用性，我保留了与 workshop 主题高度相关、并且能够公开下载的代表性论文。这些论文不默认等同于官方收录论文，但足以帮助快速建立研究背景。

## 目前优先阅读什么
- 先看 `metainfo/research.json` 里的 dates、tracks、challenge_details 和 participation_feasibility。
- 再看 `metainfo/papers/index.json` 和 `metainfo/papers/README.md` 了解补充论文。
- 推荐优先打开的代表性论文：Benchmarking Skeleton-based Motion Encoder Models for Clinical Applications: Estimating Parkinson's Disease Severity in Walking Sequences。

## 仍需复核
Challenge team limit、daily submission limit、dataset license 和官方 baseline score 未公开。
