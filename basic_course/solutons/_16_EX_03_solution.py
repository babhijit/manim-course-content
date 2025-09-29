from manim import *


class E3(Scene):
	def construct(self):
		func = lambda x: 0.1 * (x - 2) * (x - 8) * (x - 5) + 3
		axes = Axes(
			axis_config={"include_numbers": True},
			x_range=[-1,10,1],
			y_range=[-1,6,1]
		)
		plot = axes.plot(func,x_range=[0.8,9,0.01],color=RED)
		self.add(axes,plot)
		# Solution
		x_tr = ValueTracker(2)

		dot = always_redraw(
			lambda: Dot(
				axes.c2p(
					x_tr.get_value(),
					func(x_tr.get_value())
				),
				color=YELLOW
			)
		)
		lines = always_redraw(
			lambda: VGroup(
				axes.get_lines_to_point(dot.get_center())
			)
		)
		tangent = always_redraw(
			lambda: Line(LEFT,RIGHT,color=YELLOW)
				.set_angle(
					Line(
						# angle_of(p + dp)
						axes.c2p(x_tr.get_value()       ,func(x_tr.get_value())),
						axes.c2p(x_tr.get_value()+0.0001,func(x_tr.get_value()+0.0001)),
					).get_angle()
				)
				.move_to(dot.get_center())
		)

		self.add(dot,lines,tangent)
		self.play(
			x_tr.animate.set_value(8),
			run_time=8
		)
		self.wait()

