from manim import *
import numpy as np

class CyclotronLaTeX(Scene):
    def construct(self):
        # --- CẤU HÌNH ---
        R_dee = 2.5 
        gap = 0.6   
        
        # 1. SETUP MÁY
        machine = VGroup()
        dee_right = AnnularSector(inner_radius=0, outer_radius=R_dee, angle=PI, start_angle=-PI/2, color=BLUE_E, fill_opacity=0.3, stroke_color=WHITE, stroke_width=2).shift(RIGHT * gap/2)
        dee_left = AnnularSector(inner_radius=0, outer_radius=R_dee, angle=PI, start_angle=PI/2, color=BLUE_E, fill_opacity=0.3, stroke_color=WHITE, stroke_width=2).shift(LEFT * gap/2)
        machine.add(dee_right, dee_left)

        dots = VGroup()
        for x in np.arange(-2.2, 2.3, 0.4):
            for y in np.arange(-2.2, 2.3, 0.4):
                if x**2 + y**2 < R_dee**2 - 0.2 and abs(x) > gap/2 + 0.1:
                    dots.add(Dot(point=[x, y, 0], radius=0.04, color=WHITE))
        machine.add(dots)

        e_field_group = VGroup()
        for y in [-1.0, 0, 1.0]: 
            e_field_group.add(Arrow(start=RIGHT*gap/2 + UP*y, end=LEFT*gap/2 + UP*y, color=YELLOW, buff=0, stroke_width=3, max_tip_length_to_length_ratio=0.2))
        machine.add(e_field_group)
        
        lbl = Text("Cyclotron Simulator", font_size=24, font="Sans").next_to(machine, DOWN)
        
        proton = Dot(color=RED, radius=0.12)
        trace = TracedPath(proton.get_center, stroke_color=RED_A, stroke_width=2)
        
        self.add(machine, lbl, trace) 
        self.play(FadeIn(proton))

        # --- CHUYỂN ĐỘNG ---
        self.play(proton.animate.move_to(LEFT * gap/2), run_time=0.3, rate_func=rush_into)
        
        # Quay nửa vòng
        velocity = 0.8
        current_radius = 0.4
        
        center_arc_global = proton.get_center() + DOWN * current_radius
        arc_left = Arc(radius=current_radius, angle=PI, start_angle=PI/2, arc_center=center_arc_global)
        
        self.play(MoveAlongPath(proton, arc_left), run_time=1.0, rate_func=linear)
        
        # --- FREEZE & SHIFT ---
        
        frozen_trace = Arc(
            radius=current_radius, angle=PI, start_angle=PI/2, 
            arc_center=center_arc_global, color=RED_A, stroke_width=2
        )
        self.add(frozen_trace)
        self.remove(trace)
        
        full_group = VGroup(machine, lbl, proton, frozen_trace)
        
        self.play(full_group.animate.to_edge(LEFT, buff=0.5), run_time=1.0)
        
        # --- VẼ R1 ---
        new_proton_pos = proton.get_center()
        new_arc_center = new_proton_pos + UP * current_radius
        leftmost_point = new_arc_center + LEFT * current_radius
        
        center_dot = Dot(new_arc_center, color=GREEN, radius=0.06)
        line_R = Line(new_arc_center, leftmost_point, color=RED)
        
        # Label R1 MathTex
        label_R = MathTex(r"R_1", color=RED).next_to(line_R, LEFT, buff=0.1)
        
        self.play(FadeIn(center_dot), Create(line_R), Write(label_R))
        
        # --- CÔNG THỨC ---
        eq1 = MathTex(r"F = qvB", color=YELLOW, font_size=38)
        eq2 = MathTex(r"F = \frac{mv^2}{R}", color=WHITE, font_size=38)
        eq3 = MathTex(r"R = \frac{mv}{qB}", color=GREEN, font_size=38)
        
        txt1 = Text("Lực Lorentz:", font_size=20, color=YELLOW, font="Sans")
        txt2 = Text("Lực hướng tâm:", font_size=20, color=WHITE, font="Sans")
        txt3 = Text("Suy ra bán kính:", font_size=20, color=GREEN, font="Sans")
        
        formula_group = VGroup(
            txt1, eq1,
            txt2, eq2,
            txt3, eq3
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        
        formula_group.next_to(full_group, RIGHT, buff=1.5).to_edge(UP, buff=1.0)
        
        self.play(Write(formula_group[0]), Write(formula_group[1])) 
        self.wait(0.5)
        self.play(Write(formula_group[2]), Write(formula_group[3])) 
        self.wait(0.5)
        self.play(Write(formula_group[4]), Write(formula_group[5])) 
        
        box = SurroundingRectangle(eq3, color=GREEN, buff=0.15)
        self.play(Create(box))
        
        self.wait(2)
