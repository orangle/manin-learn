# 《我如何使用 Claude Code》视频设计文档 V2（9:16 竖屏）

> **目标平台**：抖音 / TikTok / YouTube Shorts / Instagram Reels  
> **目标分辨率**：1080 × 1920（9:16）  
> **素材来源**：Boris Tane（2026-02-10）

---

## 1. 版本定位

- `v1`：保留原有实现，不做破坏性修改。
- `v2`：专为手机竖屏重排，强调单屏可读性与关键守卫信息。

---

## 2. 核心表达

- 主线流程：研究 -> 规划 -> 注释循环 -> Todo -> 实现 -> 反馈
- 核心守卫：**不要实现**
- 目标效果：观众仅看视频即可记住“先计划后执行”的方法论

---

## 3. 竖屏排版策略

1. **信息纵向流动**：把横向流程改为上下流动，避免手机端文字拥挤。
2. **大字号优先**：主标题 50+，关键守卫 50 左右，保证裸眼可读。
3. **关键规则单独强调**：注释循环阶段单独显示 `不要实现` 并圈选。
4. **减少侧边元素**：把纠正信息放到底部区域，降低左右视线跳跃。
5. **安全区意识**：标题贴顶但保留留白，底部文案避免贴边。

---

## 4. 代码与文件

- 场景文件：`experiments/how_i_use_claude_code_workflow_v2.py`
- 场景类名：`HowIUseClaudeCodeWorkflowV2`
- 输出比例：在代码内固定 `1080x1920` 与 `9:16 frame`

---

## 5. 渲染命令

低清预览（推荐先看节奏）：

```bash
/Users/liuzhizhi/mygit/testing/myclaw/.venv/bin/manim experiments/how_i_use_claude_code_workflow_v2.py HowIUseClaudeCodeWorkflowV2 -pql
```

高质量导出：

```bash
/Users/liuzhizhi/mygit/testing/myclaw/.venv/bin/manim experiments/how_i_use_claude_code_workflow_v2.py HowIUseClaudeCodeWorkflowV2 -qh
```

---

## 6. 验收清单

1. 视频分辨率确认为 `1080x1920`
2. 注释循环阶段清晰显示 `不要实现`
3. Todo 与实现阶段存在明确的“进度”表达
4. 整体文案在手机上无需暂停也能读清核心句
