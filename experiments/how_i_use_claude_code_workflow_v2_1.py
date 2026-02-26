"""
《我如何使用 Claude Code》工作流视频 V2.1（竖屏原生重构）
目标：1080x1920, 9:16，适配抖音 / TikTok / YouTube Shorts / Instagram Reels
"""

from manim import *


config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16

FONT_NAME = "PingFang SC"

# 9:16 画布安全区（重点内容尽量放在这个区域内）
SAFE_CENTER_Y = -0.2
SAFE_TITLE_Y = 6.65
SAFE_SUBTITLE_Y = 5.95
SAFE_BOTTOM_TEXT_Y = -5.95


class HowIUseClaudeCodeWorkflowV21(Scene):
    """竖屏原生布局版本：居中紧凑，避免模块重叠和过度离散"""

    def construct(self):
        self.camera.background_color = BLACK
        self.play_opening()

        steps = [
            {
                "title": "第一步：研究阶段",
                "subtitle": "深入阅读 -> 详尽报告",
                "color": BLUE,
                "build": self._build_research,
                "animate": self._animate_research,
            },
            {
                "title": "第二步：规划阶段",
                "subtitle": "研究成果 -> 详细计划",
                "color": GREEN,
                "build": self._build_planning,
                "animate": self._animate_planning,
            },
            {
                "title": "第三步：注释循环",
                "subtitle": "人工注释 -> 反复修正",
                "color": YELLOW,
                "build": self._build_annotation,
                "animate": self._animate_annotation,
            },
            {
                "title": "第四步：Todo 列表",
                "subtitle": "拆分任务 -> 跟踪进度",
                "color": TEAL,
                "build": self._build_todo,
                "animate": self._animate_todo,
            },
            {
                "title": "第五步：实现阶段",
                "subtitle": "执行计划 + 勾选 Todo",
                "color": ORANGE,
                "build": self._build_implementation,
                "animate": self._animate_implementation,
            },
            {
                "title": "第六步：反馈迭代",
                "subtitle": "监督 -> 简短纠正",
                "color": PURPLE,
                "build": self._build_feedback,
                "animate": self._animate_feedback,
            },
        ]

        for step in steps:
            self.play_step(step)

        self.play_summary()

    def _card(
        self,
        text,
        width,
        height,
        color,
        text_size=32,
        fill=0.2,
        bold=False,
    ):
        box = RoundedRectangle(
            width=width,
            height=height,
            corner_radius=0.12,
            color=color,
            fill_opacity=fill,
        )
        label = Text(
            text,
            font=FONT_NAME,
            font_size=text_size,
            color=WHITE,
            weight=BOLD if bold else NORMAL,
        )
        label.move_to(box.get_center())
        return VGroup(box, label)

    def _section_title(self, title, subtitle, color):
        title_m = Text(
            title,
            font=FONT_NAME,
            font_size=52,
            color=color,
            weight=BOLD,
        )
        title_m.move_to([0, SAFE_TITLE_Y, 0])

        subtitle_m = Text(
            subtitle,
            font=FONT_NAME,
            font_size=31,
            color=GRAY,
        )
        subtitle_m.move_to([0, SAFE_SUBTITLE_Y, 0])
        return title_m, subtitle_m

    def play_opening(self):
        question = Text(
            "AI 编程工具\n为何总是一团糟？",
            font=FONT_NAME,
            font_size=58,
            color=WHITE,
            line_spacing=0.92,
        )
        question.move_to([0, 1.35, 0])

        rays = VGroup()
        for angle in np.linspace(0, TAU, 12, endpoint=False):
            line = Line(ORIGIN, RIGHT * 2.5, color=BLUE, stroke_width=3)
            line.rotate(angle, about_point=ORIGIN)
            line.shift([0, 1.35, 0])
            rays.add(line)

        self.play(Create(rays, run_time=0.8), FadeIn(question, run_time=0.8))
        self.wait(0.35)

        principle = VGroup(
            Text("核心原则", font=FONT_NAME, font_size=40, color=YELLOW),
            Text(
                "先审查计划，再执行",
                font=FONT_NAME,
                font_size=56,
                color=YELLOW,
                weight=BOLD,
            ),
        ).arrange(DOWN, buff=0.22)
        principle.move_to([0, 0.7, 0])

        author = Text(
            "Boris Tane (boristane.com)",
            font=FONT_NAME,
            font_size=20,
            color=GRAY,
        )
        author.to_edge(DOWN, buff=0.52)

        self.play(
            FadeOut(question),
            FadeOut(rays),
            FadeIn(principle),
            FadeIn(author),
            run_time=1.0,
        )
        self.wait(0.9)
        self.play(FadeOut(principle), FadeOut(author), run_time=0.55)

    def play_step(self, step):
        title_m, subtitle_m = self._section_title(step["title"], step["subtitle"], step["color"])
        self.play(FadeIn(title_m), FadeIn(subtitle_m), run_time=0.5)

        refs = step["build"]()
        step["animate"](refs)

        self.play(
            FadeOut(title_m),
            FadeOut(subtitle_m),
            *[FadeOut(obj) for obj in refs.values()],
            run_time=0.55,
        )

    # -------------------------
    # 阶段 1：研究
    # -------------------------
    def _build_research(self):
        repo = self._card("代码库", width=4.4, height=1.4, color=BLUE, text_size=36)
        scan_panel = RoundedRectangle(
            width=4.4,
            height=1.5,
            corner_radius=0.1,
            color=BLUE_D,
            fill_opacity=0.15,
        )
        files = VGroup(
            Text("file_a.py", font=FONT_NAME, font_size=25, color=GRAY),
            Text("file_b.py", font=FONT_NAME, font_size=25, color=GRAY),
            Text("file_c.py", font=FONT_NAME, font_size=25, color=GRAY),
        ).arrange(DOWN, buff=0.12)
        files.move_to(scan_panel.get_center())
        scan = VGroup(scan_panel, files)

        doc = self._card(
            "research.md",
            width=6.4,
            height=1.9,
            color=GREEN,
            text_size=52,
            fill=0.24,
            bold=True,
        )

        review = VGroup(
            Circle(radius=0.38, color=YELLOW, stroke_width=3),
            Text("审查", font=FONT_NAME, font_size=22, color=YELLOW),
        )
        review[1].move_to(review[0].get_center())

        lane = VGroup(repo, scan, doc, review).arrange(DOWN, buff=0.28)
        lane.move_to([0, SAFE_CENTER_Y + 0.15, 0])

        arrow = Arrow(scan.get_bottom(), doc.get_top(), color=WHITE, buff=0.08)
        rule = Text(
            "深入阅读 -> 详尽报告 -> 人工审查",
            font=FONT_NAME,
            font_size=24,
            color=YELLOW,
        )
        rule.next_to(review, DOWN, buff=0.24)

        return {
            "repo": repo,
            "scan": scan,
            "files": files,
            "doc": doc,
            "review": review,
            "arrow": arrow,
            "rule": rule,
        }

    def _animate_research(self, refs):
        self.play(FadeIn(refs["repo"]), run_time=0.5)
        self.play(FadeIn(refs["scan"][0]), run_time=0.35)

        for f in refs["files"]:
            self.play(FadeIn(f), run_time=0.22)
            self.play(f.animate.set_color(YELLOW), run_time=0.16)
            self.play(f.animate.set_color(GRAY), run_time=0.12)

        self.play(GrowArrow(refs["arrow"]), run_time=0.45)
        self.play(FadeIn(refs["doc"]), run_time=0.55)
        self.play(
            refs["doc"][0].animate.set_fill(GREEN, opacity=0.38),
            refs["doc"][0].animate.scale(1.03),
            run_time=0.42,
        )
        self.play(refs["doc"][0].animate.scale(1 / 1.03), run_time=0.2)
        self.play(FadeIn(refs["review"]), FadeIn(refs["rule"]), run_time=0.4)
        self.wait(0.25)

    # -------------------------
    # 阶段 2：规划
    # -------------------------
    def _build_planning(self):
        top = self._card("research.md", width=4.4, height=1.2, color=GREEN, text_size=32)
        plan_panel = RoundedRectangle(
            width=6.9,
            height=4.0,
            corner_radius=0.14,
            color=BLUE,
            fill_opacity=0.2,
        )
        plan_title = Text("plan.md", font=FONT_NAME, font_size=40, color=WHITE, weight=BOLD)
        plan_title.next_to(plan_panel.get_top(), DOWN, buff=0.32)

        items = VGroup(
            Text("• 方法解释", font=FONT_NAME, font_size=29, color=GRAY),
            Text("• 代码片段", font=FONT_NAME, font_size=29, color=GRAY),
            Text("• 文件路径", font=FONT_NAME, font_size=29, color=GRAY),
            Text("• 权衡考虑", font=FONT_NAME, font_size=29, color=GRAY),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        items.next_to(plan_title, DOWN, buff=0.22)
        items.align_to(plan_panel, LEFT).shift(RIGHT * 0.48)

        plan = VGroup(plan_panel, plan_title, items)
        lane = VGroup(top, plan).arrange(DOWN, buff=0.35)
        lane.move_to([0, SAFE_CENTER_Y + 0.05, 0])

        arrow = Arrow(top.get_bottom(), plan_panel.get_top(), color=WHITE, buff=0.1)
        return {
            "top": top,
            "plan_panel": plan_panel,
            "plan_title": plan_title,
            "items": items,
            "arrow": arrow,
        }

    def _animate_planning(self, refs):
        self.play(FadeIn(refs["top"]), run_time=0.45)
        self.play(GrowArrow(refs["arrow"]), run_time=0.4)
        self.play(FadeIn(refs["plan_panel"]), FadeIn(refs["plan_title"]), run_time=0.55)

        for it in refs["items"]:
            self.play(FadeIn(it, shift=RIGHT * 0.12), run_time=0.24)
        for it in refs["items"]:
            self.play(it.animate.set_color(YELLOW), run_time=0.16)
            self.play(it.animate.set_color(GRAY), run_time=0.13)
        self.wait(0.2)

    # -------------------------
    # 阶段 3：注释循环
    # -------------------------
    def _build_annotation(self):
        plan_panel = RoundedRectangle(
            width=6.6,
            height=3.7,
            corner_radius=0.14,
            color=BLUE,
            fill_opacity=0.2,
        )
        plan_title = Text("plan.md", font=FONT_NAME, font_size=40, color=WHITE, weight=BOLD)
        plan_title.next_to(plan_panel.get_top(), DOWN, buff=0.28)

        notes = VGroup(
            Text("批注：不是可选的", font=FONT_NAME, font_size=29, color=RED),
            Text("批注：使用 PATCH", font=FONT_NAME, font_size=29, color=RED),
            Text("批注：删除缓存", font=FONT_NAME, font_size=29, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        notes.next_to(plan_title, DOWN, buff=0.26)
        notes.align_to(plan_panel, LEFT).shift(RIGHT * 0.42)

        plan = VGroup(plan_panel, plan_title, notes)

        loop_arrow = CurvedArrow(LEFT * 0.6, RIGHT * 0.6, color=YELLOW, angle=-PI)
        loop_label = Text("1-6 次", font=FONT_NAME, font_size=33, color=YELLOW, weight=BOLD)
        loop = VGroup(loop_arrow, loop_label).arrange(RIGHT, buff=0.22)

        guard = VGroup(
            Text("强守卫指令", font=FONT_NAME, font_size=24, color=GRAY),
            Text("不要实现", font=FONT_NAME, font_size=54, color=RED, weight=BOLD),
        ).arrange(DOWN, buff=0.12)

        lane = VGroup(plan, loop, guard).arrange(DOWN, buff=0.34)
        lane.move_to([0, SAFE_CENTER_Y + 0.1, 0])

        return {
            "plan_panel": plan_panel,
            "plan_title": plan_title,
            "notes": notes,
            "loop": loop,
            "guard": guard,
        }

    def _animate_annotation(self, refs):
        self.play(FadeIn(refs["plan_panel"]), FadeIn(refs["plan_title"]), run_time=0.55)
        for n in refs["notes"]:
            self.play(FadeIn(n), run_time=0.24)
            self.play(n.animate.set_color(ORANGE), run_time=0.15)
            self.play(n.animate.set_color(RED), run_time=0.12)

        self.play(FadeIn(refs["loop"]), run_time=0.35)
        self.play(FadeIn(refs["guard"]), run_time=0.4)
        self.play(Circumscribe(refs["guard"][1], color=RED, fade_out=True), run_time=0.75)
        self.play(refs["plan_panel"].animate.set_fill(GREEN, opacity=0.18), run_time=0.35)
        self.wait(0.2)

    # -------------------------
    # 阶段 4：Todo
    # -------------------------
    def _build_todo(self):
        plan = self._card("plan.md", width=3.9, height=1.2, color=BLUE, text_size=32)
        todo_panel = RoundedRectangle(
            width=7.1,
            height=4.3,
            corner_radius=0.15,
            color=TEAL,
            fill_opacity=0.18,
        )
        todo_title = Text("Todo 列表", font=FONT_NAME, font_size=40, color=WHITE, weight=BOLD)
        todo_title.next_to(todo_panel.get_top(), DOWN, buff=0.32)

        items = VGroup(
            Text("1. 建立迁移脚本", font=FONT_NAME, font_size=30, color=GRAY),
            Text("2. 实现服务逻辑", font=FONT_NAME, font_size=30, color=GRAY),
            Text("3. 接入 API 入口", font=FONT_NAME, font_size=30, color=GRAY),
            Text("4. 通过类型检查", font=FONT_NAME, font_size=30, color=GRAY),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        items.next_to(todo_title, DOWN, buff=0.26)
        items.align_to(todo_panel, LEFT).shift(RIGHT * 0.42)

        checks = VGroup(*[Text("✓", font=FONT_NAME, font_size=35, color=GREEN) for _ in items])
        for c, i in zip(checks, items):
            c.next_to(i, RIGHT, buff=0.24)

        todo = VGroup(todo_panel, todo_title, items, checks)
        lane = VGroup(plan, todo).arrange(DOWN, buff=0.34).move_to([0, SAFE_CENTER_Y + 0.1, 0])
        arrow = Arrow(plan.get_bottom(), todo_panel.get_top(), color=WHITE, buff=0.09)

        hint = Text(
            "实现阶段逐项勾选，进度可见",
            font=FONT_NAME,
            font_size=24,
            color=YELLOW,
        )
        hint.next_to(todo_panel, DOWN, buff=0.24)

        return {
            "plan": plan,
            "todo_panel": todo_panel,
            "todo_title": todo_title,
            "items": items,
            "checks": checks,
            "arrow": arrow,
            "hint": hint,
        }

    def _animate_todo(self, refs):
        self.play(FadeIn(refs["plan"]), run_time=0.4)
        self.play(GrowArrow(refs["arrow"]), run_time=0.35)
        self.play(FadeIn(refs["todo_panel"]), FadeIn(refs["todo_title"]), run_time=0.5)
        for it, ck in zip(refs["items"], refs["checks"]):
            self.play(FadeIn(it), run_time=0.22)
            self.play(FadeIn(ck), it.animate.set_color(GREEN), run_time=0.2)
        self.play(FadeIn(refs["hint"]), run_time=0.35)
        self.wait(0.2)

    # -------------------------
    # 阶段 5：实现（重构为单容器，避免分散）
    # -------------------------
    def _build_implementation(self):
        main_panel = RoundedRectangle(
            width=7.4,
            height=7.1,
            corner_radius=0.16,
            color=ORANGE,
            fill_opacity=0.08,
        )
        main_panel.move_to([0, SAFE_CENTER_Y + 0.35, 0])

        command_panel = RoundedRectangle(
            width=6.8,
            height=2.2,
            corner_radius=0.12,
            color=YELLOW,
            fill_opacity=0.14,
        )
        command_panel.next_to(main_panel.get_top(), DOWN, buff=0.4)

        command_lines = VGroup(
            Text("实现全部内容", font=FONT_NAME, font_size=34, color=YELLOW, weight=BOLD),
            Text("完成任务后勾选 Todo", font=FONT_NAME, font_size=29, color=WHITE),
            Text("不要停止直到全部完成", font=FONT_NAME, font_size=29, color=WHITE),
            Text("持续运行类型检查", font=FONT_NAME, font_size=29, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        command_lines.move_to(command_panel.get_center())
        command_lines.align_to(command_panel, LEFT).shift(RIGHT * 0.28)

        down_arrow = Text("↓", font=FONT_NAME, font_size=34, color=WHITE)
        down_arrow.next_to(command_panel, DOWN, buff=0.16)

        code_panel = RoundedRectangle(
            width=6.8,
            height=2.4,
            corner_radius=0.12,
            color=BLUE,
            fill_opacity=0.16,
        )
        code_panel.next_to(down_arrow, DOWN, buff=0.16)

        files = VGroup(
            *[
                VGroup(
                    Rectangle(width=2.7, height=0.7, color=BLUE_D, fill_opacity=0.34),
                    Text(f"file{i}.py", font=FONT_NAME, font_size=26, color=WHITE),
                )
                for i in range(1, 5)
            ]
        )
        for f in files:
            f[1].move_to(f[0].get_center())
        files.arrange_in_grid(rows=2, cols=2, buff=0.25)
        files.move_to(code_panel.get_center())

        progress_bar = Rectangle(width=6.3, height=0.38, color=GRAY, fill_opacity=0.46)
        progress_bar.next_to(code_panel, DOWN, buff=0.36)

        progress_fill = Rectangle(
            width=0.01,
            height=0.38,
            color=GREEN,
            fill_opacity=0.82,
            stroke_width=0,
        )
        progress_fill.move_to(progress_bar.get_left() + RIGHT * (progress_fill.width / 2))
        progress_fill.set_y(progress_bar.get_y())

        status = VGroup(
            Text("✓ 类型检查", font=FONT_NAME, font_size=31, color=GREEN),
            Text("Todo 已勾选：4/4", font=FONT_NAME, font_size=29, color=GREEN),
        ).arrange(DOWN, buff=0.1)
        status.next_to(progress_bar, DOWN, buff=0.18)

        return {
            "main_panel": main_panel,
            "command_panel": command_panel,
            "command_lines": command_lines,
            "down_arrow": down_arrow,
            "code_panel": code_panel,
            "files": files,
            "progress_bar": progress_bar,
            "progress_fill": progress_fill,
            "status": status,
        }

    def _animate_implementation(self, refs):
        self.play(FadeIn(refs["main_panel"]), run_time=0.35)
        self.play(FadeIn(refs["command_panel"]), FadeIn(refs["command_lines"]), run_time=0.5)
        self.play(FadeIn(refs["down_arrow"]), FadeIn(refs["code_panel"]), run_time=0.35)

        for f in refs["files"]:
            self.play(FadeIn(f), run_time=0.18)

        self.play(FadeIn(refs["progress_bar"]), FadeIn(refs["progress_fill"]), run_time=0.25)
        scale_x = refs["progress_bar"].width / refs["progress_fill"].width
        self.play(
            refs["progress_fill"].animate.scale([scale_x, 1, 1], about_edge=LEFT),
            run_time=1.2,
            rate_func=linear,
        )
        self.play(FadeIn(refs["status"]), run_time=0.35)
        self.wait(0.2)

    # -------------------------
    # 阶段 6：反馈（保持中部紧凑）
    # -------------------------
    def _build_feedback(self):
        code_panel = RoundedRectangle(
            width=7.1,
            height=4.25,
            corner_radius=0.15,
            color=BLUE,
            fill_opacity=0.2,
        )
        code_panel.move_to([0, SAFE_CENTER_Y + 1.0, 0])

        code_title = Text("代码实现", font=FONT_NAME, font_size=44, color=WHITE)
        code_title.next_to(code_panel.get_top(), DOWN, buff=0.35)

        scan_line = Line(
            code_panel.get_left() + UP * 1.2,
            code_panel.get_right() + UP * 1.2,
            color=YELLOW,
            stroke_width=4,
        )

        corrections = VGroup(
            self._card("缺少函数", width=2.7, height=0.8, color=ORANGE, text_size=30, fill=0.16),
            self._card("位置错误", width=2.7, height=0.8, color=ORANGE, text_size=30, fill=0.16),
        ).arrange(RIGHT, buff=0.26)
        corrections.next_to(code_panel, DOWN, buff=0.36)

        hint = Text("视觉问题可附截图", font=FONT_NAME, font_size=24, color=GRAY)
        hint.next_to(corrections, DOWN, buff=0.16)

        fixed = Text("✓ 已修正", font=FONT_NAME, font_size=44, color=GREEN, weight=BOLD)
        fixed.next_to(hint, DOWN, buff=0.22)

        return {
            "code_panel": code_panel,
            "code_title": code_title,
            "scan_line": scan_line,
            "corrections": corrections,
            "hint": hint,
            "fixed": fixed,
        }

    def _animate_feedback(self, refs):
        self.play(
            FadeIn(refs["code_panel"]),
            FadeIn(refs["code_title"]),
            FadeIn(refs["scan_line"]),
            run_time=0.55,
        )
        for _ in range(2):
            self.play(refs["scan_line"].animate.shift(DOWN * 2.05), run_time=0.7, rate_func=linear)
            refs["scan_line"].shift(UP * 2.05)

        for c in refs["corrections"]:
            self.play(FadeIn(c), run_time=0.2)
            self.play(c[0].animate.set_fill(RED, opacity=0.18), run_time=0.15)

        self.play(FadeIn(refs["hint"]), run_time=0.25)
        self.wait(0.2)
        self.play(FadeOut(refs["corrections"]), FadeOut(refs["hint"]), run_time=0.35)

        self.play(
            refs["code_panel"].animate.set_fill(GREEN, opacity=0.2),
            FadeIn(refs["fixed"], scale=1.15),
            run_time=0.6,
        )
        self.wait(0.22)

    def play_summary(self):
        flow = VGroup(
            Text("1. 深入阅读", font=FONT_NAME, font_size=33, color=BLUE),
            Text("↓", font=FONT_NAME, font_size=33, color=WHITE),
            Text("2. 写计划", font=FONT_NAME, font_size=33, color=GREEN),
            Text("↓", font=FONT_NAME, font_size=33, color=WHITE),
            Text("3. 注释循环", font=FONT_NAME, font_size=33, color=YELLOW),
            Text("↓", font=FONT_NAME, font_size=33, color=WHITE),
            Text("4. Todo 列表", font=FONT_NAME, font_size=33, color=TEAL),
            Text("↓", font=FONT_NAME, font_size=33, color=WHITE),
            Text("5. 执行 + 反馈", font=FONT_NAME, font_size=33, color=ORANGE),
        ).arrange(DOWN, buff=0.06)
        flow.move_to([0, 1.7, 0])

        summary = VGroup(
            Text(
                "先把计划写对，再让 Claude 写代码",
                font=FONT_NAME,
                font_size=35,
                color=YELLOW,
                weight=BOLD,
            ),
            Text(
                "注释阶段始终坚持：不要实现",
                font=FONT_NAME,
                font_size=35,
                color=RED,
                weight=BOLD,
            ),
        ).arrange(DOWN, buff=0.2)
        summary.move_to([0, -3.45, 0])

        author = Text(
            "作者：Boris Tane / boristane.com",
            font=FONT_NAME,
            font_size=21,
            color=GRAY,
        ).to_edge(DOWN, buff=0.45)

        for item in flow:
            self.play(FadeIn(item), run_time=0.22)

        self.play(Write(summary[0]), run_time=0.8)
        self.play(Write(summary[1]), run_time=0.8)
        self.play(FadeIn(author), run_time=0.55)
        self.wait(1.0)
