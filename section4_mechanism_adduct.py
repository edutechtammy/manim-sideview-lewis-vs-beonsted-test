from manim import *

class MechanismAdduct(Scene):
    """
    Section 4: The Mechanism - Formation of the Adduct (3:45 - 5:15)
    Detailed animation of curved arrow notation and coordinate bond formation
    """
    
    def construct(self):
        # Title
        title = Text("Mechanism: Adduct Formation", font_size=44, weight=BOLD)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.scale(0.7).to_edge(UP))
        
        # Subtitle explaining curved arrow notation
        subtitle = Text("Watch the electron movement", font_size=28, color=YELLOW)
        subtitle.next_to(title, DOWN, buff=0.2)
        self.play(FadeIn(subtitle))
        self.wait(1)
        self.play(FadeOut(subtitle))
        
        # ===== Setup: NH₃ and BF₃ molecules =====
        
        # NH₃ (ammonia) - the BASE
        nh3 = MathTex("NH_3", color=BLUE, font_size=72)
        nh3.shift(LEFT * 3 + UP * 0.5)
        
        # Nitrogen with lone pair
        n_atom = Text("N", font_size=48, color=BLUE, weight=BOLD)
        n_atom.move_to(nh3.get_center() + UP * 0.5)
        
        # Lone pair on nitrogen (more visible)
        lone_pair = VGroup(
            Dot(color=BLUE, radius=0.15, fill_opacity=1),
            Dot(color=BLUE, radius=0.15, fill_opacity=1)
        ).arrange(RIGHT, buff=0.2)
        lone_pair.next_to(nh3, UP, buff=0.3)
        
        # Glow effect for lone pair
        lone_pair_glow = Circle(radius=0.5, color=BLUE, fill_opacity=0.2, stroke_width=0)
        lone_pair_glow.move_to(lone_pair.get_center())
        
        nh3_label = Text("Lewis Base", font_size=24, color=BLUE, weight=BOLD)
        nh3_label.next_to(nh3, DOWN, buff=0.5)
        nh3_sublabel = Text("(Electron pair donor)", font_size=20, color=BLUE)
        nh3_sublabel.next_to(nh3_label, DOWN, buff=0.1)
        
        # BF₃ (boron trifluoride) - the ACID
        bf3 = MathTex("BF_3", color=RED, font_size=72)
        bf3.shift(RIGHT * 3 + UP * 0.5)
        
        # Boron center
        b_atom = Text("B", font_size=48, color=RED, weight=BOLD)
        b_atom.move_to(bf3.get_center() + UP * 0.5)
        
        # Empty orbital on boron
        empty_orbital = Circle(radius=0.35, color=RED, stroke_width=4, fill_opacity=0)
        empty_orbital.next_to(bf3, UP, buff=0.3)
        
        # Label showing electron deficiency
        empty_label = Text("empty\norbital", font_size=20, color=RED)
        empty_label.next_to(empty_orbital, UP, buff=0.1)
        
        bf3_label = Text("Lewis Acid", font_size=24, color=RED, weight=BOLD)
        bf3_label.next_to(bf3, DOWN, buff=0.5)
        bf3_sublabel = Text("(Electron pair acceptor)", font_size=20, color=RED)
        bf3_sublabel.next_to(bf3_label, DOWN, buff=0.1)
        
        # Show both molecules
        self.play(
            Write(nh3),
            Create(lone_pair_glow),
            Create(lone_pair),
            FadeIn(nh3_label),
            FadeIn(nh3_sublabel)
        )
        self.wait(0.5)
        
        self.play(
            Write(bf3),
            Create(empty_orbital),
            FadeIn(empty_label),
            FadeIn(bf3_label),
            FadeIn(bf3_sublabel)
        )
        self.wait(1)
        
        # Plus sign
        plus_sign = MathTex("+", font_size=60)
        plus_sign.move_to((nh3.get_center() + bf3.get_center()) / 2 + UP * 0.5)
        self.play(Write(plus_sign))
        self.wait(0.5)
        
        # ===== Checkpoint: Ask student to predict =====
        checkpoint = Text(
            "Which atom will the nitrogen attack?",
            font_size=26,
            color=YELLOW,
            weight=BOLD
        )
        checkpoint.to_edge(DOWN, buff=1)
        
        self.play(Write(checkpoint))
        self.wait(2)
        self.play(FadeOut(checkpoint))
        
        # Highlight boron as the target
        boron_highlight = Circle(radius=0.5, color=YELLOW, stroke_width=4)
        boron_highlight.move_to(empty_orbital.get_center())
        
        self.play(Create(boron_highlight), run_time=0.5)
        self.play(FadeOut(boron_highlight), run_time=0.5)
        self.wait(0.3)
        
        # ===== The Mechanism: Curved Arrow =====
        
        mechanism_title = Text("CURVED ARROW NOTATION", font_size=28, color=YELLOW, weight=BOLD)
        mechanism_title.to_edge(DOWN, buff=2)
        self.play(Write(mechanism_title))
        self.wait(0.5)
        
        # Curved arrow from lone pair to boron
        curved_arrow = CurvedArrow(
            lone_pair.get_center(),
            empty_orbital.get_center(),
            color=BLUE,
            stroke_width=8,
            tip_length=0.3
        )
        
        # Annotation for the arrow
        arrow_annotation = Text(
            "Electron pair\nmovement",
            font_size=20,
            color=BLUE,
            weight=BOLD
        )
        arrow_annotation.next_to(curved_arrow, UP, buff=0.2)
        
        self.play(
            Create(curved_arrow),
            Write(arrow_annotation),
            run_time=2
        )
        self.wait(1)
        
        # ===== NH₃ approaching BF₃ =====
        approach_text = Text("The base attacks the acid...", font_size=24, color=YELLOW)
        approach_text.to_edge(DOWN, buff=1.2)
        
        self.play(
            FadeOut(mechanism_title),
            Write(approach_text)
        )
        
        # Animate NH₃ moving toward BF₃
        self.play(
            nh3.animate.shift(RIGHT * 1.5),
            lone_pair.animate.shift(RIGHT * 1.5),
            lone_pair_glow.animate.shift(RIGHT * 1.5),
            nh3_label.animate.shift(RIGHT * 1.5),
            nh3_sublabel.animate.shift(RIGHT * 1.5),
            curved_arrow.animate.shift(RIGHT * 0.75),
            arrow_annotation.animate.shift(RIGHT * 0.75),
            run_time=2
        )
        self.wait(0.5)
        
        # ===== Bond Formation =====
        self.play(FadeOut(approach_text))
        
        bond_text = Text("Forming a coordinate covalent bond...", font_size=24, color=GREEN)
        bond_text.to_edge(DOWN, buff=1.2)
        self.play(Write(bond_text))
        
        # The new bond (both electrons from nitrogen)
        new_bond = Line(
            nh3.get_right(),
            bf3.get_left(),
            color=GREEN,
            stroke_width=8
        )
        
        # Show bond formation
        self.play(
            FadeOut(curved_arrow),
            FadeOut(arrow_annotation),
            FadeOut(lone_pair),
            FadeOut(lone_pair_glow),
            FadeOut(empty_orbital),
            FadeOut(empty_label),
            FadeOut(plus_sign),
            Create(new_bond),
            run_time=1.5
        )
        self.wait(1)
        
        # ===== Product: The Adduct =====
        self.play(FadeOut(bond_text))
        
        # Fade out individual molecules and show adduct
        self.play(
            FadeOut(nh3),
            FadeOut(bf3),
            FadeOut(nh3_label),
            FadeOut(nh3_sublabel),
            FadeOut(bf3_label),
            FadeOut(bf3_sublabel),
            FadeOut(new_bond)
        )
        
        # Show the final product
        adduct = MathTex("H_3N{-}BF_3", color=GREEN, font_size=96)
        adduct.move_to(ORIGIN + UP * 0.5)
        
        adduct_label = Text("ADDUCT", font_size=36, color=GREEN, weight=BOLD)
        adduct_label.next_to(adduct, DOWN, buff=0.5)
        
        adduct_sublabel = Text("(Coordinate covalent compound)", font_size=24, color=GREEN)
        adduct_sublabel.next_to(adduct_label, DOWN, buff=0.2)
        
        self.play(Write(adduct))
        self.play(
            FadeIn(adduct_label),
            FadeIn(adduct_sublabel)
        )
        self.wait(1)
        
        # Highlight the bond
        bond_highlight = Line(
            adduct.get_center() + LEFT * 0.3,
            adduct.get_center() + RIGHT * 0.3,
            color=GREEN,
            stroke_width=10
        )
        bond_highlight.shift(UP * 0.15)
        
        bond_explanation = Text(
            "Both electrons came from nitrogen!",
            font_size=26,
            color=YELLOW,
            weight=BOLD
        )
        bond_explanation.next_to(adduct, UP, buff=0.8)
        
        self.play(
            Create(bond_highlight),
            Write(bond_explanation)
        )
        self.wait(2)
        
        # ===== Key Concept Box =====
        self.play(
            FadeOut(bond_highlight),
            FadeOut(bond_explanation)
        )
        
        # Create text first for proper box sizing
        key_concept_title = Text("KEY CONCEPT:", font_size=28, color=YELLOW, weight=BOLD)
        
        key_concept_text = Text(
            "The product is NOT a conjugate acid-base pair,\nbut a single combined molecule called an ADDUCT",
            font_size=22,
            color=WHITE
        )
        
        # Group text to measure total dimensions
        key_concept_content = VGroup(key_concept_title, key_concept_text).arrange(DOWN, buff=0.4)
        key_concept_content.to_edge(DOWN, buff=0.8)
        
        # Background isolation with 85% black opacity
        key_concept_bg = Rectangle(
            width=key_concept_content.width + 1.0,
            height=key_concept_content.height + 0.6,
            fill_color=BLACK,
            fill_opacity=0.85,
            stroke_width=3,
            stroke_color=YELLOW
        )
        key_concept_bg.move_to(key_concept_content.get_center())
        self.play(
            FadeIn(key_concept_bg),
            Write(key_concept_title)
        )
        self.play(Write(key_concept_text))
        self.wait(3)
