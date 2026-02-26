from manim import *
import numpy as np


class NightBabyBreathingPrototype(Scene):
    """夜间风格原型：重点演示婴儿呼吸起伏。"""

    BREATH_CYCLE_SECONDS = 3.2

    def construct(self):
        self.camera.background_color = "#E5E7EB"

        window = self._build_window().move_to(LEFT * 3.7 + UP * 1.55)
        crib = self._build_crib().move_to(RIGHT * 3.5 + DOWN * 0.55)
        mobile = self._build_mobile().next_to(crib, UP, buff=0.18)

        baby, breath_patch = self._build_baby()
        baby.move_to(crib.get_center() + DOWN * 0.12)
        # 注意：模板必须基于“已摆放到场景后的呼吸层”，否则 updater 会把呼吸层拉回原点。
        breath_template = breath_patch.copy()

        floor_line = Line(
            LEFT * 7.2 + DOWN * 2.9,
            RIGHT * 7.2 + DOWN * 2.9,
            color="#9CA3AF",
            stroke_width=2,
        )

        self.play(
            FadeIn(window, shift=UP * 0.12),
            FadeIn(crib, shift=UP * 0.12),
            FadeIn(mobile, shift=UP * 0.12),
            FadeIn(baby, shift=UP * 0.08),
            Create(floor_line),
            run_time=1.2,
        )

        breath_phase = ValueTracker(0.0)
        breath_phase.add_updater(
            lambda tracker, dt: tracker.increment_value(dt * TAU / self.BREATH_CYCLE_SECONDS)
        )
        breath_patch.add_updater(
            lambda mob: self._update_breath_patch(
                mob,
                breath_template,
                breath_phase.get_value(),
            )
        )

        self.add(breath_phase)
        self.wait(8.0)

        breath_patch.clear_updaters()
        breath_phase.clear_updaters()

    @staticmethod
    def _update_breath_patch(mob: VMobject, template: VMobject, phase: float):
        breath_ratio = 0.5 * (1 + np.sin(phase))
        height_scale = 1.0 + 0.06 * breath_ratio
        rise_distance = 0.02 * breath_ratio

        updated = template.copy()
        updated.stretch(height_scale, dim=1, about_point=template.get_bottom())
        updated.shift(UP * rise_distance)
        mob.become(updated)

    @staticmethod
    def _build_window() -> VGroup:
        frame = Square(
            side_length=2.1,
            stroke_color="#E5E7EB",
            stroke_width=4,
            fill_color="#1F4B6D",
            fill_opacity=1.0,
        )
        vertical = Line(frame.get_top(), frame.get_bottom(), color="#E5E7EB", stroke_width=4)
        horizontal = Line(frame.get_left(), frame.get_right(), color="#E5E7EB", stroke_width=4)
        moon = Arc(
            radius=0.28,
            start_angle=PI / 2,
            angle=TAU - 0.6,
            color="#FDE047",
            stroke_width=12,
        ).shift(RIGHT * 0.5 + UP * 0.5)
        stars = VGroup(
            Dot(LEFT * 0.65 + UP * 0.55, radius=0.035, color=WHITE),
            Dot(LEFT * 0.35 + UP * 0.25, radius=0.03, color=WHITE),
            Dot(RIGHT * 0.72 + DOWN * 0.08, radius=0.028, color=WHITE),
            Dot(RIGHT * 0.45 + DOWN * 0.5, radius=0.03, color=WHITE),
            Dot(LEFT * 0.55 + DOWN * 0.42, radius=0.025, color=WHITE),
        )
        return VGroup(frame, vertical, horizontal, moon, stars)

    @staticmethod
    def _build_crib() -> VGroup:
        frame = Rectangle(
            width=3.8,
            height=2.15,
            stroke_color="#D1D5DB",
            stroke_width=6,
            fill_opacity=0.0,
        )
        mattress = Rectangle(
            width=3.55,
            height=0.58,
            stroke_width=0,
            fill_color="#B7D98E",
            fill_opacity=1.0,
        ).align_to(frame, DOWN).shift(UP * 0.16)
        bars = VGroup()
        for i in range(12):
            x = -1.55 + i * 0.28
            bars.add(
                Line(
                    start=np.array([x, 0.85, 0]),
                    end=np.array([x, -0.58, 0]),
                    color="#D1D5DB",
                    stroke_width=4,
                )
            )
        base_line = Line(
            frame.get_left() + DOWN * 1.03,
            frame.get_right() + DOWN * 1.03,
            color="#9CA3AF",
            stroke_width=2,
        )
        return VGroup(frame, mattress, bars, base_line)

    @staticmethod
    def _build_mobile() -> VGroup:
        top_line = Line(UP * 0.8, ORIGIN, color="#6B7280", stroke_width=2)
        bar = Line(
            LEFT * 0.45,
            RIGHT * 0.45,
            color="#111827",
            stroke_width=2,
        ).shift(DOWN * 0.06)
        string_left = Line(
            bar.get_left(),
            bar.get_left() + DOWN * 0.32,
            color="#9CA3AF",
            stroke_width=2,
        )
        string_mid = Line(
            bar.get_center(),
            bar.get_center() + DOWN * 0.4,
            color="#9CA3AF",
            stroke_width=2,
        )
        string_right = Line(
            bar.get_right(),
            bar.get_right() + DOWN * 0.32,
            color="#9CA3AF",
            stroke_width=2,
        )
        star_left = Star(
            n=5,
            outer_radius=0.08,
            color="#7DD3FC",
            fill_opacity=1.0,
        ).move_to(string_left.get_end())
        moon = Arc(
            radius=0.085,
            start_angle=PI / 2,
            angle=TAU - 0.7,
            color="#FDE047",
            stroke_width=5,
        ).move_to(string_mid.get_end())
        star_right = Star(
            n=5,
            outer_radius=0.08,
            color="#7DD3FC",
            fill_opacity=1.0,
        ).move_to(string_right.get_end())
        return VGroup(
            top_line,
            bar,
            string_left,
            string_mid,
            string_right,
            star_left,
            moon,
            star_right,
        )

    @staticmethod
    def _build_baby() -> tuple[VGroup, VMobject]:
        blanket = RoundedRectangle(
            width=2.55,
            height=0.82,
            corner_radius=0.4,
            stroke_width=0,
            fill_color="#CBE7A6",
            fill_opacity=1.0,
        )
        breath_patch = Ellipse(
            width=2.15,
            height=0.24,
            stroke_width=0,
            fill_color="#A8CF75",
            fill_opacity=0.92,
        ).move_to(blanket.get_center() + UP * 0.02)

        head = Circle(
            radius=0.27,
            stroke_color="#8B5E3C",
            stroke_width=2,
            fill_color="#D69945",
            fill_opacity=1.0,
        ).move_to(blanket.get_left() + RIGHT * 0.52 + UP * 0.06)
        closed_eye_left = Arc(
            radius=0.05,
            start_angle=PI,
            angle=PI,
            color="#7C3E2A",
            stroke_width=2,
        ).move_to(head.get_center() + LEFT * 0.06 + UP * 0.02)
        closed_eye_right = Arc(
            radius=0.05,
            start_angle=PI,
            angle=PI,
            color="#7C3E2A",
            stroke_width=2,
        ).move_to(head.get_center() + RIGHT * 0.06 + UP * 0.02)
        mouth = Arc(
            radius=0.04,
            start_angle=200 * DEGREES,
            angle=140 * DEGREES,
            color="#7C3E2A",
            stroke_width=2,
        ).move_to(head.get_center() + DOWN * 0.06)

        baby = VGroup(blanket, breath_patch, head, closed_eye_left, closed_eye_right, mouth)
        return baby, breath_patch
