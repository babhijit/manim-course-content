from manim import *

class Slices(Scene):
    def construct(self):
        circle = Circle().scale(3)

        from colour import Color
        def HSL(hue,saturation=1,lightness=0.5):
            return Color(hsl=(hue,saturation,lightness))

        def get_slice(circle,prop,color):
            c = circle.get_subcurve(prop,prop+1)
            slice = VMobject(fill_opacity=1,stroke_width=0)
            slice.append_vectorized_mobject(
                Line(circle.get_center(),c.get_start())
            )
            slice.append_vectorized_mobject(c)
            slice.append_vectorized_mobject(
                Line(c.get_end(), circle.get_center())
            )
            slice.set_color(color)
            return slice
        partitions = 300
        colors = [HSL(i/partitions) for i in range(partitions)]

        slices = VGroup(*[
            get_slice(circle, prop/partitions, color)
            for prop,color in zip(range(partitions),colors)
        ])

        self.add(slices)