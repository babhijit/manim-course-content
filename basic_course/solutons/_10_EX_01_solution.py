from manim import *

class MT1(Scene):
    def construct(self):
        text = Text("Hello world!").scale(3)
        from random import choice

        colors = [RED,TEAL,YELLOW,PURPLE,GREEN]
        for _ in range(6):
            text.generate_target()
            for t in text.target:
                t.set_color(choice(colors))
            self.play(
                MoveToTarget(text)
            )
            self.wait()