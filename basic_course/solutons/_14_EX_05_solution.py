from manim import *


class E5(Scene):
    def construct(self):
        f = lambda x: x**2
        table = MathTable(
            [
                ["x","f(x)=x^2"],
                *[
                    [x,f(x)]
                    for x in range(6)
                ]
            ],
            include_outer_lines=True,
            h_buff=0.4,v_buff=0.4,line_config={"stroke_width":1}
        )
        table.scale(0.8)
        axes = Axes(
            x_range=[-1,6,1],
            y_range=[-1,26,1],
            x_length=5,
            y_length=11,
            axis_config={"include_numbers": True}
        )
        axes.set(height=config.frame_height-1)
        VGroup(table,axes).arrange(RIGHT,aligned_edge=UP)
        #                0    1    2
        y_tex = MathTex("y=","1","^2")\
            .next_to(table,DOWN)
        y_tex[1:].fade(1)
        _exp_2 = y_tex[-1].copy()
        y_tex_result_grp = VGroup(*[
            MathTex("y=",f"{f(x)}")\
                .align_to(y_tex,LEFT)
                .align_to(y_tex,DOWN)
            for x in range(6)
        ])
        # -------------------------
        cols = table.get_columns()
        cols[0].set_color(RED) # x col
        cols[1].set_color(BLUE) # fx col

        x_vals  = cols[0][1:]
        fx_vals = cols[1][1:]
        # table[0].remove(*x_vals) # remove x_vals  from table
        table[0].remove(*fx_vals) # remove fx_vals from table

        self.play(
            Write(table),
            Write(axes),
        )
        self.play(Write(y_tex))
        self.wait()
        for _x,_y,ytr in zip(x_vals,fx_vals,y_tex_result_grp):
            _x_copy = _x.copy()
            self.play(_x_copy.animate.match_height(y_tex[1]).move_to(y_tex[1]))
            _exp_2_copy = _exp_2.copy()
            _exp_2_copy.set_opacity(1)
            self.play(Write(_exp_2_copy))
            tmp_grp = VGroup(_x_copy,_exp_2_copy)
            _y_target = ytr[-1]
            self.play(
                ReplacementTransform(tmp_grp,_y_target)
            )
            self.wait()
            self.play(ReplacementTransform(_y_target,_y[0]))
            self.wait()
            # print(f"x: {_x.get_tex_string()}")
            dot = Dot(axes.c2p(float(_x.get_tex_string()),float(_y.get_tex_string())))
            lines = axes.get_lines_to_point(dot.get_center())
            self.play(
                ReplacementTransform(
                    VGroup(_x,_y).copy(),dot
                ),
                Create(lines)
            )
            self.wait()
        self.wait()

