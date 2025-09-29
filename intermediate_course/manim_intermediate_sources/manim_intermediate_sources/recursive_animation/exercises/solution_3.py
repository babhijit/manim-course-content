from manim import *

BETA = 60 * DEGREES
ALPHA = PI/2 - BETA

class PSquare(Square):
    def get_ul_corner(self):
        return self.point_from_proportion(0.25)

    def get_ur_corner(self):
        return self.point_from_proportion(0)

    def get_angle(self):
        return angle_of_vector(
            self.get_ul_corner(),
            self.get_ur_corner(),
        )

class PythagorasAbstract:
    def get_square(self, direction, main_sq: PSquare, angle):
        sq = main_sq.copy()
        d = direction[0]
        corner = main_sq.get_ur_corner() if d > 0 else main_sq.get_ul_corner()
        sq.scale(
            np.sin(angle),
            about_point=corner
        )
        sq.rotate(
            - d * (PI - angle),
            about_point=corner
        )
        sq.rotate(d * PI/2)
        return sq

    def next_level(self, main_sq: PSquare, left_angle):
        return VGroup(
            self.get_square(LEFT, main_sq, left_angle),
            self.get_square(RIGHT, main_sq, PI/2 - left_angle),
        )

    def get_tree(self, grp, iterations=5, angle=60*DEGREES):
        if iterations == 0:
            return
        last_level = grp[-1]
        next_level = VGroup(*[
            sq
            for previous_squares in last_level
                for sq in self.next_level(previous_squares, angle)
        ])
        # Decrease stroke
        next_level.set_stroke(
            width=last_level.get_stroke_width() * 0.8
        )
        grp.add(next_level)
        self.get_tree(grp, iterations-1)


class EX3(Scene, PythagorasAbstract):
    # render with opengl using:
    # --renderer=opengl --write_to_movie
    def construct(self):
        sq = PSquare().scale(0.8).to_edge(DOWN)
        sq.shift(RIGHT)

        ITERATIONS = 10
        grp = VGroup(
            VGroup(sq)
        )
        self.get_tree(grp, ITERATIONS)
        grp.set_color_by_gradient(RED, YELLOW)
        self.add(grp[0])

        self.wait()
        for i in range(len(grp)-1):
            self.play(
                TransformFromCopy(grp[i], grp[i+1]),
                run_time=2
            )
            self.wait()


    