from manim import *

class E2(Scene):
    def construct(self):
        func = lambda x: 0.1 * (x - 2) * (x - 8) * (x - 5) + 3
        axes = Axes(
            axis_config={"include_numbers": True},
            x_range=[-1,10,1],
            y_range=[-1,6,1]
        )
        plot = axes.plot(func,x_range=[0.8,9,0.01],color=RED)

        x_val = 2
        dot_at_x = Dot(axes.i2gp(x_val,plot))
        dx = 0.0001
        dx_vector = axes.i2gp(x_val+dx,plot) - axes.i2gp(x_val,plot)
        dx_vector_angle = angle_of_vector(dx_vector)

        pending = Line(LEFT,RIGHT)\
            .set_angle(dx_vector_angle)\
            .move_to(dot_at_x)

        self.add(axes,plot,dot_at_x,pending)