from manim import *
import numpy as np


class BottleFeedingSceneV3(Scene):
    def construct(self):
        self.camera.background_color = "#BFE8E3"

        title = Text("奶瓶喂养姿势 V3（修正力学关系）", font_size=40, color="#1F2937")
        subtitle = Text(
            "头部高于胃部，奶瓶从侧上方喂入，瓶底略高于奶嘴",
            font_size=22,
            color="#334155",
        )
        title.to_edge(UP, buff=0.28)
        subtitle.next_to(title, DOWN, buff=0.1)
        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.15), run_time=1.0)

        bed = self._build_bed().move_to(LEFT * 1.15 + DOWN * 2.0)
        parent = self._build_parent().move_to(LEFT * 4.9 + DOWN * 0.4)
        baby, mouth_anchor, head_anchor, stomach_anchor = self._build_baby()
        baby.move_to(LEFT * 1.45 + DOWN * 1.35)
        nurse = self._build_nurse().move_to(RIGHT * 4.5 + DOWN * 0.4)
        arm, hand = self._build_feeding_arm()
        VGroup(arm, hand).move_to(RIGHT * 2.7 + DOWN * 0.55)

        scene_group = VGroup(bed, parent, baby, nurse, arm, hand)
        self.play(FadeIn(scene_group, shift=UP * 0.2), run_time=1.2)

        head_mark = Circle(radius=0.12, color="#15803D", stroke_width=5).move_to(head_anchor.get_center())
        stomach_mark = Circle(radius=0.12, color="#B91C1C", stroke_width=5).move_to(stomach_anchor.get_center())
        head_line = DashedLine(
            head_anchor.get_center() + LEFT * 0.6,
            RIGHT * 1.6 + head_anchor.get_center() + LEFT * 0.6,
            color="#15803D",
            dash_length=0.1,
        )
        stomach_line = DashedLine(
            stomach_anchor.get_center() + LEFT * 0.4,
            RIGHT * 1.4 + stomach_anchor.get_center() + LEFT * 0.4,
            color="#B91C1C",
            dash_length=0.1,
        )
        head_label = Text("头部位置", font_size=20, color="#15803D").next_to(head_line, RIGHT, buff=0.1)
        stomach_label = Text("胃部位置", font_size=20, color="#B91C1C").next_to(stomach_line, RIGHT, buff=0.1)
        relation = Text("头部高于胃部", font_size=26, color="#166534").next_to(baby, UP, buff=0.2)
        self.play(
            Create(head_mark),
            Create(stomach_mark),
            Create(head_line),
            Create(stomach_line),
            Write(head_label),
            Write(stomach_label),
            Write(relation),
            run_time=1.2,
        )

        bottle = self._build_bottle(mouth_anchor.get_center())
        bottle_line = Line(
            bottle[4].get_center() + LEFT * 0.2,
            bottle[0].get_right() + RIGHT * 0.15,
            color="#1D4ED8",
            stroke_width=6,
        )
        bottle_label = Text("瓶底略高于奶嘴（非下顶）", font_size=22, color="#1D4ED8").next_to(
            bottle_line, UP, buff=0.12
        )
        nipple_focus = SurroundingRectangle(bottle[2], color="#166534", buff=0.05, corner_radius=0.08)
        milk_label = Text("奶嘴内持续有奶液", font_size=22, color="#166534").next_to(bottle, DOWN, buff=0.25)

        self.play(FadeIn(bottle, shift=LEFT * 0.2), run_time=0.8)
        self.play(Create(bottle_line), Write(bottle_label), run_time=0.9)
        self.play(Create(nipple_focus), Write(milk_label), run_time=0.8)

        self.play(
            FadeOut(head_mark),
            FadeOut(stomach_mark),
            FadeOut(head_line),
            FadeOut(stomach_line),
            FadeOut(head_label),
            FadeOut(stomach_label),
            FadeOut(relation),
            FadeOut(bottle_line),
            FadeOut(bottle_label),
            FadeOut(nipple_focus),
            FadeOut(milk_label),
            run_time=0.75,
        )

        checklist = self._build_checklist().to_edge(RIGHT, buff=0.35).shift(DOWN * 0.25)
        self.play(FadeIn(checklist, shift=LEFT * 0.1), run_time=0.9)

        summary = Text(
            "总结：半直立抱喂，头高于胃；\n奶瓶侧上方进入，奶嘴持续有奶液。",
            font_size=20,
            color="#111827",
            line_spacing=0.75,
        ).to_edge(DOWN, buff=0.22).to_edge(LEFT, buff=0.55)
        self.play(Write(summary), run_time=1.0)
        self.wait(2)

    def _build_bed(self) -> VGroup:
        frame = RoundedRectangle(
            width=6.2,
            height=2.35,
            corner_radius=0.32,
            fill_color="#F3EAA0",
            fill_opacity=1.0,
            stroke_color="#1F2937",
            stroke_width=4,
        )
        mattress = RoundedRectangle(
            width=5.85,
            height=1.85,
            corner_radius=0.25,
            fill_color="#FFF6C5",
            fill_opacity=1.0,
            stroke_width=0,
        ).move_to(frame.get_center() + UP * 0.1)
        return VGroup(frame, mattress)

    def _build_parent(self) -> VGroup:
        body = RoundedRectangle(
            width=2.35,
            height=6.0,
            corner_radius=0.35,
            fill_color="#2B4F73",
            fill_opacity=1.0,
            stroke_color="#102239",
            stroke_width=4,
        )
        head = Circle(
            radius=0.82,
            fill_color="#A56412",
            fill_opacity=1.0,
            stroke_color="#102239",
            stroke_width=4,
        ).move_to(body.get_top() + DOWN * 0.9)
        hair = Ellipse(
            width=1.5,
            height=0.9,
            fill_color="#15395A",
            fill_opacity=1.0,
            stroke_color="#15395A",
            stroke_width=0,
        ).move_to(head.get_center() + UP * 0.42 + LEFT * 0.1).rotate(-12 * DEGREES)
        eye1 = Dot(head.get_center() + RIGHT * 0.18 + UP * 0.03, radius=0.06, color=BLACK)
        eye2 = Dot(head.get_center() + RIGHT * 0.35 + UP * 0.03, radius=0.06, color=BLACK)
        return VGroup(body, head, hair, eye1, eye2)

    def _build_baby(self) -> tuple[VGroup, Dot, Dot, Dot]:
        blanket = RoundedRectangle(
            width=4.05,
            height=2.15,
            corner_radius=0.95,
            fill_color="#FF4B4B",
            fill_opacity=1.0,
            stroke_color="#8B1D1D",
            stroke_width=4,
        )
        body_shadow = Ellipse(
            width=3.4,
            height=1.45,
            fill_color="#E63D3D",
            fill_opacity=0.9,
            stroke_width=0,
        ).move_to(blanket.get_center() + DOWN * 0.12)
        head = Circle(
            radius=0.62,
            fill_color="#A56412",
            fill_opacity=1.0,
            stroke_color="#1F2937",
            stroke_width=4,
        ).move_to(blanket.get_left() + RIGHT * 0.65 + UP * 0.48)
        hair = Ellipse(
            width=0.78,
            height=0.43,
            fill_color="#18385A",
            fill_opacity=1.0,
            stroke_width=0,
        ).move_to(head.get_center() + UP * 0.34 + LEFT * 0.07).rotate(-15 * DEGREES)
        eye1 = Dot(head.get_center() + RIGHT * 0.13 + UP * 0.02, radius=0.05, color=BLACK)
        eye2 = Dot(head.get_center() + RIGHT * 0.3 + DOWN * 0.07, radius=0.05, color=BLACK)
        shoulder = Ellipse(
            width=0.62,
            height=0.44,
            fill_color="#A56412",
            fill_opacity=1.0,
            stroke_color="#1F2937",
            stroke_width=3,
        ).move_to(blanket.get_left() + RIGHT * 0.3 + DOWN * 0.34)

        mouth_anchor = Dot(head.get_center() + RIGHT * 0.56 + DOWN * 0.03, radius=0.01)
        head_anchor = Dot(head.get_center() + UP * 0.2, radius=0.01)
        stomach_anchor = Dot(blanket.get_center() + DOWN * 0.3 + RIGHT * 0.25, radius=0.01)
        for anchor in (mouth_anchor, head_anchor, stomach_anchor):
            anchor.set_fill(opacity=0.0).set_stroke(opacity=0.0)

        baby = VGroup(blanket, body_shadow, shoulder, head, hair, eye1, eye2, mouth_anchor, head_anchor, stomach_anchor)
        baby.rotate(-10 * DEGREES)
        return baby, mouth_anchor, head_anchor, stomach_anchor

    def _build_feeding_arm(self) -> tuple[VGroup, VGroup]:
        arm = RoundedRectangle(
            width=2.55,
            height=0.72,
            corner_radius=0.36,
            fill_color="#F2B37A",
            fill_opacity=1.0,
            stroke_color="#1F2937",
            stroke_width=4,
        ).rotate(-14 * DEGREES)
        palm = Circle(
            radius=0.34,
            fill_color="#F2B37A",
            fill_opacity=1.0,
            stroke_color="#1F2937",
            stroke_width=4,
        ).next_to(arm, RIGHT, buff=-0.12).shift(UP * 0.05)
        finger1 = Arc(radius=0.25, start_angle=250 * DEGREES, angle=95 * DEGREES, color="#1F2937", stroke_width=3)
        finger2 = Arc(radius=0.22, start_angle=250 * DEGREES, angle=95 * DEGREES, color="#1F2937", stroke_width=3)
        finger3 = Arc(radius=0.19, start_angle=250 * DEGREES, angle=95 * DEGREES, color="#1F2937", stroke_width=3)
        fingers = VGroup(finger1, finger2, finger3).arrange(RIGHT, buff=0.02).move_to(palm.get_center() + DOWN * 0.02)
        return VGroup(arm), VGroup(palm, fingers)

    def _build_nurse(self) -> VGroup:
        body = RoundedRectangle(
            width=2.9,
            height=4.4,
            corner_radius=0.4,
            fill_color="#1A98D0",
            fill_opacity=1.0,
            stroke_color="#1F2937",
            stroke_width=4,
        )
        head = Circle(
            radius=0.82,
            fill_color="#F2B37A",
            fill_opacity=1.0,
            stroke_color="#1F2937",
            stroke_width=4,
        ).move_to(body.get_top() + DOWN * 0.75)
        hair = RoundedRectangle(
            width=1.95,
            height=0.9,
            corner_radius=0.4,
            fill_color="#5A3688",
            fill_opacity=1.0,
            stroke_width=0,
        ).move_to(head.get_center() + UP * 0.45)
        eye1 = Dot(head.get_center() + LEFT * 0.15 + UP * 0.02, radius=0.06, color=BLACK)
        eye2 = Dot(head.get_center() + RIGHT * 0.12 + UP * 0.02, radius=0.06, color=BLACK)
        return VGroup(body, head, hair, eye1, eye2)

    def _build_bottle(self, mouth_point: np.ndarray) -> VGroup:
        body = RoundedRectangle(
            width=2.35,
            height=0.92,
            corner_radius=0.28,
            fill_color="#FFFFFF",
            fill_opacity=1.0,
            stroke_color="#1F2937",
            stroke_width=4,
        )
        milk = RoundedRectangle(
            width=1.95,
            height=0.64,
            corner_radius=0.22,
            fill_color="#FACC15",
            fill_opacity=0.95,
            stroke_width=0,
        ).move_to(body.get_center() + RIGHT * 0.15)
        neck = RoundedRectangle(
            width=0.36,
            height=0.46,
            corner_radius=0.08,
            fill_color="#DDE6EF",
            fill_opacity=1.0,
            stroke_color="#1F2937",
            stroke_width=4,
        ).next_to(body, LEFT, buff=0.0)
        nipple = Polygon(
            [0.0, 0.12, 0],
            [0.0, -0.12, 0],
            [-0.34, 0.0, 0],
            fill_color="#F4D7A8",
            fill_opacity=1.0,
            stroke_color="#1F2937",
            stroke_width=4,
        ).next_to(neck, LEFT, buff=-0.02)
        nipple_milk = Polygon(
            [-0.03, 0.06, 0],
            [-0.03, -0.06, 0],
            [-0.2, 0.0, 0],
            fill_color="#FACC15",
            fill_opacity=0.95,
            stroke_width=0,
        ).move_to(nipple.get_center() + LEFT * 0.03)
        tip_anchor = Dot(nipple.get_left() + RIGHT * 0.01, radius=0.01).set_fill(opacity=0.0).set_stroke(opacity=0.0)
        bottle = VGroup(body, milk, nipple, neck, tip_anchor, nipple_milk)
        bottle.rotate(14 * DEGREES, about_point=tip_anchor.get_center())
        bottle.shift(mouth_point - tip_anchor.get_center())
        return bottle

    def _build_checklist(self) -> VGroup:
        panel = RoundedRectangle(
            width=5.2,
            height=3.5,
            corner_radius=0.2,
            fill_color="#F4FBFF",
            fill_opacity=0.95,
            stroke_color="#94A3B8",
            stroke_width=3,
        )
        title = Text("V3 教学要点", font_size=30, color="#0F172A").move_to(panel.get_top() + DOWN * 0.35)
        line1 = Text("1. 头部高于胃部", font_size=22, color="#0F172A")
        line2 = Text("2. 奶瓶从侧上方喂入", font_size=22, color="#0F172A")
        line3 = Text("3. 瓶底略高于奶嘴", font_size=22, color="#0F172A")
        line4 = Text("4. 奶嘴持续有奶液", font_size=22, color="#0F172A")
        lines = VGroup(line1, line2, line3, line4).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        lines.next_to(title, DOWN, buff=0.25).align_to(panel, LEFT).shift(RIGHT * 0.42)
        checks = VGroup(
            Text("✓", font_size=24, color="#15803D"),
            Text("✓", font_size=24, color="#15803D"),
            Text("✓", font_size=24, color="#15803D"),
            Text("✓", font_size=24, color="#15803D"),
        ).arrange(DOWN, buff=0.16).next_to(lines, LEFT, buff=0.16).align_to(lines, UP)
        return VGroup(panel, title, checks, lines)
