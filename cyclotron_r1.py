from manim import *
import numpy as np

class CyclotronChuanChiR1(Scene):
    def construct(self):
        # --- THIẾT LẬP BACKGROUND NGHỆ THUẬT ---
        self.camera.background_color = "#0a0e27"  # Nền xanh đậm sang trọng
        
        # --- MÀU SẮC CHỦ ĐẠO (NGHỆ THUẬT) ---
        ART_COLOR = GOLD  # Màu vàng kim loại sang trọng
        
        # --- HÀM HELPER (FALLBACK KHI KHÔNG CÓ LATEX) ---
        def make_fraction(num, den, color=ART_COLOR, scale=1.0):
            # num và den là các Mobject
            target_width = max(num.width, den.width) * 1.2
            div_line = Line(LEFT, RIGHT, color=color, stroke_width=2).scale_to_fit_width(target_width)
            return VGroup(num, div_line, den).arrange(DOWN, buff=0.1).scale(scale)

        def make_formula_text(text, color=ART_COLOR, font_size=32):
             # Sử dụng font Times New Roman như yêu cầu
             return Text(text, font="Times New Roman", slant=ITALIC, font_size=font_size, color=color)
        
        def add_glow(mobject, color=ART_COLOR, intensity=0.3):
            """Thêm hiệu ứng phát sáng cho đối tượng"""
            glow = mobject.copy()
            glow.set_stroke(color=color, width=8, opacity=intensity)
            return VGroup(glow, mobject)

        # --- CẤU HÌNH ---
        R_dee = 2.5 
        gap = 0.6   
        
        machine = VGroup()
        # Dee với màu gradient đẹp hơn
        dee_right = AnnularSector(
            inner_radius=0, outer_radius=R_dee, angle=PI, start_angle=-PI/2, 
            color="#1e3a8a", fill_opacity=0.4, stroke_color="#60a5fa", stroke_width=3
        ).shift(RIGHT * gap/2)
        dee_left = AnnularSector(
            inner_radius=0, outer_radius=R_dee, angle=PI, start_angle=PI/2, 
            color="#1e3a8a", fill_opacity=0.4, stroke_color="#60a5fa", stroke_width=3
        ).shift(LEFT * gap/2)
        machine.add(dee_right, dee_left)

        # Dots với hiệu ứng tinh tế hơn
        dots = VGroup()
        for x in np.arange(-2.2, 2.3, 0.4):
            for y in np.arange(-2.2, 2.3, 0.4):
                if x**2 + y**2 < R_dee**2 - 0.2 and abs(x) > gap/2 + 0.1:
                    dot = Dot(point=[x, y, 0], radius=0.03, color="#93c5fd")
                    dot.set_opacity(0.6)
                    dots.add(dot)
        machine.add(dots)

        # Electric field arrows với glow
        e_field_group = VGroup()
        for y in np.linspace(-1.2, 1.2, 7): 
            arrow = Arrow(
                start=RIGHT*gap/2 + UP*y, end=LEFT*gap/2 + UP*y, 
                color="#fbbf24", buff=0, stroke_width=4, 
                max_tip_length_to_length_ratio=0.2
            )
            e_field_group.add(arrow)
        machine.add(e_field_group)
        
        # Label máy với glow
        lbl = Text("Cyclotron", font_size=24, font="Times New Roman", color=ART_COLOR)
        lbl.next_to(machine, DOWN)
        
        # Proton với glow effect
        proton = Dot(color="#ef4444", radius=0.12)
        proton_glow = Circle(radius=0.18, color="#ef4444", fill_opacity=0, stroke_width=2, stroke_opacity=0.4)
        proton_glow.move_to(proton.get_center())
        proton_group = VGroup(proton_glow, proton)
        
        trace = TracedPath(proton.get_center, stroke_color="#fca5a5", stroke_width=3, stroke_opacity=0.8)
        
        self.add(machine, lbl, trace) 
        self.play(FadeIn(proton_group, scale=0.5), run_time=0.8)

        # --- TIÊU ĐỀ MỚI với hiệu ứng ---
        title_intro = Text("Hạt đi vào bên trong Dee lần đầu tiên", font="Times New Roman", font_size=32, color=ART_COLOR)
        title_intro.to_edge(UP, buff=0.5)
        self.play(Write(title_intro, run_time=1.5), rate_func=smooth)
        self.wait(0.5)

        # --- CHUYỂN ĐỘNG ---
        # Di chuyển vào khe hở với animation mượt hơn
        self.play(
            proton.animate.move_to(LEFT * gap/2),
            proton_glow.animate.move_to(LEFT * gap/2),
            run_time=0.4, rate_func=rush_into
        )
        
        # Quay nửa vòng lên trên
        velocity = 0.8
        current_radius = 0.5
        
        center_arc_global = proton.get_center() + UP * current_radius
        arc_left = Arc(radius=current_radius, angle=-PI, start_angle=-PI/2, arc_center=center_arc_global)
        
        self.play(
            MoveAlongPath(proton, arc_left),
            MoveAlongPath(proton_glow, arc_left),
            run_time=1.5, rate_func=smooth
        )
        
        # --- FREEZE & SHIFT ---
        frozen_trace = Arc(
            radius=current_radius, angle=-PI, start_angle=-PI/2, 
            arc_center=center_arc_global, color="#fca5a5", stroke_width=3, stroke_opacity=0.8
        )
        self.add(frozen_trace)
        self.remove(trace)
        self.play(FadeOut(title_intro, scale=0.8), run_time=0.6)
        
        full_group = VGroup(machine, lbl, proton_group, frozen_trace)
        
        self.play(full_group.animate.to_edge(LEFT, buff=0.5), run_time=1.2, rate_func=smooth)
        
        # --- VẼ R1 với hiệu ứng đẹp ---
        new_proton_pos = proton.get_center()
        new_arc_center = new_proton_pos + DOWN * current_radius
        leftmost_point = new_arc_center + LEFT * current_radius
        
        center_dot = Dot(new_arc_center, color=ART_COLOR, radius=0.08)
        center_glow = Circle(radius=0.12, color=ART_COLOR, fill_opacity=0, stroke_width=2, stroke_opacity=0.5)
        center_glow.move_to(new_arc_center)
        
        # Đường bán kính với glow
        line_R = Line(new_arc_center, leftmost_point, color="#ef4444", stroke_width=3)
        line_R_glow = Line(new_arc_center, leftmost_point, color="#ef4444", stroke_width=8, stroke_opacity=0.3)
        
        # Label R_1
        r_char = make_formula_text("R", color=ART_COLOR, font_size=36)
        one_char = make_formula_text("1", color=ART_COLOR, font_size=20).next_to(r_char, DR, buff=0.02).shift(UP*0.05)
        label_R1 = VGroup(r_char, one_char).next_to(frozen_trace, LEFT, buff=0.2)
        
        self.play(
            FadeIn(center_glow, center_dot, scale=0.5),
            Create(line_R_glow),
            Create(line_R),
            Write(label_R1),
            run_time=1.2,
            rate_func=smooth
        )
        
        # --- CÔNG THỨC với hiệu ứng fade-in mượt ---
        
        # 1. Tiêu đề
        t1 = Text("Tại quỹ đạo bán kính R:", font="Times New Roman", font_size=24, color=ART_COLOR)
        
        # 2. Phương trình cân bằng lực
        fl_text = make_formula_text("F", color=ART_COLOR).add(
            make_formula_text("L", color=ART_COLOR, font_size=20).next_to(
                make_formula_text("F", color=ART_COLOR), DR, buff=0
            )
        )
        fht_text = make_formula_text("F", color=ART_COLOR).add(
            make_formula_text("ht", color=ART_COLOR, font_size=20).next_to(
                make_formula_text("F", color=ART_COLOR), DR, buff=0
            )
        )
        
        eq_force = VGroup(
            fl_text,
            make_formula_text("=", color=ART_COLOR),
            fht_text
        ).arrange(RIGHT, buff=0.2)

        # 3. Phương trình chi tiết
        lhs = make_formula_text("|q|vB", color=ART_COLOR)
        
        mv_text = make_formula_text("mv", color=ART_COLOR)
        two_super = make_formula_text("2", color=ART_COLOR, font_size=20).next_to(mv_text, UR, buff=0.02).shift(DOWN*0.1)
        num_frac = VGroup(mv_text, two_super)
        den_frac = make_formula_text("R", color=ART_COLOR)
        rhs = make_fraction(num_frac, den_frac, color=ART_COLOR)
        
        eq_detail = VGroup(
            lhs,
            make_formula_text("=", color=ART_COLOR),
            rhs
        ).arrange(RIGHT, buff=0.2)
        
        # 4. Kết luận
        t2 = Text("Suy ra bán kính:", font="Times New Roman", font_size=24, color=ART_COLOR)
        
        r_lhs = make_formula_text("R", color=ART_COLOR, font_size=40)
        r_num = make_formula_text("mv", color=ART_COLOR, font_size=38)
        r_den = make_formula_text("|q|B", color=ART_COLOR, font_size=38)
        r_rhs = make_fraction(r_num, r_den, color=ART_COLOR, scale=1.1)
        
        eq_final = VGroup(
            r_lhs,
            make_formula_text("=", color=ART_COLOR, font_size=40),
            r_rhs
        ).arrange(RIGHT, buff=0.2)
        
        # Gom nhóm
        formula_group = VGroup(
            t1,
            eq_force,
            eq_detail,
            t2,
            eq_final
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        
        formula_group.next_to(full_group, RIGHT, buff=1.0).to_edge(UP, buff=1.5)
        
        # Animation với hiệu ứng fade mượt mà
        self.play(FadeIn(t1, shift=DOWN*0.2), run_time=0.8)
        self.wait(0.3)
        self.play(FadeIn(eq_force, shift=DOWN*0.2), run_time=0.8)
        self.wait(0.3)
        self.play(TransformFromCopy(eq_force, eq_detail), run_time=1.0, rate_func=smooth)
        self.wait(0.3)
        self.play(FadeIn(t2, shift=DOWN*0.2), run_time=0.8)
        self.play(FadeIn(eq_final, scale=0.95), run_time=1.0, rate_func=smooth)
        
        self.wait(3)
