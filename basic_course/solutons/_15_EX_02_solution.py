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


class E2(ThreeDScene):
	def construct(self):
		self.set_camera_orientation(phi=70*DEGREES,theta=-120*DEGREES)

		axes = ThreeDAxes(x_range=(-5, 5, 1), y_range=(-5, 5, 1), z_range=(-5, 5, 1))
		plane_surface = Surface(
		    lambda u, v: axes.c2p(u, v, 0),
		    resolution=(42, 42),
		    v_range=[-5, 5],
		    u_range=[-5, 5],
		)
		surface = Surface(
		    lambda u, v: axes.c2p(u, v, 2 * np.sin(u) * np.cos(v)),
		    resolution=(42, 42),
		    v_range=[-5, 5],
		    u_range=[-5, 5],
		)
		surface.fade(0.5)
		max_range = max(*[axes.c2p(*sq.get_center())[2] for sq in surface])

		for sq in [*surface,*plane_surface]:
			center = axes.c2p(*sq.get_center())[2]
			center_prop = (center + max_range)/2
			color = interpolate_color_range(PURE_BLUE,YELLOW,PURE_RED,center_prop)
			sq.set_color(color)


		self.add(axes)
		self.play(Write(plane_surface))
		self.wait()
		self.play(ReplacementTransform(plane_surface,surface))
		self.wait()