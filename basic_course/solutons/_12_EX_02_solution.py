from manim import *

class NLine(Scene):
    def construct(self):
        up_nl = NumberLine(
            x_range=[-10,10,1],
            length=13,include_numbers=True,label_direction=UP,
        )
        down_nl = NumberLine(
            x_range=[-100,100,20],
            length=13,include_numbers=True,label_direction=DOWN,
        )
        gp = VGroup(up_nl,down_nl).arrange(DOWN,buff=3)
        func = lambda x: x**2
        dx = 0.5
        colors = [RED,YELLOW]
        x_numbers = np.arange(-10,10+dx,dx)
        fx_numbers = [func(x) for x in x_numbers]
        up_dots = VGroup(*[Dot(up_nl.n2p(x)).scale(0.7) for x in x_numbers])
        down_dots = VGroup(*[Dot(down_nl.n2p(x)).scale(0.7) for x in fx_numbers])
        lines = VGroup(*[
            Line(ds.get_center(),de.get_center(),stroke_width=2)
            for ds,de in zip(up_dots,down_dots)
        ])
        for mob in [up_dots,down_dots,lines]:
            mob.set_color_by_gradient(*colors)
        x_label = MathTex("x").scale(2).next_to(up_nl,UP)
        fx_label = MathTex("f(x)=x^2").scale(2).next_to(down_nl,DOWN)

        # self.add(gp,up_dots,down_dots,lines)
        self.play(
            Write(up_nl),Write(x_label)
        )
        self.play(*list(map(GrowFromCenter,up_dots)))
        self.wait()
        self.play(
            Write(down_nl),Write(fx_label)
        )
        self.wait()
        self.play(
            *list(map(Create,lines)),
            ReplacementTransform(up_dots.copy(),down_dots),
            run_time=5
        )
        self.wait()