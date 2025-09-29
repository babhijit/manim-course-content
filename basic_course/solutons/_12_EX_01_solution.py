from manim import *

CODE_STR = """\
class Example(Scene):
    def construct(self):
        t = Circle(radius=3,color=RED)
        t.shift(UP)

        self.play(
            DrawBorderThenFill(t, run_time=3, rate_func=there_and_back)
        )
        self.wait()"""


class CodeScene(Scene):
    remark_line_props = {
        "fill_opacity": 0.2,
        "stroke_opacity": 0,
        "stroke_width": 0,
        "color": YELLOW
    }
    def construct(self):
        code_kwargs = {"code": CODE_STR, "font": "Monospace", "language": "python", "style": "monokai"}
        code = Code(**code_kwargs,background="window",tab_width=4)
        code.width = config.frame_width-1

        self.add(code)
        rmk = self.create_remark_rectangle(code,1)
        self.play(FadeIn(rmk))
        self.wait()
        self.transform_remark_rectangle(rmk,code,3,2)
        self.wait()
        self.transform_remark_rectangle(rmk,code,6,3)
        self.wait()

    def create_remark_rectangle(self,
                                code, start,
                                nl=1, buff=0.1,
                                left_buff=0.1,
                                end=None,
                                rect_kwargs=None,
                                include_numbers=True,
                                code_index=2):
        if rect_kwargs != None:
            tmp_kw = self.remark_line_props.copy()
            for k in rect_kwargs:
                tmp_kw[k] = rect_kwargs[k]
            rect_kwargs = tmp_kw
        else:
            rect_kwargs = self.remark_line_props.copy()
        back = code[0]
        letters = code[code_index]
        if include_numbers:
            left_coords = code[1].get_left()
        else:
            left_coords = letters.get_left()
        start -= 1
        end_index = start + nl if end == None else end + 1
        letters_grp = letters[start:end_index]
        rect = Rectangle(
            width=abs(back.get_right()-left_coords)[0]+left_buff,
            height=code[1][start:end_index].height+buff,
            **rect_kwargs,
        )
        rect.move_to(letters_grp.get_center())\
            .align_to(left_coords,LEFT)\
            .align_to(code[1][start:end_index],UP)\
            .shift(left_buff*LEFT+UP*buff/2)
        return rect

    def transform_remark_rectangle(self,
                                   rmk,
                                   code,
                                   start,nl=1,
                                   rect_kwargs=None,
                                   added_anims=[],
                                   anim_kwargs={"run_time":1.3},
                                   **kwargs
                                  ):
        new_rect = self.create_remark_rectangle(code,start,nl,**kwargs)
        new_rect.match_style(rmk)
        if rect_kwargs != None:
            new_rect.set_style(**rect_kwargs)
        self.play(
            Transform(rmk,new_rect),
            *added_anims,
            **anim_kwargs,
        )