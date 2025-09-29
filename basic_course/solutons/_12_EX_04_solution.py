from manim import *

class TMatrix(Scene):
    def construct(self):
        matrix = np.array([
            [1,4,3],
            [3,5,2],
            [5,2,3]
        ])

        matrix_mob = Matrix(matrix).scale(0.8).to_edge(UP)
        transpose_matrix_mob = Matrix(matrix.transpose()).scale(0.8).to_edge(DOWN)

        self.add(matrix_mob,transpose_matrix_mob[1:])

        for row,col in zip(matrix_mob.get_rows(),transpose_matrix_mob.get_columns()):
            r = row.copy()
            row.fade(0.5)
            self.play(r.animate.move_to(ORIGIN),run_time=2)
            self.wait()
            self.play(r.animate.arrange(DOWN,buff=0.3))
            self.wait()
            self.play(ReplacementTransform(r,col))
            self.wait()