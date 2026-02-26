from manim import *
import numpy as np


class BottleFeedingSceneV2(Scene):
    def construct(self):
        self.camera.background_color = "#F7F4EE"

        title = Text("奶瓶喂养姿势 V2（避免角度误导）", font_size=40, color="#1F2937")
        subtitle = Text(
            "重点不是固定45°，而是宝宝半直立 + 奶嘴持续有奶液 + 按宝宝节奏喂",
            font_size=22,
            color="#4B5563",
        )
        title.to_edge(UP, buff=0.32)
        subtitle.next_to(title, DOWN, buff=0.12)
        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.15), run_time=1.2)

        mom = self._build_mom().move_to(LEFT * 4.15 + DOWN * 0.55)
        baby, mouth_anchor = self._build_baby()
        baby.move_to(LEFT * 1.95 + DOWN * 1.15)
        arm_back, arm_front, support_pillow = self._build_support_parts()
        caregiver_group = VGroup(mom, support_pillow, arm_back, arm_front, baby)
        self.play(FadeIn(caregiver_group, shift=UP * 0.2), run_time=1.1)

        posture_label = Text("宝宝半直立（头颈高于胃部）", font_size=24, color="#15803D")
        posture_label.next_to(baby, UP, buff=0.35).shift(RIGHT * 1.25)
        posture_arrow = Arrow(
            posture_label.get_left() + LEFT * 0.08,
            baby.get_center() + UP * 0.55 + RIGHT * 0.2,
            color="#15803D",
            buff=0.08,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.13,
        )
        self.play(Write(posture_label), GrowArrow(posture_arrow), run_time=1.0)

        mouth_point = mouth_anchor.get_center()
        bottle_wrong_45 = self._build_bottle(
            fill_ratio=0.72,
            nipple_full=True,
            tilt_deg=-45,
            mouth_point=mouth_point,
        )
        bottle_recommended = self._build_bottle(
            fill_ratio=0.66,
            nipple_full=True,
            tilt_deg=-18,
            mouth_point=mouth_point,
        )
        bottle_too_flat = self._build_bottle(
            fill_ratio=0.34,
            nipple_full=False,
            tilt_deg=-2,
            mouth_point=mouth_point,
        )

        wrong_title = Text("误区：把奶瓶固定成 45°", font_size=24, color="#B91C1C")
        wrong_title.next_to(baby, DOWN, buff=0.48).shift(RIGHT * 0.35)
        wrong_cross = Cross(stroke_color="#B91C1C", stroke_width=8).scale(0.22).next_to(
            wrong_title, LEFT, buff=0.15
        )

        self.play(FadeIn(bottle_wrong_45, shift=LEFT * 0.2), run_time=0.8)
        self.play(FadeIn(wrong_cross), Write(wrong_title), run_time=0.8)

        angle_tip = bottle_wrong_45[5].get_center()
        base_line = DashedLine(
            angle_tip + LEFT * 1.18,
            angle_tip + RIGHT * 0.32,
            color="#6B7280",
            dash_length=0.08,
        )
        arc_45 = Arc(
            radius=0.55,
            start_angle=PI,
            angle=-45 * DEGREES,
            arc_center=angle_tip,
            color="#B91C1C",
            stroke_width=6,
        )
        angle_45_label = Text("固定 45°", font_size=22, color="#B91C1C").next_to(arc_45, LEFT, buff=0.1).shift(
            UP * 0.1
        )
        self.play(Create(base_line), Create(arc_45), Write(angle_45_label), run_time=0.9)

        ok_title = Text("推荐：瓶身接近水平，略微上翘", font_size=24, color="#166534")
        ok_title.move_to(wrong_title.get_center())
        arc_small = Arc(
            radius=0.55,
            start_angle=PI,
            angle=-18 * DEGREES,
            arc_center=angle_tip,
            color="#166534",
            stroke_width=6,
        )
        angle_small_label = Text("小角度上翘", font_size=22, color="#166534").move_to(
            angle_45_label.get_center() + UP * 0.05
        )
        nipple_focus = SurroundingRectangle(bottle_wrong_45[2], color="#166534", buff=0.05, corner_radius=0.08)
        nipple_note = Text("以奶嘴持续有奶液为准", font_size=22, color="#166534").next_to(
            bottle_wrong_45, DOWN, buff=0.55
        )

        self.play(
            Transform(bottle_wrong_45, bottle_recommended),
            FadeOut(wrong_cross),
            Transform(wrong_title, ok_title),
            Transform(arc_45, arc_small),
            Transform(angle_45_label, angle_small_label),
            run_time=1.4,
        )
        self.play(Create(nipple_focus), Write(nipple_note), run_time=0.9)
        self.play(FadeOut(wrong_title), FadeOut(arc_45), FadeOut(angle_45_label), run_time=0.6)

        flat_warning = Text("太平也不行：奶嘴可能进空气", font_size=22, color="#B91C1C")
        flat_warning.to_edge(LEFT, buff=0.7).shift(DOWN * 2.45)
        flat_arrow = Arrow(
            flat_warning.get_top() + UP * 0.04,
            bottle_too_flat[2].get_bottom() + DOWN * 0.05,
            color="#B91C1C",
            buff=0.08,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.12,
        )
        self.play(FadeIn(bottle_too_flat, shift=DOWN * 0.12), run_time=0.7)
        self.play(Write(flat_warning), GrowArrow(flat_arrow), run_time=0.8)

        self.play(
            FadeOut(flat_warning),
            FadeOut(flat_arrow),
            FadeOut(bottle_too_flat),
            FadeOut(base_line),
            FadeOut(nipple_focus),
            FadeOut(nipple_note),
            FadeOut(posture_arrow),
            FadeOut(posture_label),
            run_time=0.8,
        )

        checklist = self._build_checklist().to_edge(RIGHT, buff=0.4).shift(DOWN * 0.16)
        self.play(FadeIn(checklist, shift=LEFT * 0.12), run_time=0.9)

        summary = Text(
            "总结：不要执着固定角度；保持半直立、瓶身近水平略上翘，奶嘴持续有奶液。",
            font_size=22,
            color="#111827",
        ).to_edge(DOWN, buff=0.34)
        disclaimer = Text(
            "如频繁呛奶、咳嗽或反流明显，请咨询儿科医生/健康访视人员。",
            font_size=18,
            color="#6B7280",
        ).next_to(summary, DOWN, buff=0.14)
        self.play(Write(summary), FadeIn(disclaimer, shift=UP * 0.1), run_time=1.1)
        self.wait(2)

    def _build_support_parts(self) -> tuple[RoundedRectangle, RoundedRectangle, RoundedRectangle]:
        arm_back = RoundedRectangle(
            width=1.68,
            height=0.28,
            corner_radius=0.12,
            stroke_width=0,
            fill_color="#F3C7A6",
            fill_opacity=1.0,
        ).move_to(LEFT * 2.95 + DOWN * 1.42).rotate(9 * DEGREES)
        arm_front = RoundedRectangle(
            width=1.92,
            height=0.3,
            corner_radius=0.12,
            stroke_width=0,
            fill_color="#F3C7A6",
            fill_opacity=1.0,
        ).move_to(LEFT * 2.78 + DOWN * 0.86).rotate(-11 * DEGREES)
        support_pillow = RoundedRectangle(
            width=3.4,
            height=1.0,
            corner_radius=0.45,
            stroke_color="#9CA3AF",
            stroke_width=2,
            fill_color="#E5E7EB",
            fill_opacity=0.95,
        ).move_to(LEFT * 2.0 + DOWN * 2.02)
        return arm_back, arm_front, support_pillow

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

    def _build_baby(self) -> tuple[VGroup, Dot]:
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
        mouth_anchor.set_fill(opacity=0.0).set_stroke(opacity=0.0)
        baby = VGroup(body, clothes, head, ear, eye, mouth, mouth_anchor)
        baby.rotate(22 * DEGREES, about_point=body.get_right() + DOWN * 0.15)
        return baby, mouth_anchor

    def _build_bottle(
        self,
        fill_ratio: float,
        nipple_full: bool,
        tilt_deg: float,
        mouth_point: np.ndarray,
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

        milk_height = np.clip(1.55 * fill_ratio, 0.24, 1.55)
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

        air_mark = Circle(
            radius=0.045,
            stroke_width=2,
            stroke_color="#EF4444",
            fill_opacity=0.0,
            stroke_opacity=0.0 if nipple_full else 1.0,
        ).move_to(nipple.get_center() + UP * 0.08)

        tip_anchor = Dot(nipple.get_top() + UP * 0.01, radius=0.01).set_fill(opacity=0.0).set_stroke(opacity=0.0)
        bottle = VGroup(body, milk, nipple, neck, nipple_milk, tip_anchor, air_mark)
        bottle.rotate(tilt_deg * DEGREES, about_point=tip_anchor.get_center())
        bottle.shift(mouth_point - tip_anchor.get_center())
        return bottle

    def _build_checklist(self) -> VGroup:
        panel = RoundedRectangle(
            width=5.25,
            height=3.7,
            corner_radius=0.2,
            stroke_color="#CBD5E1",
            stroke_width=2.5,
            fill_color="#FFFFFF",
            fill_opacity=0.96,
        )
        panel_title = Text("V2 教学要点", font_size=30, color="#0F172A").move_to(panel.get_top() + DOWN * 0.38)
        line1 = Text("1. 宝宝半直立，头颈高于胃部", font_size=21, color="#0F172A")
        line2 = Text("2. 奶瓶接近水平，轻微上翘", font_size=21, color="#0F172A")
        line3 = Text("3. 奶嘴持续有奶液，不灌喂", font_size=21, color="#0F172A")
        line4 = Text("4. 观察吞咽节奏，主动暂停", font_size=21, color="#0F172A")
        lines = VGroup(line1, line2, line3, line4).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        lines.next_to(panel_title, DOWN, buff=0.28).align_to(panel, LEFT).shift(RIGHT * 0.42)

        checks = VGroup(
            Text("✓", font_size=24, color="#15803D"),
            Text("✓", font_size=24, color="#15803D"),
            Text("✓", font_size=24, color="#15803D"),
            Text("✓", font_size=24, color="#15803D"),
        )
        checks.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        checks.next_to(lines, LEFT, buff=0.16).align_to(lines, UP)

        return VGroup(panel, panel_title, checks, lines)
