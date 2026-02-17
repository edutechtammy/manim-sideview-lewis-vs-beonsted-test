from manim import *

class ParadigmShift(Scene):
    """
    Section 3: The Paradigm Shift - Protons vs Electrons (2:45 - 3:45)
    Critical side-by-side animation showing cognitive transition
    LEFT: HCl + NH₃ (Brønsted-Lowry)
    RIGHT: BF₃ + NH₃ (Lewis)
    """
    
    def construct(self):
        # Title
        title = Text("The Paradigm Shift", font_size=44, weight=BOLD)
        subtitle = Text("Protons vs Electrons", font_size=32, color=YELLOW)
        subtitle.next_to(title, DOWN)
        
        self.play(Write(title))
        self.play(FadeIn(subtitle))
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))
        
        # Split screen setup
        divider = Line(UP * 3.5, DOWN * 3.5, color=WHITE, stroke_width=2)
        self.play(Create(divider))
        
        # Headers
        left_header = Text("Brønsted-Lowry", font_size=32, color=YELLOW, weight=BOLD)
        left_header.shift(LEFT * 3.5 + UP * 3.2)
        
        right_header = Text("Lewis", font_size=32, color=BLUE, weight=BOLD)
        right_header.shift(RIGHT * 3.5 + UP * 3.2)
        
        self.play(Write(left_header), Write(right_header))
        self.wait(0.5)
        
        # ===== LEFT SIDE: Brønsted-Lowry Reaction =====
        # HCl + NH₃ → Cl⁻ + NH₄⁺
        
        # Reactants
        hcl_left = MathTex("HCl", color=WHITE, font_size=48)
        hcl_left.shift(LEFT * 5.5 + UP * 1.5)
        
        plus_left = MathTex("+", font_size=40)
        plus_left.shift(LEFT * 4 + UP * 1.5)
        
        nh3_left = MathTex("NH_3", color=WHITE, font_size=48)
        nh3_left.shift(LEFT * 2.5 + UP * 1.5)
        
        # Label the acid and base
        hcl_label = Text("Acid", font_size=18, color=YELLOW)
        hcl_label.next_to(hcl_left, DOWN, buff=0.15)
        
        nh3_left_label = Text("Base", font_size=18, color=BLUE)
        nh3_left_label.next_to(nh3_left, DOWN, buff=0.15)
        
        self.play(
            Write(hcl_left),
            Write(plus_left),
            Write(nh3_left),
            FadeIn(hcl_label),
            FadeIn(nh3_left_label)
        )
        self.wait(0.5)
        
        # Proton transfer animation
        proton_left = VGroup(
            Circle(radius=0.25, color=YELLOW, fill_opacity=1),
            MathTex("H^+", font_size=24, color=BLACK)
        )
        proton_left[1].move_to(proton_left[0].get_center())
        proton_left.move_to(hcl_left.get_right() + RIGHT * 0.4)
        
        self.play(FadeIn(proton_left))
        self.wait(0.3)
        
        # Curved arrow showing proton movement
        arrow_proton = CurvedArrow(
            hcl_left.get_right() + RIGHT * 0.2,
            nh3_left.get_left() + LEFT * 0.2,
            color=YELLOW,
            stroke_width=5
        )
        
        self.play(Create(arrow_proton))
        self.play(
            proton_left.animate.move_to(nh3_left.get_right() + RIGHT * 0.4),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Products
        reaction_arrow_left = Arrow(LEFT * 4 + UP * 0.7, LEFT * 4 + DOWN * 0.3, 
                                     buff=0.1, color=YELLOW, stroke_width=3)
        
        cl_minus = MathTex("Cl^-", color=WHITE, font_size=48)
        cl_minus.shift(LEFT * 5.5 + DOWN * 1.5)
        
        plus_left_prod = MathTex("+", font_size=40)
        plus_left_prod.shift(LEFT * 4 + DOWN * 1.5)
        
        nh4_plus = MathTex("NH_4^+", color=WHITE, font_size=48)
        nh4_plus.shift(LEFT * 2.5 + DOWN * 1.5)
        
        self.play(
            Create(reaction_arrow_left),
            FadeOut(arrow_proton),
            FadeOut(proton_left),
            Write(cl_minus),
            Write(plus_left_prod),
            Write(nh4_plus)
        )
        self.wait(0.5)
        
        # "What moves" label
        what_moves_left = Text("WHAT MOVES: H⁺ (Proton)", font_size=22, color=YELLOW, weight=BOLD)
        what_moves_left.shift(LEFT * 4 + DOWN * 2.5)
        self.play(Write(what_moves_left))
        
        # ===== RIGHT SIDE: Lewis Reaction =====
        # BF₃ + NH₃ → H₃N-BF₃
        
        # Reactants
        bf3_right = MathTex("BF_3", color=RED, font_size=48)
        bf3_right.shift(RIGHT * 5.5 + UP * 1.5)
        
        # Empty orbital on boron
        empty_orbital_bf3 = Circle(radius=0.3, color=RED, stroke_width=3, fill_opacity=0)
        empty_orbital_bf3.next_to(bf3_right, UP, buff=0.1)
        
        plus_right = MathTex("+", font_size=40)
        plus_right.shift(RIGHT * 4 + UP * 1.5)
        
        nh3_right = MathTex("NH_3", color=BLUE, font_size=48)
        nh3_right.shift(RIGHT * 2.5 + UP * 1.5)
        
        # Lone pair on nitrogen
        lone_pair_nh3 = VGroup(
            Dot(color=BLUE, radius=0.12),
            Dot(color=BLUE, radius=0.12)
        ).arrange(RIGHT, buff=0.15)
        lone_pair_nh3.next_to(nh3_right, UP, buff=0.15)
        
        # Label the acid and base
        bf3_label = Text("Acid", font_size=18, color=RED)
        bf3_label.next_to(bf3_right, DOWN, buff=0.15)
        
        nh3_right_label = Text("Base", font_size=18, color=BLUE)
        nh3_right_label.next_to(nh3_right, DOWN, buff=0.15)
        
        self.play(
            Write(bf3_right),
            Create(empty_orbital_bf3),
            Write(plus_right),
            Write(nh3_right),
            Create(lone_pair_nh3),
            FadeIn(bf3_label),
            FadeIn(nh3_right_label)
        )
        self.wait(0.5)
        
        # Electron pair transfer animation
        arrow_electrons = CurvedArrow(
            lone_pair_nh3.get_center(),
            empty_orbital_bf3.get_center(),
            color=BLUE,
            stroke_width=5
        )
        
        # Animate electron dots moving
        electron_dots = lone_pair_nh3.copy()
        
        self.play(Create(arrow_electrons))
        self.play(
            electron_dots.animate.move_to(empty_orbital_bf3.get_center()),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Product
        reaction_arrow_right = Arrow(RIGHT * 4 + UP * 0.7, RIGHT * 4 + DOWN * 0.3,
                                      buff=0.1, color=BLUE, stroke_width=3)
        
        adduct = MathTex("H_3N{-}BF_3", color=GREEN, font_size=48)
        adduct.shift(RIGHT * 4 + DOWN * 1.5)
        
        # Highlight the coordinate bond
        bond_highlight = Line(
            adduct.get_center() + LEFT * 0.2 + UP * 0.1,
            adduct.get_center() + RIGHT * 0.2 + UP * 0.1,
            color=GREEN,
            stroke_width=6
        )
        
        adduct_label = Text("(adduct)", font_size=20, color=GREEN)
        adduct_label.next_to(adduct, DOWN, buff=0.2)
        
        self.play(
            Create(reaction_arrow_right),
            FadeOut(arrow_electrons),
            FadeOut(electron_dots),
            FadeOut(lone_pair_nh3),
            FadeOut(empty_orbital_bf3),
            Write(adduct),
            FadeIn(adduct_label)
        )
        
        self.play(Create(bond_highlight))
        self.wait(0.5)
        self.play(FadeOut(bond_highlight))
        
        # "What moves" label
        what_moves_right = Text("WHAT MOVES: Electron Pair", font_size=22, color=BLUE, weight=BOLD)
        what_moves_right.shift(RIGHT * 4 + DOWN * 2.5)
        self.play(Write(what_moves_right))
        
        self.wait(1)
        
        # Comparison table at bottom
        self.play(
            FadeOut(hcl_label), FadeOut(nh3_left_label),
            FadeOut(bf3_label), FadeOut(nh3_right_label)
        )
        
        table_title = Text("Key Differences", font_size=28, weight=BOLD)
        table_title.to_edge(DOWN).shift(UP * 2.5)
        
        # Create comparison table
        table_data = [
            ["Aspect", "Brønsted-Lowry", "Lewis"],
            ["What to watch", "H⁺ movement", "Electron pair movement"],
            ["Acid definition", "Proton donor", "Electron acceptor"],
            ["Scope", "Only H⁺ transfer", "ALL acid-base reactions"]
        ]
        
        table = Table(
            table_data,
            include_outer_lines=True,
            line_config={"stroke_width": 2, "color": WHITE}
        ).scale(0.35)
        table.to_edge(DOWN).shift(UP * 0.5)
        
        # Color code the table headers
        table.get_columns()[1].set_color(YELLOW)
        table.get_columns()[2].set_color(BLUE)
        
        self.play(Write(table_title))
        self.play(Create(table))
        self.wait(2)
        
        # Critical emphasis
        emphasis = Text(
            "Notice: NO hydrogen in BF₃!\nThis is ONLY explained by Lewis theory.",
            font_size=24,
            color=YELLOW,
            weight=BOLD
        )
        emphasis.next_to(bf3_right, RIGHT, buff=0.5).shift(DOWN * 0.5)
        
        emphasis_box = SurroundingRectangle(bf3_right, color=YELLOW, buff=0.2, stroke_width=3)
        
        self.play(
            Create(emphasis_box),
            Write(emphasis)
        )
        self.wait(3)
