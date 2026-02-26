"""
参考来源：
- 用户提供的原版关键帧（8 个章节）

差异点说明：
- 保留原版叙事结构：顶部标题 + 中央动画面板 + 底部公式；
- 所有章节都包含动态演示，优先突出“算法流程可视化”；
- 公式优先用 MathTex，若环境缺少 LaTeX 则自动退化为 Text。
"""

from manim import *
import numpy as np


class TrafficSignalCountdownReplica(Scene):
    def construct(self) -> None:
        self.camera.background_color = BLACK
        self._show_intro()

        steps = [
            {
                "title": "车辆轨迹数据采集  （GPS定位与速度计算）",
                "color": "#55E6DF",
                "formula_latex": r"v(t)=\frac{\sqrt{(x_{t+1}-x_t)^2+(y_{t+1}-y_t)^2}}{\Delta t}",
                "formula_text": "v(t)=sqrt((x_t+1-x_t)^2+(y_t+1-y_t)^2)/Δt",
                "build": self._build_step_1,
                "animate": self._animate_step_1,
            },
            {
                "title": "起步波聚类检测  （DBSCAN密度聚类）",
                "color": "#9AD97D",
                "formula_latex": r"Cluster=\{p_i\mid \exists p_j:dist(p_i,p_j)\le \epsilon,\ |N_{\epsilon}(p_i)|\ge MinPts\}",
                "formula_text": "Cluster={pi|存在pj, dist<=eps 且 邻域>=MinPts}",
                "build": self._build_step_2,
                "animate": self._animate_step_2,
            },
            {
                "title": "红绿灯周期挖掘  （最大公约数优化搜索）",
                "color": "#F4E233",
                "formula_latex": r"T^*=\arg\max_{T\in[30,180]}\sum_{i=1}^{n}\mathbf{I}(|t_i\bmod T-\mu_T|<\delta)",
                "formula_text": "T*=argmax(T in [30,180]) Σ I(|ti mod T - μT|<δ)",
                "build": self._build_step_3,
                "animate": self._animate_step_3,
            },
            {
                "title": "排队起步延迟修正  （饱和流率模型）",
                "color": "#63CDF7",
                "formula_latex": r"t_{green}=t_{start}-\frac{d_{queue}}{v_{sat}}=t_{start}-\frac{\sqrt{(x_{car}-x_{line})^2+(y_{car}-y_{line})^2}}{v_{sat}}",
                "formula_text": "tgreen=tstart-sqrt((xcar-xline)^2+(ycar-yline)^2)/vsat",
                "build": self._build_step_4,
                "animate": self._animate_step_4,
            },
            {
                "title": "实时相位校准  （模运算定位）",
                "color": "#62E6E8",
                "formula_latex": r"t_{countdown}=T-((t_{now}-t_{base})\ \bmod\ T)",
                "formula_text": "tcountdown = T - ((tnow - tbase) mod T)",
                "build": self._build_step_5,
                "animate": self._animate_step_5,
            },
            {
                "title": "多源数据融合  （卡尔曼滤波状态估计）",
                "color": "#F6B26B",
                "formula_latex": r"\hat{x}_{k|k}=\hat{x}_{k|k-1}+K_k(\hat{z}_k-H\hat{x}_{k|k-1})\quad K_k=P_{k|k-1}H^T(HP_{k|k-1}H^T+R)^{-1}",
                "formula_text": "x_hat=x_pred+K(z-Hx_pred), K=PHT(HPHT+R)^-1",
                "build": self._build_step_6,
                "animate": self._animate_step_6,
            },
            {
                "title": "绿波带速度推荐  （绿波协调优化）",
                "color": "#F6B26B",
                "formula_latex": r"v_{green}=\frac{n\cdot T+t_{offset}}{d_{intersection}}\quad s.t.\quad v_{min}\le v_{green}\le v_{limit}",
                "formula_text": "vgreen=(n*T+toffset)/d, vmin<=vgreen<=vlimit",
                "build": self._build_step_7,
                "animate": self._animate_step_7,
            },
            {
                "title": "深度学习预测模型  （交通大模型时序预测）",
                "color": "#B58CE9",
                "formula_latex": r"P(t_{remain}\mid \mathcal{H}_t)=LSTM(Embed(x_{t-w:t}),h_{t-1})",
                "formula_text": "P(tremain|Ht)=LSTM(Embed(x_t-w:t),h_t-1)",
                "build": self._build_step_8,
                "animate": self._animate_step_8,
            },
        ]

        for idx, step in enumerate(steps, start=1):
            title = self._build_step_title(idx, step["title"], step["color"])
            panel = self._build_panel()
            formula = self._build_formula(step["formula_latex"], step["formula_text"])
            viz, refs = step["build"]()
            self._fit_viz_in_panel(viz, panel)

            self.play(
                FadeIn(title, shift=UP * 0.1),
                Create(panel),
                FadeIn(viz, shift=UP * 0.12),
                FadeIn(formula, shift=DOWN * 0.1),
                run_time=0.9,
            )
            step["animate"](refs)
            self.wait(0.2)

            if idx < len(steps):
                self.play(FadeOut(VGroup(title, panel, viz, formula)), run_time=0.6)
            else:
                self.play(FadeOut(VGroup(title, panel, viz, formula)), run_time=0.5)
                self._show_outro()

    def _show_intro(self) -> None:
        streaks = VGroup()
        for deg in np.linspace(0, 360, 28, endpoint=False):
            angle = deg * DEGREES
            direction = np.array([np.cos(angle), np.sin(angle), 0.0])
            line = Line(
                ORIGIN + direction * 0.5,
                ORIGIN + direction * 6.8,
                color="#123D66",
                stroke_width=2,
            )
            line.set_opacity(0.45)
            streaks.add(line)

        glow = RoundedRectangle(
            width=8.0,
            height=1.2,
            corner_radius=0.1,
            fill_color="#1F2937",
            fill_opacity=0.45,
            stroke_width=0,
        ).move_to(ORIGIN + DOWN * 0.1)

        title_1 = Text("当你等红灯时导航软件", font_size=86, color="#FF962E", weight=BOLD).shift(UP * 0.7)
        title_2 = Text("怎么知道红灯还剩几秒？", font_size=86, color="#FF962E", weight=BOLD).shift(DOWN * 0.7)

        self.play(
            LaggedStart(*[GrowFromPoint(streak, ORIGIN) for streak in streaks], lag_ratio=0.02),
            run_time=1.0,
        )
        self.play(FadeIn(glow), run_time=0.3)
        self.play(
            FadeIn(title_1, shift=UP * 0.15, scale=1.03),
            FadeIn(title_2, shift=DOWN * 0.15, scale=1.03),
            run_time=0.75,
        )
        self.wait(0.65)
        self.play(FadeOut(VGroup(streaks, glow, title_1, title_2)), run_time=0.6)

    def _show_outro(self) -> None:
        l1 = Text("数据采集 -> 事件聚类 -> 周期搜索 -> 相位校准", font_size=50, color="#55E6DF")
        l2 = Text("多源融合 + 预测模型 => 更稳的红灯倒计时", font_size=54, color="#FFB870")
        l2.next_to(l1, DOWN, buff=0.4)
        self.play(Write(l1), Write(l2), run_time=1.1)
        self.wait(1.0)
        self.play(FadeOut(VGroup(l1, l2)), run_time=0.5)

    def _build_step_title(self, idx: int, title: str, color: str) -> Text:
        text = Text(f"{idx}. {title}", font_size=54, color=color)
        max_width = config.frame_width - 1.8
        if text.width > max_width:
            text.scale_to_fit_width(max_width)
        text.to_edge(UP, buff=0.48)
        return text

    def _build_panel(self) -> RoundedRectangle:
        panel = RoundedRectangle(
            width=11.0,
            height=4.3,
            corner_radius=0.25,
            fill_color="#121722",
            fill_opacity=0.8,
            stroke_color="#2A3242",
            stroke_width=2,
        )
        panel.move_to(DOWN * 0.12)
        return panel

    def _build_formula(self, latex_expr: str, fallback: str) -> Mobject:
        max_width = config.frame_width - 1.8
        try:
            formula = MathTex(latex_expr, color=WHITE)
            if formula.width > max_width:
                formula.scale_to_fit_width(max_width)
        except Exception:
            formula = Text(fallback, font_size=34, color=WHITE)
            if formula.width > max_width:
                formula.scale_to_fit_width(max_width)
        formula.to_edge(DOWN, buff=0.4)
        return formula

    def _fit_viz_in_panel(self, viz: VGroup, panel: RoundedRectangle) -> None:
        target_w = panel.width - 1.0
        target_h = panel.height - 0.85
        scale = min(target_w / max(viz.width, 1e-6), target_h / max(viz.height, 1e-6), 1.0)
        viz.scale(scale)
        viz.move_to(panel.get_center())

    def _build_step_1(self) -> tuple[VGroup, dict]:
        road_h = RoundedRectangle(
            width=9.1,
            height=1.35,
            corner_radius=0.3,
            fill_color="#272B33",
            fill_opacity=0.88,
            stroke_color="#515865",
            stroke_width=2,
        ).move_to(DOWN * 0.2)
        road_v = RoundedRectangle(
            width=1.8,
            height=4.1,
            corner_radius=0.28,
            fill_color="#272B33",
            fill_opacity=0.88,
            stroke_color="#515865",
            stroke_width=2,
        ).move_to(DOWN * 0.2)

        lane_h1 = DashedLine(LEFT * 4.3 + UP * 0.25, RIGHT * 4.3 + UP * 0.25, color="#5C6472", dash_length=0.25)
        lane_h2 = DashedLine(LEFT * 4.3 + DOWN * 0.65, RIGHT * 4.3 + DOWN * 0.65, color="#5C6472", dash_length=0.25)
        lane_v = DashedLine(UP * 1.7 + LEFT * 0.0, DOWN * 2.1 + LEFT * 0.0, color="#5C6472", dash_length=0.25)

        stop_line = DashedLine(LEFT * 1.05 + UP * 0.5, LEFT * 1.05 + DOWN * 1.05, color="#8CE486", dash_length=0.2, stroke_width=4)

        star_positions = [
            LEFT * 0.25 + UP * 0.75,
            LEFT * 0.25 + DOWN * 0.05,
            LEFT * 0.25 + DOWN * 0.8,
            RIGHT * 0.95 + DOWN * 0.1,
        ]
        stars = VGroup(*[Star(n=5, outer_radius=0.18, color="#FF8A4C", fill_opacity=1.0).move_to(pos) for pos in star_positions])

        speed_labels = VGroup()
        for star in stars:
            lbl = Text("0.0 m/s", font_size=28, color=WHITE)
            lbl.next_to(star, UP, buff=0.14)
            speed_labels.add(lbl)

        sample_tracker = ValueTracker(0)
        sample_text = always_redraw(
            lambda: Text(
                f"已采集样本: {int(sample_tracker.get_value())}",
                font_size=42,
                color=WHITE,
            ).move_to(RIGHT * 3.4 + UP * 0.95)
        )

        viz = VGroup(road_h, road_v, lane_h1, lane_h2, lane_v, stop_line, stars, speed_labels, sample_text)
        refs = {"stars": stars, "sample_tracker": sample_tracker}
        return viz, refs

    def _animate_step_1(self, refs: dict) -> None:
        flashes = [Flash(star, color="#F472B6", flash_radius=0.6, line_length=0.18, num_lines=16) for star in refs["stars"]]
        self.play(
            refs["sample_tracker"].animate.set_value(32),
            LaggedStart(*flashes, lag_ratio=0.18),
            run_time=1.5,
        )

    def _build_step_2(self) -> tuple[VGroup, dict]:
        axis = Line(LEFT * 5.0 + DOWN * 0.35, RIGHT * 5.0 + DOWN * 0.35, color="#6B7280", stroke_width=4)
        ticks = VGroup()
        for x in np.linspace(-5.0, 5.0, 13):
            tick = Line([x, -0.47, 0], [x, -0.23, 0], color="#6B7280", stroke_width=2)
            ticks.add(tick)

        bar_x = [-4.3, -3.9, -2.8, -2.6, -2.5, -2.4, -2.2, -1.6, -1.2, -0.9, -0.2, 0.1, 0.2, 0.3, 0.45, 0.7, 1.3, 1.9, 2.9, 3.1, 3.2, 3.35, 3.55, 3.9, 4.4]
        bar_h = [0.7, 0.95, 1.5, 0.9, 1.1, 1.35, 0.8, 0.9, 1.2, 0.85, 0.65, 1.75, 1.4, 1.55, 1.2, 0.9, 0.8, 1.1, 1.0, 1.35, 1.6, 1.2, 1.45, 0.95, 0.85]
        bars = VGroup()
        for x, h in zip(bar_x, bar_h):
            b = Line([x, -0.35 - h, 0], [x, -0.35, 0], color=WHITE, stroke_width=5)
            b.set_opacity(0.9)
            bars.add(b)

        scan = Line([0.0, 1.6, 0], [0.0, -1.95, 0], color="#8EE58A", stroke_width=6).shift(LEFT * 1.1)
        eps = Text("ε=3秒", font_size=52, color="#9AD97D").move_to(RIGHT * 2.8 + UP * 1.55)
        min_pts = Text("MinPts=5", font_size=52, color="#9AD97D").next_to(eps, RIGHT, buff=0.7)

        box_1 = RoundedRectangle(width=1.5, height=2.0, corner_radius=0.18, color="#55E6DF", stroke_width=4).move_to(
            LEFT * 2.55 + DOWN * 1.35
        )
        box_2 = RoundedRectangle(width=2.0, height=2.0, corner_radius=0.18, color="#FF962E", stroke_width=4).move_to(
            RIGHT * 0.35 + DOWN * 1.35
        )
        box_3 = RoundedRectangle(width=1.7, height=2.0, corner_radius=0.18, color="#B58CE9", stroke_width=4).move_to(
            RIGHT * 3.25 + DOWN * 1.35
        )
        c1 = Text("第1波", font_size=56, color="#55E6DF").next_to(box_1, UP, buff=0.15)
        c2 = Text("第2波", font_size=56, color="#FF962E").next_to(box_2, UP, buff=0.15)
        c3 = Text("第3波", font_size=56, color="#B58CE9").next_to(box_3, UP, buff=0.15)

        cluster_marks = VGroup(box_1, box_2, box_3, c1, c2, c3).set_opacity(0.0)
        viz = VGroup(axis, ticks, bars, scan, eps, min_pts, cluster_marks)
        refs = {"scan": scan, "cluster_marks": cluster_marks}
        return viz, refs

    def _animate_step_2(self, refs: dict) -> None:
        self.play(refs["scan"].animate.shift(RIGHT * 2.8), run_time=1.1, rate_func=linear)
        self.play(FadeIn(refs["cluster_marks"]), run_time=0.7)

    def _build_step_3(self) -> tuple[VGroup, dict]:
        dial = Circle(radius=1.25, color="#808080", stroke_width=5).move_to(LEFT * 3.9 + DOWN * 0.5)
        ticks = VGroup()
        for i in range(30):
            angle = PI / 2 - (i / 30) * TAU
            outer = dial.get_center() + np.array([np.cos(angle), np.sin(angle), 0]) * 1.25
            inner = dial.get_center() + np.array([np.cos(angle), np.sin(angle), 0]) * 1.13
            ticks.add(Line(inner, outer, color="#696969", stroke_width=2))

        l180 = Text("180", font_size=46, color=WHITE).next_to(dial, LEFT, buff=0.15)
        l30 = Text("30", font_size=46, color=WHITE).next_to(dial, RIGHT, buff=0.15)
        candidate_text = Text("候选周期 T=60", font_size=56, color=WHITE).move_to(LEFT * 3.2 + DOWN * 2.0)

        axis = Line(LEFT * 1.6 + DOWN * 0.9, RIGHT * 5.0 + DOWN * 0.9, color="#6B7280", stroke_width=4)
        dots_pos = [LEFT * 0.9 + DOWN * 0.7, LEFT * 0.4 + DOWN * 0.95, LEFT * 0.1 + DOWN * 0.78, RIGHT * 0.3 + DOWN * 0.95, RIGHT * 0.65 + DOWN * 0.7, RIGHT * 1.0 + DOWN * 1.0, RIGHT * 1.35 + DOWN * 0.87, RIGHT * 1.7 + DOWN * 0.95, RIGHT * 2.1 + DOWN * 0.8, RIGHT * 2.45 + DOWN * 0.93, RIGHT * 3.1 + DOWN * 0.65, RIGHT * 4.0 + DOWN * 0.95]
        dots = VGroup(*[Dot(pos, radius=0.05, color=WHITE) for pos in dots_pos])
        timeline_text = Text("停车事件时间轴", font_size=56, color=WHITE).move_to(RIGHT * 1.45 + DOWN * 0.45)

        lines = VGroup()
        src = dial.get_center() + RIGHT * 1.1
        for pos in dots_pos:
            line = Line(src, pos, color="#F4E233", stroke_width=2)
            line.set_opacity(0.35)
            lines.add(line)

        best_lines = VGroup(
            Line(src, dots_pos[0], color="#F4E233", stroke_width=4),
            Line(src, dots_pos[4], color="#F4E233", stroke_width=4),
            Line(src, dots_pos[8], color="#F4E233", stroke_width=4),
        )
        best_lines.set_opacity(0.0)
        best_tag = Text("最优 T*=90", font_size=50, color="#F4E233").move_to(RIGHT * 3.1 + UP * 1.7)
        best_tag.set_opacity(0.0)

        viz = VGroup(dial, ticks, l180, l30, candidate_text, axis, dots, timeline_text, lines, best_lines, best_tag)
        refs = {"lines": lines, "best_lines": best_lines, "best_tag": best_tag, "candidate_text": candidate_text}
        return viz, refs

    def _animate_step_3(self, refs: dict) -> None:
        self.play(LaggedStart(*[Create(line) for line in refs["lines"]], lag_ratio=0.06), run_time=1.3)
        new_text = Text("候选周期 T=90", font_size=56, color=WHITE).move_to(refs["candidate_text"])
        self.play(
            Transform(refs["candidate_text"], new_text),
            refs["best_lines"].animate.set_opacity(1.0),
            refs["best_tag"].animate.set_opacity(1.0),
            run_time=0.75,
        )

    def _build_step_4(self) -> tuple[VGroup, dict]:
        lane = RoundedRectangle(
            width=10.2,
            height=2.3,
            corner_radius=0.3,
            fill_color="#1F222B",
            fill_opacity=0.86,
            stroke_color="#3A4454",
            stroke_width=2,
        ).move_to(DOWN * 0.2)

        stop_line = DashedLine(LEFT * 2.8 + UP * 0.95, LEFT * 2.8 + DOWN * 1.4, color="#8EE58A", dash_length=0.22, stroke_width=5)
        stop_line.shift(UP * 0.1)
        stop_text = Text("停车线", font_size=58, color="#9AD97D").next_to(stop_line, UP, buff=0.16)

        cars = VGroup()
        colors = ["#F4E233", "#E8DC53", "#DDCF62", "#D2C172", "#C7B38A", "#BCA5A8"]
        for i, color in enumerate(colors):
            car = RoundedRectangle(
                width=0.8,
                height=0.42,
                corner_radius=0.18,
                fill_color=color,
                fill_opacity=0.95,
                stroke_width=0,
            )
            car.move_to(LEFT * (2.55 - i * 0.95) + DOWN * 0.2)
            cars.add(car)

        inner = VGroup()
        for car in cars:
            small = RoundedRectangle(
                width=0.34,
                height=0.18,
                corner_radius=0.08,
                fill_color="#9CA3AF",
                fill_opacity=0.65,
                stroke_width=0,
            ).move_to(car.get_center())
            inner.add(small)

        viz = VGroup(lane, stop_line, stop_text, cars, inner)
        refs = {"cars": cars, "inner": inner}
        return viz, refs

    def _animate_step_4(self, refs: dict) -> None:
        anims = []
        for idx, car in enumerate(refs["cars"]):
            anims.append(car.animate.shift(RIGHT * (1.25 + idx * 0.16)))
        for idx, car in enumerate(refs["inner"]):
            anims.append(car.animate.shift(RIGHT * (1.25 + idx * 0.16)))
        self.play(LaggedStart(*anims, lag_ratio=0.12), run_time=1.35)

    def _build_step_5(self) -> tuple[VGroup, dict]:
        center = ORIGIN + DOWN * 0.2
        outer = Circle(radius=1.78, color="#4B5563", stroke_width=6).move_to(center)
        inner = Circle(radius=1.6, color="#0D2A40", stroke_width=2).move_to(center)
        inner.set_fill("#08263A", opacity=0.95)

        ticks = VGroup()
        for i in range(60):
            angle = PI / 2 - (i / 60) * TAU
            r1 = 1.7 if i % 5 == 0 else 1.73
            r2 = 1.83
            p1 = center + np.array([np.cos(angle), np.sin(angle), 0]) * r1
            p2 = center + np.array([np.cos(angle), np.sin(angle), 0]) * r2
            ticks.add(Line(p1, p2, color="#6B7280", stroke_width=3 if i % 5 == 0 else 1.6))

        tbase_marker = Dot(center + UP * 1.68, radius=0.09, color="#FF8A4C")
        tbase_ring = Circle(radius=0.18, color="#FF8A4C", stroke_width=3).move_to(tbase_marker)
        tbase = Text("t_base", font_size=52, color="#FF8A4C").next_to(tbase_ring, UP, buff=0.12)

        hand = Line(center, center + RIGHT * 1.35 + UP * 0.45, color="#63CDF7", stroke_width=8)
        hand.add_tip(tip_length=0.2, tip_width=0.1)

        num_tracker = ValueTracker(48)
        number = always_redraw(
            lambda: Text(
                f"{int(num_tracker.get_value())}",
                color=WHITE,
                font_size=90,
            ).move_to(center)
        )

        viz = VGroup(outer, inner, ticks, tbase_marker, tbase_ring, tbase, hand, number)
        refs = {"hand": hand, "num_tracker": num_tracker, "center": center}
        return viz, refs

    def _animate_step_5(self, refs: dict) -> None:
        self.play(
            Rotate(refs["hand"], angle=-120 * DEGREES, about_point=refs["center"]),
            refs["num_tracker"].animate.set_value(24),
            run_time=0.95,
        )
        self.play(
            Rotate(refs["hand"], angle=-95 * DEGREES, about_point=refs["center"]),
            refs["num_tracker"].animate.set_value(8),
            run_time=0.75,
        )

    def _build_step_6(self) -> tuple[VGroup, dict]:
        box = RoundedRectangle(
            width=11.3,
            height=4.0,
            corner_radius=0.2,
            fill_color="#0F131D",
            fill_opacity=0.65,
            stroke_color="#273244",
            stroke_width=2,
        ).move_to(DOWN * 0.2)

        l1 = Text("算法推算", font_size=66, color="#63CDF7").move_to(LEFT * 3.9 + UP * 0.8)
        l2 = Text("官方接入", font_size=66, color="#9AD97D").move_to(LEFT * 3.9 + DOWN * 0.2)
        l3 = Text("融合显示", font_size=66, color="#F6B26B").move_to(LEFT * 3.9 + DOWN * 1.2)

        a_tracker = ValueTracker(43.9)
        b_tracker = ValueTracker(43.8)
        c_tracker = ValueTracker(44.0)

        a_val_box = RoundedRectangle(
            width=3.1,
            height=0.9,
            corner_radius=0.12,
            fill_color="#061A2A",
            fill_opacity=1.0,
            stroke_color="#204A67",
            stroke_width=2,
        ).move_to(RIGHT * 0.5 + UP * 0.9)

        a_val = always_redraw(
            lambda: Text(
                f"{a_tracker.get_value():.1f}",
                color="#63CDF7",
                font_size=72,
            ).move_to(a_val_box)
        )
        b_val = always_redraw(
            lambda: Text(
                f"{b_tracker.get_value():.1f}",
                color="#9AD97D",
                font_size=72,
            ).move_to(RIGHT * 0.6 + DOWN * 0.2)
        )
        c_val = always_redraw(
            lambda: Text(
                f"{c_tracker.get_value():.1f}",
                color="#F6B26B",
                font_size=72,
            ).move_to(RIGHT * 0.6 + DOWN * 1.2)
        )

        p1 = Dot(RIGHT * 3.3 + DOWN * 0.1, radius=0.12, color="#3FA9F5")
        p2 = Dot(RIGHT * 4.8 + UP * 0.4, radius=0.12, color="#9AD97D")
        link = Line(p1.get_center(), p2.get_center(), color="#E9A86E", stroke_width=6)

        viz = VGroup(box, l1, l2, l3, a_val_box, a_val, b_val, c_val, p1, p2, link)
        refs = {"a_tracker": a_tracker, "b_tracker": b_tracker, "c_tracker": c_tracker, "c_val": c_val}
        return viz, refs

    def _animate_step_6(self, refs: dict) -> None:
        self.play(
            refs["a_tracker"].animate.set_value(43.9),
            refs["b_tracker"].animate.set_value(43.8),
            run_time=0.55,
        )
        self.play(refs["c_tracker"].animate.set_value(44.0), Flash(refs["c_val"], color="#F6B26B"), run_time=0.8)

    def _build_step_7(self) -> tuple[VGroup, dict]:
        box = RoundedRectangle(
            width=11.4,
            height=4.0,
            corner_radius=0.2,
            fill_color="#0F131D",
            fill_opacity=0.65,
            stroke_color="#273244",
            stroke_width=2,
        ).move_to(DOWN * 0.2)

        columns = VGroup()
        labels = VGroup()
        x_positions = [-4.6, -2.4, -0.2, 2.0, 4.2, 6.4]
        for i, x in enumerate(x_positions, start=1):
            lane = Rectangle(width=1.05, height=3.2, fill_color="#4A0404", fill_opacity=0.35, stroke_width=0).move_to(
                [x, -0.05, 0]
            )
            green = Rectangle(width=1.05, height=0.46, fill_color="#95C85A", fill_opacity=0.45, stroke_color="#A0D36B", stroke_width=2)
            green.move_to([x, -1.2 + ((i % 4) * 0.65), 0])
            columns.add(VGroup(lane, green))
            labels.add(Text(f"路口{i}", font_size=52, color=WHITE).move_to([x, 1.7, 0]))

        center_line = Line(LEFT * 4.6 + DOWN * 1.4, RIGHT * 6.4 + UP * 1.0, color="#FFB870", stroke_width=8)
        band_top = Line(center_line.get_start() + UP * 0.22, center_line.get_end() + UP * 0.22, color="#F26C4F", stroke_width=6)
        band_bottom = Line(center_line.get_start() + DOWN * 0.22, center_line.get_end() + DOWN * 0.22, color="#F26C4F", stroke_width=6)
        marker = Dot(center_line.get_start(), radius=0.1, color="#FDE047")

        viz = VGroup(box, columns, labels, center_line, band_top, band_bottom, marker).shift(LEFT * 1.1)
        refs = {"marker": marker, "path": center_line}
        return viz, refs

    def _animate_step_7(self, refs: dict) -> None:
        self.play(MoveAlongPath(refs["marker"], refs["path"]), run_time=1.6, rate_func=linear)

    def _build_step_8(self) -> tuple[VGroup, dict]:
        box = RoundedRectangle(
            width=11.4,
            height=4.0,
            corner_radius=0.2,
            fill_color="#0F131D",
            fill_opacity=0.65,
            stroke_color="#273244",
            stroke_width=2,
        ).move_to(DOWN * 0.2)

        history_label = Text("历史窗口", font_size=56, color="#55E6DF").move_to(LEFT * 4.8 + UP * 1.35)
        history = VGroup()
        for i in range(6):
            sq = Square(side_length=0.38, stroke_color="#55E6DF", fill_color="#55E6DF", fill_opacity=0.08, stroke_width=3)
            sq.move_to(LEFT * 4.8 + UP * (0.9 - i * 0.5))
            history.add(sq)

        cells = VGroup()
        for i in range(6):
            cell = RoundedRectangle(
                width=1.25,
                height=0.78,
                corner_radius=0.16,
                fill_color="#2B143A",
                fill_opacity=0.45,
                stroke_color="#A77ED6",
                stroke_width=2,
            ).move_to(LEFT * (1.2 - i * 1.55) + DOWN * 0.1)
            dots = VGroup(
                Dot(cell.get_left() + RIGHT * 0.26 + UP * 0.18, radius=0.05, color="#FF962E"),
                Dot(cell.get_left() + RIGHT * 0.56 + UP * 0.18, radius=0.05, color="#9AD97D"),
                Dot(cell.get_left() + RIGHT * 0.86 + UP * 0.18, radius=0.05, color="#63CDF7"),
            )
            cells.add(VGroup(cell, dots))
        cells.shift(RIGHT * 0.9)

        ht = Square(side_length=0.48, stroke_color="#63CDF7", stroke_width=4).move_to(RIGHT * 2.3 + UP * 0.95)
        ht.rotate(20 * DEGREES)
        ht_label = Text("h_t", font_size=50, color="#63CDF7").next_to(ht, UP, buff=0.07)

        axis_x = Line(RIGHT * 3.2 + DOWN * 1.35, RIGHT * 6.0 + DOWN * 1.35, color="#6B7280", stroke_width=4)
        axis_y = Line(RIGHT * 3.2 + DOWN * 1.35, RIGHT * 3.2 + UP * 0.8, color="#6B7280", stroke_width=4)
        curve = VMobject(color="#F4E233", stroke_width=6)
        curve.set_points_smoothly(
            [
                RIGHT * 3.25 + DOWN * 1.3,
                RIGHT * 3.9 + DOWN * 0.9,
                RIGHT * 4.6 + DOWN * 0.2,
                RIGHT * 5.2 + UP * 0.1,
                RIGHT * 5.9 + DOWN * 0.7,
            ]
        )
        curve.set_opacity(0.0)

        pred_tracker = ValueTracker(21)
        pred_num = always_redraw(
            lambda: Text(
                f"{int(pred_tracker.get_value())}",
                color="#F4E233",
                font_size=70,
            ).move_to(RIGHT * 4.9 + DOWN * 2.0)
        )

        token = Dot(cells[0][0].get_center(), radius=0.08, color="#9AD97D")

        viz = VGroup(box, history_label, history, cells, ht, ht_label, axis_x, axis_y, curve, pred_num, token)
        refs = {"history": history, "cells": cells, "token": token, "curve": curve, "pred_tracker": pred_tracker}
        return viz, refs

    def _animate_step_8(self, refs: dict) -> None:
        self.play(
            LaggedStart(
                *[sq.animate.set_fill("#55E6DF", opacity=0.22) for sq in refs["history"]],
                lag_ratio=0.12,
            ),
            run_time=1.0,
        )
        for i in range(1, len(refs["cells"])):
            self.play(refs["token"].animate.move_to(refs["cells"][i][0].get_center()), run_time=0.2)
        self.play(refs["curve"].animate.set_opacity(1.0), refs["pred_tracker"].animate.set_value(21), run_time=0.9)
