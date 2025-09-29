from manim import *


class E4(Scene):
	def construct(self):
		init_points = [
			(-2,-2), # start
			(-2,2),  # handle 1
			(2,2),   # handle 2
			(2,-2)   # end
		]

		start = Dot([*init_points[0],0])
		handle1 = Dot([*init_points[1],0])
		handle2 = Dot([*init_points[2],0])
		end = Dot([*init_points[3],0])

		dots = [start,handle1,handle2,end]

		join_line = always_redraw(lambda: VMobject().set_points_as_corners(
			[d.get_center() for d in dots]
		))

		bezier_curve = always_redraw(
			# ParametricFunction is the same as
			# axes.plot_parametric_curve but
			# using the camera system as reference
			lambda: ParametricFunction(
					bezier(
						[d.get_center() for d in dots]
					),
					color=RED
				)
		)

		self.add(start,handle1,handle2,end,join_line,bezier_curve)
		self.wait()
		self.play(start.animate.shift(LEFT*2))
		self.wait()
		self.play(end.animate.shift(RIGHT*2))
		self.wait()
		self.play(
			start.animate.shift(UP*4),
			handle1.animate.shift(DOWN*4),
			run_time=3
		)
		self.wait()
		self.play(end.animate.shift(DL*1.5+LEFT))
		self.wait()
