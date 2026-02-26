# 《我如何使用 Claude Code》视频设计文档 V2.1（竖屏原生布局）

> 版本目标：解决 V2 的“模块重叠 + 过度离散”问题  
> 输出规格：1080 × 1920（9:16）  
> 场景文件：`experiments/how_i_use_claude_code_workflow_v2_1.py`

---

## 1. 设计原则

1. **中轴紧凑**：所有核心模块沿竖直中轴排布，不做左右分裂布局。
2. **单容器分区**：实现阶段采用一个主容器内分区（命令区、代码区、进度区），避免“上下一大片断裂感”。
3. **安全区优先**：标题区、内容区、底部提示区三段固定，关键文本不贴边。
4. **可读性优先**：手机端主文本字号 29-35，关键守卫 `不要实现` 使用 54 号红色粗体。

---

## 2. 布局规范（V2.1）

- 标题基线：`y = 6.65`
- 副标题基线：`y = 5.95`
- 内容带中心：`y = -0.2`
- 底部提示基线：`y = -5.95`

> 说明：每个章节都在同一“中部内容带”里构建，模块间只使用 `arrange(DOWN)` 和 `next_to()` 排版，禁止手工硬编码跨层偏移，避免重叠。

---

## 3. 章节改造重点

### 研究阶段
- 改为纵向链路：`代码库 -> 扫描区 -> research.md -> 审查`
- 文件扫描与箭头处于同一列，杜绝扫描文字压在文档上的情况

### 实现阶段
- 改为单一主容器：
  - 上：执行指令
  - 中：代码文件网格
  - 下：进度条 + 状态
- 解决“上方命令块 + 下方代码块分离过远”的问题

### 反馈阶段
- 代码区、纠正项、结果提示三层紧凑堆叠
- 取消过度上下拉开，保持视线在中部连续移动

---

## 4. 渲染命令

低清预览：

```bash
/Users/liuzhizhi/mygit/testing/myclaw/.venv/bin/manim experiments/how_i_use_claude_code_workflow_v2_1.py HowIUseClaudeCodeWorkflowV21 -pql
```

高质量导出：

```bash
/Users/liuzhizhi/mygit/testing/myclaw/.venv/bin/manim experiments/how_i_use_claude_code_workflow_v2_1.py HowIUseClaudeCodeWorkflowV21 -qh
```

---

## 5. 参考规范（竖屏）

- TikTok TopView Creative Specs（强调安全区与 UI 遮挡）  
  https://ads.tiktok.com/help/article/topview?lang=en
- Google Ads / YouTube Shorts Vertical Spec（9:16, 推荐 1080x1920）  
  https://support.google.com/google-ads/answer/15230485?hl=en
- Meta Reels Ads Spec（支持 9:16，建议竖屏素材）  
  https://www.facebook.com/business/ads-guide/update/placement/instagram/reels
- Google Video Ad Safe Zones（9:16 视频关键内容安全区域原则）  
  https://support.google.com/google-ads/answer/16021993?hl=en
