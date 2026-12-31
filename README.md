<div align="center">

<h1>Ben (Jiangan) Yuan</h1>

<p>
  <a href="./README.md"><strong>中文</strong></a>
  &nbsp;|&nbsp;
  <a href="./README.en.md">English</a>
</p>

<p><strong>大模型预训练与中后训练 · 知识蒸馏 · 数据与评测 · Agent 行为诊断</strong></p>

<p>
  <a href="https://ben3892.github.io/">
    <img alt="个人主页 · ben3892.github.io" src="https://img.shields.io/badge/Homepage-ben3892.github.io-0969da?style=flat&amp;labelColor=1f2328" />
  </a>
  &nbsp;
  <a href="https://scholar.google.com/citations?user=hUOpBWsAAAAJ">
    <img alt="Google Scholar" src="https://img.shields.io/badge/Google_Scholar-Profile-0969da?style=flat&amp;logo=googlescholar&amp;logoColor=white&amp;labelColor=1f2328" />
  </a>
  &nbsp;
  <a href="mailto:jianganyuan@link.cuhk.edu.cn">
    <img alt="邮件联系 · jianganyuan@link.cuhk.edu.cn" src="https://img.shields.io/badge/Email-Contact-0969da?style=flat&amp;labelColor=1f2328" />
  </a>
</p>

<p>
  <sub>
    <a href="#研究与项目">研究与项目</a>
    &nbsp;·&nbsp;
    <a href="#开源实现">开源实现</a>
    &nbsp;·&nbsp;
    <a href="#chatgpt-研究工具">ChatGPT 研究工具</a>
    &nbsp;·&nbsp;
    <a href="#工作与教育">工作与教育</a>
    &nbsp;·&nbsp;
    <a href="#技术栈与动态">技术栈与动态</a>
  </sub>
</p>

</div>

> - **2026.02 — 至今 · 百度 AMU 团队（中训练与后训练）**：围绕 Mid-training、SFT 数据合成、CoT 质量与 Benchmark 错误归因，开展方案设计与可复盘的对照实验。
> - **2025.08 — 2026.02 · 百度搜索策略部**：参与 **100B 级 MoE 搜索大模型**的预训练与中训练，聚焦蒸馏目标、数学与代码数据策略、评测归因及搜索 Agent 数据合成。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-overview-dark.svg" />
  <img width="100%" alt="Ben (Jiangan) Yuan 核心研究与工程指标概览：100B MoE 训练、90+% 离线蒸馏恢复、~100B 数学与代码数据闭环、5 个公开仓库" src="assets/profile-overview.svg" />
</picture>

## 研究与项目

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/research-loop-dark.svg" />
  <img width="100%" alt="研究与工程可复盘实验闭环：数据合成与过滤、蒸馏与训练目标、评测归因与行为诊断" src="assets/research-loop.svg" />
</picture>

### 蒸馏目标与监督信号选择

针对离线蒸馏与下一 Token 预测（NTP）在不同领域的能力权衡，完成裁剪模型的离线 Forward KL 恢复训练（在代表性评测上保留 Teacher 约 **90+%** 能力），并进一步设计**领域条件目标路由**，从代理实验扩展至目标模型验证；同时基于 1B Proxy 模型搜索 Top-k、Temperature 与损失权重等配置。

