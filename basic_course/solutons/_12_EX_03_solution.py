from manim import *


class FTable(Scene):
    def construct(self):
        f = lambda x: x**2
        table = MathTable(
            [
                ["x","f(x)=x^2"],
                *[
                    [x,f(x)]
                    for x in range(8)
                ]
            ],
            include_outer_lines=True,
            h_buff=0.4,v_buff=0.4,line_config={"stroke_width":1}
        )
        table.scale(0.8)
        cols = table.get_columns()
        cols[0].set_color(RED) # x col
        cols[1].set_color(BLUE) # fx col

        x_vals  = cols[0][1:]
        fx_vals = cols[1][1:]
        # table[0].remove(*x_vals) # remove x_vals  from table
        table[0].remove(*fx_vals) # remove fx_vals from table

        self.play(Write(table))
        self.wait()
        self.play(
            LaggedStartMap(
                lambda x: ReplacementTransform(x[0].copy(),x[1]),
                zip(x_vals,fx_vals),
                run_time=6
            )
        )
        self.wait()