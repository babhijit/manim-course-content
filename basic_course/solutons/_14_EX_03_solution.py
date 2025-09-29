from manim import *

class E3(Scene):
    def construct(self):
        axes = Axes(
            x_range=(-1, 12, 1),
            y_range=(-1, 3, 1),
            x_length=12,
            y_length=7,
        )
        func = axes.plot(lambda x: 0.7*np.sqrt(x),x_range=[0,12,0.05])

        rects = VGroup(*[
                axes.get_riemann_rectangles(
                func,
                x_range=[1,11],
                dx=dx,
                input_sample_type="left",
                stroke_width=dx if dx > 0.1 else 0.8,
            )
                .set_color_by_gradient(PURPLE,ORANGE)
                .set_stroke(color=BLACK if dx > 0.1 else None)
            for dx in [1/(i) for i in range(1,15)]
        ])

        r = rects[0]

        self.add(axes,func,r)

        for rect in rects[1:]:
            self.play(
                Transform(r,rect)
            )
            self.wait(0.3)
        self.wait()