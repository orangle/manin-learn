# manim-learn

用于学习 Manim 视频制作的实践仓库，包含基础用法、经典案例与探索实验。

## 目录结构

```text
.
├── assets/                # 图片、音频、字体等素材
├── basics/                # 基本用法与入门示例
├── classic_cases/         # 经典案例复刻
├── experiments/           # 探索与试验代码
├── notes/                 # 学习笔记
├── requirements.txt       # Python 依赖
└── README.md
```

## 环境初始化

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt
```

## 快速开始

1. 激活虚拟环境后，渲染第一个示例：

```bash
manim basics/hello_manim.py HelloManim -pqh
```

2. 默认渲染输出在 `media/` 目录（已加入 `.gitignore`）。

## 学习建议

1. 先完成 `basics/` 的基础示例。
2. 再复刻 `classic_cases/` 的经典动画。
3. 最后在 `experiments/` 做参数与效果探索，沉淀结论到 `notes/`。
