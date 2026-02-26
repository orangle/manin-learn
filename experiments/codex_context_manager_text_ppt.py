"""
《Codex 为什么上下文更耐用》纯文字 PPT 风格视频
9:16 竖屏，纯文字主导，但加入结构化转场与卡片动效
"""

from manim import *


config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16

FONT_NAME = "PingFang SC"
TITLE_Y = 4.8
SUBTITLE_Y = 4.05
DIVIDER_Y = 3.55
PANEL_Y = 0.55
BODY_Y = 0.55
BODY_WIDTH = 7.6

KEYWORD_COLORS = {
    "上下文": BLUE_B,
    "状态流": BLUE_C,
    "前缀": TEAL_B,
    "缓存": TEAL_C,
    "追加": ORANGE,
    "Append-only": ORANGE,
    "压缩": GREEN_B,
    "compact": GREEN_C,
    "可观测": GREEN_A,
    "大窗口": PURPLE_B,
    "组合": YELLOW_B,
}


class CodexContextManagerTextPPT(Scene):
    """纯文本页播放：标题与要点卡片。"""

    def construct(self):
        self.camera.background_color = BLACK

        slides = [
            {
                "title": "为什么 Codex 上下文更耐用？",
                "subtitle": "问题定义",
                "color": BLUE_B,
                "bullets": [
                    "同样是 AI Agent，为什么有的会话很快失忆或变慢？",
                    "关键不只在窗口大小，而在上下文管理机制。",
                    "我们按“问题 -> 机制 -> 证据 -> 对比 -> 实践”展开。",
                ],
            },
            {
                "title": "长会话的三类典型问题",
                "subtitle": "Pain Points",
                "color": RED_B,
                "bullets": [
                    "上下文 token 持续膨胀，推理成本升高。",
                    "响应时延变大，交互节奏被拖慢。",
                    "关键信息被历史噪声稀释，任务连贯性下降。",
                ],
            },
            {
                "title": "机制 1：Agent 状态流",
                "subtitle": "Stateful Loop",
                "color": BLUE_C,
                "bullets": [
                    "上下文不是聊天记录，而是可执行状态流。",
                    "每轮由“思考 -> 行动 -> 观察”驱动下一步。",
                    "工具调用结果会回流上下文，形成闭环。",
                ],
            },
            {
                "title": "机制 2：前缀缓存友好",
                "subtitle": "Prompt Caching",
                "color": TEAL_C,
                "bullets": [
                    "缓存按 prompt 前缀命中，前缀越稳定越省成本。",
                    "稳定信息前置，易变化信息后置。",
                    "效果是减少重复计算与时延。",
                ],
            },
            {
                "title": "机制 3：Append-only 追加写入",
                "subtitle": "Context Diffs",
                "color": ORANGE,
                "bullets": [
                    "状态变化时追加新消息，而不是回改旧历史。",
                    "前缀更稳定，缓存失效率更低。",
                    "因果链可追溯，长任务更稳。",
                ],
            },
            {
                "title": "机制 4：压缩与可观测",
                "subtitle": "Compaction",
                "color": GREEN_B,
                "bullets": [
                    "接近阈值时可触发自动 compact。",
                    "也支持手动 compact，保留高密度关键信息。",
                    "API 侧可观测 compaction 事件。",
                ],
            },
            {
                "title": "横向对比：三家都在做缓存",
                "subtitle": "OpenAI / Anthropic / Gemini",
                "color": PURPLE_B,
                "bullets": [
                    "Anthropic：强调 prompt caching 与大窗口策略。",
                    "Gemini：强调 context caching 复用上下文。",
                    "Codex：缓存 + 追加写入 + 压缩可观测 + 大窗口组合更完整。",
                ],
            },
            {
                "title": "开发者落地清单",
                "subtitle": "Takeaways",
                "color": YELLOW_B,
                "bullets": [
                    "1. 稳定前缀：把系统规则与长期约束固定在前面。",
                    "2. 追加更新：优先追加状态，而不是覆写历史。",
                    "3. 定期压缩：控制上下文长度并监控压缩事件。",
                    "结论：上下文耐用性 = 机制组合能力。",
                ],
            },
        ]

        for slide in slides:
            self.play_slide(slide)

    def _styled_text(self, content, size, color=WHITE, weight=NORMAL):
        return Text(
            content,
            font=FONT_NAME,
            font_size=size,
            color=color,
            weight=weight,
            t2c=KEYWORD_COLORS,
        )

    def _build_bullet_item(self, text, accent_color):
        content = self._styled_text(text, size=33, color=WHITE)
        if content.width > BODY_WIDTH - 1.0:
            content.scale_to_fit_width(BODY_WIDTH - 1.0)

        dot = Dot(radius=0.06, color=accent_color)

        row = VGroup(dot, content).arrange(RIGHT, buff=0.22, aligned_edge=UP)
        card_height = max(1.05, row.height + 0.38)

        card = RoundedRectangle(
            width=BODY_WIDTH,
            height=card_height,
            corner_radius=0.16,
            color=GRAY_D,
            stroke_width=1.5,
            fill_color=WHITE,
            fill_opacity=0.05,
        )
        row.move_to(card.get_center())
        row.align_to(card.get_left() + RIGHT * 0.42, LEFT)

        return VGroup(card, row)

    def play_slide(self, slide):
        accent = slide["color"]

        halo_a = Circle(radius=2.7, color=accent, stroke_width=0)
        halo_a.set_fill(accent, opacity=0.05).move_to([-2.9, 2.2, 0])
        halo_b = Circle(radius=2.2, color=BLUE_E, stroke_width=0)
        halo_b.set_fill(BLUE_E, opacity=0.06).move_to([3.1, -2.8, 0])
        bg = VGroup(halo_a, halo_b)

        panel = RoundedRectangle(
            width=8.3,
            height=9.15,
            corner_radius=0.24,
            color=GRAY_D,
            stroke_width=1.4,
            fill_color=BLACK,
            fill_opacity=0.35,
        )
        panel.move_to([0, PANEL_Y, 0])

        title = Text(
            slide["title"],
            font=FONT_NAME,
            font_size=54,
            color=WHITE,
            weight=BOLD,
        )
        title.move_to([0, TITLE_Y, 0])
        if title.width > BODY_WIDTH + 0.45:
            title.scale_to_fit_width(BODY_WIDTH + 0.45)

        subtitle = Text(
            slide["subtitle"],
            font=FONT_NAME,
            font_size=30,
            color=GRAY_B,
        )
        subtitle.move_to([0, SUBTITLE_Y, 0])

        divider = Line(
            start=[-3.75, DIVIDER_Y, 0],
            end=[3.75, DIVIDER_Y, 0],
            color=GRAY_D,
            stroke_width=2,
        )
        accent_bar = Line(
            start=[-3.75, DIVIDER_Y, 0],
            end=[-2.35, DIVIDER_Y, 0],
            color=accent,
            stroke_width=6,
        )

        bullet_group = VGroup()
        for text in slide["bullets"]:
            bullet_group.add(self._build_bullet_item(text=text, accent_color=accent))

        bullet_group.arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        bullet_group.move_to([0, BODY_Y, 0])

        self.play(
            FadeIn(bg[0], scale=1.05, rate_func=smooth),
            FadeIn(bg[1], scale=1.05, rate_func=smooth),
            FadeIn(panel, shift=UP * 0.16),
            run_time=0.55,
        )
        self.play(
            FadeIn(title, shift=UP * 0.2, scale=0.95),
            FadeIn(subtitle, shift=UP * 0.14),
            Create(divider),
            GrowFromEdge(accent_bar, LEFT),
            run_time=0.6,
        )
        self.play(
            ShowPassingFlash(
                divider.copy().set_color(accent).set_stroke(width=6),
                time_width=0.35,
            ),
            run_time=0.55,
        )

        for item in bullet_group:
            self.play(
                LaggedStart(
                    FadeIn(item[0], shift=UP * 0.1),
                    FadeIn(item[1], shift=RIGHT * 0.14),
                    lag_ratio=0.18,
                ),
                run_time=0.45,
            )
            self.play(
                item[0].animate.set_stroke(accent, width=2.2).set_fill(opacity=0.08),
                run_time=0.18,
            )

        self.play(
            halo_a.animate.shift(RIGHT * 0.2 + DOWN * 0.1),
            halo_b.animate.shift(LEFT * 0.2 + UP * 0.1),
            run_time=0.8,
            rate_func=there_and_back,
        )

        self.wait(0.85)
        self.play(
            FadeOut(
                VGroup(
                    bg,
                    panel,
                    title,
                    subtitle,
                    divider,
                    accent_bar,
                    bullet_group,
                ),
                shift=DOWN * 0.16,
            ),
            run_time=0.42,
        )
