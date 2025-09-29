from manim import *

def interpolate_color_range(*colors):
    alpha = colors[-1]
    colors = colors[:-1]
    partition = len(colors)
    dx = 1 / (partition-1)
    colors_steps = [
        (colors[i],colors[i+1])
        for i in range(partition-1)
    ]
    alpha_steps = [
        (dx * i, dx * (i+1))
        for i in range(partition-1)
    ]
    i_count = 0
    for c_s,a_s in zip(colors_steps,alpha_steps):
        if a_s[0] <= alpha <= a_s[1]:
            d_alpha = alpha - dx * i_count
            c_alpha = d_alpha / dx
            return interpolate_color(c_s[0], c_s[1], c_alpha)
        i_count += 1

class E6(Scene):
    def construct(self):
        func = lambda x: 0.1 * (x - 2) * (x - 8) * (x - 5) + 3
        axes = Axes(
            axis_config={"include_numbers": True},
            x_range=[-1,10,1],
            y_range=[-1,6,1]
        )
        plot = axes.plot(func,x_range=[0.8,9,0.01],color=RED)

        color_gradient = [BLUE,YELLOW,RED]
        line_color = Line(
            axes.y_axis.n2p(-1),
            axes.y_axis.n2p(6),
            stroke_width=15
        )
        line_color.set_color(color=color_gradient)
        line_color.set_sheen_direction(UP)

        Y_MIN, Y_MAX, Y_STEP = axes.y_range
        Y_MIN = axes.y_axis.n2p(Y_MIN)[1]
        Y_MAX = axes.y_axis.n2p(Y_MAX)[1]
        DY = Y_MAX - Y_MIN

        plot_pieces = DashedVMobject(plot,num_dashes=200,dashed_ratio=1.05)
        for p in plot_pieces:
            y_coord = p.get_center()[1]
            alpha = (y_coord - Y_MIN) / DY
            c = interpolate_color_range(*color_gradient, alpha)
            p.set_color(c)

        self.add(axes,plot_pieces,line_color)