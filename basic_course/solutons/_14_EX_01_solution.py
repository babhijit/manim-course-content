from manim import *

class E1(Scene):
    def construct(self):
        axes = Axes()
        x_min,x_max,x_res = axes.x_range
        y_min,y_max,y_res = axes.y_range

        h_lines = VGroup(*[
            DashedLine(
                axes.c2p(x_min,y),
                axes.c2p(x_max,y),
                stroke_opacity=0.5,
                stroke_width=1,
            )
            for y in np.arange(y_min,y_max+y_res,y_res)
        ])
        v_lines = VGroup(*[
            DashedLine(
                axes.c2p(x,y_min),
                axes.c2p(x,y_max),
                stroke_opacity=0.5,
                stroke_width=1,
            )
            for x in np.arange(x_min,x_max+x_res,x_res)
        ])

        self.add(axes,h_lines,v_lines)