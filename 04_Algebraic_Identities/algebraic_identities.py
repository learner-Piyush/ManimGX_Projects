"""Visualization of Algebraic Identities Using Squares and Cubes - ManimGX 60-Second Short.

Explaining all 8 fundamental algebraic identities using geometric 2D squares and 3D isometric cubes.
Resolution: 1080 x 1920 (9:16 vertical), 30 FPS, duration: exactly 60.0 seconds.
"""

import numpy as np
import manimgx as m

# Vertical canvas configuration
m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30
m.config.background_color = "#0B0F19"  # Dark navy / charcoal

# Color Palette
COLOR_BG = "#0B0F19"
COLOR_A = "#00E5FF"        # Variable a: Vibrant Cyan
COLOR_B = "#FACC15"        # Variable b: Bright Yellow
COLOR_C = "#C084FC"        # Variable c: Purple
COLOR_POS = "#4ADE80"      # Positive / assembled regions: Emerald Green
COLOR_NEG = "#EF4444"      # Subtracted / negative regions: Red
COLOR_OP = "#FB923C"       # Operations (+, -, x): Orange
COLOR_TEXT = "#F1F5F9"     # Crisp off-white text
COLOR_MUTED = "#94A3B8"    # Slate grey
COLOR_CARD = "#161E2E"     # Dark card fill
COLOR_BORDER = "#334155"   # Card border
COLOR_GOLD = "#FDE047"     # Accent gold

# -------------------------------------------------------------
# Isometric 3D Projection Helpers (Vector Graphics)
# -------------------------------------------------------------
def iso_project(x: float, y: float, z: float, origin=np.zeros(3), scale: float = 1.0) -> np.ndarray:
    """Project 3D coordinate (x,y,z) to 2D screen space using 30-degree isometric projection."""
    ux = np.array([np.cos(np.pi / 6), np.sin(np.pi / 6), 0.0]) * scale
    uy = np.array([-np.cos(np.pi / 6), np.sin(np.pi / 6), 0.0]) * scale
    uz = np.array([0.0, 1.0, 0.0]) * scale
    return origin + x * ux + y * uy + z * uz


def make_iso_cuboid(
    x: float,
    y: float,
    z: float,
    dx: float,
    dy: float,
    dz: float,
    color: str,
    stroke_color: str = "#FFFFFF",
    stroke_width: float = 1.5,
    origin=np.zeros(3),
    scale: float = 1.0,
    opacity: float = 0.90,
) -> m.VGroup:
    """Construct an isometric cuboid with 3 visible shaded faces (Top, Front-Left, Front-Right)."""
    p000 = iso_project(x, y, z, origin, scale)
    p100 = iso_project(x + dx, y, z, origin, scale)
    p110 = iso_project(x + dx, y + dy, z, origin, scale)
    p010 = iso_project(x, y + dy, z, origin, scale)

    p001 = iso_project(x, y, z + dz, origin, scale)
    p101 = iso_project(x + dx, y, z + dz, origin, scale)
    p111 = iso_project(x + dx, y + dy, z + dz, origin, scale)
    p011 = iso_project(x, y + dy, z + dz, origin, scale)

    base_c = m.ManimColor(color)
    c_top = m.interpolate_color(base_c, m.ManimColor("#FFFFFF"), 0.22)
    c_left = base_c
    c_right = m.interpolate_color(base_c, m.ManimColor("#000000"), 0.25)

    f_top = m.Polygon(
        p001, p101, p111, p011,
        fill_color=c_top,
        fill_opacity=opacity,
        stroke_color=stroke_color,
        stroke_width=stroke_width,
    )
    f_left = m.Polygon(
        p000, p010, p011, p001,
        fill_color=c_left,
        fill_opacity=opacity,
        stroke_color=stroke_color,
        stroke_width=stroke_width,
    )
    f_right = m.Polygon(
        p000, p100, p101, p001,
        fill_color=c_right,
        fill_opacity=opacity,
        stroke_color=stroke_color,
        stroke_width=stroke_width,
    )
    return m.VGroup(f_left, f_right, f_top)


