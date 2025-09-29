from manim import *


class E4(Scene):
    def construct(self):
        func = lambda x: 0.1 * (x - 2) * (x - 8) * (x - 5) + 3
        axes = Axes(
            axis_config={"include_numbers": True},
            x_range=[-1,10,1],
            y_range=[-1,6,1]
        )
        plot = axes.plot(func,x_range=[1,9,0.01],color=RED)

        init_dots = VGroup(*[
            Dot(axes.x_axis.n2p(x),color=YELLOW)
            for x in range(1,10)
        ])
        end_dots = VGroup(*[
            Dot(axes.i2gp(x,plot),color=RED)
            for x in range(1,10)
        ])
        arrows = VGroup(*[
            Arrow(i_d,e_d)
            for i_d,e_d in zip(init_dots,end_dots)
        ])

        self.add(axes,init_dots)
        self.wait()
        self.play(
            ReplacementTransform(init_dots,end_dots,run_time=4),
            *list(map(lambda m: GrowArrow(m,run_time=4.3),arrows)),
        )
        self.play(FadeOut(arrows))
        self.play(Create(plot,run_time=3))
        self.wait()
