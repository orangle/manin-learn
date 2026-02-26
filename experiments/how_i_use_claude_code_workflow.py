"""
《我如何使用 Claude Code》工作流视频
作者：Boris Tane (boristane.com)
发布日期：2026 年 2 月 10 日
"""

from manim import *


FONT_NAME = "PingFang SC"


class HowIUseClaudeCodeWorkflow(Scene):
    """展示 Claude Code 高效工作流的技术解释视频"""

    def construct(self):
        self.camera.background_color = BLACK

        # 开场
        self.play_opening()

        # 6 个核心阶段（研究 -> 规划 -> 注释 -> Todo -> 实现 -> 反馈）
        steps = [
            {
                "title": "第一步：研究阶段",
                "subtitle": "深入阅读 → 详尽报告",
                "color": BLUE,
                "build": self._build_research,
                "animate": self._animate_research,
            },
            {
                "title": "第二步：规划阶段",
                "subtitle": "研究成果 → 详细计划",
                "color": GREEN,
                "build": self._build_planning,
                "animate": self._animate_planning,
            },
            {
                "title": "第三步：注释循环",
                "subtitle": "人工注释 → 反复修正",
                "color": YELLOW,
                "build": self._build_annotation,
                "animate": self._animate_annotation,
            },
            {
                "title": "第四步：Todo 列表",
                "subtitle": "拆分任务 → 跟踪进度",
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
                "subtitle": "监督 → 简短纠正",
                "color": PURPLE,
                "build": self._build_feedback,
                "animate": self._animate_feedback,
            },
        ]

        for step in steps:
            self.play_step(step)

        # 结尾总结
        self.play_summary()

    def play_opening(self):
        """开场：核心问题与原则"""
        question = Text(
            "AI 编程工具为何总是一团糟？",
            font_size=48,
            color=WHITE,
            font=FONT_NAME,
        ).move_to(ORIGIN)

        lines = VGroup()
        for angle in np.linspace(0, TAU, 16, endpoint=False):
            line = Line(ORIGIN, 3 * RIGHT, color=BLUE, stroke_width=2)
            line.rotate(angle, about_point=ORIGIN)
            lines.add(line)

        self.play(Create(lines, run_time=0.8), FadeIn(question, run_time=0.8))
        self.wait(0.5)

        principle = VGroup(
            Text("核心原则：", font_size=36, color=YELLOW, font=FONT_NAME),
            Text(
                "先审查计划，再执行",
                font_size=40,
                color=YELLOW,
                weight=BOLD,
                font=FONT_NAME,
            ),
        ).arrange(DOWN, buff=0.3)
        principle.move_to(ORIGIN)

        author = Text(
            "Boris Tane (boristane.com)",
            font_size=20,
            color=GRAY,
            font=FONT_NAME,
        )
        author.to_corner(DR, buff=0.3)

        self.play(
            FadeOut(question),
            FadeOut(lines),
            FadeIn(principle),
            FadeIn(author),
            run_time=1.0,
        )
        self.wait(1.0)
        self.play(FadeOut(principle), FadeOut(author), run_time=0.6)

    def play_step(self, step):
        """播放单个章节"""
        title = Text(
            step["title"],
            font_size=40,
            color=step["color"],
            weight=BOLD,
            font=FONT_NAME,
        )
        title.to_edge(UP, buff=0.5)

        subtitle = Text(
            step["subtitle"],
            font_size=28,
            color=GRAY,
            font=FONT_NAME,
        )
        subtitle.next_to(title, DOWN, buff=0.2)

        self.play(FadeIn(title), FadeIn(subtitle), run_time=0.6)
        refs = step["build"]()
        step["animate"](refs)

        self.play(
            FadeOut(title),
            FadeOut(subtitle),
            *[FadeOut(obj) for obj in refs.values()],
            run_time=0.6,
        )

    def _build_research(self):
        """构建研究阶段的视觉元素"""
        folder = VGroup(
            Rectangle(width=1.5, height=1.2, color=BLUE, fill_opacity=0.3),
            Text("代码库", font_size=24, color=WHITE, font=FONT_NAME),
        )
        folder[1].move_to(folder[0].get_center())
        folder.shift(LEFT * 3.5)

        arrow = Arrow(
            folder.get_right(),
            folder.get_right() + RIGHT * 2,
            color=WHITE,
            buff=0.2,
        )

        doc = VGroup(
            Rectangle(width=2.0, height=2.5, color=GREEN, fill_opacity=0.3),
            Text("research.md", font_size=24, color=WHITE, font=FONT_NAME),
        )
        doc[1].move_to(doc[0].get_center())
        doc.next_to(arrow, RIGHT, buff=0.2)

        code_files = VGroup(
            *[
                Text(f"file_{i}.py", font_size=18, color=GRAY, font=FONT_NAME)
                for i in range(1, 6)
            ]
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        code_files.next_to(folder, DOWN, buff=0.5)

        review_circle = Circle(radius=0.36, color=YELLOW, stroke_width=2)
        review_label = Text("审查", font_size=18, color=YELLOW, font=FONT_NAME)
        review_label.move_to(review_circle.get_center())
        review_icon = VGroup(review_circle, review_label)
        review_icon.next_to(doc, RIGHT, buff=0.8)

        return {
            "folder": folder,
            "arrow": arrow,
            "doc": doc,
            "code_files": code_files,
            "review_icon": review_icon,
        }

    def _animate_research(self, refs):
        self.play(FadeIn(refs["folder"]), run_time=0.8)

        for file in refs["code_files"]:
            self.play(FadeIn(file), run_time=0.3)
            self.play(file.animate.set_color(YELLOW), run_time=0.2)
            self.play(file.animate.set_color(GRAY), run_time=0.2)

        self.play(GrowArrow(refs["arrow"]), run_time=0.6)
        self.play(FadeIn(refs["doc"]), run_time=0.8)
        self.play(
            refs["doc"][0].animate.set_fill(GREEN, opacity=0.6),
            refs["doc"][0].animate.scale(1.1),
            run_time=0.8,
        )
        self.play(refs["doc"][0].animate.scale(1 / 1.1), run_time=0.4)
        self.play(FadeIn(refs["review_icon"], scale=1.5), run_time=1.0)
        self.wait(0.5)

    def _build_planning(self):
        """构建规划阶段的视觉元素"""
        research_doc = VGroup(
            Rectangle(width=1.8, height=1.5, color=GREEN, fill_opacity=0.3),
            Text("research.md", font_size=20, color=WHITE, font=FONT_NAME),
        )
        research_doc[1].move_to(research_doc[0].get_center())
        research_doc.shift(LEFT * 4)

        arrow = Arrow(
            research_doc.get_right(),
            research_doc.get_right() + RIGHT * 2.5,
            color=WHITE,
            buff=0.2,
        )

        plan_doc = VGroup(
            Rectangle(width=2.5, height=3.0, color=BLUE, fill_opacity=0.3),
            Text("plan.md", font_size=24, color=WHITE, font=FONT_NAME),
        )
        plan_doc[1].move_to(plan_doc[0].get_center() + UP * 1.2)
        plan_doc.next_to(arrow, RIGHT, buff=0.2)

        plan_items = VGroup(
            Text("• 方法解释", font_size=18, color=GRAY, font=FONT_NAME),
            Text("• 代码片段", font_size=18, color=GRAY, font=FONT_NAME),
            Text("• 文件路径", font_size=18, color=GRAY, font=FONT_NAME),
            Text("• 权衡考虑", font_size=18, color=GRAY, font=FONT_NAME),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        plan_items.move_to(plan_doc[0].get_center() + DOWN * 0.3)

        return {
            "research_doc": research_doc,
            "arrow": arrow,
            "plan_doc": plan_doc,
            "plan_items": plan_items,
        }

    def _animate_planning(self, refs):
        self.play(FadeIn(refs["research_doc"]), run_time=0.6)
        self.play(GrowArrow(refs["arrow"]), run_time=0.8)
        self.play(FadeIn(refs["plan_doc"][0]), FadeIn(refs["plan_doc"][1]), run_time=0.8)

        for item in refs["plan_items"]:
            self.play(FadeIn(item, shift=RIGHT * 0.3), run_time=0.4)

        for item in refs["plan_items"]:
            self.play(item.animate.set_color(YELLOW), run_time=0.3)
            self.play(item.animate.set_color(GRAY), run_time=0.2)

        self.wait(0.5)

    def _build_annotation(self):
        """构建注释循环的视觉元素"""
        plan_doc = VGroup(
            Rectangle(width=4.0, height=4.5, color=BLUE, fill_opacity=0.2),
            Text("plan.md", font_size=28, color=WHITE, font=FONT_NAME),
        )
        plan_doc[1].move_to(plan_doc[0].get_center() + UP * 1.8)
        plan_doc.move_to(ORIGIN + LEFT * 1.8)

        annotations = VGroup(
            Text("批注：不是可选的", font_size=20, color=RED, font=FONT_NAME),
            Text("批注：使用 PATCH", font_size=20, color=RED, font=FONT_NAME),
            Text("批注：删除缓存", font_size=20, color=RED, font=FONT_NAME),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        annotations.move_to(plan_doc[0].get_center() + DOWN * 0.5)

        loop_arrow = CurvedArrow(
            plan_doc.get_right() + UP * 0.5,
            plan_doc.get_right() + DOWN * 0.5,
            color=YELLOW,
            angle=-TAU / 4,
        )
        loop_arrow.shift(RIGHT * 1.2)

        loop_count = Text("1-6 次", font_size=24, color=YELLOW, font=FONT_NAME)
        loop_count.next_to(loop_arrow, RIGHT, buff=0.25)

        guard = VGroup(
            Text("强守卫指令", font_size=18, color=GRAY, font=FONT_NAME),
            Text("不要实现", font_size=32, color=RED, weight=BOLD, font=FONT_NAME),
        ).arrange(DOWN, buff=0.15)
        guard.next_to(loop_count, DOWN, buff=0.35)

        return {
            "plan_doc": plan_doc,
            "annotations": annotations,
            "loop_arrow": loop_arrow,
            "loop_count": loop_count,
            "guard": guard,
        }

    def _animate_annotation(self, refs):
        self.play(FadeIn(refs["plan_doc"]), run_time=0.8)

        for annotation in refs["annotations"]:
            self.play(FadeIn(annotation, shift=LEFT * 0.3), run_time=0.5)
            self.play(annotation.animate.set_color(ORANGE), run_time=0.3)
            self.play(annotation.animate.set_color(RED), run_time=0.2)

        self.play(Create(refs["loop_arrow"]), run_time=1.0)
        self.play(FadeIn(refs["loop_count"]), run_time=0.6)
        self.play(FadeIn(refs["guard"], scale=1.1), run_time=0.6)
        self.play(Circumscribe(refs["guard"][1], color=RED, fade_out=True), run_time=0.9)

        for _ in range(2):
            self.play(
                refs["loop_arrow"].animate.set_color(WHITE),
                refs["loop_count"].animate.set_color(WHITE),
                run_time=0.35,
            )
            self.play(
                refs["loop_arrow"].animate.set_color(YELLOW),
                refs["loop_count"].animate.set_color(YELLOW),
                run_time=0.35,
            )

        self.play(refs["plan_doc"][0].animate.set_fill(GREEN, opacity=0.4), run_time=1.0)
        self.wait(0.5)

    def _build_todo(self):
        """构建 Todo 列表阶段视觉元素"""
        plan_doc = VGroup(
            Rectangle(width=2.0, height=2.5, color=BLUE, fill_opacity=0.3),
            Text("plan.md", font_size=24, color=WHITE, font=FONT_NAME),
        )
        plan_doc[1].move_to(plan_doc[0].get_center())
        plan_doc.shift(LEFT * 4)

        arrow = Arrow(
            plan_doc.get_right(),
            plan_doc.get_right() + RIGHT * 2.0,
            color=WHITE,
            buff=0.2,
        )

        todo_panel = RoundedRectangle(
            width=5.0,
            height=3.4,
            corner_radius=0.12,
            color=TEAL,
            fill_opacity=0.18,
        )
        todo_panel.next_to(arrow, RIGHT, buff=0.2)

        todo_title = Text("Todo 列表", font_size=26, color=WHITE, font=FONT_NAME)
        todo_title.move_to(todo_panel.get_top() + DOWN * 0.35)

        todo_items = VGroup(
            Text("1. 建立迁移脚本", font_size=20, color=GRAY, font=FONT_NAME),
            Text("2. 实现服务逻辑", font_size=20, color=GRAY, font=FONT_NAME),
            Text("3. 接入 API 入口", font_size=20, color=GRAY, font=FONT_NAME),
            Text("4. 通过类型检查", font_size=20, color=GRAY, font=FONT_NAME),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        todo_items.next_to(todo_title, DOWN, buff=0.25)
        todo_items.align_to(todo_panel, LEFT)
        todo_items.shift(RIGHT * 0.35)

        check_marks = VGroup(
            *[Text("✓", font_size=22, color=GREEN, font=FONT_NAME) for _ in todo_items]
        )
        for check, item in zip(check_marks, todo_items):
            check.next_to(item, RIGHT, buff=0.25)

        hint = Text("实现阶段逐项勾选，进度可见", font_size=20, color=YELLOW, font=FONT_NAME)
        hint.next_to(todo_panel, DOWN, buff=0.45)

        return {
            "plan_doc": plan_doc,
            "arrow": arrow,
            "todo_panel": todo_panel,
            "todo_title": todo_title,
            "todo_items": todo_items,
            "check_marks": check_marks,
            "hint": hint,
        }

    def _animate_todo(self, refs):
        self.play(FadeIn(refs["plan_doc"]), run_time=0.6)
        self.play(GrowArrow(refs["arrow"]), run_time=0.6)
        self.play(FadeIn(refs["todo_panel"]), FadeIn(refs["todo_title"]), run_time=0.8)

        for item, check in zip(refs["todo_items"], refs["check_marks"]):
            self.play(FadeIn(item, shift=RIGHT * 0.2), run_time=0.35)
            self.play(FadeIn(check), item.animate.set_color(GREEN), run_time=0.35)

        self.play(FadeIn(refs["hint"]), run_time=0.7)
        self.wait(0.4)

    def _build_implementation(self):
        """构建实现阶段视觉元素"""
        plan_doc = VGroup(
            Rectangle(width=1.8, height=2.4, color=GREEN, fill_opacity=0.3),
            Text("plan.md", font_size=22, color=WHITE, font=FONT_NAME),
        )
        plan_doc[1].move_to(plan_doc[0].get_center())
        plan_doc.shift(LEFT * 5.0)

        command_box = RoundedRectangle(
            width=4.9,
            height=2.8,
            corner_radius=0.12,
            color=YELLOW,
            fill_opacity=0.12,
        )
        command_box.move_to(LEFT * 1.4)

        command_lines = VGroup(
            Text("实现全部内容", font_size=21, color=YELLOW, font=FONT_NAME, weight=BOLD),
            Text("完成任务后勾选 Todo", font_size=19, color=WHITE, font=FONT_NAME),
            Text("不要停止直到全部完成", font_size=19, color=WHITE, font=FONT_NAME),
            Text("持续运行类型检查", font_size=19, color=WHITE, font=FONT_NAME),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        command_lines.move_to(command_box.get_center())
        command_lines.align_to(command_box, LEFT)
        command_lines.shift(RIGHT * 0.22)

        arrow = Arrow(
            command_box.get_right(),
            command_box.get_right() + RIGHT * 1.0,
            color=WHITE,
            buff=0.15,
        )

        code_files = VGroup(
            *[
                VGroup(
                    Rectangle(width=1.25, height=0.82, color=BLUE, fill_opacity=0.3),
                    Text(f"file{i}.py", font_size=16, color=WHITE, font=FONT_NAME),
                )
                for i in range(1, 5)
            ]
        )
        for file in code_files:
            file[1].move_to(file[0].get_center())
        code_files.arrange_in_grid(rows=2, cols=2, buff=0.25)
        code_files.next_to(arrow, RIGHT, buff=0.22)

        progress_bar = Rectangle(width=3.0, height=0.3, color=GRAY, fill_opacity=0.45)
        progress_bar.next_to(code_files, DOWN, buff=0.5)

        progress_fill = Rectangle(
            width=0.01,
            height=0.3,
            color=GREEN,
            fill_opacity=0.8,
            stroke_width=0,
        )
        progress_fill.move_to(progress_bar.get_left() + RIGHT * (progress_fill.width / 2))
        progress_fill.set_y(progress_bar.get_y())

        typecheck_icon = Text("✓ 类型检查", font_size=20, color=GREEN, font=FONT_NAME)
        typecheck_icon.next_to(progress_bar, DOWN, buff=0.3)

        todo_done = Text("Todo 已勾选：4/4", font_size=19, color=GREEN, font=FONT_NAME)
        todo_done.next_to(typecheck_icon, DOWN, buff=0.2)

        return {
            "plan_doc": plan_doc,
            "command_box": command_box,
            "command_lines": command_lines,
            "arrow": arrow,
            "code_files": code_files,
            "progress_bar": progress_bar,
            "progress_fill": progress_fill,
            "typecheck_icon": typecheck_icon,
            "todo_done": todo_done,
        }

    def _animate_implementation(self, refs):
        self.play(FadeIn(refs["plan_doc"]), run_time=0.5)
        self.play(FadeIn(refs["command_box"]), FadeIn(refs["command_lines"]), run_time=1.0)
        self.play(GrowArrow(refs["arrow"]), run_time=0.6)

        for file in refs["code_files"]:
            self.play(FadeIn(file), run_time=0.35)

        self.play(FadeIn(refs["progress_bar"]), FadeIn(refs["progress_fill"]), run_time=0.35)
        scale_x = refs["progress_bar"].width / refs["progress_fill"].width
        self.play(
            refs["progress_fill"].animate.scale([scale_x, 1, 1], about_edge=LEFT),
            run_time=1.8,
            rate_func=linear,
        )

        self.play(FadeIn(refs["typecheck_icon"], scale=1.2), run_time=0.6)
        self.play(FadeIn(refs["todo_done"]), run_time=0.5)
        self.wait(0.4)

    def _build_feedback(self):
        """构建反馈迭代视觉元素"""
        code_block = VGroup(
            Rectangle(width=5.0, height=3.0, color=BLUE, fill_opacity=0.2),
            Text("代码实现", font_size=24, color=WHITE, font=FONT_NAME),
        )
        code_block[1].move_to(code_block[0].get_center() + UP * 1.2)
        code_block.shift(LEFT * 1.5)

        scan_line = Line(
            code_block[0].get_left() + UP * 1.0,
            code_block[0].get_right() + UP * 1.0,
            color=YELLOW,
            stroke_width=3,
        )

        corrections = VGroup(
            Text("缺少函数", font_size=20, color=ORANGE, font=FONT_NAME),
            Text("位置错误", font_size=20, color=ORANGE, font=FONT_NAME),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        corrections.next_to(code_block, RIGHT, buff=0.8)

        screenshot_hint = Text("视觉问题可附截图", font_size=18, color=GRAY, font=FONT_NAME)
        screenshot_hint.next_to(corrections, DOWN, buff=0.35)

        fixed_icon = Text("✓ 已修正", font_size=28, color=GREEN, font=FONT_NAME)
        fixed_icon.next_to(code_block, DOWN, buff=0.8)

        return {
            "code_block": code_block,
            "scan_line": scan_line,
            "corrections": corrections,
            "screenshot_hint": screenshot_hint,
            "fixed_icon": fixed_icon,
        }

    def _animate_feedback(self, refs):
        self.play(FadeIn(refs["code_block"]), FadeIn(refs["scan_line"]), run_time=0.8)

        for _ in range(2):
            self.play(
                refs["scan_line"].animate.shift(DOWN * 2.0),
                run_time=1.1,
                rate_func=linear,
            )
            refs["scan_line"].shift(UP * 2.0)

        for correction in refs["corrections"]:
            self.play(FadeIn(correction, shift=LEFT * 0.3), run_time=0.5)
            self.play(correction.animate.set_color(RED), run_time=0.25)

        self.play(FadeIn(refs["screenshot_hint"]), run_time=0.45)
        self.wait(0.4)
        self.play(FadeOut(refs["corrections"]), FadeOut(refs["screenshot_hint"]), run_time=0.5)

        self.play(
            refs["code_block"][0].animate.set_fill(GREEN, opacity=0.3),
            FadeIn(refs["fixed_icon"], scale=1.3),
            run_time=1.0,
        )
        self.wait(0.4)

    def play_summary(self):
        """结尾总结"""
        flow_steps = VGroup(
            Text("深入阅读", font_size=23, color=BLUE, font=FONT_NAME),
            Text("→", font_size=28, color=WHITE),
            Text("写计划", font_size=23, color=GREEN, font=FONT_NAME),
            Text("→", font_size=28, color=WHITE),
            Text("注释循环", font_size=23, color=YELLOW, font=FONT_NAME),
            Text("→", font_size=28, color=WHITE),
            Text("Todo 列表", font_size=23, color=TEAL, font=FONT_NAME),
            Text("→", font_size=28, color=WHITE),
            Text("执行", font_size=23, color=ORANGE, font=FONT_NAME),
            Text("→", font_size=28, color=WHITE),
            Text("持续反馈", font_size=23, color=PURPLE, font=FONT_NAME),
        ).arrange(RIGHT, buff=0.12)
        flow_steps.move_to(ORIGIN + UP * 1.1)

        summary_lines = VGroup(
            Text("先把计划写对，再让 Claude 写代码", font_size=30, color=YELLOW, weight=BOLD, font=FONT_NAME),
            Text("注释阶段始终坚持：不要实现", font_size=28, color=RED, font=FONT_NAME),
        ).arrange(DOWN, buff=0.34)
        summary_lines.move_to(ORIGIN + DOWN * 0.95)

        author = VGroup(
            Text("作者：Boris Tane", font_size=24, color=WHITE, font=FONT_NAME),
            Text("boristane.com", font_size=20, color=BLUE, font=FONT_NAME),
        ).arrange(DOWN, buff=0.2)
        author.to_edge(DOWN, buff=0.5)

        for step in flow_steps:
            self.play(FadeIn(step, shift=UP * 0.2), run_time=0.26)

        self.wait(0.4)
        for line in summary_lines:
            self.play(Write(line), run_time=0.95)

        self.play(FadeIn(author), run_time=1.0)
        self.wait(1.8)