class AlgebraicIdentities(m.Scene):
    """60-Second Short visualizing Algebraic Identities using Squares and Cubes."""

    def construct(self) -> None:
        # =====================================================
        # 1. Global UI Shell: Header, Step Badge, Subtitle Pill
        # =====================================================
        header_bg = m.RoundedRectangle(
            corner_radius=0.35,
            width=6.6,
            height=0.76,
            fill_color="#111827",
            fill_opacity=0.95,
            stroke_color=COLOR_A,
            stroke_width=2,
        ).move_to([0, 5.35, 0])
        header_text = m.Text(
            "ALGEBRAIC IDENTITIES",
            font_size=32,
            weight="BOLD",
            color=COLOR_TEXT,
        ).move_to(header_bg.get_center())
        header_group = m.VGroup(header_bg, header_text)

        step_bg = m.RoundedRectangle(
            corner_radius=0.24,
            width=5.2,
            height=0.72,
            fill_color=COLOR_CARD,
            fill_opacity=0.9,
            stroke_color="#F59E0B",
            stroke_width=1.5,
        ).move_to([0, 4.35, 0])
        step_label = m.Text(
            "SEE THE FORMULAS",
            font_size=28,
            weight="BOLD",
            color=COLOR_GOLD,
        ).move_to(step_bg.get_center())
        step_group = m.VGroup(step_bg, step_label)

        sub_bg = m.RoundedRectangle(
            corner_radius=0.28,
            width=6.8,
            height=1.15,
            fill_color="#0F172A",
            fill_opacity=0.95,
            stroke_color=COLOR_BORDER,
            stroke_width=1.5,
        ).move_to([0, -5.25, 0])
        sub_text = m.Text(
            "See the Math. Know the Formula.",
            font_size=29,
            color=COLOR_TEXT,
        ).move_to(sub_bg.get_center())
        sub_group = m.VGroup(sub_bg, sub_text)

        def update_sub(new_string: str, run_time: float = 0.4) -> None:
            nonlocal sub_text
            new_text_mobj = m.Text(
                new_string,
                font_size=29,
                color=COLOR_TEXT,
            ).move_to(sub_bg.get_center())
            self.play(m.ReplacementTransform(sub_text, new_text_mobj), run_time=run_time)
            sub_text = new_text_mobj

        def update_step(new_step_str: str, stroke_color: str = "#F59E0B", text_color: str = COLOR_GOLD, run_time: float = 0.4) -> None:
            nonlocal step_label, step_bg
            new_label = m.Text(
                new_step_str,
                font_size=28,
                weight="BOLD",
                color=text_color,
            ).move_to([0, 4.35, 0])
            new_w = min(7.2, max(4.6, new_label.width + 0.9))
            new_bg = m.RoundedRectangle(
                corner_radius=0.24,
                width=new_w,
                height=0.72,
                fill_color=COLOR_CARD,
                fill_opacity=0.9,
                stroke_color=stroke_color,
                stroke_width=1.5,
            ).move_to([0, 4.35, 0])
            self.play(
                m.ReplacementTransform(step_bg, new_bg),
                m.ReplacementTransform(step_label, new_label),
                run_time=run_time,
            )
            step_bg = new_bg
            step_label = new_label

        # =====================================================
        # SCENE 1: Introduction (0.00s - 3.00s)
        # =====================================================
        self.play(
            m.FadeIn(header_group, shift=m.DOWN * 0.3),
            m.FadeIn(step_group, shift=m.DOWN * 0.2),
            m.FadeIn(sub_group, shift=m.UP * 0.3),
            run_time=0.8,
        )

        # Intro Square & 3D Cube demo
        intro_sq = m.Square(side_length=1.6, fill_color=COLOR_A, fill_opacity=0.85, stroke_color="#FFFFFF", stroke_width=2).move_to([-1.5, 0.4, 0])
        intro_sq_label = m.Text("Square (Area)", font_size=24, color=COLOR_A).next_to(intro_sq, m.DOWN, buff=0.2)
        intro_cube = make_iso_cuboid(-0.8, -0.8, -0.8, 1.6, 1.6, 1.6, color=COLOR_B, stroke_color="#FFFFFF", stroke_width=1.8, origin=np.array([1.5, 0.4, 0]), scale=0.6)
        intro_cube_label = m.Text("Cube (Volume)", font_size=24, color=COLOR_B).next_to(intro_cube, m.DOWN, buff=0.25)
        intro_vis = m.VGroup(intro_sq, intro_sq_label, intro_cube, intro_cube_label)

        self.play(m.FadeIn(intro_vis, shift=m.UP * 0.2), run_time=1.0)
        self.play(m.Circumscribe(intro_vis, color=COLOR_GOLD, buff=0.2), run_time=0.8)
        self.wait(0.4)
        self.play(m.FadeOut(intro_vis), run_time=0.5)

        # =====================================================
        # SCENE 2: Square of a Sum (3.00s - 10.00s, 7.0s)
        # (a + b)^2 = a^2 + 2ab + b^2
        # =====================================================
        update_step("1. SQUARE OF A SUM", stroke_color=COLOR_A, text_color=COLOR_A, run_time=0.3)
        update_sub("(a + b)²: Area of 4 parts", run_time=0.3)

        eq_s2 = m.MathTex(r"(a + b)^2", r"=", r"a^2", r"+", r"2ab", r"+", r"b^2", font_size=50).move_to([0, 2.8, 0])
        eq_s2[0].set_color(COLOR_POS)
        eq_s2[2].set_color(COLOR_A)
        eq_s2[4].set_color(COLOR_POS)
        eq_s2[6].set_color(COLOR_B)

        self.play(m.Write(eq_s2), run_time=1.0)

        # 4 Geometric Regions of (a+b)^2: a=2.2, b=1.0
        sa, sb = 2.2, 1.0
        sq_center = np.array([0.0, -0.4, 0.0])
        bottom_left = sq_center - np.array([(sa + sb) / 2, (sa + sb) / 2, 0])

        r_a2 = m.Rectangle(width=sa, height=sa, fill_color=COLOR_A, fill_opacity=0.85, stroke_color="#FFFFFF", stroke_width=2)
        r_a2.move_to(bottom_left + np.array([sa / 2, sa / 2, 0]))
        lbl_a2 = m.MathTex("a^2", font_size=38, color="#0B0F19").move_to(r_a2.get_center())

        r_ab1 = m.Rectangle(width=sb, height=sa, fill_color=COLOR_POS, fill_opacity=0.85, stroke_color="#FFFFFF", stroke_width=2)
        r_ab1.move_to(bottom_left + np.array([sa + sb / 2, sa / 2, 0]))
        lbl_ab1 = m.MathTex("ab", font_size=40, color="#0B0F19").move_to(r_ab1.get_center())

        r_ab2 = m.Rectangle(width=sa, height=sb, fill_color=COLOR_POS, fill_opacity=0.85, stroke_color="#FFFFFF", stroke_width=2)
        r_ab2.move_to(bottom_left + np.array([sa / 2, sa + sb / 2, 0]))
        lbl_ab2 = m.MathTex("ab", font_size=40, color="#0B0F19").move_to(r_ab2.get_center())

        r_b2 = m.Rectangle(width=sb, height=sb, fill_color=COLOR_B, fill_opacity=0.85, stroke_color="#FFFFFF", stroke_width=2)
        r_b2.move_to(bottom_left + np.array([sa + sb / 2, sa + sb / 2, 0]))
        lbl_b2 = m.MathTex("b^2", font_size=34, color="#0B0F19").move_to(r_b2.get_center())

        geom_s2 = m.VGroup(r_a2, lbl_a2, r_ab1, lbl_ab1, r_ab2, lbl_ab2, r_b2, lbl_b2)

        lbl_w = m.Text("Side = a + b", font_size=26, color=COLOR_TEXT).next_to(geom_s2, m.DOWN, buff=0.25)

        self.play(m.FadeIn(geom_s2, shift=m.UP * 0.3), m.FadeIn(lbl_w), run_time=1.3)

        update_sub("Sum of parts: a² + 2ab + b²", run_time=0.4)
        self.play(m.Indicate(r_a2, scale_factor=1.05, color=COLOR_A), run_time=0.8)
        self.play(
            m.Indicate(r_ab1, scale_factor=1.05, color=COLOR_POS),
            m.Indicate(r_ab2, scale_factor=1.05, color=COLOR_POS),
            run_time=0.9,
        )
        self.play(m.Indicate(r_b2, scale_factor=1.08, color=COLOR_B), run_time=0.8)
        self.wait(0.7)
        self.play(m.FadeOut(m.VGroup(eq_s2, geom_s2, lbl_w)), run_time=0.5)

        # =====================================================
        # SCENE 3: Square of a Difference (10.00s - 16.50s, 6.5s)
        # (a - b)^2 = a^2 - 2ab + b^2
        # =====================================================
        update_step("2. SQUARE OF DIFFERENCE", stroke_color=COLOR_OP, text_color=COLOR_OP, run_time=0.3)
        update_sub("From a², subtract two ab strips", run_time=0.3)

        eq_s3 = m.MathTex(r"(a - b)^2", r"=", r"a^2", r"-", r"2ab", r"+", r"b^2", font_size=50).move_to([0, 2.8, 0])
        eq_s3[0].set_color(COLOR_POS)
        eq_s3[2].set_color(COLOR_A)
        eq_s3[4].set_color(COLOR_NEG)
        eq_s3[6].set_color(COLOR_B)

        self.play(m.Write(eq_s3), run_time=0.9)

        # Base square of side a = 3.2
        a_side = 3.2
        b_cut = 1.0
        diff_side = a_side - b_cut  # 2.2
        c_orig = np.array([0.0, -0.4, 0.0])
        bl_orig = c_orig - np.array([a_side / 2, a_side / 2, 0])

        sq_amb = m.Rectangle(width=diff_side, height=diff_side, fill_color=COLOR_POS, fill_opacity=0.9, stroke_color="#FFFFFF", stroke_width=2)
        sq_amb.move_to(bl_orig + np.array([diff_side / 2, diff_side / 2, 0]))
        lbl_amb = m.MathTex(r"(a-b)^2", font_size=34, color="#0B0F19").move_to(sq_amb.get_center())

        strip_top = m.Rectangle(width=a_side, height=b_cut, fill_color=COLOR_NEG, fill_opacity=0.65, stroke_color=COLOR_NEG, stroke_width=2)
        strip_top.move_to(bl_orig + np.array([a_side / 2, diff_side + b_cut / 2, 0]))
        lbl_st = m.MathTex("-ab", font_size=40, color="#FFFFFF").move_to(strip_top.get_center())

        strip_rt = m.Rectangle(width=b_cut, height=a_side, fill_color=COLOR_NEG, fill_opacity=0.65, stroke_color=COLOR_NEG, stroke_width=2)
        strip_rt.move_to(bl_orig + np.array([diff_side + b_cut / 2, a_side / 2, 0]))

        corner_b2 = m.Rectangle(width=b_cut, height=b_cut, fill_color=COLOR_B, fill_opacity=0.95, stroke_color="#FFFFFF", stroke_width=2.5)
        corner_b2.move_to(bl_orig + np.array([diff_side + b_cut / 2, diff_side + b_cut / 2, 0]))
        lbl_cb2 = m.MathTex("+b^2", font_size=30, color="#0B0F19").move_to(corner_b2.get_center())

        geom_s3 = m.VGroup(sq_amb, lbl_amb, strip_top, lbl_st, strip_rt, corner_b2, lbl_cb2)

        self.play(m.FadeIn(geom_s3, shift=m.UP * 0.2), run_time=1.1)

        update_sub("Corner b² subtracted twice: +b²", run_time=0.4)
        self.play(m.Indicate(corner_b2, scale_factor=1.2, color=COLOR_B), run_time=0.9)
        self.play(m.Circumscribe(sq_amb, color=COLOR_POS, buff=0.15), run_time=0.9)
        self.wait(0.7)
        self.play(m.FadeOut(m.VGroup(eq_s3, geom_s3)), run_time=0.5)

        # =====================================================
        # SCENE 4: Difference of Two Squares (16.50s - 23.00s, 6.5s)
        # a^2 - b^2 = (a - b)(a + b)
        # =====================================================
        update_step("3. DIFFERENCE OF SQUARES", stroke_color=COLOR_A, text_color=COLOR_A, run_time=0.3)
        update_sub("Remove b²: leaves L-shaped area", run_time=0.3)

        eq_s4 = m.MathTex(r"a^2", r"-", r"b^2", r"=", r"(a - b)(a + b)", font_size=50).move_to([0, 2.8, 0])
        eq_s4[0].set_color(COLOR_A)
        eq_s4[2].set_color(COLOR_B)
        eq_s4[4].set_color(COLOR_POS)

        self.play(m.Write(eq_s4), run_time=0.9)

        p1 = m.Rectangle(width=2.0, height=3.0, fill_color=COLOR_A, fill_opacity=0.85, stroke_color="#FFFFFF", stroke_width=2)
        p1.move_to([-0.5, -0.3, 0])
        lbl_p1 = m.MathTex("a-b", font_size=38, color="#FFFFFF").move_to([-0.5, -0.3, 0])

        p2 = m.Rectangle(width=1.0, height=2.0, fill_color=COLOR_POS, fill_opacity=0.85, stroke_color="#FFFFFF", stroke_width=2)
        p2.move_to([1.0, -0.8, 0])
        lbl_p2 = m.MathTex("b", font_size=40, color="#FFFFFF").move_to([1.0, -0.8, 0])

        rem_b2 = m.Square(side_length=1.0, stroke_color=COLOR_NEG, stroke_width=2, stroke_opacity=0.8, fill_color=COLOR_NEG, fill_opacity=0.25)
        rem_b2.move_to([1.0, 0.7, 0])
        lbl_rem = m.MathTex("-b^2", font_size=38, color=COLOR_NEG).next_to(rem_b2, m.RIGHT, buff=0.15)

        s4_init = m.VGroup(p1, lbl_p1, p2, lbl_p2, rem_b2, lbl_rem)
        self.play(m.FadeIn(s4_init, shift=m.UP * 0.2), run_time=1.1)

        update_sub("Forms rectangle (a-b) × (a+b)", run_time=0.4)
        rect_total = m.Rectangle(width=4.0, height=2.0, fill_color=COLOR_CARD, fill_opacity=0.9, stroke_color=COLOR_POS, stroke_width=2.5).move_to([0, -0.4, 0])
        lbl_width = m.MathTex("a + b", font_size=36, color=COLOR_POS).next_to(rect_total, m.UP, buff=0.15)
        lbl_height = m.MathTex("a - b", font_size=38, color=COLOR_POS).next_to(rect_total, m.LEFT, buff=0.2)
        lbl_area = m.MathTex(r"\text{Area} = (a-b)(a+b)", font_size=32, color=COLOR_TEXT).move_to(rect_total.get_center())
        rect_group = m.VGroup(rect_total, lbl_width, lbl_height, lbl_area)

        self.play(
            m.FadeOut(rem_b2),
            m.FadeOut(lbl_rem),
            m.ReplacementTransform(m.VGroup(p1, lbl_p1, p2, lbl_p2), rect_group),
            run_time=1.4,
        )
        self.play(m.Circumscribe(rect_total, color=COLOR_POS, buff=0.15), run_time=0.9)
        self.wait(0.7)
        self.play(m.FadeOut(m.VGroup(eq_s4, rect_group)), run_time=0.5)

        # =====================================================
        # SCENE 5: Cube of a Sum (23.00s - 31.00s, 8.0s)
        # (a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3
        # =====================================================
        update_step("4. CUBE OF A SUM", stroke_color=COLOR_A, text_color=COLOR_A, run_time=0.3)
        update_sub("(a + b)³: Volume of 8 parts", run_time=0.3)

        eq_s5 = m.MathTex(r"(a+b)^3", r"=", r"a^3", r"+", r"3a^2b", r"+", r"3ab^2", r"+", r"b^3", font_size=42).move_to([0, 3.0, 0])
        eq_s5[0].set_color(COLOR_POS)
        eq_s5[2].set_color(COLOR_A)
        eq_s5[4].set_color(COLOR_POS)
        eq_s5[6].set_color(COLOR_GOLD)
        eq_s5[8].set_color(COLOR_B)

        self.play(m.Write(eq_s5), run_time=1.0)

        # Lowered cube origin to avoid overlapping top formula
        cube_origin = np.array([0.0, -1.2, 0.0])
        ca, cb = 1.3, 0.65

        # 8 blocks assembled
        b_a3 = make_iso_cuboid(0, 0, 0, ca, ca, ca, color=COLOR_A, origin=cube_origin, scale=0.80)
        b_a2b_1 = make_iso_cuboid(ca, 0, 0, cb, ca, ca, color=COLOR_POS, origin=cube_origin, scale=0.80)
        b_a2b_2 = make_iso_cuboid(0, ca, 0, ca, cb, ca, color=COLOR_POS, origin=cube_origin, scale=0.80)
        b_a2b_3 = make_iso_cuboid(0, 0, ca, ca, ca, cb, color=COLOR_POS, origin=cube_origin, scale=0.80)
        b_ab2_1 = make_iso_cuboid(ca, ca, 0, cb, cb, ca, color=COLOR_GOLD, origin=cube_origin, scale=0.80)
        b_ab2_2 = make_iso_cuboid(ca, 0, ca, cb, ca, cb, color=COLOR_GOLD, origin=cube_origin, scale=0.80)
        b_ab2_3 = make_iso_cuboid(0, ca, ca, ca, cb, cb, color=COLOR_GOLD, origin=cube_origin, scale=0.80)
        b_b3 = make_iso_cuboid(ca, ca, ca, cb, cb, cb, color=COLOR_B, origin=cube_origin, scale=0.80)

        cube_8 = m.VGroup(b_ab2_1, b_a2b_2, b_a2b_1, b_b3, b_ab2_3, b_ab2_2, b_a2b_3, b_a3)

        leg_bg = m.RoundedRectangle(corner_radius=0.15, width=6.6, height=0.75, fill_color=COLOR_CARD, fill_opacity=0.9, stroke_color=COLOR_BORDER, stroke_width=1.5).move_to([0, -3.3, 0])
        leg_txt = m.MathTex(r"1\cdot a^3 + 3\cdot a^2b + 3\cdot ab^2 + 1\cdot b^3 = 8\text{ blocks}", font_size=28, color=COLOR_TEXT).move_to(leg_bg.get_center())
        legend_s5 = m.VGroup(leg_bg, leg_txt)

        self.play(m.FadeIn(cube_8, shift=m.UP * 0.3), m.FadeIn(legend_s5), run_time=1.5)

        update_sub("Total: a³ + 3a²b + 3ab² + b³", run_time=0.4)
        self.play(m.Indicate(b_a3, scale_factor=1.05, color=COLOR_A), run_time=0.9)
        self.play(
            m.Indicate(b_a2b_1, scale_factor=1.05, color=COLOR_POS),
            m.Indicate(b_a2b_3, scale_factor=1.05, color=COLOR_POS),
            run_time=0.9,
        )
        self.play(m.Indicate(b_b3, scale_factor=1.1, color=COLOR_B), run_time=0.8)
        self.wait(0.9)
        self.play(m.FadeOut(m.VGroup(eq_s5, cube_8, legend_s5)), run_time=0.5)

        # =====================================================
        # SCENE 6: Cube of a Difference (31.00s - 37.50s, 6.5s)
        # (a - b)^3 = a^3 - 3a^2b + 3ab^2 - b^3
        # =====================================================
        update_step("5. CUBE OF A DIFFERENCE", stroke_color=COLOR_OP, text_color=COLOR_OP, run_time=0.3)
        update_sub("(a - b)³: Volume decomposition", run_time=0.3)

        eq_s6 = m.MathTex(r"(a - b)^3", r"=", r"a^3", r"-", r"3a^2b", r"+", r"3ab^2", r"-", r"b^3", font_size=42).move_to([0, 2.9, 0])
        eq_s6[0].set_color(COLOR_POS)
        eq_s6[2].set_color(COLOR_A)
        eq_s6[4].set_color(COLOR_NEG)
        eq_s6[6].set_color(COLOR_GOLD)
        eq_s6[8].set_color(COLOR_NEG)

        self.play(m.Write(eq_s6), run_time=1.0)

        origin_s6 = np.array([0.0, -0.9, 0.0])
        cube_amb3 = make_iso_cuboid(0, 0, 0, 1.4, 1.4, 1.4, color=COLOR_POS, stroke_color="#FFFFFF", stroke_width=2, origin=origin_s6, scale=0.85)
        slab_red1 = make_iso_cuboid(1.4, 0, 0, 0.6, 1.4, 1.4, color=COLOR_NEG, stroke_color=COLOR_NEG, stroke_width=1.5, origin=origin_s6, scale=0.85, opacity=0.45)
        slab_red2 = make_iso_cuboid(0, 0, 1.4, 1.4, 1.4, 0.6, color=COLOR_NEG, stroke_color=COLOR_NEG, stroke_width=1.5, origin=origin_s6, scale=0.85, opacity=0.45)

        vis_s6 = m.VGroup(slab_red1, slab_red2, cube_amb3)

        s6_card_bg = m.RoundedRectangle(corner_radius=0.15, width=6.6, height=0.76, fill_color=COLOR_CARD, fill_opacity=0.9, stroke_color=COLOR_BORDER, stroke_width=1.5).move_to([0, -3.1, 0])
        s6_card_t = m.MathTex(r"- 3a^2b \text{ slabs} \quad + 3ab^2 \text{ rods} \quad - b^3", font_size=28, color=COLOR_TEXT).move_to(s6_card_bg.get_center())
        s6_card = m.VGroup(s6_card_bg, s6_card_t)

        self.play(m.FadeIn(vis_s6, shift=m.UP * 0.2), m.FadeIn(s6_card), run_time=1.3)

        update_sub("Signed terms yield (a - b)³!", run_time=0.4)
        self.play(m.Indicate(cube_amb3, scale_factor=1.06, color=COLOR_POS), run_time=1.0)
        self.play(m.Circumscribe(eq_s6[0], color=COLOR_POS, buff=0.15), run_time=0.8)
        self.wait(0.7)
        self.play(m.FadeOut(m.VGroup(eq_s6, vis_s6, s6_card)), run_time=0.5)

        # =====================================================
        # SCENE 7A: Sum of Cubes (37.50s - 43.00s, 5.5s)
        # a^3 + b^3 = (a + b)(a^2 - ab + b^2)
        # =====================================================
        update_step("6. SUM OF CUBES", stroke_color=COLOR_A, text_color=COLOR_A, run_time=0.3)
        update_sub("Two cubes: a³ and b³", run_time=0.3)

        eq_s7a = m.MathTex(r"a^3", r"+", r"b^3", r"=", r"(a + b)(a^2 - ab + b^2)", font_size=42).move_to([0, 2.85, 0])
        eq_s7a[0].set_color(COLOR_A)
        eq_s7a[2].set_color(COLOR_B)
        eq_s7a[4].set_color(COLOR_POS)

        self.play(m.Write(eq_s7a), run_time=0.9)

        c_a3 = make_iso_cuboid(-0.8, -0.8, -0.8, 1.6, 1.6, 1.6, color=COLOR_A, stroke_color="#FFFFFF", stroke_width=1.8, origin=np.array([-1.5, -0.4, 0]), scale=0.7)
        lbl_ca3 = m.MathTex("a^3", font_size=36, color=COLOR_A).next_to(c_a3, m.DOWN, buff=0.2)

        c_b3 = make_iso_cuboid(-0.5, -0.5, -0.5, 1.0, 1.0, 1.0, color=COLOR_B, stroke_color="#FFFFFF", stroke_width=1.8, origin=np.array([1.5, -0.4, 0]), scale=0.7)
        lbl_cb3 = m.MathTex("b^3", font_size=36, color=COLOR_B).next_to(c_b3, m.DOWN, buff=0.2)

        vis_7a = m.VGroup(c_a3, lbl_ca3, c_b3, lbl_cb3)

        f_card_bg = m.RoundedRectangle(corner_radius=0.15, width=6.6, height=0.75, fill_color=COLOR_CARD, fill_opacity=0.9, stroke_color=COLOR_POS, stroke_width=1.5).move_to([0, -2.8, 0])
        f_card_t = m.MathTex(r"\text{Factors: } (a+b) \times (a^2 - ab + b^2)", font_size=28, color=COLOR_TEXT).move_to(f_card_bg.get_center())
        card_7a = m.VGroup(f_card_bg, f_card_t)

        self.play(m.FadeIn(vis_7a, shift=m.UP * 0.2), m.FadeIn(card_7a), run_time=1.1)

        update_sub("Factors: (a+b)(a² - ab + b²)", run_time=0.4)
        self.play(m.Indicate(c_a3, scale_factor=1.05, color=COLOR_A), m.Indicate(c_b3, scale_factor=1.08, color=COLOR_B), run_time=0.9)
        self.wait(0.6)
        self.play(m.FadeOut(m.VGroup(eq_s7a, vis_7a, card_7a)), run_time=0.4)

        # =====================================================
        # SCENE 7B: Difference of Cubes (43.00s - 49.00s, 6.0s)
        # a^3 - b^3 = (a - b)(a^2 + ab + b^2)
        # =====================================================
        update_step("7. DIFFERENCE OF CUBES", stroke_color=COLOR_OP, text_color=COLOR_OP, run_time=0.3)
        update_sub("a³ − b³ splits into 3 slabs", run_time=0.3)

        eq_s7b = m.MathTex(r"a^3", r"-", r"b^3", r"=", r"(a - b)(a^2 + ab + b^2)", font_size=42).move_to([0, 2.85, 0])
        eq_s7b[0].set_color(COLOR_A)
        eq_s7b[2].set_color(COLOR_B)
        eq_s7b[4].set_color(COLOR_POS)

        self.play(m.Write(eq_s7b), run_time=0.9)

        s7b_origin = np.array([0.0, -0.6, 0.0])
        slab1 = make_iso_cuboid(0, 0, 0, 0.6, 1.4, 1.4, color=COLOR_A, stroke_color="#FFFFFF", stroke_width=1.5, origin=s7b_origin, scale=0.9)
        slab2 = make_iso_cuboid(0.6, 0, 0, 0.6, 1.4, 0.7, color=COLOR_POS, stroke_color="#FFFFFF", stroke_width=1.5, origin=s7b_origin, scale=0.9)
        slab3 = make_iso_cuboid(0.6, 0.7, 0, 0.6, 0.7, 0.7, color=COLOR_GOLD, stroke_color="#FFFFFF", stroke_width=1.5, origin=s7b_origin, scale=0.9)

        vis_7b = m.VGroup(slab1, slab2, slab3)

        slab_card_bg = m.RoundedRectangle(corner_radius=0.15, width=6.6, height=0.76, fill_color=COLOR_CARD, fill_opacity=0.9, stroke_color=COLOR_BORDER, stroke_width=1.5).move_to([0, -2.9, 0])
        slab_card_t = m.MathTex(r"(a-b)[a^2 + ab + b^2] = 3\text{ geometric slabs}", font_size=28, color=COLOR_TEXT).move_to(slab_card_bg.get_center())
        card_7b = m.VGroup(slab_card_bg, slab_card_t)

        self.play(m.FadeIn(vis_7b, shift=m.UP * 0.2), m.FadeIn(card_7b), run_time=1.2)

        update_sub("Common thickness: (a - b)", run_time=0.4)
        self.play(m.Indicate(vis_7b, scale_factor=1.04, color=COLOR_POS), run_time=0.9)
        self.wait(0.7)
        self.play(m.FadeOut(m.VGroup(eq_s7b, vis_7b, card_7b)), run_time=0.4)

        # =====================================================
        # SCENE 8: The Three-Variable Identity (49.00s - 56.50s, 7.5s)
        # a^3 + b^3 + c^3 - 3abc = (a+b+c)(a^2+b^2+c^2-ab-bc-ca)
        # =====================================================
        update_step("8. THREE VARIABLES", stroke_color=COLOR_C, text_color=COLOR_C, run_time=0.3)
        update_sub("Three cubes minus 3abc", run_time=0.3)

        eq_s8 = m.MathTex(r"a^3 + b^3 + c^3 - 3abc", font_size=40).move_to([0, 3.1, 0])
        eq_s8[0][:2].set_color(COLOR_A)
        eq_s8[0][3:5].set_color(COLOR_B)
        eq_s8[0][6:8].set_color(COLOR_C)
        eq_s8[0][8:].set_color(COLOR_OP)

        eq_s8_fact = m.MathTex(r"= (a+b+c)(a^2+b^2+c^2 - ab - bc - ca)", font_size=32, color=COLOR_POS).move_to([0, 2.3, 0])

        self.play(m.Write(eq_s8), run_time=0.9)
        self.play(m.FadeIn(eq_s8_fact, shift=m.DOWN * 0.15), run_time=0.8)

        # 3 Cubes: a^3 (cyan), b^3 (yellow), c^3 (purple)
        cb_a = make_iso_cuboid(-0.6, -0.6, -0.6, 1.2, 1.2, 1.2, color=COLOR_A, stroke_color="#FFFFFF", stroke_width=1.5, origin=np.array([-2.2, 0.2, 0]), scale=0.6)
        lbl_a = m.MathTex("a^3", font_size=32, color=COLOR_A).next_to(cb_a, m.DOWN, buff=0.15)

        cb_b = make_iso_cuboid(-0.5, -0.5, -0.5, 1.0, 1.0, 1.0, color=COLOR_B, stroke_color="#FFFFFF", stroke_width=1.5, origin=np.array([0.0, 0.2, 0]), scale=0.6)
        lbl_b = m.MathTex("b^3", font_size=32, color=COLOR_B).next_to(cb_b, m.DOWN, buff=0.15)

        cb_c = make_iso_cuboid(-0.4, -0.4, -0.4, 0.8, 0.8, 0.8, color=COLOR_C, stroke_color="#FFFFFF", stroke_width=1.5, origin=np.array([2.2, 0.2, 0]), scale=0.6)
        lbl_c = m.MathTex("c^3", font_size=32, color=COLOR_C).next_to(cb_c, m.DOWN, buff=0.15)

        vis_3cubes = m.VGroup(cb_a, lbl_a, cb_b, lbl_b, cb_c, lbl_c)
        self.play(m.FadeIn(vis_3cubes, shift=m.UP * 0.2), run_time=1.0)

        spec_card_bg = m.RoundedRectangle(
            corner_radius=0.20,
            width=6.6,
            height=1.2,
            fill_color="#1E293B",
            fill_opacity=0.95,
            stroke_color=COLOR_GOLD,
            stroke_width=2,
        ).move_to([0, -2.5, 0])
        spec_t1 = m.Text("GOLDEN SPECIAL CASE:", font_size=28, weight="BOLD", color=COLOR_GOLD)
        spec_t2 = m.MathTex(r"\text{If } a + b + c = 0 \implies a^3 + b^3 + c^3 = 3abc", font_size=30, color=COLOR_TEXT)
        spec_group_text = m.VGroup(spec_t1, spec_t2).arrange(m.DOWN, buff=0.12).move_to(spec_card_bg.get_center())
        spec_badge = m.VGroup(spec_card_bg, spec_group_text)

        update_sub("If a + b + c = 0 → sum = 3abc!", run_time=0.4)
        self.play(m.FadeIn(spec_badge, shift=m.UP * 0.2), run_time=1.0)
        self.play(m.Indicate(spec_t2, scale_factor=1.1, color=COLOR_GOLD), run_time=0.9)
        self.wait(1.5)
        self.play(m.FadeOut(m.VGroup(eq_s8, eq_s8_fact, vis_3cubes, spec_badge)), run_time=0.5)

        # =====================================================
        # SCENE 9: Outro (56.50s - 60.00s, 3.5s)
        # =====================================================
        update_step("REMEMBER THE SHAPES", stroke_color=COLOR_GOLD, text_color=COLOR_GOLD, run_time=0.3)
        update_sub("Understand Shape, Master Math!", run_time=0.3)

        outro_title = m.Text(
            "MATHEMATICS IS VISUAL!",
            font_size=36,
            weight="BOLD",
            color=COLOR_TEXT,
        ).move_to([0, 1.5, 0])

        outro_sub1 = m.Text(
            "Squares represent 2D Area.",
            font_size=26,
            color=COLOR_A,
        )
        outro_sub2 = m.Text(
            "Cubes represent 3D Volume.",
            font_size=26,
            color=COLOR_B,
        )
        outro_sub3 = m.Text(
            "Formulas are geometric truths!",
            font_size=26,
            weight="BOLD",
            color=COLOR_POS,
        )
        outro_lines = m.VGroup(outro_sub1, outro_sub2, outro_sub3).arrange(m.DOWN, buff=0.25).move_to([0, -0.4, 0])

        cta_bg = m.RoundedRectangle(
            corner_radius=0.22,
            width=6.6,
            height=1.2,
            fill_color=COLOR_CARD,
            fill_opacity=0.95,
            stroke_color=COLOR_GOLD,
            stroke_width=2,
        ).move_to([0, -2.6, 0])
        cta_t1 = m.Text("Like & Save for Revision! 📐", font_size=26, weight="BOLD", color=COLOR_GOLD)
        cta_t2 = m.Text("Follow for visual math explanations", font_size=24, color=COLOR_TEXT)
        cta_text = m.VGroup(cta_t1, cta_t2).arrange(m.DOWN, buff=0.12).move_to(cta_bg.get_center())
        cta_card = m.VGroup(cta_bg, cta_text)

        self.play(m.FadeIn(outro_title, shift=m.DOWN * 0.2), run_time=0.6)
        self.play(m.FadeIn(outro_lines, shift=m.UP * 0.2), run_time=0.8)
        self.play(m.FadeIn(cta_card, shift=m.UP * 0.2), run_time=0.6)
        self.play(m.Circumscribe(outro_title, color=COLOR_GOLD, buff=0.2), run_time=0.6)
        self.wait(2.4)
