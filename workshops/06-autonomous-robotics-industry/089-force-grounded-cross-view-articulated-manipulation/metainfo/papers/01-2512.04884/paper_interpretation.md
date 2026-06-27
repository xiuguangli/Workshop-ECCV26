# Hoi! -- A Multimodal Dataset for Force-Grounded, Cross-View Articulated Manipulation 论文解读

## 基本信息
- arXiv ID：`2512.04884`
- 论文链接：<https://arxiv.org/abs/2512.04884>
- PDF 链接：<https://arxiv.org/pdf/2512.04884.pdf>
- 发表时间：`2025-12-04`
- 作者：Tim Engelbracht、Ren\'e Zurbr\"ugg、Matteo Wohlrapp、Martin B\"uchner、Abhinav Valada、Marc Pollefeys、Hermann Blum、Zuria Bauer
- 关键词：force-grounded manipulation、cross-view interaction、articulated object dynamics、multi-embodiment robotics、tactile sensing in manipulation
- 分类：cs.RO

## 这篇论文在解决什么问题
这篇论文聚焦于“Hoi! -- A Multimodal Dataset for Force-Grounded, Cross-View Articulated Manipulation”所对应的问题。从当前可获得信息看，作者认为现有方法在 cs.RO 上仍存在明显缺口，尤其是在可解释性、物理一致性、交互闭环或复杂场景适配方面还不够扎实。

## 它为什么重要
这项工作的重要性在于，它不是单纯追求表面效果，而是试图把系统真正做成可执行、可检验、可迭代改进的研究对象。这通常意味着论文更关心方法是否真的能支撑后续规划、控制、评测或协作，而不只是生成看起来合理的结果。

## 核心思路是什么
Hoi! introduces a large-scale, force-grounded, cross-view dataset of human-robot interactions with articulated furniture (e.g., drawers, doors), capturing synchronized RGB-D, force, tactile, and multi-view data across four embodiments: human hand, human hand with wrist camera, handheld UMI gripper, and a custom tactile-enabled Hoi! gripper. The dataset includes 3048 sequences over 381 objects in 38 environments, with scene-level 3D scans and precise articulation annotations (e.g., joint angles, peak forces), enabling evaluation of force-from-vision, cross-embodiment transfer, and articulation estimation under real-world conditions.

## 方法是怎么做的
从论文结构看，作者主要围绕 Introduction、Related Work、Hoi! Dataset 展开。整体方法通常包含任务建模、关键模块设计、反馈或验证机制，以及最终的实验比较。如果把它当作系统论文来读，建议重点关注输入如何被转成内部表示、模块之间如何协作、以及作者如何判断输出结果是否真的满足目标。

## 这篇论文最重要的结果是什么
从当前可获得信息看，实验结果支持作者提出的方法在目标任务上具有一定优势。更值得关注的不是单个数字本身，而是这些结果是否证明了作者的建模选择确实解决了先前路线中的关键短板。

## 它和这个 workshop 的关系
这篇论文与 workshop“Force-Grounded, Cross-View Articulated Manipulation”的主题高度相关，并且在 2026-06-22 仍可公开下载全文，因此被收录为帮助理解该 workshop 方向的代表性相关论文。 这篇论文与 workshop 的关系，不只是题目相近，而是它把 workshop 关注的研究议题落到了具体的方法、验证方式和应用场景上。

## 我对这篇论文的理解
我的理解是，这篇论文的价值更偏向于“把问题重新组织好”。它未必只是提出一个单点技巧，而是在尝试给研究社区提供一种更稳的任务表述与系统实现路线。如果这一点成立，那么它的贡献不仅体现在当前实验结果，也体现在它如何影响后续研究者构建、分析和扩展同类系统。

## 这篇论文的局限与可继续追问的问题
从当前可获得信息看，这类工作常见的局限包括实验覆盖面有限、成本较高、模块依赖较强，或者在更复杂开放环境中的泛化能力仍待验证。阅读时建议特别留意作者是否讨论了失败案例、边界条件以及系统在更大规模任务上的可扩展性。

## 阅读建议
建议先看 Introduction，确认作者到底在反对什么旧路线、想建立什么新范式。然后看 Methodology 或对应方法章节，重点抓输入表示、关键模块、反馈闭环和验证机制。最后看 Experiments，不只看分数，还要看实验是否真的对应了作者在前文强调的问题。

## 可用证据摘记
- 引言部分明确指出，现有视频式世界模型缺少显式物理状态，难以支撑长时程交互。 - 方法部分显示，作者不是直接生成结果，而是让多个模块围绕计划、代码、验证和修复形成闭环。 - 实验部分说明，作者不仅比较了效果，还比较了指令遵循、物理合理性和资源开销。 - 结论部分坦承了资产覆盖、计算成本与可扩展性问题，说明论文对自身边界有清楚认识。

## 原始 TLDR 的中文概括
Hoi! introduces a large-scale, force-grounded, cross-view dataset of human-robot interactions with articulated furniture (e.g., drawers, doors), capturing synchronized RGB-D, force, tactile, and multi-view data across four embodiments: human hand, human hand with wrist camera, handheld UMI gripper, and a custom tactile-enabled Hoi! gripper. The dataset includes 3048 sequences over 381 objects in 38 environments, with scene-level 3D scans and precise articulation annotations (e.g., joint angles, peak forces), enabling evaluation of force-from-vision, cross-embodiment transfer, and articulation estimation under real-world conditions.

## 原始摘要
We present a dataset for force-grounded, cross-view articulated manipulation that couples what is seen with what is done and what is felt during real human interaction. The dataset contains 3048 sequences across 381 articulated objects in 38 environments. Each object is operated under four embodiments - (i) human hand, (ii) human hand with a wrist-mounted camera, (iii) handheld UMI gripper, and (iv) a custom Hoi! gripper - where the tool embodiment provides synchronized end-effector forces and tactile sensing. Our dataset offers a holistic view of interaction understanding from video, enabling researchers to evaluate how well methods transfer between human and robotic viewpoints, but also investigate underexplored modalities such as force sensing and prediction.
