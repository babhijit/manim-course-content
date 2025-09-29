from manim import *


class E2(Scene):
    def construct(self):
        A = 1
        B = 0
        C = 0

        equation = VGroup(
            MathTex(r"\cos(at)+{\cos(bt)\over 2}+{\sin(ct)\over 3}"),
            MathTex(r"\sin(at)+{\sin(bt)\over 2}+{\cos(ct)\over 3}")
        ).scale(0.9).arrange(DOWN,aligned_edge=LEFT)

        equation.to_corner(UR)

        brace = Brace(equation,LEFT)
        C_ = brace.get_tex("C")

        range_ = MathTex(r"t\in[0,2\pi]")
        range_.next_to(equation,DOWN).align_to(equation,RIGHT)

        values = VGroup(*[
            MathTex(f"{t}=",tex_to_color_map={f"{t}":color}).scale(1.3)
            for t,color in zip(["a","b","c"],[RED,BLUE,YELLOW])
        ])
        values.arrange(DOWN,aligned_edge=LEFT,buff=1.2)
        values.next_to(equation,DOWN,buff=1.4)
        values.align_to(equation,LEFT).shift(RIGHT*0.2)

        dn_kwargs = {"unit": r"^\circ"}
        D_A = DecimalNumber(A,**dn_kwargs)
        D_B = DecimalNumber(B,**dn_kwargs)
        D_C = DecimalNumber(C,**dn_kwargs)
        D_G = VGroup(D_A,D_B,D_C)
        for d,s in zip(D_G,values):
            d.next_to(s,aligned_edge=DOWN)

        axes = Axes(
        	x_range=[-2,2,1],
        	y_range=[-2,2,1],
        	x_length=4,
        	y_length=4
        )
        axes.shift(LEFT*3)

        pc = always_redraw(
        	lambda: self.get_param_func(
        		axes,
        		D_A.get_value(),
        		D_B.get_value(),
        		D_C.get_value()
        	)
        )

        self.wait(0.3)
        self.play(
        	Write(axes),
        	Create(pc),
            Write(equation),
            GrowFromCenter(brace),
            Write(C_),
            Write(range_)
        )
        self.wait(0.5)
        self.play(
            Write(values),
            Write(D_G),
        )
        self.wait(0.5)
        self.play(
            ChangeDecimalToValue(D_B,15),
            run_time=7,
            rate_func=linear,
        )
        self.wait(0.3)
        self.play(
            ChangeDecimalToValue(D_A,15),
            run_time=7,
            rate_func=linear,
        )
        self.wait(0.3)
        self.play(
            ChangeDecimalToValue(D_C,15),
            run_time=7,
            rate_func=linear,
        )
        self.wait(0.3)


    def get_param_func(self, axes, a, b, c):
        return axes.plot_parametric_curve(
            lambda t: np.array([
                np.cos(a * t) + np.cos(b * t) / 2 + np.sin(c * t) / 3,
                np.sin(a * t) + np.sin(b * t) / 2 + np.cos(c * t) / 3,
                0
            ]),
            t_range=[0,2*PI,0.007],
            color=RED
        )
