from manim import *

class Polyline(VMobject):
    def __init__(self, *points, **kwargs):
        super().__init__(**kwargs)
        self.set_points_as_corners(points)

    def get_vertices(self):
        return [*self.get_start_anchors(),self.get_end()]

class EX4(Scene):
    def construct(self):
        self.directions = [ UL, DL, DR, UR ]
        sq = self.get_out_squares()
        self.play(Create(sq))
        self.wait()
        for _ in range(7):
            self.play(Transform(sq[-1], self.get_next_step(sq)[-1]))
            self.wait()

    def get_out_squares(self):
        square = Square(side_length=config.frame_height)
        sq = square.copy().scale(0.5)
        grp = VGroup(*[sq.copy().align_to(square,v) for _,v in zip(range(4),self.directions)])
        grp.fade(1)
        path = Polyline(*[s.get_center() for s in grp],color=RED)
        grp.add(path)
        return grp

    def get_next_step(self, sq, scale=0.5):
        squares = [sq.copy() for _ in range(4)]
        S_UL, S_DL, S_DR, S_UR = [
            s.scale(scale).align_to(sq,v)
                for s,v in zip(squares,self.directions)
        ]
        S_UL.flip().rotate(PI/2)
        S_UR.flip().rotate(-PI/2)
        paths = VGroup(*[p[-1] for p in squares])
        vertices = [v.get_vertices() for v in paths]
        all_vertices = [
            v
                for sub in vertices
                for v in sub
        ]
        path = Polyline(*all_vertices,color=RED)
        recs = VGroup(*[
            sq
                for submob in squares
                for sq in submob[:-1]
                ])
        recs.add(path)
        return recs