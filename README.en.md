<div align="center">

<h1>Ben (Jiangan) Yuan</h1>

<p>
  <a href="./README.md">中文</a>
  &nbsp;|&nbsp;
  <a href="./README.en.md"><strong>English</strong></a>
</p>

<p><strong>LLM training · Knowledge distillation · Data quality and evaluation · Agent behavior</strong></p>

<p>
  <a href="https://ben3892.github.io/">
    <img alt="Personal website · ben3892.github.io" src="https://img.shields.io/badge/Homepage-ben3892.github.io-0969da?style=flat&amp;labelColor=1f2328" />
  </a>
  &nbsp;
  <a href="https://scholar.google.com/citations?user=hUOpBWsAAAAJ">
    <img alt="Google Scholar" src="https://img.shields.io/badge/Google_Scholar-Profile-0969da?style=flat&amp;logo=googlescholar&amp;logoColor=white&amp;labelColor=1f2328" />
  </a>
  &nbsp;
  <a href="mailto:jianganyuan@link.cuhk.edu.cn">
    <img alt="Email · jianganyuan@link.cuhk.edu.cn" src="https://img.shields.io/badge/Email-Contact-0969da?style=flat&amp;labelColor=1f2328" />
  </a>
</p>

<p>
  <sub>
    <a href="#research">Research</a>
    &nbsp;·&nbsp;
    <a href="#open-source">Open source</a>
    &nbsp;·&nbsp;
    <a href="#chatgpt-skills">ChatGPT skills</a>
    &nbsp;·&nbsp;
    <a href="#experience-and-education">Experience and education</a>
    &nbsp;·&nbsp;
    <a href="#tools-and-writing">Tools and writing</a>
  </sub>
</p>

</div>

I work on mid-training and post-training as part of **Baidu’s AMU team**. I study how training data and supervision shape the way language models solve problems. When a score changes, I compare answers to the same questions, trace where the models diverge, and test one change to the training recipe at a time.

Previously, I worked on pretraining and mid-training a **100B-class mixture-of-experts (MoE) model** for Baidu Search.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-overview-en-dark.svg" />
  <img width="100%" alt="100B-class MoE training, 90%+ of teacher performance retained after pruning and distillation, about 100B math and code tokens, and five featured repositories." src="assets/profile-overview-en.svg" />
</picture>

## Research

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/research-loop-en-dark.svg" />
  <img width="100%" alt="I use question-level errors and agent traces to refine training data, choose supervision, and retest with matched token budgets." src="assets/research-loop-en.svg" />
</picture>

### When should a model learn from its teacher?

I used offline forward KL distillation to recover a pruned model’s performance. The student retained **90%+ of the teacher’s performance** on a set of representative evaluations. I found that the choice between distillation and next-token prediction depended on the domain, so I used domain labels to select the objective for each example. I tested it on a proxy model and then on the target model. I also used a 1B-parameter proxy to tune top-k, temperature, and loss weights.

