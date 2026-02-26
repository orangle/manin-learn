from manim import Scene, Text, Write


class HelloManim(Scene):
    def construct(self) -> None:
        text = Text("Hello, Manim!")
        self.play(Write(text))
        self.wait(1)
