<div align="center">

<h1>Ben (Jiangan) Yuan</h1>

<p><strong>大模型预训练与中训练 · 知识蒸馏 · 数据与评测</strong></p>

<p>
  <a href="https://ben3892.github.io/"><strong>个人主页</strong></a>
  &nbsp;·&nbsp;
  <a href="https://scholar.google.com/citations?user=hUOpBWsAAAAJ">Google Scholar</a>
  &nbsp;·&nbsp;
  <a href="mailto:jianganyuan@link.cuhk.edu.cn">邮件联系</a>
</p>

<p>
  <a href="#研究与项目">研究项目</a>
  &nbsp;/&nbsp;
  <a href="#开源实现">开源实现</a>
  &nbsp;/&nbsp;
  <a href="#chatgpt-研究工具">ChatGPT 研究工具</a>
  &nbsp;/&nbsp;
  <a href="#工作与教育">工作与教育</a>
</p>

</div>

2025.08-2026.02 在百度搜索策略部参与 **100B 级 MoE 搜索大模型**的预训练与中训练。围绕训练目标、数据质量和能力评测，开展可复盘的对照实验。
2026.02-至今 在百度AMU团队（中训练和后训练）围绕mid-train、sft数据合成、CoT质量和benchmark错误归因开展方案设计与可复盘的对照实验相关工作。

## 研究与项目

### 蒸馏目标与监督信号选择

比较 **Forward KL 与 NTP 的领域能力差异**，设计领域条件目标路由，并从代理实验扩展到目标模型验证；进一步使用 1B Proxy 模型搜索 Top-k、Temperature 与损失权重等配置。