→ [项目详情 · 蒸馏目标设计与规模化验证](https://ben3892.github.io/portfolio/llm-distillation-objectives/) &nbsp;·&nbsp; [开源代码 · `domain_routing_distillation`](https://github.com/Ben3892/domain_routing_distillation)

### 多 Teacher SFT 与思维链诊断

针对同一底座学习不同教师后出现数学排序反转的现象，对比三类 Teacher 的 SFT 示范，通过逐项判分追踪学生遗漏或放宽的硬约束；进一步比较 **Kimi K2.6 与 K3** 的同题轨迹，拆解推导后验证、事实依据与重复作答稳定性——观察到**筛除省略中间说明的“电报体”轨迹后学生多项通用评测回升**（同时受样本组成变化影响），且学 K3 的学生在同题稳定答对次数与 `pass@32` 覆盖率之间呈现明显权衡。

→ [项目详情 · 多教师 SFT 与 K2.6 / K3 轨迹分析](https://ben3892.github.io/portfolio/teacher-cot-transfer/)

### 数学与代码数据质量闭环

构建覆盖**知识点驱动合成、分领域过滤、多答案投票与沙箱执行校验**的数据流水线，形成约 **100B 级别 Token** 的有效训练数据；通过等 Token 预算对照实验与题级错误归因，区分数据规模与质量收益，持续针对薄弱能力定向迭代数据策略。

→ [项目详情 · 数学与代码数据合成—过滤—评测闭环](https://ben3892.github.io/portfolio/math-code-data-pipeline/)

### 搜索 Agent 数据与原子能力

结合 **Wikipedia、混合检索与实体图**合成多跳问题与搜索轨迹，将端到端搜索拆解为查询改写、证据定位与状态转移等原子任务，开展课程式中训练与原子能力评测，并结合后训练 SFT 与 **BrowseComp** 评估在线搜索能力。

→ [项目详情 · 搜索 Agent 多跳推理数据合成](https://ben3892.github.io/portfolio/search-agent-data-synthesis/) &nbsp;·&nbsp; [配套离线检索环境 · `search_agent_environment`](https://github.com/Ben3892/search_agent_environment)

## 开源实现

<!-- .github/workflows/snake.yml 每天同步公开仓库信息并更新此状态看板。 -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/repo-board-dark.svg" />
  <img width="100%" alt="5 个公开仓库的核心聚焦、验证边界与同步状态看板" src="assets/repo-board.svg" />
</picture>

### 编程代理行为回放 · [`AgentProbe`](https://github.com/Ben3892/AgentProbe)

面向编程与科研代理的可视化行为回放与诊断工具。源码提供 **12 组成对任务**，新增[双约束修复与测试完整性检查](https://github.com/Ben3892/AgentProbe/blob/91c7bcee78d5ae9876e140c8a0ad9eb604729667/agentprobe/multiturn.py)。这些任务检查任务依赖、代码复用、连续训练与实验归因等行为。新增[反复修改诊断](https://ben3892.github.io/agentprobe/#oscillation)，逐步标出无证据反悔、无验证重写、修改振荡和正确解破坏。

→ [在线交互回放](https://ben3892.github.io/agentprobe/) &nbsp;·&nbsp; [项目说明](https://ben3892.github.io/portfolio/agentprobe/) &nbsp;·&nbsp; [源码与测试](https://github.com/Ben3892/AgentProbe)

<sub>说明：站内固定版回放含 10 组任务、40 条脚本轨迹，支持本地导入真实运行记录。</sub>

### 题级评测与诊断闭环 · [`data_evaluation_loop`](https://github.com/Ben3892/data_evaluation_loop)

面向模型迭代的细粒度评测与错误归因工具：支持能力切片统计、定位首错与主因错误（`first_error` / `primary_error`）、追踪重复作答中的正确性迁移；内置 AIME 最终答案与原始响应提取、整数判分、`pass@k` 与模型—金标一致性校验，并附两组论文实验的启动与对照说明。

<sub>验证边界：fixture 与 12 条公开 AIME 2024 模型响应回放用例已覆盖提取、配对与统计；过程错误依赖显式标注，完整榜单验证与论文训练复现需另行接入外部数据与模型产物。</sub>

### 最小训练、递归 SFT 与实验记忆 · [`nano_model_experiment_framework`](https://github.com/Ben3892/nano_model_experiment_framework)

面向小规模对照实验的训练与自动实验框架：打通 PyTorch 与 Pai-Megatron-Patch 预训练/SFT、热启校验与递归 Rollout，新增 Megatron Bridge 预训练、HF 权重导出与 verl GRPO 启动入口及阶段间产物检查。内置 AutoResearch 实验记忆模块，用同 Seed 的 Replay 配比对照在 SQLite 中积累证据，按协议隔离历史记录以调整候选排序，再以目标实验核对预测。[HF 训练入口](https://github.com/Ben3892/nano_model_experiment_framework/blob/27d14c8f7e49bf88f311a9a5cea0eaf7232f617e/src/opd/run_opd.py) 支持教师与学生分设备运行，用无标签问题生成蒸馏轨迹，并可混入带答案的回放样本。

<sub>验证边界：已完成 CPU 合成实验与模拟 Worker 契约测试；真实 Bridge 训练/导出、verl Rollout/Reward、A800 与完整 Benchmark 仍待目标环境验收，本地 PyTorch 在线策略蒸馏（OPD）已通过 CPU 合成测试。学生先采样回复，冻结教师在同一轨迹上打分，只对回复与 EOS 计算正向 KL、反向 KL 或 JSD。 verl OPD 启动入口仅经模拟 worker 验证。</sub>

### 领域条件蒸馏路由配置 · [`domain_routing_distillation`](https://github.com/Ben3892/domain_routing_distillation)

配套蒸馏目标研究的公开代码与实验启动器：提供 LM、KD、领域条件路由、匹配 KD 预算的混合/随机对照，以及 Top-k、Temperature 与 Token 级路由配置。[缓存诊断脚本](https://github.com/Ben3892/domain_routing_distillation/blob/c66fc42235b32a24fba19b92c1fa4219d144a367/projects/run_experiment.py) 可直接读取教师 Top-k 缓存，统计原文 token 的覆盖率与概率质量。

<sub>验证边界：已通过 CPU 合成 Smoke 检查目标与路由行为；完整 GPU 复现需另行接入训练数据、Checkpoint 与训练环境。</sub>

### 搜索 Agent 离线检索环境 · [`search_agent_environment`](https://github.com/Ben3892/search_agent_environment)

面向搜索 Agent 训练与评测的可复现离线检索服务：集成 BM25、Embedding/FAISS 向量召回与重排，提供 `/search`、`/search_chunks`、`/visit` 接口及部署说明。

<sub>验证边界：完整 GPU 检索与重排链路需在目标环境中验证。</sub>

### 近期合并

- `2026-12-26` · [跨规模 OPD 与 HF 自训练实验入口](https://github.com/Ben3892/nano_model_experiment_framework/pull/7)（支持分块计算损失，GPU 显存与 GSM8K 效果待验收）
- `2026-12-13` · [PyTorch 在线策略蒸馏与稀疏 MoE](https://github.com/Ben3892/nano_model_experiment_framework/blob/a9c43405a2520ffdf31ec0d3228179145209c629/tests/test_opd.py)（CPU 合成测试覆盖稠密与 MoE 学生）
- `2026-12-06` · [Bridge 预训练、HF 导出与 verl GRPO 入口](https://github.com/Ben3892/nano_model_experiment_framework/pull/6)（`nano_model_experiment_framework`）
- `2026-12-04` · [跨实验记忆与预测核对](https://github.com/Ben3892/nano_model_experiment_framework/pull/5)（`nano_model_experiment_framework`）
- `2026-11-26` · [领域路由实验启动器与对照配置](https://github.com/Ben3892/domain_routing_distillation/pull/1)（`domain_routing_distillation`）

## ChatGPT 研究工具

我用这组 Skills 协调代码实现与验收、诊断训练结果，也用它们梳理论文与代码的对应关系。

- **[pair-code · 双 Agent 编程与独立验收](https://github.com/Ben3892/Ben3892/tree/main/skills/pair-code)**　执行者把 A 送审后立即做 B，审查者独立验证 A，最后再联测整批改动。[查看协作规则](https://github.com/Ben3892/Ben3892/blob/main/skills/pair-code/SKILL.md) · [安装到 agy](https://github.com/Ben3892/Ben3892/tree/main/skills/pair-code#安装到-antigravity-cli)
- **[大模型训练与 Case 分析](https://chatgpt.com/skills?skill_id=6b0934f8e364819187111fbff94f0f4b)**：上传训练日志或两组评测结果，先看指标变化，再并排比较同一题的多次作答——例如找出蒸馏后答对次数变少的题，定位模型提出正确候选、随后又改错的原句。
- **[设计评审 · 一问一图](https://chatgpt.com/skills?skill_id=6b093aa3b11c8191bfd48908fa8f2a11)**：把论文、GitHub 仓库或设计文档中的关键问题画成图——例如用一条训练样本串起论文方法与仓库调用路径，每张图附对应章节或代码位置。

## 工作与教育

**百度 · AMU 团队（中训练与后训练）** &nbsp; `2026.02 — 至今`<br />
围绕 Mid-training、SFT 数据合成、CoT 质量与 Benchmark 错误归因，开展方案设计与可复盘的对照实验。

**百度 · 搜索策略部** &nbsp; `2025.08 — 2026.02`<br />
参与 100B 级 MoE 搜索大模型预训练与中训练，负责蒸馏目标设计、数学与代码数据策略、评测归因与搜索 Agent 数据合成。

<details>
<summary><strong>展开搜索策略部工作职责与实验背景</strong></summary>

- **预训练与中训练蒸馏目标**：完成裁剪后模型的离线 Forward KL 恢复训练，在代表性评测上保留 Teacher 约 **90+%** 的能力；分析 Forward KL 与下一 Token 预测（NTP）在不同领域的能力权衡，设计领域条件目标路由，并在代理模型与目标模型上验证。
- **数学与代码数据**：搭建合成、质量过滤、知识规则约束、多答案投票与沙箱执行校验的数据流水线，形成约 **100B 级别 Token** 的有效训练数据；通过等 Token 对照实验与错误归因持续改进数据质量。
- **搜索 Agent**：基于 Wikipedia、BM25、向量召回、重排与实体图合成多跳问题和搜索轨迹，将查询改写、证据定位与状态转移等能力拆解为原子任务，开展课程式中训练与细粒度评测。
- **后训练跨词表蒸馏**：设计 off-policy KD 目标，对齐不同模型的输出分布，为跨词表 MOPD 提供热启模型。

</details>

**教育经历**

- **香港中文大学（深圳）** · `2023.09 — 2025.07`
- **华南理工大学** · `2019.09 — 2023.07`

## 技术栈与动态

核心方向覆盖大模型训练与蒸馏、数据合成与评测归因、检索与 Agent 系统，并在 [博客与实验复盘](https://ben3892.github.io/blog/) 与 [论文阅读笔记](https://ben3892.github.io/blog-paper-reading/) 中持续整理 Megatron-LM、verl 源码阅读、Attention 机制 / Attention Sink 及对照实验复盘（近期：[只回答一次，还该选领域路由吗？](https://ben3892.github.io/blog/routing-pass-k/) · [少训练一步，旧实验的预测还成立吗？](https://ben3892.github.io/blog/replay-memory/)）。

<details>
<summary><strong>工具链与技术方向</strong></summary>

<p align="center">
  <a href="https://skillicons.dev">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py,pytorch,cpp,linux,bash,git,github,docker&amp;theme=dark&amp;perline=8" />
      <img alt="Python, PyTorch, C++, Linux, Bash, Git, GitHub and Docker" src="https://skillicons.dev/icons?i=py,pytorch,cpp,linux,bash,git,github,docker&amp;theme=light&amp;perline=8" />
    </picture>
  </a>
</p>

<p align="center">
  <img alt="CUDA" src="https://img.shields.io/badge/CUDA-76B900?style=flat&amp;logo=nvidia&amp;logoColor=white" />
  <img alt="Triton" src="https://img.shields.io/badge/Triton-2563EB?style=flat" />
  <img alt="Megatron-LM" src="https://img.shields.io/badge/Megatron--LM-76B900?style=flat&amp;logo=nvidia&amp;logoColor=white" />
  <img alt="verl" src="https://img.shields.io/badge/verl-7C3AED?style=flat" />
</p>

- **模型训练**：LLM Pre-training、Mid-training、SFT、MoE、Knowledge Distillation、Forward KL、NTP。
- **数据与评测**：数据合成、质量过滤、沙箱校验、能力评测与错误归因、课程学习。
- **检索与 Agent**：BM25、Embedding、Reranking、实体图、多跳推理、Query Reformulation、Evidence Grounding。
- **训练系统**：分布式训练、CUDA、Triton、Kernel Fusion。

</details>

<details>
<summary><strong>GitHub 活跃度 · 统计与贡献动画</strong></summary>

<p align="center">
  <a href="https://github.com/Ben3892">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://github-stats-extended.vercel.app/api?username=Ben3892&amp;show_icons=true&amp;theme=github_dark&amp;hide_border=true&amp;rank_icon=github" />
      <img height="175" alt="Ben3892 GitHub stats: stars, commits, pull requests, issues and contributions" src="https://github-stats-extended.vercel.app/api?username=Ben3892&amp;show_icons=true&amp;theme=default&amp;hide_border=true&amp;rank_icon=github" />
    </picture>
  </a>
  <a href="https://github.com/Ben3892?tab=repositories">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://github-stats-extended.vercel.app/api/top-langs/?username=Ben3892&amp;layout=compact&amp;langs_count=6&amp;theme=github_dark&amp;hide_border=true" />
      <img height="175" alt="Most used languages in Ben3892's public repositories" src="https://github-stats-extended.vercel.app/api/top-langs/?username=Ben3892&amp;layout=compact&amp;langs_count=6&amp;theme=default&amp;hide_border=true" />
    </picture>
  </a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/github-activity-dark.svg" />
  <img width="100%" alt="Ben3892 GitHub contribution activity over the last 31 days" src="assets/github-activity.svg" />
</picture>

<!-- .github/workflows/snake.yml 每天更新 assets 中的活跃度图和贡献动画。 -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/github-contribution-grid-snake-dark.svg" />
  <img width="100%" alt="Animated snake following Ben3892's GitHub contribution calendar" src="assets/github-contribution-grid-snake.svg" />
</picture>

</details>

---

欢迎围绕大模型训练、知识蒸馏、数据与评测归因及 Agent 行为诊断交流：**[jianganyuan@link.cuhk.edu.cn](mailto:jianganyuan@link.cuhk.edu.cn)**。
