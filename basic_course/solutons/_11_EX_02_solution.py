from manim import *

class Clock(Scene):
    def construct(self):
        circle = Circle(radius=2,color=WHITE)\
            .rotate(90*DEGREES)\
            .flip(UP) # Why this? Try to remove it
        # self.add(Dot(circle.get_start())) # see that the start point is the top
        minutes_ticks = VGroup(*[
            Line(
                circle.get_center(),
                circle.point_from_proportion(i/60)
            ).get_subcurve(0.89 if i%5==0 else 0.965,1)
            for i in range(60)
        ])

        hours = [12,*range(1,12)]

        hours_tex = VGroup(*[
            MathTex(h)
                .set(height=0.3)
                .move_to(
                Line(
                    circle.get_center(),
                    circle.point_from_proportion(i/12)
                ).point_from_proportion(0.8)
            )
            for h,i in zip(hours,range(12))
        ])
        # hours + minutes
        hour_tr = 2+30j

        hour_arrow = Arrow(
                circle.get_center(),
                circle.point_from_proportion(
                    ((hour_tr.real+hour_tr.imag/60)%12)/12
                ),
                buff=0,
                color=RED
            ).scale(0.7,about_point=circle.get_center())

        minute_arrow = Arrow(
                circle.get_center(),
                circle.point_from_proportion(
                    ((hour_tr.imag)%60)/60
                ),
                buff=0,
                color=BLUE
            ).scale(0.9,about_point=circle.get_center())

        self.add(circle, minutes_ticks, hour_arrow, minute_arrow, hours_tex)