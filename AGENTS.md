## 运行环境约定

- 所有 Manim 渲染命令默认直接使用：
  - `/Users/liuzhizhi/mygit/testing/myclaw/.venv/bin/manim <scene_file.py> <SceneName> -pql`
- 若以上路径不可用，再退回仓库本地虚拟环境：
  - `.venv/bin/python -m manim <scene_file.py> <SceneName> -pql`
- 禁止直接使用 `python`、`python3`、`manim`（依赖系统 PATH，容易找错解释器）。
- 默认生成低质量视频（`-pql`）以便快速反馈和调整；仅在最终出片时按需切换到更高质量参数。

## 常用命令模板

```bash
/Users/liuzhizhi/mygit/testing/myclaw/.venv/bin/manim basics/hello_manim.py HelloManim -pql
```

## 故障排查

- 若提示找不到 `manim`，先检查默认路径是否存在：

```bash
ls -l /Users/liuzhizhi/mygit/testing/myclaw/.venv/bin/manim
```

- 若默认路径不可用，再在本仓库虚拟环境安装依赖：

```bash
.venv/bin/python -m pip install -r requirements.txt
```

## 视频制作经验教训

### 内容设计原则

1. **完整性优先**：仔细阅读原文，列出所有关键步骤，避免遗漏重要环节
2. **核心信息强调**：识别核心概念和守卫规则，用多种方式强调（大字号、颜色、圈选、重复）
3. **关键信息重复**：重要概念在开场、章节、结尾多次出现，确保观众记住

### 视觉设计规范

1. **字体选择**：使用系统默认字体（macOS: `PingFang SC`），避免缺失警告
2. **图标设计**：使用几何图形 + 文字组合，避免 emoji（跨平台显示不一致）
3. **视觉层次**：关键守卫/规则单独强调（大字号 + 粗体 + 高亮色 + 圈选动画）

### 代码组织规范

1. **常量管理**：全局配置（如字体）提取为顶部常量
2. **命名清晰**：变量名体现用途（`command_box`, `todo_panel`, `guard`）
3. **精确控制**：动画时长精确到小数点后两位，避免节奏拖沓

### 案例：《我如何使用 Claude Code》

**问题复盘**：
- ❌ 遗漏"Todo 列表"阶段（6 阶段变成 5 阶段）
- ❌ "不要实现"守卫未突出强调（原文核心规则）
- ❌ 使用不存在的字体（Noto Sans CJK SC）
- ❌ 过度依赖 emoji（👁、✏️）

**改进方案**：
- ✅ 补齐完整 6 阶段：研究 → 规划 → 注释循环 → Todo → 实现 → 反馈
- ✅ 单独创建 `guard` 元素，32 号红色粗体 + 圈选动画
- ✅ 使用 `PingFang SC` 系统字体
- ✅ 用圆形 + 文字替代 emoji
