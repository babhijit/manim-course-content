from manim import *

class MmodN(Scene):
    def construct(self):
        circle = Circle().set(height=config.frame_height)
        circle.scale(0.85)
        circle.to_edge(RIGHT,buff=1)
        self.play(Create(circle))
        for x,y in [(2,100),(3,60),(4,60),(5,70)]:
            self.show_lines(self.get_m_mod_n_objects(x,y,circle),x,y)
        self.play(FadeOut(circle))
        self.wait()
       
    def show_lines(self,obj,x,y):
        circle,lines = obj
        lines.set_stroke(width=1)
        label = MathTex(f"f({x},{y})").scale(2.5).to_edge(LEFT,buff=1)
        VGroup(circle,lines).to_edge(RIGHT,buff=1)
        self.play(
                Write(label),
                Write(lines)
            )
        self.wait()
        self.play(FadeOut(lines),Unwrite(label))
        self.wait()

    def get_m_mod_n_objects(self,x,y,circle):
        lines = VGroup()
        for i in range(y):
            start_point = circle.point_from_proportion((i%y)/y)
            end_point = circle.point_from_proportion(((i*x)%y)/y)
            line = Line(start_point,end_point).set_stroke(width=1)
            lines.add(line)
        return [circle,lines]

