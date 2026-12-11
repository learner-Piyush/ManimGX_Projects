"""Algebraic Identities — Part 1: Understanding Formulas Through Squares.

A 60-second vertical educational mathematics short explaining three foundational
algebraic identities through rigorous 2D geometric area proofs:
  1. Square of a Sum:        (a + b)^2 = a^2 + 2ab + b^2
  2. Square of a Difference: (a - b)^2 = a^2 - 2ab + b^2  (Inclusion-Exclusion)
  3. Difference of Squares:  a^2 - b^2 = (a - b)(a + b)   (Cut & Rearrange)

Target Format: 1080 x 1920 (9:16 Vertical), 30 FPS, Duration: ~60.0 seconds.
"""

import numpy as np
import manimgx as m

# ---------------------------------------------------------------------------
# Vertical Canvas & Frame Configuration
# ---------------------------------------------------------------------------
m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30
m.config.background_color = "#0B0F19"

# ---------------------------------------------------------------------------
# Design System Color Palette
# ---------------------------------------------------------------------------
COLOR_BG = "#0B0F19"       # Deep dark navy background
COLOR_A = "#00E5FF"        # Cyan for variable a and a^2
COLOR_B = "#FACC15"        # Yellow for variable b and b^2
COLOR_POS = "#4ADE80"      # Green for positive / target regions
COLOR_NEG = "#EF4444"      # Red for subtracted regions
COLOR_OP = "#FB923C"       # Orange for mathematical operators
COLOR_TEXT = "#F1F5F9"     # Crisp white for readable text
COLOR_PURPLE = "#C084FC"   # Secondary purple accent
COLOR_MUTED = "#94A3B8"    # Slate grey for muted labels
COLOR_CARD = "#161E2E"     # Dark card surface
COLOR_BORDER = "#334155"   # Subtle card border
COLOR_DARK_INK = "#0B0F19" # High-contrast dark text on bright regions


# ---------------------------------------------------------------------------
# Modular Geometric & Educational Helper Functions
# ---------------------------------------------------------------------------
def make_glow_rect(
    width: float,
    height: float,
    center: np.ndarray,
    fill_color: str,
    stroke_color: str = "#FFFFFF",
    fill_opacity: float = 0.85,
    stroke_width: float = 2.5,
    glow: bool = True,
) -> m.VGroup:
    """Create a sharp geometric rectangle with an optional subtle outer glow."""
    core = m.Rectangle(
        width=width,
        height=height,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=stroke_width,
    ).move_to(center)
    if not glow:
        return m.VGroup(core)
    halo = m.Rectangle(
        width=width + 0.07,
        height=height + 0.07,
        fill_opacity=0.0,
        stroke_color=fill_color,
        stroke_width=6.0,
        stroke_opacity=0.22,
    ).move_to(center)
    return m.VGroup(halo, core)


def make_square_region(
    width: float,
    height: float,
    center: np.ndarray,
    fill_color: str,
    label_tex: str,
    label_color: str = COLOR_DARK_INK,
    font_size: int = 44,
    fill_opacity: float = 0.88,
    stroke_color: str = "#FFFFFF",
) -> tuple[m.VGroup, m.Rectangle, m.MathTex]:
    """Create a labeled area region (square or rectangle) centered at `center`."""
    rect_group = make_glow_rect(
        width=width,
        height=height,
        center=center,
        fill_color=fill_color,
        stroke_color=stroke_color,
        fill_opacity=fill_opacity,
        stroke_width=2.2,
        glow=False,
    )
    rect = rect_group[0]
    label = m.MathTex(label_tex, font_size=font_size, color=label_color).move_to(center)
    return m.VGroup(rect, label), rect, label


def make_dimension_brace(
    p1: np.ndarray,
    p2: np.ndarray,
    direction: np.ndarray,
    label_tex: str,
    color: str = COLOR_TEXT,
    buff: float = 0.08,
    font_size: int | None = None,
) -> m.VGroup:
    """Attach a geometric brace between p1 and p2 with a clear dimension label."""
    if font_size is None:
        # Standalone lowercase 'a' lacks ascenders, so use larger font for crisp readability
        font_size = 58 if label_tex.strip() == "a" else 48
    brace = m.BraceBetweenPoints(p1, p2, direction=direction, color=color, buff=buff)
    label = m.MathTex(label_tex, font_size=font_size, color=color)
    label.next_to(brace, direction, buff=0.14)
    return m.VGroup(brace, label)


def make_card(
    width: float,
    height: float,
    center: np.ndarray,
    stroke_color: str = COLOR_BORDER,
    fill_color: str = COLOR_CARD,
    corner_radius: float = 0.22,
) -> m.RoundedRectangle:
    """Create a clean rounded dark container card for derivations and formulas."""
    return m.RoundedRectangle(
        corner_radius=corner_radius,
        width=width,
        height=height,
        fill_color=fill_color,
        fill_opacity=0.94,
        stroke_color=stroke_color,
        stroke_width=2.0,
    ).move_to(center)


def make_two_line_text(
    line1: str,
    line2: str | None = None,
    font_size: int = 31,
    color: str = COLOR_TEXT,
    center: np.ndarray = np.array([0.0, -5.50, 0.0]),
) -> m.VGroup:
    """Create crisp 1- or 2-line subtitle text safely sized for mobile screens."""
    t1 = m.Text(line1, font_size=font_size, color=color)
    if not line2:
        return m.VGroup(t1).move_to(center)
    t2 = m.Text(line2, font_size=font_size, color=color)
    return m.VGroup(t1, t2).arrange(m.DOWN, buff=0.12).move_to(center)


