"""
《我如何使用 Claude Code》工作流视频 V2（竖屏 9:16）
作者：Boris Tane (boristane.com)
发布日期：2026 年 2 月 10 日
"""

from manim import *


# 竖屏输出：1080x1920，适配抖音/TikTok/YouTube Shorts/Reels
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16

FONT_NAME = "PingFang SC"


class HowIUseClaudeCodeWorkflowV2(Scene):
    """手机竖屏版本：信息层级更大、流程改为纵向布局"""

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

    def _make_card(
        self,
        label,
        width=4.8,
        height=1.4,
        color=BLUE,
        font_size=34,
        fill=0.18,
        bold=False,
    ):
        box = RoundedRectangle(
            width=width,
            height=height,
            corner_radius=0.12,
            color=color,
            fill_opacity=fill,
        )
        text = Text(
            label,
            font=FONT_NAME,
            font_size=font_size,
            color=WHITE,
            weight=BOLD if bold else NORMAL,
        )
        text.move_to(box.get_center())
        return VGroup(box, text)

    def play_opening(self):
        question = Text(
            "AI 编程工具\n为何总是一团糟？",
            font=FONT_NAME,
            font_size=58,
            color=WHITE,
            line_spacing=0.95,
        )
        question.move_to(UP * 1.2)

        rays = VGroup()
        for angle in np.linspace(0, TAU, 12, endpoint=False):
            line = Line(ORIGIN, 2.6 * RIGHT, color=BLUE, stroke_width=3)
            line.rotate(angle, about_point=ORIGIN)
            line.shift(UP * 1.2)
            rays.add(line)

        self.play(Create(rays, run_time=0.8), FadeIn(question, run_time=0.8))
        self.wait(0.3)

        principle = VGroup(
            Text("核心原则", font=FONT_NAME, font_size=40, color=YELLOW),
            Text(
                "先审查计划，再执行",
                font=FONT_NAME,
                font_size=54,
                color=YELLOW,
                weight=BOLD,
            ),
        ).arrange(DOWN, buff=0.24)
        principle.move_to(UP * 0.6)

        author = Text(
            "Boris Tane (boristane.com)",
            font=FONT_NAME,
            font_size=20,
            color=GRAY,
        )
        author.to_edge(DOWN, buff=0.55)

        self.play(
            FadeOut(question),
            FadeOut(rays),
            FadeIn(principle),
            FadeIn(author),
            run_time=1.0,
        )
        self.wait(0.9)
        self.play(FadeOut(principle), FadeOut(author), run_time=0.6)

    def play_step(self, step):
        title = Text(
            step["title"],
            font=FONT_NAME,
            font_size=50,
            color=step["color"],
            weight=BOLD,
        )
        title.to_edge(UP, buff=0.45)

        subtitle = Text(
            step["subtitle"],
            font=FONT_NAME,
            font_size=30,
            color=GRAY,
        )
        subtitle.next_to(title, DOWN, buff=0.2)

        self.play(FadeIn(title), FadeIn(subtitle), run_time=0.5)
        refs = step["build"]()
        step["animate"](refs)
        self.play(
            FadeOut(title),
            FadeOut(subtitle),
            *[FadeOut(obj) for obj in refs.values()],
            run_time=0.55,
        )

    def _build_research(self):
        folder = self._make_card("代码库", width=3.4, height=1.5, color=BLUE, font_size=34)
        folder.move_to(UP * 2.4)

        scan_items = VGroup(
            Text("file_a.py", font=FONT_NAME, font_size=24, color=GRAY),
            Text("file_b.py", font=FONT_NAME, font_size=24, color=GRAY),
            Text("file_c.py", font=FONT_NAME, font_size=24, color=GRAY),
        ).arrange(DOWN, buff=0.14)
        scan_items.next_to(folder, DOWN, buff=0.22)

        doc = self._make_card(
            "research.md",
            width=5.8,
            height=2.0,
            color=GREEN,
            font_size=36,
            fill=0.22,
            bold=True,
        )
        doc.move_to(DOWN * 0.35)

        arrow = Arrow(folder.get_bottom(), doc.get_top(), color=WHITE, buff=0.15)

        review_circle = Circle(radius=0.42, color=YELLOW, stroke_width=3)
        review_text = Text("审查", font=FONT_NAME, font_size=22, color=YELLOW)
        review_text.move_to(review_circle.get_center())
        review = VGroup(review_circle, review_text)
        review.next_to(doc, DOWN, buff=0.45)

        rule = Text(
            "深入阅读 -> 详尽报告 -> 人工审查",
            font=FONT_NAME,
            font_size=24,
            color=YELLOW,
        )
        rule.to_edge(DOWN, buff=0.7)

        return {
            "folder": folder,
            "scan_items": scan_items,
            "doc": doc,
            "arrow": arrow,
            "review": review,
            "rule": rule,
        }

    def _animate_research(self, refs):
        self.play(FadeIn(refs["folder"]), run_time=0.6)
        for item in refs["scan_items"]:
            self.play(FadeIn(item), run_time=0.25)
            self.play(item.animate.set_color(YELLOW), run_time=0.18)
            self.play(item.animate.set_color(GRAY), run_time=0.16)

        self.play(GrowArrow(refs["arrow"]), run_time=0.55)
        self.play(FadeIn(refs["doc"]), run_time=0.7)
        self.play(
            refs["doc"][0].animate.set_fill(GREEN, opacity=0.38),
            refs["doc"][0].animate.scale(1.04),
            run_time=0.55,
        )
        self.play(refs["doc"][0].animate.scale(1 / 1.04), run_time=0.25)
        self.play(FadeIn(refs["review"]), run_time=0.45)
        self.play(FadeIn(refs["rule"]), run_time=0.45)
        self.wait(0.35)

    def _build_planning(self):
        research = self._make_card("research.md", width=4.3, height=1.3, color=GREEN, font_size=30)
        research.move_to(UP * 2.7)

        arrow = Arrow(research.get_bottom(), ORIGIN + UP * 1.25, color=WHITE, buff=0.12)

        plan_panel = RoundedRectangle(
            width=6.8,
            height=3.7,
            corner_radius=0.14,
            color=BLUE,
            fill_opacity=0.2,
        )
        plan_panel.move_to(DOWN * 0.15)

        plan_title = Text("plan.md", font=FONT_NAME, font_size=36, color=WHITE, weight=BOLD)
        plan_title.next_to(plan_panel.get_top(), DOWN, buff=0.34)

        items = VGroup(
            Text("• 方法解释", font=FONT_NAME, font_size=26, color=GRAY),
            Text("• 代码片段", font=FONT_NAME, font_size=26, color=GRAY),
            Text("• 文件路径", font=FONT_NAME, font_size=26, color=GRAY),
            Text("• 权衡考虑", font=FONT_NAME, font_size=26, color=GRAY),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        items.next_to(plan_title, DOWN, buff=0.22)
        items.align_to(plan_panel, LEFT)
        items.shift(RIGHT * 0.5)

        return {
            "research": research,
            "arrow": arrow,
            "plan_panel": plan_panel,
            "plan_title": plan_title,
            "items": items,
        }

    def _animate_planning(self, refs):
        self.play(FadeIn(refs["research"]), run_time=0.55)
        self.play(GrowArrow(refs["arrow"]), run_time=0.5)
        self.play(FadeIn(refs["plan_panel"]), FadeIn(refs["plan_title"]), run_time=0.75)

        for item in refs["items"]:
            self.play(FadeIn(item, shift=RIGHT * 0.2), run_time=0.3)

        for item in refs["items"]:
            self.play(item.animate.set_color(YELLOW), run_time=0.2)
            self.play(item.animate.set_color(GRAY), run_time=0.16)

        self.wait(0.32)

    def _build_annotation(self):
        plan_panel = RoundedRectangle(
            width=5.9,
            height=4.1,
            corner_radius=0.14,
            color=BLUE,
            fill_opacity=0.2,
        )
        plan_panel.move_to(UP * 0.95 + LEFT * 0.75)

        plan_title = Text("plan.md", font=FONT_NAME, font_size=34, color=WHITE, weight=BOLD)
        plan_title.next_to(plan_panel.get_top(), DOWN, buff=0.3)

        annotations = VGroup(
            Text("批注：不是可选的", font=FONT_NAME, font_size=26, color=RED),
            Text("批注：使用 PATCH", font=FONT_NAME, font_size=26, color=RED),
            Text("批注：删除缓存", font=FONT_NAME, font_size=26, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        annotations.next_to(plan_title, DOWN, buff=0.32)
        annotations.align_to(plan_panel, LEFT)
        annotations.shift(RIGHT * 0.34)

        loop_arrow = CurvedArrow(
            plan_panel.get_right() + UP * 0.55,
            plan_panel.get_right() + DOWN * 0.45,
            angle=-TAU / 3,
            color=YELLOW,
        )
        loop_arrow.shift(RIGHT * 0.32)

        loop_text = Text("1-6 次", font=FONT_NAME, font_size=34, color=YELLOW, weight=BOLD)
        loop_text.next_to(loop_arrow, RIGHT, buff=0.14)

        guard = VGroup(
            Text("强守卫指令", font=FONT_NAME, font_size=24, color=GRAY),
            Text("不要实现", font=FONT_NAME, font_size=50, color=RED, weight=BOLD),
        ).arrange(DOWN, buff=0.12)
        guard.to_edge(DOWN, buff=0.85)

        return {
            "plan_panel": plan_panel,
            "plan_title": plan_title,
            "annotations": annotations,
            "loop_arrow": loop_arrow,
            "loop_text": loop_text,
            "guard": guard,
        }

    def _animate_annotation(self, refs):
        self.play(FadeIn(refs["plan_panel"]), FadeIn(refs["plan_title"]), run_time=0.7)

        for note in refs["annotations"]:
            self.play(FadeIn(note), run_time=0.32)
            self.play(note.animate.set_color(ORANGE), run_time=0.18)
            self.play(note.animate.set_color(RED), run_time=0.15)

        self.play(Create(refs["loop_arrow"]), FadeIn(refs["loop_text"]), run_time=0.7)
        self.play(FadeIn(refs["guard"]), run_time=0.45)
        self.play(Circumscribe(refs["guard"][1], color=RED, fade_out=True), run_time=0.85)
        self.play(refs["plan_panel"].animate.set_fill(GREEN, opacity=0.2), run_time=0.45)
        self.wait(0.3)

    def _build_todo(self):
        plan = self._make_card("plan.md", width=3.5, height=1.3, color=BLUE, font_size=30)
        plan.move_to(UP * 2.9)

        arrow = Arrow(plan.get_bottom(), ORIGIN + UP * 1.9, color=WHITE, buff=0.14)

        panel = RoundedRectangle(
            width=7.0,
            height=4.6,
            corner_radius=0.15,
            color=TEAL,
            fill_opacity=0.18,
        )
        panel.move_to(DOWN * 0.15)

        title = Text("Todo 列表", font=FONT_NAME, font_size=38, color=WHITE, weight=BOLD)
        title.next_to(panel.get_top(), DOWN, buff=0.35)

        items = VGroup(
            Text("1. 建立迁移脚本", font=FONT_NAME, font_size=29, color=GRAY),
            Text("2. 实现服务逻辑", font=FONT_NAME, font_size=29, color=GRAY),
            Text("3. 接入 API 入口", font=FONT_NAME, font_size=29, color=GRAY),
            Text("4. 通过类型检查", font=FONT_NAME, font_size=29, color=GRAY),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.23)
        items.next_to(title, DOWN, buff=0.3)
        items.align_to(panel, LEFT)
        items.shift(RIGHT * 0.42)

        checks = VGroup(*[Text("✓", font=FONT_NAME, font_size=34, color=GREEN) for _ in items])
        for check, item in zip(checks, items):
            check.next_to(item, RIGHT, buff=0.26)

        hint = Text("实现阶段逐项勾选，进度可见", font=FONT_NAME, font_size=24, color=YELLOW)
        hint.to_edge(DOWN, buff=0.75)

        return {
            "plan": plan,
            "arrow": arrow,
            "panel": panel,
            "title": title,
            "items": items,
            "checks": checks,
            "hint": hint,
        }

    def _animate_todo(self, refs):
        self.play(FadeIn(refs["plan"]), run_time=0.5)
        self.play(GrowArrow(refs["arrow"]), run_time=0.5)
        self.play(FadeIn(refs["panel"]), FadeIn(refs["title"]), run_time=0.7)

        for item, check in zip(refs["items"], refs["checks"]):
            self.play(FadeIn(item), run_time=0.28)
            self.play(FadeIn(check), item.animate.set_color(GREEN), run_time=0.22)

        self.play(FadeIn(refs["hint"]), run_time=0.4)
        self.wait(0.3)

    def _build_implementation(self):
        command_panel = RoundedRectangle(
            width=7.4,
            height=3.0,
            corner_radius=0.15,
            color=YELLOW,
            fill_opacity=0.14,
        )
        command_panel.move_to(UP * 2.0)

        command_lines = VGroup(
            Text("实现全部内容", font=FONT_NAME, font_size=32, color=YELLOW, weight=BOLD),
            Text("完成任务后勾选 Todo", font=FONT_NAME, font_size=28, color=WHITE),
            Text("不要停止直到全部完成", font=FONT_NAME, font_size=28, color=WHITE),
            Text("持续运行类型检查", font=FONT_NAME, font_size=28, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        command_lines.move_to(command_panel.get_center())
        command_lines.align_to(command_panel, LEFT)
        command_lines.shift(RIGHT * 0.35)

        arrow = Arrow(command_panel.get_bottom(), ORIGIN + DOWN * 0.1, color=WHITE, buff=0.18)

        code_panel = RoundedRectangle(
            width=6.6,
            height=2.8,
            corner_radius=0.14,
            color=BLUE,
            fill_opacity=0.18,
        )
        code_panel.move_to(DOWN * 0.95)

        files = VGroup(
            *[
                VGroup(
                    Rectangle(width=2.2, height=0.7, color=BLUE_E, fill_opacity=0.35),
                    Text(f"file{i}.py", font=FONT_NAME, font_size=22, color=WHITE),
                )
                for i in range(1, 5)
            ]
        )
        for file in files:
            file[1].move_to(file[0].get_center())
        files.arrange_in_grid(rows=2, cols=2, buff=0.25)
        files.move_to(code_panel.get_center())

        progress_bar = Rectangle(width=6.2, height=0.38, color=GRAY, fill_opacity=0.45)
        progress_bar.move_to(DOWN * 3.25)

        progress_fill = Rectangle(
            width=0.01,
            height=0.38,
            color=GREEN,
            fill_opacity=0.82,
            stroke_width=0,
        )
        progress_fill.move_to(progress_bar.get_left() + RIGHT * (progress_fill.width / 2))
        progress_fill.set_y(progress_bar.get_y())

        typecheck = Text("✓ 类型检查", font=FONT_NAME, font_size=30, color=GREEN)
        typecheck.next_to(progress_bar, DOWN, buff=0.24)

        todo_done = Text("Todo 已勾选：4/4", font=FONT_NAME, font_size=28, color=GREEN)
        todo_done.next_to(typecheck, DOWN, buff=0.14)

        return {
            "command_panel": command_panel,
            "command_lines": command_lines,
            "arrow": arrow,
            "code_panel": code_panel,
            "files": files,
            "progress_bar": progress_bar,
            "progress_fill": progress_fill,
            "typecheck": typecheck,
            "todo_done": todo_done,
        }

    def _animate_implementation(self, refs):
        self.play(FadeIn(refs["command_panel"]), FadeIn(refs["command_lines"]), run_time=0.85)
        self.play(GrowArrow(refs["arrow"]), run_time=0.45)
        self.play(FadeIn(refs["code_panel"]), run_time=0.4)

        for file in refs["files"]:
            self.play(FadeIn(file), run_time=0.24)

        self.play(FadeIn(refs["progress_bar"]), FadeIn(refs["progress_fill"]), run_time=0.3)
        scale_x = refs["progress_bar"].width / refs["progress_fill"].width
        self.play(
            refs["progress_fill"].animate.scale([scale_x, 1, 1], about_edge=LEFT),
            run_time=1.45,
            rate_func=linear,
        )
        self.play(FadeIn(refs["typecheck"]), run_time=0.4)
        self.play(FadeIn(refs["todo_done"]), run_time=0.35)
        self.wait(0.28)

    def _build_feedback(self):
        code_block = RoundedRectangle(
            width=6.8,
            height=4.4,
            corner_radius=0.15,
            color=BLUE,
            fill_opacity=0.2,
        )
        code_block.move_to(UP * 1.0)

        code_title = Text("代码实现", font=FONT_NAME, font_size=36, color=WHITE)
        code_title.next_to(code_block.get_top(), DOWN, buff=0.34)

        scan_line = Line(
            code_block.get_left() + UP * 1.2,
            code_block.get_right() + UP * 1.2,
            color=YELLOW,
            stroke_width=4,
        )

        corrections = VGroup(
            Text("缺少函数", font=FONT_NAME, font_size=30, color=ORANGE),
            Text("位置错误", font=FONT_NAME, font_size=30, color=ORANGE),
        ).arrange(DOWN, buff=0.2)
        corrections.move_to(DOWN * 2.25)

        screenshot_hint = Text("视觉问题可附截图", font=FONT_NAME, font_size=24, color=GRAY)
        screenshot_hint.next_to(corrections, DOWN, buff=0.28)

        fixed = Text("✓ 已修正", font=FONT_NAME, font_size=42, color=GREEN, weight=BOLD)
        fixed.to_edge(DOWN, buff=0.7)

        return {
            "code_block": code_block,
            "code_title": code_title,
            "scan_line": scan_line,
            "corrections": corrections,
            "screenshot_hint": screenshot_hint,
            "fixed": fixed,
        }

    def _animate_feedback(self, refs):
        self.play(
            FadeIn(refs["code_block"]),
            FadeIn(refs["code_title"]),
            FadeIn(refs["scan_line"]),
            run_time=0.75,
        )

        for _ in range(2):
            self.play(
                refs["scan_line"].animate.shift(DOWN * 2.3),
                run_time=0.9,
                rate_func=linear,
            )
            refs["scan_line"].shift(UP * 2.3)

        for correction in refs["corrections"]:
            self.play(FadeIn(correction), run_time=0.28)
            self.play(correction.animate.set_color(RED), run_time=0.2)

        self.play(FadeIn(refs["screenshot_hint"]), run_time=0.35)
        self.wait(0.25)
        self.play(FadeOut(refs["corrections"]), FadeOut(refs["screenshot_hint"]), run_time=0.4)
        self.play(
            refs["code_block"].animate.set_fill(GREEN, opacity=0.23),
            FadeIn(refs["fixed"], scale=1.2),
            run_time=0.75,
        )
        self.wait(0.3)

    def play_summary(self):
        flow = VGroup(
            Text("1. 深入阅读", font=FONT_NAME, font_size=32, color=BLUE),
            Text("↓", font=FONT_NAME, font_size=34, color=WHITE),
            Text("2. 写计划", font=FONT_NAME, font_size=32, color=GREEN),
            Text("↓", font=FONT_NAME, font_size=34, color=WHITE),
            Text("3. 注释循环", font=FONT_NAME, font_size=32, color=YELLOW),
            Text("↓", font=FONT_NAME, font_size=34, color=WHITE),
            Text("4. Todo 列表", font=FONT_NAME, font_size=32, color=TEAL),
            Text("↓", font=FONT_NAME, font_size=34, color=WHITE),
            Text("5. 执行 + 反馈", font=FONT_NAME, font_size=32, color=ORANGE),
        ).arrange(DOWN, buff=0.08)
        flow.move_to(UP * 1.55)

        summary = VGroup(
            Text(
                "先把计划写对，再让 Claude 写代码",
                font=FONT_NAME,
                font_size=34,
                color=YELLOW,
                weight=BOLD,
            ),
            Text(
                "注释阶段始终坚持：不要实现",
                font=FONT_NAME,
                font_size=34,
                color=RED,
                weight=BOLD,
            ),
        ).arrange(DOWN, buff=0.24)
        summary.move_to(DOWN * 2.45)

        author = Text("作者：Boris Tane / boristane.com", font=FONT_NAME, font_size=21, color=GRAY)
        author.to_edge(DOWN, buff=0.45)

        for item in flow:
            self.play(FadeIn(item), run_time=0.24)

        self.play(Write(summary[0]), run_time=0.9)
        self.play(Write(summary[1]), run_time=0.9)
        self.play(FadeIn(author), run_time=0.7)
        self.wait(1.2)