[蒸馏目标设计与规模化验证](https://ben3892.github.io/portfolio/llm-distillation-objectives/) · [源码与实验配置](https://github.com/Ben3892/domain_routing_distillation)

公开代码提供 LM、KD、领域路由、匹配 KD 预算的混合/随机对照及 Top-k、温度和 token 级路由配置。CPU 合成 smoke 用于检查目标与路由行为；完整 GPU 复现还需训练数据、checkpoint 和环境接入。

### 多 Teacher SFT 与思维链诊断

在同一底座上比较三种教师的 SFT 示范，用逐项判分追踪学生遗漏或放宽的硬约束。进一步比较 **Kimi K2.6 与 K3** 的同题轨迹，分析推导后验证、事实依据与重复作答稳定性，并检验筛选电报体示范后学生的表现。

[多教师 SFT 与 K2.6 / K3 轨迹分析](https://ben3892.github.io/portfolio/teacher-cot-transfer/)

### 数学与代码数据质量闭环

连接**知识点驱动合成、分领域过滤、答案投票与沙箱校验**。通过等 Token 对照和错误归因，区分数据规模与质量收益，再针对薄弱能力调整数据。

[数学与代码数据合成—过滤—评测闭环](https://ben3892.github.io/portfolio/math-code-data-pipeline/)

### 搜索 Agent 数据与原子能力

结合 **Wikipedia、混合检索与实体图**构造多跳问题和轨迹，拆解查询改写、证据定位与状态转移，开展课程式中训练和原子能力评测，并结合后训练 SFT 与 BrowseComp 评估在线搜索能力。

[搜索 Agent 多跳推理数据合成](https://ben3892.github.io/portfolio/search-agent-data-synthesis/)

## 开源实现

### [AgentProbe · 编程代理行为回放](https://ben3892.github.io/portfolio/agentprobe/)

**9 组成对实验**覆盖任务依赖、代码复用、连续训练与实验归因等行为。可逐步核对补丁、故障重试与匹配复跑结果，或导入自己的 JSONL 记录。内置 36 条轨迹来自脚本演示。

[交互回放](https://ben3892.github.io/agentprobe/) · [GitHub 源码与测试](https://github.com/Ben3892/AgentProbe)

### [题级评测与诊断闭环](https://github.com/Ben3892/data_evaluation_loop)

`data_evaluation_loop`

- **实现**：能力切片、`EvaluationResult`、`first_error` / `primary_error`、重复作答与正确性迁移；支持 AIME 最终答案及原始响应提取、整数判分和 `pass@k`，并检查模型与金标的一致性。
- **验证范围**：fixture 与 12 条公开 AIME 2024 模型响应回放用例覆盖提取、配对和统计；过程错误依赖显式标注，完整榜单结果需另行验证。另提供两组论文实验的启动与对照说明，完整训练复现仍需外部数据和模型产物。

### [最小训练、递归 SFT 与实验记忆](https://github.com/Ben3892/nano_model_experiment_framework)

`nano_model_experiment_framework`

- **实现**：PyTorch 与 Pai-Megatron-Patch 预训练/SFT、热启校验及递归 rollout；新增 Megatron Bridge 预训练、HF 权重导出与 verl GRPO 启动入口，并检查阶段间产物。
- **实验记忆**：AutoResearch 用同 seed 的 replay 配比对照积累 SQLite 证据；按协议隔离历史实验，用旧结果调整候选顺序，再以目标实验核对预测。
- **验证范围**：已有 CPU 合成实验与模拟 worker 契约测试；真实 Bridge 训练/导出、verl rollout/reward、A800 与完整 benchmark 仍待验收；OPD 尚未实现。

### [搜索 Agent 离线检索环境](https://github.com/Ben3892/search_agent_environment)

`search_agent_environment`

- **实现**：BM25、Embedding/FAISS 与重排，提供 `/search`、`/search_chunks`、`/visit` 接口及部署说明。
- **验证范围**：完整 GPU 链路需在目标环境验证。

近期合并：[Bridge 预训练、HF 导出与 verl GRPO 入口 · 2026-12-06](https://github.com/Ben3892/nano_model_experiment_framework/pull/6) · [跨实验记忆与预测核对 · 2026-12-04](https://github.com/Ben3892/nano_model_experiment_framework/pull/5) · [领域路由实验启动器与对照配置 · 2026-11-26](https://github.com/Ben3892/domain_routing_distillation/pull/1)。

## ChatGPT 研究工具

- [大模型训练与 Case 分析](https://chatgpt.com/skills?skill_id=6b0934f8e364819187111fbff94f0f4b) · 上传训练日志或两组评测结果，先看指标变化，再并排比较同一题的多次作答。例如，找出蒸馏后答对次数变少的题，定位模型提出正确候选、随后又改错的原句。
- [设计评审 · 一问一图](https://chatgpt.com/skills?skill_id=6b093aa3b11c8191bfd48908fa8f2a11) · 把论文、GitHub 仓库或设计文档中的关键问题画成图。例如，用一条训练样本串起论文中的方法和仓库里的调用路径，每张图附对应章节或代码位置。

## 工作与教育

**百度 · 搜索策略部** &nbsp; 2025.08 — 至今  
蒸馏目标设计、数学与代码数据策略、评测归因与搜索 Agent 数据合成。

<details>
<summary><strong>展开工作职责与实验背景</strong></summary>

从事大模型预训练与中训练，主要负责蒸馏目标设计、数学与代码数据策略、评测归因和搜索 Agent 数据合成。

- **预训练与中训练蒸馏目标**：完成裁剪后模型的离线 Forward KL 恢复训练，在代表性评测上保留 Teacher 约 **90+%** 的能力；分析 Forward KL 与下一 Token 预测（NTP）在不同领域的能力权衡，设计领域条件目标路由，并在代理模型与目标模型上验证。
- **数学与代码数据**：搭建合成、质量过滤、知识规则约束、多答案投票与沙箱执行校验的数据流水线，形成约 **100B级别 Token** 的有效训练数据；通过等 Token 对照实验与错误归因持续改进数据质量。
- **搜索 Agent**：基于 Wikipedia、BM25、向量召回、重排与实体图合成多跳问题和搜索轨迹，将查询改写、证据定位与状态转移等能力拆解为原子任务，开展课程式中训练与细粒度评测。
- **后训练跨词表蒸馏**：设计 off-policy KD 目标，对齐不同模型的输出分布，为跨词表 MOPD 提供热启模型。

</details>

**教育经历**

- **香港中文大学（深圳）** · 2023.09 — 2025.07
- **华南理工大学** · 2019.09 — 2023.07

## 技术与分享

<details>
<summary><strong>工具、技术方向与阅读笔记</strong></summary>

<p align="center">
  <a href="https://skillicons.dev">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py,pytorch,cpp,linux,bash,git,github,docker&amp;theme=dark&amp;perline=8" />
      <img alt="Python, PyTorch, C++, Linux, Bash, Git, GitHub and Docker" src="https://skillicons.dev/icons?i=py,pytorch,cpp,linux,bash,git,github,docker&amp;theme=light&amp;perline=8" />
    </picture>
  </a>
</p>

<p align="center">
  <img alt="CUDA" src="https://img.shields.io/badge/CUDA-76B900?style=flat-square&amp;logo=nvidia&amp;logoColor=white" />
  <img alt="Triton" src="https://img.shields.io/badge/Triton-2563EB?style=flat-square" />
  <img alt="Megatron-LM" src="https://img.shields.io/badge/Megatron--LM-76B900?style=flat-square&amp;logo=nvidia&amp;logoColor=white" />
  <img alt="verl" src="https://img.shields.io/badge/verl-7C3AED?style=flat-square" />
</p>

- **模型训练**：LLM Pre-training、Mid-training、SFT、MoE、Knowledge Distillation、Forward KL、NTP。
- **数据与评测**：数据合成、质量过滤、沙箱校验、能力评测与错误归因、课程学习。
- **检索与 Agent**：BM25、Embedding、Reranking、实体图、多跳推理、Query Reformulation、Evidence Grounding。
- **训练系统**：分布式训练、CUDA、Triton、Kernel Fusion。

持续整理大模型训练与系统相关笔记，包括 Megatron-LM、verl 源码阅读，以及 Attention 机制、Attention Sink 和技术报告阅读。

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

欢迎围绕大模型训练、知识蒸馏、训练数据与可解释性交流：**[jianganyuan@link.cuhk.edu.cn](mailto:jianganyuan@link.cuhk.edu.cn)**。
