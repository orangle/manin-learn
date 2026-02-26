# Codex 上下文管理视频素材包（首版）

更新时间：2026-02-25  
主题：为什么 Codex 的上下文“更耐用”，以及它在 Agent 工程上的关键优势

## 1. 本次素材目标

- 不是复述单篇文章，而是建立“问题-机制-证据-对比-落地”的知识闭环。
- 所有关键结论尽量绑定官方一手来源（OpenAI / Anthropic / Google 官方文档）。
- 输出可直接用于下一步视频分镜与旁白脚本。

## 2. 一句话主结论（视频开场可直接用）

Codex 的上下文耐用，不是因为“记忆更玄学”，而是因为它把上下文当成可工程化状态系统：前缀缓存友好、状态追加写入、触发式压缩、API 级可观测压缩事件，再叠加大窗口模型，形成了可长期运行的 Agent 闭环。

## 3. 知识闭环结构图

```mermaid
flowchart TD
    A["用户提问：为什么 Codex 上下文更耐用？"] --> B["机制层：前缀缓存 / 追加写入 / 压缩"]
    B --> C["证据层：OpenAI 官方博客与文档"]
    C --> D["对比层：Anthropic / Gemini 官方机制"]
    D --> E["结论层：优势来自“组合工程”，非单点魔法"]
    E --> F["实践层：如何写提示词、如何控制上下文成本"]
```

## 4. 机制拆解（结论 + 可引用证据）

### 4.1 上下文不是聊天记录，而是 Agent 状态流

- 关键点：在 Codex Agent Loop 中，模型每轮都基于“历史消息 + 工具执行结果 + 系统指令”做下一步决策。
- 证据：OpenAI 在 2026-01-23 发布的《Unrolling the Codex agent loop》将循环定义为“思考-行动-观察”的迭代流程，并展示了工具输出如何回流到上下文中。

### 4.2 缓存友好：把稳定内容放前缀

- 关键点：Prompt Caching 按前缀命中，前缀越稳定，重复推理成本越低。
- 证据：OpenAI Prompt Caching 文档明确指出会缓存 prompt 前缀，可显著降低成本与时延。

### 4.3 追加写入（Append-only）减少缓存失效

- 关键点：环境状态变化时，Codex 倾向追加新的状态消息，而不是修改历史内容，减少前缀被破坏的概率。
- 证据：
  - OpenAI Agent Loop 文档描述“当状态变化时，插入新消息描述变化”。
  - Codex 开源实现中有“append only context diffs to minimize token overhead”注释，体现该工程取向。

### 4.4 压缩不是删历史，而是生成“高密度记忆块”

- 关键点：当上下文变长时，Codex 会触发自动压缩（auto compact），并可手动 `/compact`，保留关键信息并释放窗口。
- 证据：
  - Codex Context Compaction 文档说明 `auto_compact_limit` 触发自动压缩，并保留最早系统/开发者消息不压缩。
  - OpenAI Responses API 参考包含 `response.compaction` 事件类型，可观测压缩发生。

### 4.5 大窗口提供上限，但真正差异在“管理策略”

- 关键点：GPT-5.3-Codex 提供 400k 上下文窗口（输出上限 272k），但耐用性来自“窗口 + 策略”。
- 证据：OpenAI 模型页面（GPT-5.3-Codex）给出窗口和输出上限规格。

## 5. 为什么说“组合优势明显”（对比维度）

注意：这里强调“公开资料可验证的机制差异”，避免绝对化口号。

| 维度 | OpenAI Codex（公开资料） | Anthropic Claude（公开资料） | Google Gemini（公开资料） |
| --- | --- | --- | --- |
| 缓存机制 | Prompt 前缀缓存 + Agent 架构下前缀稳定策略 | Prompt caching（支持写入/刷新缓存断点） | Context caching（复用提示上下文以降延迟和成本） |
| 长会话管理 | 自动压缩 + 手动压缩 + API 压缩事件可观测 | 强调 200k 窗口和 token 管理策略 | 强调缓存复用能力 |
| Agent 状态更新风格 | 公开文档与实现体现 append-only 倾向 | 重点在上下文窗口和提示缓存策略 | 重点在缓存能力和模型调用路径 |
| 可讲故事性（视频表达） | “循环状态机 + 压缩事件 + 缓存命中”链路完整 | 偏“长窗口 + 提示策略” | 偏“缓存能力” |

可落地结论：Codex 的亮点不是单个指标领先，而是“缓存友好 + 追加写入 + 压缩可观测 + 大窗口”这套组合在 Agent 场景里更完整。

## 6. 视频叙事骨架（先素材，不做最终脚本）

### 6.1 叙事主线

1. 痛点：为什么很多 Agent 聊久就“失忆”或变慢。
2. 机制：Codex 把上下文当状态系统，不是拼接聊天记录。
3. 证据：官方文档中的缓存、追加写入、压缩机制。
4. 对比：与 Anthropic / Gemini 的公开机制做维度化比较。
5. 落地：开发者如何写出“更耐用”的上下文结构。

### 6.2 可直接展开的金句素材

- “大窗口解决的是容量上限，压缩策略解决的是长期可持续。”
- “上下文管理的本质是状态工程，不是提示词玄学。”
- “耐用性来自机制组合，而不是某个神奇参数。”

## 7. 画面素材建议（供下一步 Manim 分镜）

- 画面 A：Token 条形图（原始历史膨胀）→ 触发压缩后回落。
- 画面 B：消息队列动画（append-only 追加写入，不回改旧节点）。
- 画面 C：缓存命中示意（稳定前缀高亮，热区在尾部变化）。
- 画面 D：三家机制雷达图（缓存/压缩/状态可观测/窗口）。
- 画面 E：最终闭环图（问题->机制->证据->对比->实践）。

## 8. 边界与风险（避免视频里说过头）

- 不能说“Codex 全面碾压其他 Agent”，应说“在公开可验证机制上，Codex 的组合更完整”。
- 不能把第三方二手文章当证据主轴，必须回到官方原文。
- 模型规格和产品能力会迭代，视频成片前需要二次核对发布时间和参数。

## 9. 一手引用源（首轮）

- OpenAI 博客（2026-01-23）：[Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)
- OpenAI 文档：[Prompt Caching](https://platform.openai.com/docs/guides/prompt-caching)
- OpenAI Codex 文档：[Context compaction](https://developers.openai.com/codex/context-management)
- OpenAI API 参考：[Responses API + compaction type](https://platform.openai.com/docs/api-reference/responses/object)
- OpenAI 模型页：[GPT-5.3-Codex](https://platform.openai.com/docs/models/gpt-5.3-codex)
- Anthropic 文档：[Prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)
- Anthropic 文档：[Context windows](https://docs.anthropic.com/en/docs/build-with-claude/context-windows)
- Google 文档：[Gemini context caching](https://ai.google.dev/gemini-api/docs/caching)

