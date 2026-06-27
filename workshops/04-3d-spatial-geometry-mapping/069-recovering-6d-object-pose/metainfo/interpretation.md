# Recovering 6D Object Pose 的内容解读

## 这是什么 workshop
`R6D` 是 ECCV 2026 官方 workshop 名单中的一个专题活动。当前已核验的信息来自 ECCV 官方列表、workshop 官网和/或 OpenReview 等公开来源。

## 我对它主题的理解
R6D 2026 是第 11 届 Recovering 6D Object Pose workshop，2026 主题转向 monocular 3D object grounding，并与 BOP Challenge 2026 / BOP-Refer benchmark 联动。官网确认 workshop 时间为 2026-09-08 08:00-12:00 CEST，论文截止 2026-07-24，通知 2026-08-07，camera-ready 2026-08-14，BOP Challenge 最终提交截止 2026-11-27。

从研究脉络看，它主要围绕 六自由度位姿估计、3D object grounding、BOP Challenge、视觉语言模型 展开。需要特别注意的是：这里记录的是公开可验证信息；官网没有明确公布的日期、奖金、评测指标或组织细节不会被补造。

## 投稿/参与判断
当前最重要的近期节点是 `2026-07-24`。 具体投稿格式、review 类型、是否归档、challenge 平台和可行性评估见 `metainfo/research.json` / `metainfo/research.md`。

## Challenge / Competition
本 workshop 已确认包含 challenge：BOP Challenge 2026。参赛细节见 `metainfo/research.json` 的 `challenge_details` 和 `participation_feasibility` 字段。

## 为什么这里还要补论文
截至 2026-06-26，很多 ECCV 2026 workshop 的正式 accepted papers 还没有统一公开。为了让这个目录现在就具备可读性和可用性，我额外收集了与 workshop 主题相关、并且能够公开下载的代表性论文。这些论文不默认等同于官方收录论文，但能帮助快速建立研究背景。

## 目前优先阅读什么
- 先看 `metainfo/metadata.json` 了解结构化核心字段。
- 再看 `metainfo/research.md` 获取人工可读总结与行动建议。
- 推荐优先打开的代表性论文：Deep-6DPose: Recovering 6D Object Pose from a Single RGB Image。
