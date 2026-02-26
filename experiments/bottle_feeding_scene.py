from manim import *
import numpy as np


class BottleFeedingScene(Scene):
    def construct(self):
        self.camera.background_color = "#F7F4EE"

        title = Text("奶瓶喂养正确姿势（教学版）", font_size=42, color="#1F2937")
        subtitle = Text(
            "先看错误，再看正确：半卧位 + 奶瓶45° + 奶嘴充满奶液",
            font_size=24,
            color="#4B5563",
        )
        title.to_edge(UP, buff=0.35)
        subtitle.next_to(title, DOWN, buff=0.15)
        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.2), run_time=1.3)

        mom = self._build_mom().move_to(LEFT * 4.2 + DOWN * 0.6)
        baby, mouth_anchor, hip_anchor = self._build_baby()
        baby.move_to(LEFT * 1.9 + DOWN * 1.25)

        arm_back = RoundedRectangle(
            width=1.7,
            height=0.28,
            corner_radius=0.12,
            stroke_width=0,
            fill_color="#F3C7A6",
            fill_opacity=1.0,
        ).move_to(LEFT * 2.95 + DOWN * 1.45).rotate(9 * DEGREES)
        arm_front = RoundedRectangle(
            width=1.9,
            height=0.3,
            corner_radius=0.12,
            stroke_width=0,
            fill_color="#F3C7A6",
            fill_opacity=1.0,
        ).move_to(LEFT * 2.78 + DOWN * 0.88).rotate(-12 * DEGREES)

        support_pillow = RoundedRectangle(
            width=3.4,
            height=1.0,
            corner_radius=0.45,
            stroke_color="#9CA3AF",
            stroke_width=2,
            fill_color="#E5E7EB",
            fill_opacity=0.95,
        ).move_to(LEFT * 2.0 + DOWN * 2.05)

        caregiver_group = VGroup(mom, support_pillow, arm_back, arm_front, baby)
        self.play(FadeIn(caregiver_group, shift=UP * 0.25), run_time=1.2)

        torso_base = hip_anchor.get_center() + DOWN * 0.2 + LEFT * 0.15
        ref_line = DashedLine(
            torso_base,
            torso_base + RIGHT * 2.2,
            color="#6B7280",
            dash_length=0.09,
        )
        torso_line = Line(
            torso_base,
            torso_base + RIGHT * 1.9 * np.cos(33 * DEGREES) + UP * 1.9 * np.sin(33 * DEGREES),
            color="#15803D",
            stroke_width=6,
        )
        torso_arc = Arc(
            radius=0.55,
            start_angle=0,
            angle=33 * DEGREES,
            arc_center=torso_base,
            color="#15803D",
            stroke_width=6,
        )
        torso_label = Text("宝宝上身约 30°~45°", font_size=24, color="#15803D").next_to(
            torso_line.get_end(), UP, buff=0.08
        ).shift(LEFT * 0.25)
        self.play(Create(ref_line), Create(torso_line), Create(torso_arc), Write(torso_label), run_time=1.2)

        mouth_point = mouth_anchor.get_center()
        bottle_wrong = self._build_bottle(fill_ratio=0.42, nipple_full=False, angle_deg=-14, mouth_point=mouth_point)
        bottle_right = self._build_bottle(fill_ratio=0.72, nipple_full=True, angle_deg=-44, mouth_point=mouth_point)

        wrong_text = Text("错误：奶瓶太平，奶嘴容易进空气", font_size=24, color="#B91C1C")
        wrong_text.next_to(baby, DOWN, buff=0.6).shift(RIGHT * 0.2)
        wrong_cross = Cross(stroke_color="#B91C1C", stroke_width=10).scale(0.25).next_to(
            wrong_text, LEFT, buff=0.18
        )

        self.play(FadeIn(bottle_wrong, shift=LEFT * 0.2), run_time=0.9)
        self.play(FadeIn(wrong_cross), Write(wrong_text), run_time=0.9)
        self.wait(0.5)

        angle_tip = bottle_wrong[5].get_center()
        angle_ref = DashedLine(
            angle_tip + LEFT * 1.15,
            angle_tip + RIGHT * 0.25,
            color="#6B7280",
            dash_length=0.08,
        )
        angle_arc = Arc(
            radius=0.5,
            start_angle=PI,
            angle=-44 * DEGREES,
            arc_center=angle_tip,
            color="#1D4ED8",
            stroke_width=6,
        )
        angle_label = Text("奶瓶约 45°", font_size=24, color="#1D4ED8").next_to(angle_arc, UP, buff=0.08)

        nipple_focus = SurroundingRectangle(bottle_wrong[2], color="#15803D", buff=0.05, corner_radius=0.08)
        nipple_text = Text("奶液需充满奶嘴", font_size=24, color="#15803D").next_to(
            bottle_wrong, RIGHT, buff=0.4
        )
        nipple_arrow = Arrow(
            nipple_text.get_left() + LEFT * 0.08,
            bottle_wrong[2].get_right() + RIGHT * 0.02,
            color="#15803D",
            buff=0.08,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.13,
        )

        self.play(
            Transform(bottle_wrong, bottle_right),
            FadeOut(wrong_cross),
            FadeOut(wrong_text),
            run_time=1.5,
        )
        self.play(Create(angle_ref), Create(angle_arc), Write(angle_label), run_time=1.0)
        self.play(Create(nipple_focus), GrowArrow(nipple_arrow), Write(nipple_text), run_time=1.1)

        checklist = self._build_checklist().to_edge(RIGHT, buff=0.45).shift(DOWN * 0.2)
        self.play(FadeIn(checklist, shift=LEFT * 0.2), run_time=1.0)
        self.play(
            FadeOut(ref_line),
            FadeOut(torso_line),
            FadeOut(torso_arc),
            FadeOut(torso_label),
            FadeOut(angle_ref),
            FadeOut(angle_arc),
            FadeOut(angle_label),
            FadeOut(nipple_focus),
            FadeOut(nipple_arrow),
            FadeOut(nipple_text),
            run_time=0.8,
        )

        final_note = Text(
            "总结：宝宝半卧 30°~45°，奶瓶约45°，奶嘴始终有奶液。",
            font_size=22,
            color="#111827",
        ).to_edge(DOWN, buff=0.35)
        self.play(Write(final_note), run_time=1.2)
        self.wait(2.0)

    def _build_mom(self) -> VGroup:
        torso = RoundedRectangle(
            width=2.7,
            height=3.8,
            corner_radius=0.45,
            stroke_color="#5B6C8F",
            stroke_width=3,
            fill_color="#CFE0FF",
            fill_opacity=0.95,
        ).rotate(16 * DEGREES)
        dress = RoundedRectangle(
            width=2.2,
            height=2.2,
            corner_radius=0.35,
            stroke_width=0,
            fill_color="#91B4FF",
            fill_opacity=0.95,
        ).move_to(torso.get_center() + DOWN * 0.65 + RIGHT * 0.05).rotate(10 * DEGREES)
        head = Circle(
            radius=0.56,
            stroke_color="#8B5E3C",
            stroke_width=3,
            fill_color="#F6D7B9",
            fill_opacity=1.0,
        ).next_to(torso, UP, buff=0.05).shift(LEFT * 0.15)
        hair = Arc(
            radius=0.58,
            start_angle=135 * DEGREES,
            angle=250 * DEGREES,
            color="#1F2937",
            stroke_width=10,
        ).move_to(head.get_center() + UP * 0.03)
        eye = Dot(head.get_center() + RIGHT * 0.14 + UP * 0.05, radius=0.03, color="#1F2937")
        smile = Arc(
            radius=0.12,
            start_angle=210 * DEGREES,
            angle=120 * DEGREES,
            color="#7C3E2A",
            stroke_width=3,
        ).move_to(head.get_center() + RIGHT * 0.05 + DOWN * 0.1)
        return VGroup(torso, dress, head, hair, eye, smile)

    def _build_baby(self) -> tuple[VGroup, Dot, Dot]:
        body = RoundedRectangle(
            width=2.55,
            height=1.28,
            corner_radius=0.55,
            stroke_color="#5B6C8F",
            stroke_width=3,
            fill_color="#FFF2B3",
            fill_opacity=1.0,
        )
        clothes = RoundedRectangle(
            width=2.2,
            height=1.0,
            corner_radius=0.45,
            stroke_width=0,
            fill_color="#FDE68A",
            fill_opacity=0.96,
        ).move_to(body.get_center())
        head = Circle(
            radius=0.48,
            stroke_color="#8B5E3C",
            stroke_width=3,
            fill_color="#F8D9BA",
            fill_opacity=1.0,
        ).next_to(body, LEFT, buff=-0.04).shift(UP * 0.08)
        ear = Circle(
            radius=0.07,
            stroke_color="#8B5E3C",
            stroke_width=2,
            fill_color="#F8D9BA",
            fill_opacity=1.0,
        ).move_to(head.get_left() + RIGHT * 0.07 + DOWN * 0.02)
        eye = Dot(head.get_center() + LEFT * 0.08 + UP * 0.05, radius=0.028, color="#1F2937")
        mouth = Arc(
            radius=0.08,
            start_angle=205 * DEGREES,
            angle=130 * DEGREES,
            color="#7C3E2A",
            stroke_width=3,
        ).move_to(head.get_center() + LEFT * 0.05 + DOWN * 0.12)

        mouth_anchor = Dot(head.get_left() + LEFT * 0.02 + DOWN * 0.02, radius=0.01)
        hip_anchor = Dot(body.get_right() + DOWN * 0.15, radius=0.01)
        for anchor in (mouth_anchor, hip_anchor):
            anchor.set_fill(opacity=0.0).set_stroke(opacity=0.0)

        baby = VGroup(body, clothes, head, ear, eye, mouth, mouth_anchor, hip_anchor)
        baby.rotate(24 * DEGREES, about_point=hip_anchor.get_center())
        return baby, mouth_anchor, hip_anchor

    def _build_bottle(
        self, fill_ratio: float, nipple_full: bool, angle_deg: float, mouth_point: np.ndarray
    ) -> VGroup:
        body = RoundedRectangle(
            width=0.86,
            height=2.18,
            corner_radius=0.14,
            stroke_color="#1F2937",
            stroke_width=3,
            fill_color="#FFFFFF",
            fill_opacity=0.12,
        )
        neck = RoundedRectangle(
            width=0.34,
            height=0.44,
            corner_radius=0.05,
            stroke_color="#1F2937",
            stroke_width=3,
            fill_color="#F9FAFB",
            fill_opacity=0.9,
        ).next_to(body, UP, buff=0.0)
        nipple = Polygon(
            [-0.12, -0.02, 0],
            [0.12, -0.02, 0],
            [0.0, 0.33, 0],
            stroke_color="#1F2937",
            stroke_width=3,
            fill_color="#FADBB2",
            fill_opacity=0.98,
        ).next_to(neck, UP, buff=-0.02)

        milk_height = np.clip(1.55 * fill_ratio, 0.25, 1.55)
        milk = RoundedRectangle(
            width=0.62,
            height=milk_height,
            corner_radius=0.08,
            stroke_width=0,
            fill_color="#FACC15",
            fill_opacity=0.92,
        )
        milk.align_to(body, DOWN).shift(UP * 0.12)

        nipple_milk = Polygon(
            [-0.07, 0.02, 0],
            [0.07, 0.02, 0],
            [0.0, 0.21, 0],
            stroke_width=0,
            fill_color="#FACC15",
            fill_opacity=0.9 if nipple_full else 0.1,
        ).move_to(nipple.get_center() + UP * 0.02)

        bubble = Circle(radius=0.045, stroke_width=2, stroke_color="#EF4444", fill_opacity=0.0).move_to(
            nipple.get_center() + UP * 0.08
        )
        if nipple_full:
            bubble.set_stroke(opacity=0.0)

        tip_anchor = Dot(nipple.get_top() + UP * 0.01, radius=0.01).set_fill(opacity=0.0).set_stroke(opacity=0.0)
        bottle = VGroup(body, milk, nipple, neck, nipple_milk, tip_anchor, bubble)
        bottle.rotate(angle_deg * DEGREES, about_point=tip_anchor.get_center())
        bottle.shift(mouth_point - tip_anchor.get_center())
        return bottle

    def _build_checklist(self) -> VGroup:
        panel = RoundedRectangle(
            width=5.2,
            height=3.65,
            corner_radius=0.2,
            stroke_color="#CBD5E1",
            stroke_width=2.5,
            fill_color="#FFFFFF",
            fill_opacity=0.96,
        )
        panel_title = Text("教学要点", font_size=30, color="#0F172A").move_to(panel.get_top() + DOWN * 0.38)

        line1 = Text("1. 宝宝保持半卧位（30°~45°）", font_size=22, color="#0F172A")
        line2 = Text("2. 奶瓶持续倾斜约45°", font_size=22, color="#0F172A")
        line3 = Text("3. 奶嘴内始终可见奶液", font_size=22, color="#0F172A")
        lines = VGroup(line1, line2, line3).arrange(DOWN, aligned_edge=LEFT, buff=0.24)
        lines.next_to(panel_title, DOWN, buff=0.35).align_to(panel, LEFT).shift(RIGHT * 0.45)

        checks = VGroup(
            Text("✓", font_size=26, color="#15803D"),
            Text("✓", font_size=26, color="#15803D"),
            Text("✓", font_size=26, color="#15803D"),
        )
        checks.arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        checks.next_to(lines, LEFT, buff=0.18).align_to(lines, UP)

        return VGroup(panel, panel_title, checks, lines)
