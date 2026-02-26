"""
《Codex 为什么上下文更耐用》科普类动画（9:16）
章节化技术解释：每章都有中央面板 + 机制动画 + 结论文本
"""

from manim import *


config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16

FONT_NAME = "PingFang SC"

# 竖屏布局基线（来自项目布局规范）
SAFE_TITLE_Y = 6.65
SAFE_SUBTITLE_Y = 5.95
SAFE_CONTENT_Y = -0.2
SAFE_BOTTOM_Y = -5.95

KEYWORD_COLORS = {
    "上下文": BLUE_B,
    "缓存": TEAL_B,
    "前缀": TEAL_A,
    "追加": ORANGE,
    "压缩": GREEN_B,
    "可观测": GREEN_A,
    "组合": YELLOW_B,
    "大窗口": PURPLE_B,
}


class CodexContextManagerExplainerV1(Scene):
    """技术解释类短视频：输入问题 -> 四个机制 -> 协同闭环 -> 落地。"""

    def construct(self):
        self.camera.background_color = "#04070C"
        self.play_opening()

        steps = [
            {
                "title": "问题：长会话失焦",
                "subtitle": "为什么长会话会变慢和失焦",
                "color": RED_C,
                "formula": "上下文膨胀 -> 成本升高 -> 连贯性下降",
                "build": self._build_problem_viz,
                "animate": self._animate_problem_viz,
            },
            {
                "title": "方案1：状态流循环",
                "subtitle": "Think -> Act -> Observe",
                "color": BLUE_C,
                "formula": "上下文是状态流，不是静态聊天记录",
                "build": self._build_loop_viz,
                "animate": self._animate_loop_viz,
            },
            {
                "title": "方案2：前缀缓存友好",
                "subtitle": "Stable Prefix, Dynamic Tail",
                "color": TEAL_C,
                "formula": "稳定前缀越长，重复计算越少",
                "build": self._build_prefix_cache_viz,
                "animate": self._animate_prefix_cache_viz,
            },
            {
                "title": "方案3：Append-only 更新",
                "subtitle": "只追加，不覆写历史",
                "color": ORANGE,
                "formula": "追加写入保留因果链，同时减少缓存失效",
                "build": self._build_append_only_viz,
                "animate": self._animate_append_only_viz,
            },
            {
                "title": "方案4：压缩与可观测",
                "subtitle": "Auto Compact + Event",
                "color": GREEN_B,
                "formula": "压缩释放窗口，并能观测 compaction 事件",
                "build": self._build_compaction_viz,
                "animate": self._animate_compaction_viz,
            },
            {
                "title": "收束：机制协同闭环",
                "subtitle": "从单点能力到长程稳定",
                "color": PURPLE_C,
                "formula": "单点能力叠加后，才能形成稳定的长任务体验",
                "build": self._build_synergy_viz,
                "animate": self._animate_synergy_viz,
            },
        ]

        for step in steps:
            self.play_step(step)

        self.play_summary()

    # ---------------------------
    # 公共构件
    # ---------------------------
    def _styled_text(self, content, size, color=WHITE, weight=NORMAL):
        return Text(
            content,
            font=FONT_NAME,
            font_size=size,
            color=color,
            weight=weight,
            t2c=KEYWORD_COLORS,
        )

    def _section_title(self, title, subtitle, color):
        title_m = self._styled_text(title, size=50, color=WHITE, weight=BOLD)
        if title_m.width > 8.2:
            title_m.scale_to_fit_width(8.2)
        title_m.move_to([0, SAFE_TITLE_Y, 0])

        subtitle_m = self._styled_text(subtitle, size=30, color=GRAY_B)
        if subtitle_m.width > 8.0:
            subtitle_m.scale_to_fit_width(8.0)
        subtitle_m.move_to([0, SAFE_SUBTITLE_Y, 0])

        line = Line(
            [-3.9, SAFE_SUBTITLE_Y - 0.45, 0],
            [3.9, SAFE_SUBTITLE_Y - 0.45, 0],
            color=GRAY_D,
            stroke_width=2,
        )
        accent = Line(
            [-3.9, SAFE_SUBTITLE_Y - 0.45, 0],
            [-2.4, SAFE_SUBTITLE_Y - 0.45, 0],
            color=color,
            stroke_width=6,
        )
        return VGroup(title_m, subtitle_m, line, accent)

    def _main_panel(self, color):
        panel = RoundedRectangle(
            width=8.2,
            height=8.8,
            corner_radius=0.26,
            color=BLACK,
            stroke_width=0,
            fill_color=BLACK,
            fill_opacity=0.0,
        )
        panel.move_to([0, SAFE_CONTENT_Y, 0])

        glow = RoundedRectangle(
            width=8.2,
            height=8.8,
            corner_radius=0.26,
            color=color,
            stroke_width=0,
        )
        glow.set_fill(color, opacity=0.03)
        glow.move_to(panel.get_center())
        return VGroup(panel, glow)

    def _fit_viz_in_panel(self, viz, panel_group, pad_w=1.0, pad_h=1.4):
        panel = panel_group[0] if isinstance(panel_group, VGroup) else panel_group
        target_w = panel.width - pad_w
        target_h = panel.height - pad_h
        ratio = min(target_w / viz.width, target_h / viz.height, 1.0)
        viz.scale(ratio)
        viz.move_to(panel.get_center() + DOWN * 0.35)
        return viz

    def _formula_line(self, text, color):
        label = self._styled_text("结论", size=24, color=color, weight=BOLD)
        body = self._styled_text(text, size=28, color=WHITE)
        group = VGroup(label, body).arrange(DOWN, buff=0.1)
        group.move_to([0, SAFE_BOTTOM_Y, 0])
        return group

    def play_step(self, step):
        title_group = self._section_title(step["title"], step["subtitle"], step["color"])
        panel_group = self._main_panel(step["color"])
        formula_group = self._formula_line(step["formula"], step["color"])

        refs = step["build"](panel_group, step["color"])

        self.add(panel_group)
        self.play(
            LaggedStart(
                FadeIn(title_group[0], shift=UP * 0.22, scale=0.95),
                FadeIn(title_group[1], shift=UP * 0.18),
                Create(title_group[2]),
                GrowFromEdge(title_group[3], LEFT),
                lag_ratio=0.15,
            ),
            run_time=0.75,
        )
        self.play(
            ShowPassingFlash(
                title_group[2].copy().set_color(step["color"]).set_stroke(width=6),
                time_width=0.35,
            ),
            run_time=0.55,
        )

        step["animate"](refs, step["color"])

        self.play(
            FadeIn(formula_group[0], shift=UP * 0.08),
            FadeIn(formula_group[1], shift=UP * 0.1),
            run_time=0.45,
        )
        self.play(
            Indicate(formula_group[1], color=step["color"], scale_factor=1.04),
            run_time=0.45,
        )
        self.wait(0.5)

        self.play(
            FadeOut(
                VGroup(
                    panel_group,
                    title_group,
                    formula_group,
                    refs["viz"],
                ),
                shift=DOWN * 0.18,
            ),
            run_time=0.42,
        )

    # ---------------------------
    # 章节1：问题复现
    # ---------------------------
    def _build_problem_viz(self, panel_group, color):
        base_line = Line(LEFT * 2.9, RIGHT * 2.9, color=GRAY_D, stroke_width=2)

        labels = VGroup(
            self._styled_text("上下文长度", 24, color=GRAY_B),
            self._styled_text("成本", 24, color=GRAY_B),
            self._styled_text("延迟", 24, color=GRAY_B),
        )
        labels.arrange(RIGHT, buff=1.35).next_to(base_line, DOWN, buff=0.3)

        bars = VGroup(
            Rectangle(width=0.85, height=0.25, fill_opacity=0.75, color=BLUE_B, stroke_width=0),
            Rectangle(width=0.85, height=0.25, fill_opacity=0.75, color=ORANGE, stroke_width=0),
            Rectangle(width=0.85, height=0.25, fill_opacity=0.75, color=RED_C, stroke_width=0),
        )
        bars.arrange(RIGHT, buff=1.35).move_to(base_line.get_center() + UP * 0.14)
        targets = [2.2, 1.6, 1.2]

        tip = self._styled_text("会话越长，推理越慢，注意力越分散", 30, color=WHITE, weight=BOLD)
        if tip.width > 6.9:
            tip.scale_to_fit_width(6.9)
        tip.next_to(base_line, UP, buff=0.9)

        viz = VGroup(base_line, labels, bars, tip)
        self._fit_viz_in_panel(viz, panel_group)
        return {"viz": viz, "bars": bars, "targets": targets, "tip": tip, "base_line": base_line}

    def _animate_problem_viz(self, refs, color):
        self.play(Create(refs["base_line"]), FadeIn(refs["tip"], shift=UP * 0.1), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(m) for m in refs["viz"][1]], lag_ratio=0.15), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(bar, shift=DOWN * 0.1) for bar in refs["bars"]], lag_ratio=0.1), run_time=0.4)

        bar_anims = []
        for bar, target in zip(refs["bars"], refs["targets"]):
            new_bar = bar.copy().stretch_to_fit_height(target)
            new_bar.align_to(bar, DOWN)
            bar_anims.append(Transform(bar, new_bar))
        self.play(LaggedStart(*bar_anims, lag_ratio=0.16), run_time=1.2)
        self.play(
            LaggedStart(*[Indicate(bar, color=color) for bar in refs["bars"]], lag_ratio=0.1),
            run_time=0.8,
        )

    # ---------------------------
    # 章节2：状态流循环
    # ---------------------------
    def _build_loop_viz(self, panel_group, color):
        think = RoundedRectangle(width=2.1, height=0.95, corner_radius=0.14, color=BLUE_B, fill_opacity=0.12)
        act = RoundedRectangle(width=2.1, height=0.95, corner_radius=0.14, color=TEAL_B, fill_opacity=0.12)
        observe = RoundedRectangle(width=2.1, height=0.95, corner_radius=0.14, color=GREEN_B, fill_opacity=0.12)
        boxes = VGroup(think, act, observe)
        boxes.arrange(RIGHT, buff=0.6)
        labels = VGroup(
            self._styled_text("思考", 30, color=BLUE_B, weight=BOLD).move_to(think),
            self._styled_text("行动", 30, color=TEAL_B, weight=BOLD).move_to(act),
            self._styled_text("观察", 30, color=GREEN_B, weight=BOLD).move_to(observe),
        )

        a1 = Arrow(think.get_right(), act.get_left(), buff=0.12, color=GRAY_B)
        a2 = Arrow(act.get_right(), observe.get_left(), buff=0.12, color=GRAY_B)
        a3 = CurvedArrow(
            observe.get_bottom() + DOWN * 0.05,
            think.get_bottom() + DOWN * 0.05,
            angle=-TAU / 2.3,
            color=GRAY_B,
        )

        context_box = RoundedRectangle(width=3.4, height=1.0, corner_radius=0.14, color=YELLOW_B, fill_opacity=0.08)
        context_text = self._styled_text("上下文状态", 30, color=YELLOW_B, weight=BOLD)
        context = VGroup(context_box, context_text).arrange(ORIGIN)
        context.next_to(boxes, DOWN, buff=0.9)
        context_text.move_to(context_box.get_center())

        viz = VGroup(boxes, labels, a1, a2, a3, context)
        self._fit_viz_in_panel(viz, panel_group)
        return {"viz": viz, "arrows": [a1, a2, a3], "context": context_box}

    def _animate_loop_viz(self, refs, color):
        boxes = refs["viz"][0]
        labels = refs["viz"][1]
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.08) for b in boxes], lag_ratio=0.12), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.12), run_time=0.45)
        self.play(LaggedStart(*[Create(arrow) for arrow in refs["arrows"]], lag_ratio=0.15), run_time=0.75)
        self.play(FadeIn(refs["viz"][-1], shift=UP * 0.1), run_time=0.5)

        marker = Dot(radius=0.06, color=color)
        marker.move_to(refs["arrows"][0].get_start())
        self.add(marker)
        for path in refs["arrows"]:
            self.play(MoveAlongPath(marker, path), run_time=0.45, rate_func=linear)
            self.play(refs["context"].animate.set_stroke(color, width=3), run_time=0.15)
            self.play(refs["context"].animate.set_stroke(YELLOW_B, width=2), run_time=0.12)
        self.remove(marker)

    # ---------------------------
    # 章节3：前缀缓存友好
    # ---------------------------
    def _build_prefix_cache_viz(self, panel_group, color):
        frame = RoundedRectangle(width=6.8, height=1.15, corner_radius=0.15, color=GRAY_B, fill_opacity=0.05)
        prefix = Rectangle(width=4.0, height=0.92, color=TEAL_C, fill_opacity=0.42, stroke_width=0)
        suffix = Rectangle(width=2.45, height=0.92, color=ORANGE, fill_opacity=0.38, stroke_width=0)
        prompt_bar = VGroup(prefix, suffix).arrange(RIGHT, buff=0.0)
        prompt_bar.move_to(frame.get_center())

        p_label = self._styled_text("稳定前缀", 24, color=TEAL_C, weight=BOLD).move_to(prefix.get_center())
        s_label = self._styled_text("动态尾部", 24, color=ORANGE, weight=BOLD).move_to(suffix.get_center())

        meter_frame = RoundedRectangle(width=4.6, height=0.78, corner_radius=0.12, color=GRAY_B, fill_opacity=0.05)
        meter_fill_low = Rectangle(width=1.0, height=0.58, color=GRAY, fill_opacity=0.65, stroke_width=0)
        meter_fill_high = Rectangle(width=4.1, height=0.58, color=GREEN_B, fill_opacity=0.75, stroke_width=0)
        meter_fill_low.align_to(meter_frame, LEFT).shift(RIGHT * 0.25)
        meter_fill_high.align_to(meter_frame, LEFT).shift(RIGHT * 0.25)

        meter_title = self._styled_text("Cache Hit", 26, color=WHITE, weight=BOLD)
        meter = VGroup(meter_title, meter_frame, meter_fill_low).arrange(DOWN, buff=0.22)
        meter.next_to(frame, DOWN, buff=0.85)

        tip = self._styled_text("前缀稳定，命中率上升", 30, color=WHITE, weight=BOLD)
        tip.next_to(frame, UP, buff=0.65)

        viz = VGroup(frame, prompt_bar, p_label, s_label, meter, tip)
        self._fit_viz_in_panel(viz, panel_group)
        return {
            "viz": viz,
            "frame": frame,
            "prefix": prefix,
            "suffix": suffix,
            "p_label": p_label,
            "s_label": s_label,
            "meter": meter,
            "meter_fill_low": meter_fill_low,
            "meter_fill_high": meter_fill_high,
            "tip": tip,
        }

    def _animate_prefix_cache_viz(self, refs, color):
        self.play(FadeIn(refs["tip"], shift=UP * 0.1), run_time=0.4)
        self.play(Create(refs["frame"]), run_time=0.45)
        self.play(FadeIn(refs["prefix"]), FadeIn(refs["suffix"]), run_time=0.45)
        self.play(FadeIn(refs["p_label"]), FadeIn(refs["s_label"]), run_time=0.35)

        suffix_new = refs["suffix"].copy().set_fill(color=YELLOW_B, opacity=0.28)
        self.play(Transform(refs["suffix"], suffix_new), run_time=0.35)
        self.play(Transform(refs["suffix"], refs["suffix"].copy().set_fill(color=ORANGE, opacity=0.38)), run_time=0.3)

        self.play(FadeIn(refs["meter"][0]), Create(refs["meter"][1]), FadeIn(refs["meter_fill_low"]), run_time=0.45)
        self.play(Transform(refs["meter_fill_low"], refs["meter_fill_high"]), run_time=0.8)
        self.play(Indicate(refs["meter"][0], color=GREEN_B), run_time=0.4)

    # ---------------------------
    # 章节4：Append-only 更新
    # ---------------------------
    def _build_append_only_viz(self, panel_group, color):
        msgs = VGroup()
        for i in range(1, 4):
            box = RoundedRectangle(
                width=5.8,
                height=0.78,
                corner_radius=0.12,
                color=GRAY_B,
                fill_opacity=0.06,
            )
            txt = self._styled_text(f"历史消息 {i}", 26, color=GRAY_B)
            txt.move_to(box.get_center())
            msgs.add(VGroup(box, txt))
        msgs.arrange(DOWN, buff=0.22)

        append_box = RoundedRectangle(width=5.8, height=0.82, corner_radius=0.12, color=ORANGE, fill_opacity=0.15)
        append_txt = self._styled_text("+ 新状态消息", 28, color=ORANGE, weight=BOLD)
        append_txt.move_to(append_box.get_center())
        append_msg = VGroup(append_box, append_txt).next_to(msgs, DOWN, buff=0.22)

        wrong = self._styled_text("覆写旧消息", 24, color=RED_C, weight=BOLD)
        wrong.next_to(msgs[0], RIGHT, buff=0.35)
        cross_1 = Line(wrong.get_left() + UL * 0.15, wrong.get_right() + DR * 0.15, color=RED_C, stroke_width=4)
        cross_2 = Line(wrong.get_left() + DL * 0.15, wrong.get_right() + UR * 0.15, color=RED_C, stroke_width=4)
        bad = VGroup(wrong, cross_1, cross_2)

        timeline = Arrow(msgs.get_top() + UP * 0.15, append_msg.get_bottom() + DOWN * 0.15, color=GRAY_B)

        viz = VGroup(msgs, append_msg, bad, timeline)
        self._fit_viz_in_panel(viz, panel_group)
        return {"viz": viz, "msgs": msgs, "append_msg": append_msg, "bad": bad, "timeline": timeline}

    def _animate_append_only_viz(self, refs, color):
        self.play(LaggedStart(*[FadeIn(item, shift=UP * 0.08) for item in refs["msgs"]], lag_ratio=0.13), run_time=0.7)
        self.play(GrowArrow(refs["timeline"]), run_time=0.45)
        self.play(FadeIn(refs["bad"], scale=0.92), run_time=0.35)
        self.play(Indicate(refs["msgs"][0][0], color=RED_C), run_time=0.3)
        self.play(FadeOut(refs["bad"]), run_time=0.25)
        self.play(FadeIn(refs["append_msg"], shift=UP * 0.12), run_time=0.45)
        self.play(refs["append_msg"][0].animate.set_stroke(color, width=3), run_time=0.25)

    # ---------------------------
    # 章节5：压缩与可观测
    # ---------------------------
    def _build_compaction_viz(self, panel_group, color):
        tokens = VGroup()
        for _ in range(16):
            block = RoundedRectangle(
                width=0.38,
                height=0.3,
                corner_radius=0.05,
                color=BLUE_E,
                fill_color=BLUE_E,
                fill_opacity=0.9,
                stroke_width=0,
            )
            tokens.add(block)
        tokens.arrange_in_grid(rows=4, cols=4, buff=(0.14, 0.14))

        warn = self._styled_text("接近上下文阈值", 28, color=RED_C, weight=BOLD)
        warn.next_to(tokens, UP, buff=0.5)

        capsule = RoundedRectangle(width=5.7, height=1.25, corner_radius=0.2, color=GREEN_B, fill_opacity=0.16)
        cap_text = self._styled_text("高密度摘要（compact）", 34, color=GREEN_B, weight=BOLD)
        cap_text.move_to(capsule.get_center())
        compact = VGroup(capsule, cap_text).next_to(tokens, DOWN, buff=0.95)

        event = self._styled_text("response.compaction", 30, color=YELLOW_B, weight=BOLD)
        event.next_to(compact, DOWN, buff=0.48)

        down_arrow = Arrow(tokens.get_bottom() + DOWN * 0.05, compact.get_top() + UP * 0.05, color=GRAY_B)

        viz = VGroup(warn, tokens, down_arrow, compact, event)
        self._fit_viz_in_panel(viz, panel_group)
        return {"viz": viz, "warn": warn, "tokens": tokens, "down_arrow": down_arrow, "compact": compact, "event": event}

    def _animate_compaction_viz(self, refs, color):
        self.play(FadeIn(refs["warn"], shift=UP * 0.12), run_time=0.45)
        self.play(LaggedStart(*[FadeIn(t, scale=0.85) for t in refs["tokens"]], lag_ratio=0.05), run_time=0.9)
        self.play(Indicate(refs["warn"], color=RED_C), run_time=0.35)
        self.play(GrowArrow(refs["down_arrow"]), run_time=0.35)
        self.play(FadeIn(refs["compact"], scale=0.92), run_time=0.55)
        self.play(FadeOut(refs["tokens"], shift=UP * 0.1), run_time=0.4)
        self.play(FadeIn(refs["event"], shift=UP * 0.1), run_time=0.35)
        self.play(Indicate(refs["event"], color=YELLOW_B), run_time=0.35)

    # ---------------------------
    # 章节6：机制协同闭环
    # ---------------------------
    def _build_synergy_viz(self, panel_group, color):
        def make_node(text, border):
            box = RoundedRectangle(
                width=2.55,
                height=1.02,
                corner_radius=0.14,
                color=border,
                fill_opacity=0.12,
            )
            label = self._styled_text(text, 26, color=border, weight=BOLD)
            label.move_to(box.get_center())
            return VGroup(box, label)

        n1 = make_node("前缀缓存", TEAL_C).move_to([-2.35, 1.55, 0])
        n2 = make_node("Append-only", ORANGE).move_to([2.35, 1.55, 0])
        n3 = make_node("压缩可观测", GREEN_B).move_to([-2.35, -1.55, 0])
        n4 = make_node("大窗口", PURPLE_B).move_to([2.35, -1.55, 0])
        nodes = VGroup(n1, n2, n3, n4)

        center_box = RoundedRectangle(
            width=3.6,
            height=1.35,
            corner_radius=0.18,
            color=YELLOW_B,
            fill_opacity=0.16,
        )
        center_text = self._styled_text("长程稳定", 38, color=YELLOW_B, weight=BOLD)
        center = VGroup(center_box, center_text)
        center_text.move_to(center_box.get_center())
        center.move_to([0, 0.0, 0])

        arrows = VGroup(
            Arrow(n1.get_bottom() + RIGHT * 0.35, center_box.get_top() + LEFT * 0.65, buff=0.12, color=GRAY_B),
            Arrow(n2.get_bottom() + LEFT * 0.35, center_box.get_top() + RIGHT * 0.65, buff=0.12, color=GRAY_B),
            Arrow(n3.get_top() + RIGHT * 0.35, center_box.get_bottom() + LEFT * 0.65, buff=0.12, color=GRAY_B),
            Arrow(n4.get_top() + LEFT * 0.35, center_box.get_bottom() + RIGHT * 0.65, buff=0.12, color=GRAY_B),
        )

        output = self._styled_text("结果：上下文更耐用，长任务更稳", 31, color=WHITE, weight=BOLD)
        output.next_to(center, DOWN, buff=1.05)

        viz = VGroup(nodes, center, arrows, output)
        self._fit_viz_in_panel(viz, panel_group)
        return {"viz": viz, "nodes": nodes, "center": center, "arrows": arrows, "output": output}

    def _animate_synergy_viz(self, refs, color):
        self.play(
            LaggedStart(*[FadeIn(node, shift=UP * 0.12) for node in refs["nodes"]], lag_ratio=0.16),
            run_time=0.9,
        )
        self.play(
            LaggedStart(*[Create(arrow) for arrow in refs["arrows"]], lag_ratio=0.14),
            run_time=0.8,
        )
        self.play(FadeIn(refs["center"], scale=0.92), run_time=0.45)
        self.play(Indicate(refs["center"][0], color=YELLOW_B, scale_factor=1.05), run_time=0.45)
        self.play(FadeIn(refs["output"], shift=UP * 0.1), run_time=0.45)
        self.play(ShowPassingFlash(refs["output"].copy().set_color(color), time_width=0.35), run_time=0.4)

    # ---------------------------
    # 开场与结尾
    # ---------------------------
    def play_opening(self):
        question = self._styled_text("为什么 Codex 的上下文\n看起来更耐用？", 62, color=WHITE, weight=BOLD)
        question.move_to([0, 1.0, 0])
        if question.width > 8.0:
            question.scale_to_fit_width(8.0)

        sub = self._styled_text("答案不在玄学，在上下文工程", 36, color=YELLOW_B, weight=BOLD)
        sub.next_to(question, DOWN, buff=0.45)

        rays = VGroup()
        for ang in np.linspace(0, TAU, 14, endpoint=False):
            seg = Line(ORIGIN, RIGHT * 2.7, color=BLUE_D, stroke_width=3)
            seg.rotate(ang)
            seg.shift(question.get_center())
            rays.add(seg)

        self.play(Create(rays), FadeIn(question, scale=0.96), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.15), run_time=0.45)
        self.wait(0.35)
        self.play(FadeOut(VGroup(rays, question, sub)), run_time=0.45)

    def play_summary(self):
        title = self._styled_text("最终结论", 48, color=WHITE, weight=BOLD)

        line_1 = self._styled_text("耐用性 = 缓存友好 + 追加写入", 31, color=YELLOW_B, weight=BOLD)
        line_2 = self._styled_text("+ 压缩可观测 + 大窗口", 31, color=YELLOW_B, weight=BOLD)
        line = VGroup(line_1, line_2).arrange(DOWN, buff=0.16)

        checklist = VGroup(
            self._styled_text("1. 固定稳定前缀", 32, color=WHITE),
            self._styled_text("2. 状态只追加不覆写", 32, color=WHITE),
            self._styled_text("3. 定期压缩并监控事件", 32, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        checklist.align_to(line, LEFT)

        summary_group = VGroup(title, line, checklist).arrange(DOWN, buff=0.56, aligned_edge=LEFT)
        summary_group.move_to([0, 1.2, 0])

        self.play(FadeIn(title, shift=UP * 0.15), run_time=0.45)
        self.play(
            LaggedStart(
                FadeIn(line_1, shift=UP * 0.1),
                FadeIn(line_2, shift=UP * 0.1),
                lag_ratio=0.2,
            ),
            run_time=0.5,
        )
        self.play(
            LaggedStart(*[FadeIn(item, shift=RIGHT * 0.14) for item in checklist], lag_ratio=0.16),
            run_time=0.75,
        )
        self.wait(0.85)
        self.play(FadeOut(summary_group), run_time=0.45)