def build_colored_tex(parts: list[tuple[str, str]], font_size: int = 50) -> m.MathTex:
    """Build a MathTex expression from (tex_fragment, color_hex) pairs."""
    tex_strings = [p[0] for p in parts]
    expr = m.MathTex(*tex_strings, font_size=font_size)
    for idx, (_, col) in enumerate(parts):
        expr[idx].set_color(col)
    return expr


# ---------------------------------------------------------------------------
# Main Educational Animation Scene
# ---------------------------------------------------------------------------
class AlgebraicIdentitiesPart1(m.Scene):
    """Part 1: Visualizing Square Identities with Step-by-Step Area Proofs."""

    def construct(self) -> None:
        # ===================================================================
        # Global UI Shell: Header, Section Badge, Bottom Subtitle Pill
        # ===================================================================
        header_bg = make_card(
            width=6.9,
            height=0.98,
            center=np.array([0.0, 5.85, 0.0]),
            stroke_color=COLOR_A,
            fill_color="#111827",
            corner_radius=0.30,
        )
        header_l1 = m.Text(
            "ALGEBRAIC IDENTITIES",
            font_size=31,
            weight="BOLD",
            color=COLOR_TEXT,
        )
        header_l2 = m.Text(
            "PART 1 • SQUARES",
            font_size=28,
            weight="BOLD",
            color=COLOR_A,
        )
        header_text = m.VGroup(header_l1, header_l2).arrange(m.DOWN, buff=0.06).move_to(header_bg.get_center())
        header_group = m.VGroup(header_bg, header_text)

        step_bg = make_card(
            width=7.3,
            height=0.68,
            center=np.array([0.0, 4.82, 0.0]),
            stroke_color=COLOR_PURPLE,
            fill_color=COLOR_CARD,
            corner_radius=0.24,
        )
        step_label = m.Text(
            "INTRODUCTION",
            font_size=30,
            weight="BOLD",
            color=COLOR_PURPLE,
        ).move_to(step_bg.get_center())
        step_group = m.VGroup(step_bg, step_label)

        sub_bg = make_card(
            width=7.1,
            height=1.42,
            center=np.array([0.0, -5.50, 0.0]),
            stroke_color=COLOR_BORDER,
            fill_color="#0F172A",
            corner_radius=0.28,
        )
        sub_text = make_two_line_text(
            "Formulas aren't just symbols —",
            "let's see why they work!",
            center=sub_bg.get_center(),
        )
        sub_group = m.VGroup(sub_bg, sub_text)

        def set_subtitle(line1: str, line2: str | None = None, run_time: float = 0.35) -> None:
            nonlocal sub_text
            new_sub = make_two_line_text(line1, line2, center=sub_bg.get_center())
            self.play(
                m.FadeOut(sub_text, shift=m.UP * 0.08),
                m.FadeIn(new_sub, shift=m.UP * 0.08),
                run_time=run_time,
            )
            sub_text = new_sub

        def set_step(title: str, color: str, run_time: float = 0.35) -> None:
            nonlocal step_label
            new_label = m.Text(
                title,
                font_size=30,
                weight="BOLD",
                color=color,
            ).move_to(step_bg.get_center())
            self.play(
                step_bg.animate.set_stroke(color=color),
                m.FadeOut(step_label, shift=m.DOWN * 0.06),
                m.FadeIn(new_label, shift=m.DOWN * 0.06),
                run_time=run_time,
            )
            step_label = new_label

        # ===================================================================
        # SCENE 1: Introduction (0.00s - 5.00s, 5.0s)
        # ===================================================================
        intro_title = m.Text(
            "Understanding Formulas",
            font_size=36,
            weight="BOLD",
            color=COLOR_TEXT,
        ).move_to([0.0, 3.65, 0.0])
        intro_sub = m.Text(
            "Through Squares",
            font_size=34,
            weight="BOLD",
            color=COLOR_B,
        ).move_to([0.0, 3.05, 0.0])

        sq_center_s1 = np.array([0.0, 0.65, 0.0])
        s1_outer = make_glow_rect(
            width=3.3,
            height=3.3,
            center=sq_center_s1,
            fill_color=COLOR_CARD,
            stroke_color=COLOR_A,
            fill_opacity=0.65,
            stroke_width=3.0,
            glow=True,
        )

        # Gradually divide the empty square into 4 smaller regions
        div_v = m.DashedLine(
            sq_center_s1 + np.array([0.55, -1.65, 0]),
            sq_center_s1 + np.array([0.55, 1.65, 0]),
            color=COLOR_B,
            stroke_width=3.0,
        )
        div_h = m.DashedLine(
            sq_center_s1 + np.array([-1.65, -0.55, 0]),
            sq_center_s1 + np.array([1.65, -0.55, 0]),
            color=COLOR_B,
            stroke_width=3.0,
        )

        q1 = m.Rectangle(width=2.20, height=2.20, fill_color=COLOR_A, fill_opacity=0.35, stroke_width=0).move_to(sq_center_s1 + np.array([-0.55, 0.55, 0]))
        q2 = m.Rectangle(width=1.10, height=2.20, fill_color=COLOR_POS, fill_opacity=0.35, stroke_width=0).move_to(sq_center_s1 + np.array([1.10, 0.55, 0]))
        q3 = m.Rectangle(width=2.20, height=1.10, fill_color=COLOR_POS, fill_opacity=0.35, stroke_width=0).move_to(sq_center_s1 + np.array([-0.55, -1.10, 0]))
        q4 = m.Rectangle(width=1.10, height=1.10, fill_color=COLOR_B, fill_opacity=0.35, stroke_width=0).move_to(sq_center_s1 + np.array([1.10, -1.10, 0]))

        s1_caption = m.Text(
            "3 Square Identities • Visualized",
            font_size=32,
            weight="BOLD",
            color=COLOR_B,
        ).move_to([0.0, -2.05, 0.0])

        self.play(
            m.FadeIn(header_group, shift=m.DOWN * 0.25),
            m.FadeIn(step_bg, shift=m.DOWN * 0.2),
            m.FadeIn(step_label, shift=m.DOWN * 0.2),
            m.FadeIn(sub_bg, shift=m.UP * 0.25),
            m.FadeIn(sub_text, shift=m.UP * 0.25),
            m.Write(intro_title),
            m.FadeIn(intro_sub, shift=m.UP * 0.15),
            run_time=0.9,
        )
        self.play(m.Create(s1_outer), run_time=0.8)
        self.play(
            m.Create(div_v),
            m.Create(div_h),
            m.FadeIn(m.VGroup(q1, q2, q3, q4)),
            run_time=1.0,
        )
        set_subtitle("Let's discover 3 square identities", "step by step using areas!", run_time=0.35)
        self.play(m.FadeIn(s1_caption, shift=m.UP * 0.2), run_time=0.6)
        self.wait(0.85)
        self.play(
            m.FadeOut(m.VGroup(intro_title, intro_sub, s1_outer, div_v, div_h, q1, q2, q3, q4, s1_caption)),
            run_time=0.5,
        )

        # ===================================================================
        # SCENE 2: Square of a Sum (5.00s - 25.00s, 20.0s)
        # (a + b)^2 = a^2 + 2ab + b^2
        # ===================================================================
        set_step("1. SQUARE OF A SUM", COLOR_A, run_time=0.35)
        set_subtitle("Build a large square", "with side length (a + b)", run_time=0.35)

        eq_s2_top = build_colored_tex(
            [("(", COLOR_TEXT), ("a", COLOR_A), ("+", COLOR_OP), ("b", COLOR_B), (")^2", COLOR_TEXT), ("=", COLOR_TEXT), ("?", COLOR_PURPLE)],
            font_size=52,
        ).move_to([0.0, 3.95, 0.0])

        # Square dimensions: a = 2.2, b = 1.1 -> total side = 3.3
        a2_len, b2_len = 2.2, 1.1
        tot2 = a2_len + b2_len  # 3.3
        sq2_center = np.array([0.35, 0.65, 0.0])
        tl2 = sq2_center + np.array([-tot2 / 2, tot2 / 2, 0.0])
        tr2 = sq2_center + np.array([tot2 / 2, tot2 / 2, 0.0])
        bl2 = sq2_center + np.array([-tot2 / 2, -tot2 / 2, 0.0])
        br2 = sq2_center + np.array([tot2 / 2, -tot2 / 2, 0.0])

        outer_sq2 = make_glow_rect(
            width=tot2,
            height=tot2,
            center=sq2_center,
            fill_color=COLOR_CARD,
            stroke_color=COLOR_TEXT,
            fill_opacity=0.85,
            stroke_width=2.5,
            glow=True,
        )

        brace_top_tot = make_dimension_brace(tl2, tr2, m.UP, "a + b", COLOR_TEXT, buff=0.08, font_size=46)
        brace_left_tot = make_dimension_brace(tl2, bl2, m.LEFT, "a + b", COLOR_TEXT, buff=0.08, font_size=46)

        self.play(m.Write(eq_s2_top), m.Create(outer_sq2), run_time=1.0)
        self.play(m.FadeIn(brace_top_tot), m.FadeIn(brace_left_tot), run_time=0.9)
        self.wait(0.8)

        # Step 2: Divide sides into a and b
        set_subtitle("Split each side into", "lengths a and b", run_time=0.35)
        t_mid = tl2 + np.array([a2_len, 0.0, 0.0])
        l_mid = tl2 + np.array([0.0, -a2_len, 0.0])

        brace_top_a = make_dimension_brace(tl2, t_mid, m.UP, "a", COLOR_A)
        brace_top_b = make_dimension_brace(t_mid, tr2, m.UP, "b", COLOR_B)
        brace_left_a = make_dimension_brace(tl2, l_mid, m.LEFT, "a", COLOR_A)
        brace_left_b = make_dimension_brace(l_mid, bl2, m.LEFT, "b", COLOR_B)

        cut_v2 = m.Line(t_mid, bl2 + np.array([a2_len, 0.0, 0.0]), color="#FFFFFF", stroke_width=2.5)
        cut_h2 = m.Line(l_mid, br2 + np.array([0.0, b2_len, 0.0]), color="#FFFFFF", stroke_width=2.5)

        c_a2 = tl2 + np.array([a2_len / 2, -a2_len / 2, 0.0])
        c_ab1 = tl2 + np.array([a2_len + b2_len / 2, -a2_len / 2, 0.0])
        c_ab2 = tl2 + np.array([a2_len / 2, -(a2_len + b2_len / 2), 0.0])
        c_b2 = tl2 + np.array([a2_len + b2_len / 2, -(a2_len + b2_len / 2), 0.0])

        reg_a2, box_a2, lbl_a2 = make_square_region(a2_len, a2_len, c_a2, COLOR_A, "a^2", font_size=50)
        reg_ab1, box_ab1, lbl_ab1 = make_square_region(b2_len, a2_len, c_ab1, COLOR_POS, "ab", font_size=44)
        reg_ab2, box_ab2, lbl_ab2 = make_square_region(a2_len, b2_len, c_ab2, COLOR_POS, "ab", font_size=44)
        reg_b2, box_b2, lbl_b2 = make_square_region(b2_len, b2_len, c_b2, COLOR_B, "b^2", font_size=42)

        self.play(
            m.ReplacementTransform(brace_top_tot, m.VGroup(brace_top_a, brace_top_b)),
            m.ReplacementTransform(brace_left_tot, m.VGroup(brace_left_a, brace_left_b)),
            run_time=1.0,
        )
        self.play(m.Create(cut_v2), m.Create(cut_h2), run_time=0.8)
        self.play(
            m.FadeIn(box_a2),
            m.FadeIn(box_ab1),
            m.FadeIn(box_ab2),
            m.FadeIn(box_b2),
            run_time=0.9,
        )
        self.wait(0.5)

        # Step 3: Explain each region's area carefully
        deriv_card2 = make_card(width=7.0, height=2.65, center=np.array([0.0, -3.05, 0.0]), stroke_color=COLOR_BORDER)
        self.play(m.FadeIn(deriv_card2, shift=m.UP * 0.2), run_time=0.5)

        set_subtitle("Find the area of each", "of the 4 inner regions", run_time=0.35)

        calc_line1 = build_colored_tex(
            [("a \\times a = ", COLOR_TEXT), ("a^2", COLOR_A), (",\\quad b \\times b = ", COLOR_TEXT), ("b^2", COLOR_B)],
            font_size=40,
        ).move_to([0.0, -2.25, 0.0])

        calc_line2 = build_colored_tex(
            [("a \\times b = ", COLOR_TEXT), ("ab", COLOR_POS), (",\\quad b \\times a = ", COLOR_TEXT), ("ab", COLOR_POS)],
            font_size=40,
        ).move_to([0.0, -2.95, 0.0])

        self.play(m.Indicate(box_a2, scale_factor=1.04, color=COLOR_A), m.Write(lbl_a2), run_time=0.9)
        self.play(m.Indicate(box_b2, scale_factor=1.06, color=COLOR_B), m.Write(lbl_b2), m.Write(calc_line1), run_time=1.1)
        self.wait(0.5)

        self.play(
            m.Indicate(box_ab1, scale_factor=1.05, color=COLOR_POS),
            m.Write(lbl_ab1),
            run_time=0.8,
        )
        self.play(
            m.Indicate(box_ab2, scale_factor=1.05, color=COLOR_POS),
            m.Write(lbl_ab2),
            m.Write(calc_line2),
            run_time=1.0,
        )
        self.wait(0.6)

        # Step 4: Highlight the two identical rectangles -> ab + ab = 2ab
        set_subtitle("Two identical green rectangles:", "ab + ab = 2ab!", run_time=0.35)
        calc_line3 = build_colored_tex(
            [("ab", COLOR_POS), ("+", COLOR_OP), ("ab", COLOR_POS), ("=", COLOR_TEXT), ("2ab", COLOR_POS)],
            font_size=44,
        ).move_to([0.0, -3.70, 0.0])

        self.play(
            m.Indicate(box_ab1, scale_factor=1.08, color=COLOR_POS),
            m.Indicate(box_ab2, scale_factor=1.08, color=COLOR_POS),
            m.Write(calc_line3),
            run_time=1.2,
        )
        self.wait(1.2)

        # Step 5: Complete derivation
        set_subtitle("All 4 areas fill the square:", "a² + 2ab + b²!", run_time=0.35)

        final_deriv2_a = build_colored_tex(
            [("(a+b)^2", COLOR_TEXT), ("=", COLOR_TEXT), ("a^2", COLOR_A), ("+", COLOR_OP), ("ab", COLOR_POS), ("+", COLOR_OP), ("ab", COLOR_POS), ("+", COLOR_OP), ("b^2", COLOR_B)],
            font_size=40,
        ).move_to([0.0, -2.50, 0.0])
        final_deriv2_b = build_colored_tex(
            [("=", COLOR_TEXT), ("a^2", COLOR_A), ("+", COLOR_OP), ("2ab", COLOR_POS), ("+", COLOR_OP), ("b^2", COLOR_B)],
            font_size=48,
        ).move_to([0.0, -3.45, 0.0])

        eq_s2_final = build_colored_tex(
            [("(a+b)^2", COLOR_TEXT), ("=", COLOR_TEXT), ("a^2", COLOR_A), ("+", COLOR_OP), ("2ab", COLOR_POS), ("+", COLOR_OP), ("b^2", COLOR_B)],
            font_size=50,
        ).move_to([0.0, 3.95, 0.0])

        self.play(
            m.FadeOut(m.VGroup(calc_line1, calc_line2, calc_line3)),
            m.FadeIn(final_deriv2_a),
            m.FadeIn(final_deriv2_b),
            m.ReplacementTransform(eq_s2_top, eq_s2_final),
            run_time=1.2,
        )
        self.play(m.Circumscribe(eq_s2_final, color=COLOR_POS, buff=0.16), run_time=1.0)
        self.wait(1.8)

        s2_all = m.VGroup(
            eq_s2_final, outer_sq2, cut_v2, cut_h2,
            brace_top_a, brace_top_b, brace_left_a, brace_left_b,
            reg_a2, reg_ab1, reg_ab2, reg_b2,
            deriv_card2, final_deriv2_a, final_deriv2_b,
        )
        self.play(m.FadeOut(s2_all), run_time=0.55)

        # ===================================================================
        # SCENE 3: Square of a Difference (25.00s - 43.00s, 18.0s)
        # (a - b)^2 = a^2 - 2ab + b^2
        # ===================================================================
        set_step("2. SQUARE OF DIFFERENCE", COLOR_OP, run_time=0.35)
        set_subtitle("Start with a large square", "of side a (area = a²)", run_time=0.35)

        eq_s3_top = build_colored_tex(
            [("(", COLOR_TEXT), ("a", COLOR_A), ("-", COLOR_OP), ("b", COLOR_B), (")^2", COLOR_TEXT), ("=", COLOR_TEXT), ("?", COLOR_PURPLE)],
            font_size=52,
        ).move_to([0.0, 3.95, 0.0])

        # Inclusion-exclusion square: a = 3.3, b = 1.1 -> remaining (a-b) = 2.2
        a3_len, b3_len = 3.3, 1.1
        rem3_len = a3_len - b3_len  # 2.2
        sq3_center = np.array([0.35, 0.85, 0.0])
        tl3 = sq3_center + np.array([-a3_len / 2, a3_len / 2, 0.0])
        tr3 = sq3_center + np.array([a3_len / 2, a3_len / 2, 0.0])
        bl3 = sq3_center + np.array([-a3_len / 2, -a3_len / 2, 0.0])
        br3 = sq3_center + np.array([a3_len / 2, -a3_len / 2, 0.0])

        # Step 1: Full a x a square
        full_a2 = make_glow_rect(
            width=a3_len,
            height=a3_len,
            center=sq3_center,
            fill_color=COLOR_A,
            stroke_color="#FFFFFF",
            fill_opacity=0.65,
            stroke_width=2.5,
            glow=True,
        )
        lbl_full_a2 = m.MathTex("a^2", font_size=52, color=COLOR_DARK_INK).move_to(sq3_center)
        brace_s3_top = make_dimension_brace(tl3, tr3, m.UP, "a", COLOR_A)
        brace_s3_left = make_dimension_brace(tl3, bl3, m.LEFT, "a", COLOR_A)

        deriv_card3 = make_card(width=7.0, height=2.45, center=np.array([0.0, -3.28, 0.0]), stroke_color=COLOR_BORDER)
        d3_step1 = build_colored_tex([("a^2", COLOR_A)], font_size=46).move_to([0.0, -2.80, 0.0])

        self.play(
            m.Write(eq_s3_top),
            m.Create(full_a2),
            m.Write(lbl_full_a2),
            m.FadeIn(brace_s3_top),
            m.FadeIn(brace_s3_left),
            m.FadeIn(deriv_card3),
            m.Write(d3_step1),
            run_time=1.3,
        )
        self.wait(0.9)

        # Step 2: Subtract top horizontal strip (a x b)
        set_subtitle("Remove top horizontal strip", "of size a × b (area ab)", run_time=0.35)
        strip_top_center = sq3_center + np.array([0.0, rem3_len / 2, 0.0])
        strip_top = m.Rectangle(
            width=a3_len,
            height=b3_len,
            fill_color=COLOR_NEG,
            fill_opacity=0.68,
            stroke_color=COLOR_NEG,
            stroke_width=2.5,
        ).move_to(strip_top_center)
        lbl_strip_top = m.MathTex("-ab", font_size=44, color="#FFFFFF").move_to(strip_top_center + np.array([-b3_len / 2, 0.0, 0.0]))
        brace_top_b_s3 = make_dimension_brace(tr3, br3 + np.array([0.0, rem3_len, 0.0]), m.RIGHT, "b", COLOR_B)

        d3_step2 = build_colored_tex([("a^2", COLOR_A), ("-", COLOR_OP), ("ab", COLOR_NEG)], font_size=46).move_to([0.0, -2.80, 0.0])

        self.play(
            m.FadeOut(lbl_full_a2),
            m.FadeIn(strip_top),
            m.Write(lbl_strip_top),
            m.FadeIn(brace_top_b_s3),
            m.ReplacementTransform(d3_step1, d3_step2),
            run_time=1.3,
        )
        self.wait(1.0)

        # Step 3: Subtract right vertical strip (a x b)
        set_subtitle("Remove right vertical strip", "of size a × b (area ab)", run_time=0.35)
        strip_right_center = sq3_center + np.array([rem3_len / 2, 0.0, 0.0])
        strip_right = m.Rectangle(
            width=b3_len,
            height=a3_len,
            fill_color=COLOR_NEG,
            fill_opacity=0.68,
            stroke_color=COLOR_NEG,
            stroke_width=2.5,
        ).move_to(strip_right_center)
        lbl_strip_right = m.MathTex("-ab", font_size=44, color="#FFFFFF").move_to(strip_right_center + np.array([0.0, -b3_len / 2, 0.0]))
        brace_bot_b_s3 = make_dimension_brace(br3 + np.array([-b3_len, 0.0, 0.0]), br3, m.DOWN, "b", COLOR_B)

        d3_step3 = build_colored_tex([("a^2", COLOR_A), ("-", COLOR_OP), ("ab", COLOR_NEG), ("-", COLOR_OP), ("ab", COLOR_NEG)], font_size=44).move_to([0.0, -2.80, 0.0])

        self.play(
            m.FadeIn(strip_right),
            m.Write(lbl_strip_right),
            m.FadeIn(brace_bot_b_s3),
            m.ReplacementTransform(d3_step2, d3_step3),
            run_time=1.3,
        )
        self.wait(1.0)

        # Step 4: Inclusion-Exclusion! Highlight overlapping b x b corner
        set_subtitle("Corner b² was subtracted TWICE!", "Add b² back once to fix it!", run_time=0.4)
        corner_center = sq3_center + np.array([rem3_len / 2, rem3_len / 2, 0.0])
        corner_overlap = m.Rectangle(
            width=b3_len,
            height=b3_len,
            fill_color=COLOR_B,
            fill_opacity=0.92,
            stroke_color="#FFFFFF",
            stroke_width=3.0,
        ).move_to(corner_center)
        lbl_corner = m.MathTex("+b^2", font_size=40, color=COLOR_DARK_INK).move_to(corner_center)

        overlap_note = m.Text("Subtracted 2× → Add +b²", font_size=30, weight="BOLD", color=COLOR_B).move_to([0.0, -2.42, 0.0])
        d3_step4 = build_colored_tex(
            [("a^2", COLOR_A), ("-", COLOR_OP), ("ab", COLOR_NEG), ("-", COLOR_OP), ("ab", COLOR_NEG), ("+", COLOR_OP), ("b^2", COLOR_B)],
            font_size=42,
        ).move_to([0.0, -3.08, 0.0])

        self.play(
            m.FadeIn(corner_overlap),
            m.Write(lbl_corner),
            m.Indicate(corner_overlap, scale_factor=1.18, color=COLOR_B),
            m.FadeIn(overlap_note),
            m.ReplacementTransform(d3_step3, d3_step4),
            run_time=1.5,
        )
        self.wait(1.6)

        # Simplify to a^2 - 2ab + b^2 and label remaining square as (a-b) x (a-b)
        set_subtitle("Remaining green square has", "both sides equal to (a − b)!", run_time=0.35)

        rem_center = sq3_center + np.array([-b3_len / 2, -b3_len / 2, 0.0])
        rem_square = make_glow_rect(
            width=rem3_len,
            height=rem3_len,
            center=rem_center,
            fill_color=COLOR_POS,
            stroke_color="#FFFFFF",
            fill_opacity=0.90,
            stroke_width=2.8,
            glow=True,
        )
        lbl_rem_sq = m.MathTex("(a-b)^2", font_size=44, color=COLOR_DARK_INK).move_to(rem_center)

        brace_rem_bot = make_dimension_brace(bl3, br3 + np.array([-b3_len, 0.0, 0.0]), m.DOWN, "a - b", COLOR_POS, font_size=44)
        brace_rem_left = make_dimension_brace(tl3 + np.array([0.0, -b3_len, 0.0]), bl3, m.LEFT, "a - b", COLOR_POS, font_size=44)

        d3_final = build_colored_tex(
            [("(a-b)^2", COLOR_POS), ("=", COLOR_TEXT), ("a^2", COLOR_A), ("-", COLOR_OP), ("2ab", COLOR_NEG), ("+", COLOR_OP), ("b^2", COLOR_B)],
            font_size=44,
        ).move_to([0.0, -3.88, 0.0])

        eq_s3_final = build_colored_tex(
            [("(a-b)^2", COLOR_POS), ("=", COLOR_TEXT), ("a^2", COLOR_A), ("-", COLOR_OP), ("2ab", COLOR_NEG), ("+", COLOR_OP), ("b^2", COLOR_B)],
            font_size=50,
        ).move_to([0.0, 3.95, 0.0])

        self.play(
            m.FadeOut(brace_s3_left),
            m.FadeIn(rem_square),
            m.Write(lbl_rem_sq),
            m.FadeIn(brace_rem_bot),
            m.FadeIn(brace_rem_left),
            m.FadeIn(d3_final),
            m.ReplacementTransform(eq_s3_top, eq_s3_final),
            run_time=1.4,
        )
        self.play(m.Circumscribe(eq_s3_final, color=COLOR_POS, buff=0.16), run_time=0.9)
        self.wait(1.8)

        s3_all = m.VGroup(
            eq_s3_final, full_a2, brace_s3_top, brace_top_b_s3, brace_bot_b_s3,
            strip_top, lbl_strip_top, strip_right, lbl_strip_right,
            corner_overlap, lbl_corner, rem_square, lbl_rem_sq,
            brace_rem_bot, brace_rem_left,
            deriv_card3, overlap_note, d3_step4, d3_final,
        )
        self.play(m.FadeOut(s3_all), run_time=0.55)

        # ===================================================================
        # SCENE 4: Difference of Two Squares (43.00s - 56.00s, 13.0s)
        # a^2 - b^2 = (a - b)(a + b)
        # ===================================================================
        set_step("3. DIFFERENCE OF SQUARES", COLOR_A, run_time=0.35)
        set_subtitle("Start with square a²", "and cut out smaller square b²", run_time=0.35)

        eq_s4_top = build_colored_tex(
            [("a^2", COLOR_A), ("-", COLOR_OP), ("b^2", COLOR_B), ("=", COLOR_TEXT), ("?", COLOR_PURPLE)],
            font_size=52,
        ).move_to([0.0, 3.95, 0.0])

        # Exact dimensions preserving areas:
        # a = 3.0, b = 1.4 -> a - b = 1.6, a + b = 4.4
        a4_len, b4_len = 3.0, 1.4
        rem4_len = a4_len - b4_len  # 1.6
        sq4_center = np.array([0.25, 0.85, 0.0])
        tl4 = sq4_center + np.array([-a4_len / 2, a4_len / 2, 0.0])
        tr4 = sq4_center + np.array([a4_len / 2, a4_len / 2, 0.0])
        bl4 = sq4_center + np.array([-a4_len / 2, -a4_len / 2, 0.0])
        br4 = sq4_center + np.array([a4_len / 2, -a4_len / 2, 0.0])

        # R1 (Bottom): width a (3.0), height (a-b) (1.6)
        # R2 (Top-left): width (a-b) (1.6), height b (1.4)
        # B_cut (Top-right): width b (1.4), height b (1.4)
        c_r1 = np.array([sq4_center[0], bl4[1] + rem4_len / 2, 0.0])
        c_r2 = np.array([tl4[0] + rem4_len / 2, tr4[1] - b4_len / 2, 0.0])
        c_bcut = np.array([tr4[0] - b4_len / 2, tr4[1] - b4_len / 2, 0.0])

        r1_rect = m.Rectangle(width=a4_len, height=rem4_len, fill_color=COLOR_A, fill_opacity=0.86, stroke_color="#FFFFFF", stroke_width=2.2).move_to(c_r1)
        r2_rect = m.Rectangle(width=rem4_len, height=b4_len, fill_color=COLOR_POS, fill_opacity=0.86, stroke_color="#FFFFFF", stroke_width=2.2).move_to(c_r2)
        bcut_rect = m.Rectangle(width=b4_len, height=b4_len, fill_color=COLOR_B, fill_opacity=0.88, stroke_color="#FFFFFF", stroke_width=2.2).move_to(c_bcut)
        lbl_bcut = m.MathTex("b^2", font_size=42, color=COLOR_DARK_INK).move_to(c_bcut)

        brace_s4_left_a = make_dimension_brace(tl4, bl4, m.LEFT, "a", COLOR_A)
        brace_s4_bot_a = make_dimension_brace(bl4, br4, m.DOWN, "a", COLOR_A)

        deriv_card4 = make_card(width=7.0, height=2.40, center=np.array([0.0, -3.00, 0.0]), stroke_color=COLOR_BORDER)
        d4_line1 = build_colored_tex(
            [("\\text{Remaining L-shape} = ", COLOR_TEXT), ("a^2", COLOR_A), ("-", COLOR_OP), ("b^2", COLOR_B)],
            font_size=38,
        ).move_to([0.0, -2.50, 0.0])

        self.play(
            m.Write(eq_s4_top),
            m.FadeIn(r1_rect),
            m.FadeIn(r2_rect),
            m.FadeIn(bcut_rect),
            m.Write(lbl_bcut),
            m.FadeIn(brace_s4_left_a),
            m.FadeIn(brace_s4_bot_a),
            m.FadeIn(deriv_card4),
            run_time=1.2,
        )
        self.wait(0.7)

        # Remove b^2 to highlight remaining L-shape
        set_subtitle("Removing b² leaves", "an L-shaped area: a² − b²", run_time=0.35)
        self.play(
            m.FadeToColor(bcut_rect, COLOR_NEG),
            m.FadeOut(m.VGroup(bcut_rect, lbl_bcut), shift=m.UR * 0.6),
            m.Write(d4_line1),
            run_time=1.3,
        )
        self.wait(0.7)

        # Cut L-shape horizontally
        cut_line4 = m.DashedLine(
            np.array([tl4[0], bl4[1] + rem4_len, 0.0]),
            np.array([tr4[0], bl4[1] + rem4_len, 0.0]),
            color=COLOR_B,
            stroke_width=3.5,
        )
        lbl_r1_part = m.MathTex("a(a-b)", font_size=38, color=COLOR_DARK_INK).move_to(c_r1)
        lbl_r2_part = m.MathTex("b(a-b)", font_size=34, color=COLOR_DARK_INK).move_to(c_r2)

        set_subtitle("Cut along the dashed line", "and rotate the top piece 90°", run_time=0.35)
        self.play(
            m.Create(cut_line4),
            m.Write(lbl_r1_part),
            m.Write(lbl_r2_part),
            m.FadeOut(brace_s4_left_a),
            m.FadeOut(brace_s4_bot_a),
            run_time=1.1,
        )
        self.wait(0.95)

        # Exact physical rearrangement:
        # Target combined rectangle centered at [0.35, 0.75, 0.0] (shifted slightly right for left brace)
        # width = a + b = 4.4, height = a - b = 1.6
        # Left edge = 0.35 - 2.2 = -1.85, Right edge = 0.35 + 2.2 = 2.55
        # Top edge = 0.75 + 0.8 = 1.55, Bottom edge = 0.75 - 0.8 = -0.05
        # R1 (width 3.0, height 1.6) moves to [-1.85 + 1.5, 0.75, 0] = [-0.35, 0.75, 0]
        # R2 (originally width 1.6, height 1.4) rotates -90 deg -> width 1.4, height 1.6, moves to [2.55 - 0.7, 0.75, 0] = [1.85, 0.75, 0]
        r1_target_c = np.array([-0.35, 0.75, 0.0])
        r2_target_c = np.array([1.85, 0.75, 0.0])

        self.play(
            m.FadeOut(cut_line4),
            m.FadeOut(lbl_r1_part),
            m.FadeOut(lbl_r2_part),
            r1_rect.animate.move_to(r1_target_c),
            r2_rect.animate.rotate(-m.PI / 2).move_to(r2_target_c),
            run_time=1.6,
        )

        # Label final rectangle dimensions: length (a+b) and width (a-b)
        set_subtitle("It forms a rectangle with", "length (a + b) and width (a − b)!", run_time=0.35)
        rect_tl = np.array([-1.85, 1.55, 0.0])
        rect_tr = np.array([2.55, 1.55, 0.0])
        rect_bl = np.array([-1.85, -0.05, 0.0])
        rect_br = np.array([2.55, -0.05, 0.0])
        rect_top_mid = np.array([1.15, 1.55, 0.0])

        b_top_a = make_dimension_brace(rect_tl, rect_top_mid, m.UP, "a", COLOR_A)
        b_top_b = make_dimension_brace(rect_top_mid, rect_tr, m.UP, "b", COLOR_B)
        b_bot_tot = make_dimension_brace(rect_bl, rect_br, m.DOWN, "a + b", COLOR_TEXT, font_size=44)
        b_left_h = make_dimension_brace(rect_tl, rect_bl, m.LEFT, "a - b", COLOR_POS, font_size=44)

        lbl_r1_final = m.MathTex("a(a-b)", font_size=38, color=COLOR_DARK_INK).move_to(r1_target_c)
        lbl_r2_final = m.MathTex("b(a-b)", font_size=30, color=COLOR_DARK_INK).move_to(r2_target_c)

        d4_line2 = build_colored_tex(
            [("a^2", COLOR_A), ("-", COLOR_OP), ("b^2", COLOR_B), ("=", COLOR_TEXT), ("(a-b)", COLOR_POS), ("(a+b)", COLOR_TEXT)],
            font_size=44,
        ).move_to([0.0, -3.40, 0.0])

        eq_s4_final = build_colored_tex(
            [("a^2", COLOR_A), ("-", COLOR_OP), ("b^2", COLOR_B), ("=", COLOR_TEXT), ("(a-b)(a+b)", COLOR_POS)],
            font_size=50,
        ).move_to([0.0, 3.95, 0.0])

        self.play(
            m.FadeIn(b_top_a),
            m.FadeIn(b_top_b),
            m.FadeIn(b_bot_tot),
            m.FadeIn(b_left_h),
            m.Write(lbl_r1_final),
            m.Write(lbl_r2_final),
            m.Write(d4_line2),
            m.ReplacementTransform(eq_s4_top, eq_s4_final),
            run_time=1.3,
        )
        self.play(m.Circumscribe(eq_s4_final, color=COLOR_POS, buff=0.16), run_time=0.9)
        self.wait(1.35)

        s4_all = m.VGroup(
            eq_s4_final, r1_rect, r2_rect,
            b_top_a, b_top_b, b_bot_tot, b_left_h,
            lbl_r1_final, lbl_r2_final,
            deriv_card4, d4_line1, d4_line2,
        )
        self.play(m.FadeOut(s4_all), run_time=0.55)

        # ===================================================================
        # SCENE 5: Revision and Outro (56.00s - 60.00s, 4.0s)
        # ===================================================================
        set_step("SUMMARY & REVISION", COLOR_B, run_time=0.3)
        set_subtitle("Understand the geometry —", "next, let's explore cubes!", run_time=0.3)

        outro_headline = m.Text(
            "Every Formula Has a Shape!",
            font_size=36,
            weight="BOLD",
            color=COLOR_B,
        ).move_to([0.0, 3.70, 0.0])

        c1 = make_card(width=6.8, height=1.18, center=np.array([0.0, 2.15, 0.0]), stroke_color=COLOR_A)
        f1 = build_colored_tex(
            [("1.\\; (a+b)^2", COLOR_TEXT), ("=", COLOR_TEXT), ("a^2", COLOR_A), ("+", COLOR_OP), ("2ab", COLOR_POS), ("+", COLOR_OP), ("b^2", COLOR_B)],
            font_size=42,
        ).move_to(c1.get_center())

        c2 = make_card(width=6.8, height=1.18, center=np.array([0.0, 0.55, 0.0]), stroke_color=COLOR_OP)
        f2 = build_colored_tex(
            [("2.\\; (a-b)^2", COLOR_POS), ("=", COLOR_TEXT), ("a^2", COLOR_A), ("-", COLOR_OP), ("2ab", COLOR_NEG), ("+", COLOR_OP), ("b^2", COLOR_B)],
            font_size=42,
        ).move_to(c2.get_center())

        c3 = make_card(width=6.8, height=1.18, center=np.array([0.0, -1.05, 0.0]), stroke_color=COLOR_POS)
        f3 = build_colored_tex(
            [("3.\\; ", COLOR_TEXT), ("a^2", COLOR_A), ("-", COLOR_OP), ("b^2", COLOR_B), ("=", COLOR_TEXT), ("(a-b)(a+b)", COLOR_POS)],
            font_size=42,
        ).move_to(c3.get_center())

        outro_cta = make_two_line_text(
            "Save for Revision!",
            "Part 2: Cubes Coming Next!",
            font_size=31,
            color=COLOR_TEXT,
            center=np.array([0.0, -2.90, 0.0]),
        )

        self.play(m.FadeIn(outro_headline, shift=m.DOWN * 0.2), run_time=0.5)
        self.play(
            m.FadeIn(m.VGroup(c1, f1), shift=m.UP * 0.15),
            m.FadeIn(m.VGroup(c2, f2), shift=m.UP * 0.15),
            m.FadeIn(m.VGroup(c3, f3), shift=m.UP * 0.15),
            run_time=0.9,
        )
        self.play(m.FadeIn(outro_cta, shift=m.UP * 0.15), run_time=0.5)
        self.play(m.Circumscribe(outro_headline, color=COLOR_B, buff=0.16), run_time=0.6)
        self.wait(1.45)
