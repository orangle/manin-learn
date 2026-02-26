# Traffic Signal Countdown Replica Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 在 `classic_cases` 新增一个可渲染的 Manim 场景，复刻“导航软件估算红灯剩余时间”的 8 步讲解视频。

**Architecture:** 使用单一 `Scene` 作为时间线容器，统一步骤面板布局（标题/公式/说明/进度条），每一步调用独立的右侧可视化构建方法。通过通用渲染函数降低重复，保证后续内容替换和节奏调整成本低。

**Tech Stack:** Python 3 + Manim CE（仓库既有依赖）

---

### Task 1: 准备场景骨架与步骤元数据

**Files:**
- Create: `classic_cases/traffic_signal_countdown.py`

1. 定义 `TrafficSignalCountdownReplica(Scene)` 主类与 `construct`。
2. 建立 8 步元数据结构（步骤标题、方法名、公式、说明）。
3. 实现开场与结尾文案。

### Task 2: 实现统一步骤渲染框架

**Files:**
- Modify: `classic_cases/traffic_signal_countdown.py`

1. 编写步骤卡片渲染函数（左侧文本 + 底部进度条）。
2. 编写步骤切换逻辑（淡入淡出 + 清场）。
3. 规范配色与字体大小常量，保证视觉一致性。

### Task 3: 实现 8 个可视化子场景

**Files:**
- Modify: `classic_cases/traffic_signal_countdown.py`

1. 为每一步提供一个 `_viz_step_n` 方法，返回对应图元组。
2. 每步至少包含一个动态演示（路径、聚类、相位环、多源融合等）。
3. 控制每步动画时长，避免总时长过长。

### Task 4: 冒烟验证与结果记录

**Files:**
- Modify: `classic_cases/traffic_signal_countdown.py`（如需微调）

1. 按仓库约定执行渲染命令：
   `/Users/liuzhizhi/mygit/testing/myclaw/.venv/bin/manim classic_cases/traffic_signal_countdown.py TrafficSignalCountdownReplica -qh`
2. 若报错，按报错定位修复后再次渲染。
3. 记录输出路径与可配置项（如步长、停顿时长）。
