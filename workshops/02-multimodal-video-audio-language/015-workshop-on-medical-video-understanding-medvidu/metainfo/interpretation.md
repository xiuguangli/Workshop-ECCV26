# Workshop on Medical Video Understanding (MedVidU) 的内容解读

## 这是什么 workshop
`MedVidU` 是 ECCV 2026 官方 workshop 名单中的一个专题活动。当前从官方总表可以确定它的标题、主联系人和时长信息。

## 我对它主题的理解
MedVidU 专注于医学视频理解（Medical Video Understanding）。与自然视频不同，医学视频（如腹腔镜手术视频、超声动态扫描等）具有强专业语义、弱光照变化和高细粒度定位要求。研讨会旨在利用多模态强化学习和通用医疗基础模型（如 MedGRPO、MedVidBench），实现精准的手术步骤追踪与医学指令解答。
## 为什么这里还要补论文
截至 2026-06-22，很多 ECCV 2026 workshop 的正式 accepted papers 还没有统一公开。为了让这个目录现在就具备可读性和可用性，我额外收集了与 workshop 主题高度相关、并且能够公开下载的代表性论文。这些论文不默认等同于官方收录论文，但足以帮助快速建立对该 workshop 研究背景和技术主线的理解。

## 目前优先阅读什么
- 先看 `metainfo/metadata.json` 了解结构化字段。
- 再看 `metainfo/papers/index.json` 和 `metainfo/papers/README.md` 了解补充论文。
- 推荐优先打开的代表性论文：MedGRPO: Multi-Task Reinforcement Learning for Heterogeneous Medical Video Understanding。