→ [Distillation experiments](https://ben3892.github.io/portfolio/llm-distillation-objectives/) &nbsp;·&nbsp; [Code](https://github.com/Ben3892/domain_routing_distillation)

### What do students pick up from a teacher’s reasoning?

The ranking on math problems reversed when the same base model learned from different teachers. I compared demonstrations from three teachers and scored each requirement separately to see which constraints the students skipped or relaxed.

I also compared **Kimi K2.6 and K3** on the same questions, looking at how they checked derivations and supported factual claims. Filtering out terse traces that skipped intermediate explanations coincided with higher student scores on several general benchmarks. The sample mix also changed. With K3 demonstrations, I saw a trade-off between consistency on individual questions and the share of questions solved at least once in 32 attempts (`pass@32`).

→ [Multi-teacher SFT and reasoning traces](https://ben3892.github.io/portfolio/teacher-cot-transfer/)

### How much does data quality matter at a fixed token budget?

I built a pipeline that produced **about 100 billion usable math and code tokens**. It generated problems around specific concepts, filtered them by domain, compared candidate answers by majority vote, and ran code in a sandbox. I held the token budget fixed across experiments and used question-level errors to decide which skills needed better examples.

→ [Math and code data pipeline](https://ben3892.github.io/portfolio/math-code-data-pipeline/)

### Which steps make a search task difficult?

I broke multi-hop search into skills such as rewriting a query, locating evidence, and deciding what to do next. The design combines Wikipedia, hybrid retrieval, and an entity graph to generate questions and search traces. The training plan pairs a mid-training curriculum with supervised fine-tuning (SFT) and uses BrowseComp for end-to-end evaluation.

→ [Multi-hop search data](https://ben3892.github.io/portfolio/search-agent-data-synthesis/) &nbsp;·&nbsp; [Offline retrieval environment](https://github.com/Ben3892/search_agent_environment)

## Open source

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/repo-board-en-dark.svg" />
  <img width="100%" alt="Five open-source projects and their validation status, from scripted replays and CPU tests to pending GPU runs." src="assets/repo-board-en.svg" />
</picture>

### [AgentProbe](https://github.com/Ben3892/AgentProbe) · Coding and research agents

Two patches can pass the same tests even if one agent broke a correct solution along the way. [Replay the edits](https://ben3892.github.io/agentprobe/#oscillation) to see when an agent reverses a decision without new evidence, rewrites code without testing, or oscillates between fixes.

The repository includes **12 task pairs** covering dependencies, code reuse, interrupted training runs, and experimental confounds. [Two multi-turn tasks](https://github.com/Ben3892/AgentProbe/blob/91c7bcee78d5ae9876e140c8a0ad9eb604729667/agentprobe/multiturn.py) check whether a fix satisfies both constraints and whether an agent changes the tests.

→ [Interactive replay](https://ben3892.github.io/agentprobe/) &nbsp;·&nbsp; [Project notes](https://ben3892.github.io/portfolio/agentprobe/) &nbsp;·&nbsp; [Source and tests](https://github.com/Ben3892/AgentProbe)

<sub>The hosted demo uses a fixed snapshot with 10 task pairs and 40 scripted traces. You can also load your own runs locally.</sub>

### [data_evaluation_loop](https://github.com/Ben3892/data_evaluation_loop) · Question-level evaluation

Compare repeated attempts by skill and track which answers change from wrong to right or vice versa. Separate annotations capture the first error (`first_error`) and the main cause of failure (`primary_error`). The AIME adapter extracts integer answers from raw responses, checks them against reference answers, and computes `pass@k`. The repository also documents controls and launch commands for two paper experiments.

<sub>Fixtures and 12 public AIME 2024 responses exercise extraction, pairing, and aggregation. Process errors require explicit annotations. Full benchmark runs and training replications require external data and model artifacts.</sub>

### [nano_model_experiment_framework](https://github.com/Ben3892/nano_model_experiment_framework) · Training and experiment memory

Run small pretraining and SFT experiments with PyTorch or Pai-Megatron-Patch, check which checkpoint a run starts from, and compare recursive rollouts. AutoResearch stores matched-seed comparisons of replay ratios in SQLite. It uses past experiments to prioritize candidates, then tests those predictions under the new protocol.

For on-policy distillation (OPD), a frozen teacher scores the student’s own responses. Forward KL, reverse KL, or Jensen–Shannon divergence applies only to the response and end-of-sequence tokens. The [Hugging Face training code](https://github.com/Ben3892/nano_model_experiment_framework/blob/27d14c8f7e49bf88f311a9a5cea0eaf7232f617e/src/opd/run_opd.py) can put teacher and student on separate devices and mix unlabeled prompts with labeled replay data.

<sub>Local PyTorch OPD passed CPU tests with synthetic data. Mock workers check the interfaces for Megatron Bridge pretraining, Hugging Face weight export, and verl GRPO and OPD. A800 training, live rollouts and rewards, and full benchmark runs still need validation.</sub>

### [domain_routing_distillation](https://github.com/Ben3892/domain_routing_distillation) · Choosing supervision by domain

Compare language modeling, distillation, and domain routing against mixed and random controls with matched distillation budgets. The launcher supports top-k, temperature, and token-level routing. A [cache analysis script](https://github.com/Ben3892/domain_routing_distillation/blob/c66fc42235b32a24fba19b92c1fa4219d144a367/projects/run_experiment.py) measures how often the original token appears in the teacher’s top-k predictions and how much probability it receives.

<sub>Synthetic CPU tests cover the objectives and routing logic. Reproducing the full GPU runs requires the training corpus, checkpoints, and training environment.</sub>

### [search_agent_environment](https://github.com/Ben3892/search_agent_environment) · Offline retrieval

Combine BM25 with FAISS vector search and reranking. Agents can search documents, retrieve passages, and open pages through `/search`, `/search_chunks`, and `/visit`. The repository includes deployment instructions.

<sub>The full GPU retrieval and reranking pipeline still needs validation in the target environment.</sub>

### Recent updates

- `2026-12-26` · [Cross-scale OPD and self-training with Hugging Face](https://github.com/Ben3892/nano_model_experiment_framework/pull/7) added chunked loss computation. GPU memory use and GSM8K performance await measurement.
- `2026-12-13` · [PyTorch OPD and sparse MoE](https://github.com/Ben3892/nano_model_experiment_framework/blob/a9c43405a2520ffdf31ec0d3228179145209c629/tests/test_opd.py) added synthetic CPU tests for dense and MoE students.
- `2026-12-06` · [Megatron Bridge pretraining, Hugging Face export, and verl GRPO](https://github.com/Ben3892/nano_model_experiment_framework/pull/6)
- `2026-12-04` · [Experiment memory and prediction checks](https://github.com/Ben3892/nano_model_experiment_framework/pull/5)
- `2026-11-26` · [Domain routing experiments and matched controls](https://github.com/Ben3892/domain_routing_distillation/pull/1)

## ChatGPT skills

- **[pair-code](https://github.com/Ben3892/Ben3892/tree/main/skills/pair-code)** lets one agent start the next change while another independently reviews the previous one. They test the full batch together at the end. [Workflow](https://github.com/Ben3892/Ben3892/blob/main/skills/pair-code/SKILL.md) · [Install for Antigravity CLI](https://github.com/Ben3892/Ben3892/tree/main/skills/pair-code#安装到-antigravity-cli)
- **[Training run analysis](https://chatgpt.com/skills?skill_id=6b0934f8e364819187111fbff94f0f4b)** compares metrics and repeated answers side by side. I use it to find questions where a student became less consistent after distillation and pinpoint where it abandoned a correct answer.
- **[One question, one diagram](https://chatgpt.com/skills?skill_id=6b093aa3b11c8191bfd48908fa8f2a11)** turns one research question into one diagram. For example, it can trace a training example from a paper’s method through the code that implements it, with references to both.

## Experience and education

**Baidu · AMU team** &nbsp; `Feb 2026 – present`<br />
I design controlled experiments on mid-training, synthetic SFT data, reasoning quality, and benchmark error attribution.

**Baidu · Search Strategy** &nbsp; `Aug 2025 – Feb 2026`<br />
I worked on pretraining and mid-training a 100B-class MoE search model, focusing on distillation objectives, math and code data, error analysis, and training examples for search agents.

<details>
<summary><strong>More about my work on Baidu Search</strong></summary>

- **Distillation.** I used forward KL to recover performance after pruning, then compared distillation with next-token prediction by domain. I tested domain routing on both proxy and target models.
- **Math and code.** I combined concept-based generation, filtering, answer voting, and sandboxed execution. I evaluated changes at a fixed token budget and traced failures back to individual problems.
- **Search agents.** I used Wikipedia, BM25, vector retrieval, reranking, and entity graphs to design multi-hop training examples and skill-level evaluations.
- **Cross-vocabulary distillation.** I designed an off-policy loss to align output distributions across vocabularies and give subsequent MOPD training a warm start.

</details>

**Education**

- **The Chinese University of Hong Kong, Shenzhen** · `Sep 2023 – Jul 2025`
- **South China University of Technology** · `Sep 2019 – Jul 2023`

## Tools and writing

I write about Megatron-LM and verl internals, attention mechanisms, attention sinks, and controlled training experiments. My [blog](https://ben3892.github.io/blog/) and [paper notes](https://ben3892.github.io/blog-paper-reading/) are in Chinese.

- [Would I still choose domain routing with only one attempt?](https://ben3892.github.io/blog/routing-pass-k/)
- [Does an old prediction hold if I train for one fewer step?](https://ben3892.github.io/blog/replay-memory/)

<details>
<summary><strong>Tools and methods</strong></summary>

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

- **Training** · Pretraining, mid-training, SFT, MoE, knowledge distillation, forward KL, and next-token prediction.
- **Data and evaluation** · Data synthesis, quality filtering, sandboxed verification, skill evaluation, error attribution, and curriculum learning.
- **Retrieval and agents** · BM25, embeddings, reranking, entity graphs, multi-hop reasoning, query rewriting, and evidence grounding.
- **Systems** · Distributed training, CUDA, Triton, and kernel fusion.

</details>

<details>
<summary><strong>GitHub activity and contributions</strong></summary>

<p align="center">
  <a href="https://github.com/Ben3892">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://github-stats-extended.vercel.app/api?username=Ben3892&amp;show_icons=true&amp;theme=github_dark&amp;hide_border=true&amp;rank_icon=github" />
      <img height="175" alt="GitHub activity for Ben3892, including stars, commits, pull requests, issues and contributions" src="https://github-stats-extended.vercel.app/api?username=Ben3892&amp;show_icons=true&amp;theme=default&amp;hide_border=true&amp;rank_icon=github" />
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

<!-- The contribution workflow updates these graphics daily. -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/github-contribution-grid-snake-dark.svg" />
  <img width="100%" alt="Animated snake following Ben3892's GitHub contribution calendar" src="assets/github-contribution-grid-snake.svg" />
</picture>

</details>

---

Feel free to reach out about LLM training, distillation, data quality, evaluation, and agent behavior. **[jianganyuan@link.cuhk.edu.cn](mailto:jianganyuan@link.cuhk.edu.cn)**
