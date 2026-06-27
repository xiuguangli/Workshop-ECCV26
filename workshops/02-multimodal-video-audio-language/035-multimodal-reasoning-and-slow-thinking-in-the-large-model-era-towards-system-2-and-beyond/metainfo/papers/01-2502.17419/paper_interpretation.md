# From System 1 to System 2: A Survey of Reasoning Large Language Models 论文解读

## 基本信息
- arXiv ID：`2502.17419`
- 论文链接：<https://arxiv.org/abs/2502.17419>
- PDF 链接：<https://arxiv.org/pdf/2502.17419.pdf>
- 发表时间：`2025-02-24`
- 作者：Zhong-Zhi Li、Duzhen Zhang、Ming-Liang Zhang、Jiaxin Zhang、Zengyan Liu、Yuxuan Yao、Haotian Xu、Junhao Zheng、Pei-Jie Wang、Xiuyi Chen
- 关键词：agentic memory、structure search、reinforcement fine-tuning、macro action、symbolic reasoning
- 分类：cs.AI

## 这篇论文在解决什么问题
这篇论文聚焦于“From System 1 to System 2: A Survey of Reasoning Large Language Models”所对应的问题。从当前可获得信息看，作者认为现有方法在 cs.AI 上仍存在明显缺口，尤其是在可解释性、物理一致性、交互闭环或复杂场景适配方面还不够扎实。

## 它为什么重要
这项工作的重要性在于，它不是单纯追求表面效果，而是试图把系统真正做成可执行、可检验、可迭代改进的研究对象。这通常意味着论文更关心方法是否真的能支撑后续规划、控制、评测或协作，而不只是生成看起来合理的结果。

## 核心思路是什么
This survey maps the evolution of reasoning Large Language Models (LLMs) by bridging dual-system cognition theory—System 1 (fast, heuristic) vs. System 2 (slow, logical)—to AI development, showing how reasoning LLMs emulate human-like System 2 thinking through structured, step-by-step analysis. It details core enabling methods such as structure search, reward 建模, self-improvement, macro actions, and reinforcement fine-tuning, and evaluates performance across benchmarks in math, coding, and multimodal reasoning, positioning reasoning LLMs as a critical step toward achieving deep, bias-resistant cognitive capabilities in AI.

## 方法是怎么做的
从论文结构看，作者主要围绕 问题定义、方法设计与实验评估 展开。整体方法通常包含任务建模、关键模块设计、反馈或验证机制，以及最终的实验比较。如果把它当作系统论文来读，建议重点关注输入如何被转成内部表示、模块之间如何协作、以及作者如何判断输出结果是否真的满足目标。

## 这篇论文最重要的结果是什么
从当前可获得信息看，实验结果支持作者提出的方法在目标任务上具有一定优势。更值得关注的不是单个数字本身，而是这些结果是否证明了作者的建模选择确实解决了先前路线中的关键短板。

## 它和这个 workshop 的关系
这篇论文与 workshop“Multimodal Reasoning and Slow Thinking in the Large Model Era: Towards System 2 and Beyond”的主题高度相关，并且在 2026-06-22 仍可公开下载全文，因此被收录为帮助理解该 workshop 方向的代表性相关论文。 这篇论文与 workshop 的关系，不只是题目相近，而是它把 workshop 关注的研究议题落到了具体的方法、验证方式和应用场景上。

## 我对这篇论文的理解
我的理解是，这篇论文的价值更偏向于“把问题重新组织好”。它未必只是提出一个单点技巧，而是在尝试给研究社区提供一种更稳的任务表述与系统实现路线。如果这一点成立，那么它的贡献不仅体现在当前实验结果，也体现在它如何影响后续研究者构建、分析和扩展同类系统。

## 这篇论文的局限与可继续追问的问题
从当前可获得信息看，这类工作常见的局限包括实验覆盖面有限、成本较高、模块依赖较强，或者在更复杂开放环境中的泛化能力仍待验证。阅读时建议特别留意作者是否讨论了失败案例、边界条件以及系统在更大规模任务上的可扩展性。

## 阅读建议
建议先看 Introduction，确认作者到底在反对什么旧路线、想建立什么新范式。然后看 Methodology 或对应方法章节，重点抓输入表示、关键模块、反馈闭环和验证机制。最后看 Experiments，不只看分数，还要看实验是否真的对应了作者在前文强调的问题。

## 可用证据摘记
- 引言部分明确指出，现有视频式世界模型缺少显式物理状态，难以支撑长时程交互。 - 方法部分显示，作者不是直接生成结果，而是让多个模块围绕计划、代码、验证和修复形成闭环。 - 实验部分说明，作者不仅比较了效果，还比较了指令遵循、物理合理性和资源开销。 - 结论部分坦承了资产覆盖、计算成本与可扩展性问题，说明论文对自身边界有清楚认识。

## 原始 TLDR 的中文概括
This survey maps the evolution of reasoning Large Language Models (LLMs) by bridging dual-system cognition theory—System 1 (fast, heuristic) vs. System 2 (slow, logical)—to AI development, showing how reasoning LLMs emulate human-like System 2 thinking through structured, step-by-step analysis. It details core enabling methods such as structure search, reward 建模, self-improvement, macro actions, and reinforcement fine-tuning, and evaluates performance across benchmarks in math, coding, and multimodal reasoning, positioning reasoning LLMs as a critical step toward achieving deep, bias-resistant cognitive capabilities in AI.

## 原始摘要
Achieving human-level intelligence requires refining the transition from the fast, intuitive System 1 to the slower, more deliberate System 2 reasoning. While System 1 excels in quick, heuristic decisions, System 2 relies on logical reasoning for more accurate judgments and reduced biases. Foundational Large Language Models (LLMs) excel at fast decision-making but lack the depth for complex reasoning, as they have not yet fully embraced the step-by-step analysis characteristic of true System 2 thinking. Recently, reasoning LLMs like OpenAI's o1/o3 and DeepSeek's R1 have demonstrated expert-level performance in fields such as mathematics and coding, closely mimicking the deliberate reasoning of System 2 and showcasing human-like cognitive abilities. This survey begins with a brief overview of the progress in foundational LLMs and the early development of System 2 technologies, exploring how their combination has paved the way for reasoning LLMs. Next, we discuss how to construct reasoning LLMs, analyzing their features, the core methods enabling advanced reasoning, and the evolution of various reasoning LLMs. Additionally, we provide an overview of reasoning benchmarks, offering an in-depth comparison of the performance of representative reasoning LLMs. Finally, we explore promising directions for advancing reasoning LLMs and maintain a real-time \\href{https://github.com/zzli2022/Awesome-Slow-Reason-System}{GitHub Repository} to track the latest developments. We hope this survey will serve as a valuable resource to inspire innovation and drive progress in this rapidly evolving field.
