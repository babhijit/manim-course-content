from manim import *

# https://stackoverflow.com/a/51905057

from itertools import cycle

class EX2(MovingCameraScene):
    ITERATIONS = 18
    def construct(self):
        self.vector      = UP
        self.points_path = [ORIGIN]
        self.sub_points  = VGroup()
        camera_frame = self.camera.frame
        self.camera.cairo_line_width_multiple = 0.003
        default_clwm = self.camera.cairo_line_width_multiple
        def clwm_updater(mob):
            proportion = camera_frame.width / config.frame_width
            self.camera.cairo_line_width_multiple = proportion * default_clwm
        some_mob = Mobject()
        some_mob.add_updater(clwm_updater)
        some_mob.update() # <== execute update once
        self.add(some_mob)

        colors = cycle([RED, YELLOW, GREEN, BLUE, PURPLE])

        START = "fx"
        RULES = {'x':'x+yf+', 'y':'-fx-y', 'f':'f', '+':'+', '-':'-'}
        LEVEL = self.ITERATIONS

        sub_string = string = START

        for i in range(LEVEL):
            for character in sub_string:
                if character == '+':
                    self.right(90)
                elif character == '-':
                    self.left(90)
                elif character == 'f':
                    self.forward(1)

            color = next(colors)
            if i == 0:
                self.start_mob = VMobject(color=color).set_points_as_corners(self.points_path)
                camera_frame.set(height=self.start_mob.height*1.2)
                camera_frame.move_to(self.start_mob)
                self.play(Create(self.start_mob))
            else:
                end_mob   = VMobject(color=color).set_points_as_corners(self.points_path[self.len_points_path-1:])
                start_mob = self.start_mob.copy().set_color(color)
                next_mob  = VGroup(end_mob, start_mob)
                self.play(
                    Rotate(start_mob, PI/2, about_point=start_mob.get_end()),
                    camera_frame.animate
                                        .set(height=next_mob.height*1.2)
                                        .move_to(next_mob.get_center())
                )
                self.add_foreground_mobject(end_mob)
                self.start_mob.append_vectorized_mobject(end_mob)
            self.len_points_path = len(self.points_path)
            full_string = "".join(RULES[character] for character in string)
            sub_string = full_string[len(string):]  # only the new information
            string = full_string  # the complete string for the next generation

        self.wait()
    
    def left(self, angle):
        self.vector = rotate_vector(self.vector, angle * DEGREES)

    def right(self, angle):
        self.left(-angle)

    def forward(self, length):
        last_point = self.points_path[-1]
        self.points_path.append( last_point + self.vector * length )