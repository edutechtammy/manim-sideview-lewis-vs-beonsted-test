from manim import *

class ApplicationAssessment(Scene):
    """
    Section 5: Application & Assessment (5:15 - 5:45)
    Real-world examples and decision flowchart for LO5.1.1
    """
    
    def construct(self):
        # Title
        title = Text("Real-World Applications", font_size=44, weight=BOLD)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.scale(0.7).to_edge(UP))
        
        # ===== Example 1: Hemoglobin-O₂ Binding =====
        
        hemoglobin_title = Text("Example 1: Oxygen Transport in Blood", 
                               font_size=32, color=RED, weight=BOLD)
        hemoglobin_title.shift(UP * 2.5)
        
        self.play(Write(hemoglobin_title))
        self.wait(0.5)
        
        # Fe²⁺ in heme
        fe_ion = MathTex("Fe^{2+}", color=RED, font_size=64)
        fe_ion.shift(LEFT * 2.5 + UP * 0.5)
        
        fe_label = Text("in hemoglobin\n(Lewis Acid)", font_size=20, color=RED)
        fe_label.next_to(fe_ion, DOWN, buff=0.3)
        
        # O₂ molecule
        o2_molecule = MathTex("O_2", color=BLUE, font_size=64)
        o2_molecule.shift(RIGHT * 2.5 + UP * 0.5)
        
        # Lone pairs on oxygen
        o2_lone_pairs = VGroup(
            VGroup(
                Dot(color=BLUE, radius=0.1),
                Dot(color=BLUE, radius=0.1)
            ).arrange(RIGHT, buff=0.12),
            VGroup(
                Dot(color=BLUE, radius=0.1),
                Dot(color=BLUE, radius=0.1)
            ).arrange(RIGHT, buff=0.12)
        ).arrange(DOWN, buff=0.15)
        o2_lone_pairs.next_to(o2_molecule, UP, buff=0.2)
        
        o2_label = Text("oxygen\n(Lewis Base)", font_size=20, color=BLUE)
        o2_label.next_to(o2_molecule, DOWN, buff=0.3)
        
        plus_hemo = MathTex("+", font_size=48)
        plus_hemo.move_to((fe_ion.get_center() + o2_molecule.get_center()) / 2 + UP * 0.5)
        
        self.play(
            Write(fe_ion),
            FadeIn(fe_label),
            Write(plus_hemo),
            Write(o2_molecule),
            Create(o2_lone_pairs),
            FadeIn(o2_label)
        )
        self.wait(1)
        
        # Arrow showing binding
        binding_arrow = Arrow(ORIGIN + UP * 0.2, ORIGIN + DOWN * 0.8, 
                             buff=0.1, color=GREEN, stroke_width=4)
        
        complex_product = MathTex("Fe^{2+}{-}O_2", color=GREEN, font_size=56)
        complex_product.shift(DOWN * 1.5)
        
        complex_label = Text("Oxyhemoglobin complex", font_size=22, color=GREEN)
        complex_label.next_to(complex_product, DOWN, buff=0.2)
        
        self.play(
            Create(binding_arrow),
            Write(complex_product),
            FadeIn(complex_label)
        )
        self.wait(2)
        
        # Clear for next example
        self.play(
            *[FadeOut(mob) for mob in [
                hemoglobin_title, fe_ion, fe_label, plus_hemo,
                o2_molecule, o2_lone_pairs, o2_label,
                binding_arrow, complex_product, complex_label
            ]]
        )
        
        # ===== Example 2: Metal Hydration =====
        
        hydration_title = Text("Example 2: Metal Ion Hydration", 
                              font_size=32, color=PURPLE, weight=BOLD)
        hydration_title.shift(UP * 2.5)
        
        self.play(Write(hydration_title))
        self.wait(0.5)
        
        # Cu²⁺ ion
        cu_ion = MathTex("Cu^{2+}", color=RED, font_size=56)
        cu_ion.shift(LEFT * 3 + UP * 0.3)
        
        cu_label = Text("Lewis Acid", font_size=18, color=RED)
        cu_label.next_to(cu_ion, DOWN, buff=0.2)
        
        # Multiple NH₃ molecules
        plus_hydration = MathTex("+", font_size=40)
        plus_hydration.shift(LEFT * 1.5 + UP * 0.3)
        
        nh3_count = MathTex("4 \\ NH_3", color=BLUE, font_size=56)
        nh3_count.shift(RIGHT * 0.5 + UP * 0.3)
        
        nh3_count_label = Text("Lewis Bases", font_size=18, color=BLUE)
        nh3_count_label.next_to(nh3_count, DOWN, buff=0.2)
        
        self.play(
            Write(cu_ion),
            FadeIn(cu_label),
            Write(plus_hydration),
            Write(nh3_count),
            FadeIn(nh3_count_label)
        )
        self.wait(1)
        
        # Product: complex ion
        hydration_arrow = Arrow(LEFT * 0.5 + DOWN * 0.2, LEFT * 0.5 + DOWN * 1.2,
                               buff=0.1, color=PURPLE, stroke_width=4)
        
        complex_ion = MathTex("[Cu(NH_3)_4]^{2+}", color=PURPLE, font_size=56)
        complex_ion.shift(DOWN * 2)
        
        complex_ion_label = Text("Tetraamminecopper(II) complex", font_size=20, color=PURPLE)
        complex_ion_label.next_to(complex_ion, DOWN, buff=0.2)
        
        self.play(
            Create(hydration_arrow),
            Write(complex_ion),
            FadeIn(complex_ion_label)
        )
        self.wait(2)
        
        # Clear screen
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob != title])
        
        # ===== Decision Flowchart =====
        
        flowchart_title = Text("How to Identify Lewis Acids & Bases", 
                              font_size=36, weight=BOLD, color=YELLOW)
        flowchart_title.shift(UP * 3)
        
        self.play(Write(flowchart_title))
        self.wait(0.5)
        
        # Start question
        start_box = Rectangle(width=6, height=1, color=WHITE, stroke_width=3)
        start_box.shift(UP * 1.8)
        start_text = Text("Look at the molecule", font_size=24, weight=BOLD)
        start_text.move_to(start_box.get_center())
        
        self.play(Create(start_box), Write(start_text))
        self.wait(0.5)
        
        # Arrow down
        arrow1 = Arrow(start_box.get_bottom(), UP * 0.9, buff=0.1, color=WHITE, stroke_width=3)
        self.play(Create(arrow1))
        
        # Decision diamond
        decision_text = Text("Does it have\nlone pairs?", font_size=22)
        decision_text.shift(UP * 0.3)
        
        self.play(Write(decision_text))
        self.wait(0.5)
        
        # Left path: YES (Lewis Base)
        arrow_yes = Arrow(decision_text.get_left() + LEFT * 0.3, 
                         LEFT * 3.5 + DOWN * 0.8, buff=0.1, color=BLUE, stroke_width=3)
        yes_label = Text("YES", font_size=20, color=BLUE, weight=BOLD)
        yes_label.next_to(arrow_yes.get_start(), LEFT, buff=0.2)
        
        base_box = Rectangle(width=3, height=1.2, color=BLUE, stroke_width=3, fill_opacity=0.2, fill_color=BLUE)
        base_box.shift(LEFT * 3.5 + DOWN * 1.8)
        base_box_text = Text("LEWIS BASE\n(Electron donor)", font_size=20, color=BLUE, weight=BOLD)
        base_box_text.move_to(base_box.get_center())
        
        self.play(
            Create(arrow_yes),
            Write(yes_label),
            Create(base_box),
            Write(base_box_text)
        )
        self.wait(0.5)
        
        # Right path: NO (Check for empty orbitals/electron deficiency)
        arrow_no = Arrow(decision_text.get_right() + RIGHT * 0.3,
                        RIGHT * 3.5 + DOWN * 0.8, buff=0.1, color=RED, stroke_width=3)
        no_label = Text("NO", font_size=20, color=RED, weight=BOLD)
        no_label.next_to(arrow_no.get_start(), RIGHT, buff=0.2)
        
        acid_check = Text("Check for:\n• Empty orbitals\n• Electron deficiency", 
                         font_size=18, color=RED)
        acid_check.shift(RIGHT * 3.5 + DOWN * 0.5)
        
        self.play(
            Create(arrow_no),
            Write(no_label),
            Write(acid_check)
        )
        self.wait(0.5)
        
        arrow_acid = Arrow(acid_check.get_bottom(), RIGHT * 3.5 + DOWN * 1.3, 
                          buff=0.1, color=RED, stroke_width=3)
        
        acid_box = Rectangle(width=3, height=1.2, color=RED, stroke_width=3, fill_opacity=0.2, fill_color=RED)
        acid_box.shift(RIGHT * 3.5 + DOWN * 2.2)
        acid_box_text = Text("LEWIS ACID\n(Electron acceptor)", font_size=20, color=RED, weight=BOLD)
        acid_box_text.move_to(acid_box.get_center())
        
        self.play(
            Create(arrow_acid),
            Create(acid_box),
            Write(acid_box_text)
        )
        self.wait(2)
        
        # ===== Practice Problem =====
        
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob != title])
        
        practice_title = Text("Practice Problem (LO 5.1.1)", 
                             font_size=32, color=YELLOW, weight=BOLD)
        practice_title.shift(UP * 2.5)
        
        self.play(Write(practice_title))
        self.wait(0.5)
        
        # Problem
        problem_text = Text("Identify the Lewis acid and Lewis base:", font_size=26)
        problem_text.shift(UP * 1.5)
        
        reaction = MathTex("Cu^{2+}", "+", "4NH_3", "\\rightarrow", "[Cu(NH_3)_4]^{2+}", font_size=48)
        reaction.shift(UP * 0.5)
        
        self.play(Write(problem_text))
        self.play(Write(reaction))
        self.wait(2)
        
        # Answer reveal
        answer_cu = Text("Lewis Acid: Cu²⁺", font_size=28, color=RED, weight=BOLD)
        answer_cu.shift(DOWN * 0.8)
        
        answer_nh3 = Text("Lewis Base: NH₃", font_size=28, color=BLUE, weight=BOLD)
        answer_nh3.shift(DOWN * 1.6)
        
        reasoning = Text("(Cu²⁺ accepts electrons, NH₃ donates lone pairs)", 
                        font_size=20, color=YELLOW)
        reasoning.shift(DOWN * 2.4)
        
        self.play(Write(answer_cu))
        self.wait(0.5)
        self.play(Write(answer_nh3))
        self.wait(0.5)
        self.play(Write(reasoning))
        self.wait(2)
        
        # Final message
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob != title])
        
        final_message = Text(
            "Lewis Theory explains ALL acid-base reactions,\nfrom biological systems to industrial catalysis!",
            font_size=28,
            color=YELLOW,
            weight=BOLD
        )
        final_message.move_to(ORIGIN)
        
        self.play(Write(final_message))
        self.wait(3)
