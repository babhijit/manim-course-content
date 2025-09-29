from manim import *


class E1(Scene):
	def construct(self):
		# Title
		fx_tex = MathTex("f(x)=x^2").scale(2)\
			.to_corner(UR)

		# Create sliders
		slider_kwargs = {"include_numbers": True}
		x_slider  = NumberLine(x_range=[0,10,1],length=7,**slider_kwargs)
		fx_slider = NumberLine(x_range=[0,100,10],length=12,**slider_kwargs)

		sliders_grp = VGroup(x_slider,fx_slider)\
			.arrange(DOWN,buff=2,aligned_edge=LEFT)\
			.to_edge(LEFT)

		# Create marks
		x_mark = Triangle(fill_opacity=1)\
			.set(height=0.2)\
			.flip(RIGHT)\
			.next_to(x_slider.n2p(0),UP,buff=0.03)
		fx_mark = x_mark.copy()
		fx_mark.next_to(fx_slider.n2p(0),UP,buff=0.03)\
			.set_color(RED)

		# Create DecimalNumber
		x_dn  = DecimalNumber(0)\
			.next_to(x_mark,UP,buff=0.1)
		fx_dn = x_dn.copy()
		fx_dn.next_to(fx_mark,UP,buff=0.1)

		# Add updaters
		x_dn.add_updater(lambda mob: mob.next_to(x_mark,UP,buff=0.1))
		fx_dn.add_updater(lambda mob: 
										mob.next_to(fx_mark,UP,buff=0.1)
										   .set_value(x_dn.get_value()**2)
		)
		x_mark.add_updater(lambda mob: mob.next_to(x_slider.n2p(x_dn.get_value()),UP,buff=0.03))
		fx_mark.add_updater(lambda mob: mob.next_to(fx_slider.n2p(fx_dn.get_value()),UP,buff=0.03))


		self.add(
			fx_tex,
			sliders_grp,
			x_mark,fx_mark,
			x_dn,fx_dn
		)
		self.wait()
		self.play(
			ChangeDecimalToValue(x_dn,3),
			run_time=3
		)
		self.wait()
		self.play(
			ChangeDecimalToValue(x_dn,1),
			run_time=2
		)
		self.wait()
		self.play(
			ChangeDecimalToValue(x_dn,10),
			run_time=5
		)
		self.wait()

