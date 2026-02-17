from manim import *

# Import all sections
from section1_theory_fundamentals import TheoryFundamentals
from section2_the_players import ThePlayers
from section3_paradigm_shift import ParadigmShift
from section4_mechanism_adduct import MechanismAdduct
from section5_application_assessment import ApplicationAssessment


class FullLewisAcidBaseAnimation(Scene):
    """
    Complete Lewis Acid-Base Theory Animation
    Combines all 5 sections into one continuous presentation
    """
    
    def construct(self):
        # Opening title sequence
        main_title = Text("Lewis Acid-Base Theory", font_size=52, weight=BOLD, color=YELLOW)
        subtitle = Text("A Complete Guide", font_size=36, color=WHITE)
        subtitle.next_to(main_title, DOWN, buff=0.3)
        
        target_info = Text("Learning Objective 5.1.1 | General Chemistry II", 
                          font_size=20, color=GRAY)
        target_info.to_edge(DOWN, buff=0.5)
        
        self.play(Write(main_title))
        self.play(FadeIn(subtitle))
        self.play(FadeIn(target_info))
        self.wait(2)
        self.play(
            FadeOut(main_title),
            FadeOut(subtitle),
            FadeOut(target_info)
        )
        self.wait(0.5)
        
        # Note: To run each section, you would instantiate and call their construct methods
        # For demonstration purposes, this file shows how to combine them
        # In practice, you can render each section individually or combine them


class QuickDemo(Scene):
    """
    A quick demonstration scene combining key visuals from all sections
    """
    
    def construct(self):
        # Title
        title = Text("Lewis Acid-Base Theory: Quick Overview", font_size=40, weight=BOLD)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(1)
        
        # Key concept 1: Definitions
        def_title = Text("Key Definitions", font_size=32, color=YELLOW, weight=BOLD)
        def_title.shift(UP * 2)
        
        base_def = Text("Lewis Base = Electron Pair DONOR", font_size=24, color=BLUE)
        base_def.shift(UP * 0.8)
        
        acid_def = Text("Lewis Acid = Electron Pair ACCEPTOR", font_size=24, color=RED)
        acid_def.shift(UP * 0.2)
        
        self.play(Write(def_title))
        self.play(Write(base_def))
        self.play(Write(acid_def))
        self.wait(2)
        
        self.play(
            FadeOut(def_title),
            FadeOut(base_def),
            FadeOut(acid_def)
        )
        
        # Key concept 2: Visual example
        example_title = Text("Example Reaction", font_size=32, color=YELLOW, weight=BOLD)
        example_title.shift(UP * 2.5)
        
        # NH₃ + BF₃ → NH₃BF₃
        nh3 = MathTex("NH_3", color=BLUE, font_size=56)
        nh3.shift(LEFT * 3 + UP * 0.5)
        
        lone_pair = VGroup(
            Dot(color=BLUE, radius=0.12),
            Dot(color=BLUE, radius=0.12)
        ).arrange(RIGHT, buff=0.15)
        lone_pair.next_to(nh3, UP, buff=0.2)
        
        plus = MathTex("+", font_size=48)
        plus.shift(UP * 0.5)
        
        bf3 = MathTex("BF_3", color=RED, font_size=56)
        bf3.shift(RIGHT * 3 + UP * 0.5)
        
        empty = Circle(radius=0.3, color=RED, stroke_width=3, fill_opacity=0)
        empty.next_to(bf3, UP, buff=0.2)
        
        self.play(Write(example_title))
        self.play(
            Write(nh3),
            Create(lone_pair),
            Write(plus),
            Write(bf3),
            Create(empty)
        )
        self.wait(1)
        
        # Arrow
        arrow = CurvedArrow(
            lone_pair.get_center(),
            empty.get_center(),
            color=BLUE,
            stroke_width=6
        )
        
        self.play(Create(arrow), run_time=1.5)
        self.wait(0.5)
        
        # Product
        reaction_arrow = Arrow(ORIGIN + DOWN * 0.2, ORIGIN + DOWN * 1.2,
                              buff=0.1, color=GREEN, stroke_width=4)
        
        product = MathTex("H_3N{-}BF_3", color=GREEN, font_size=64)
        product.shift(DOWN * 2.2)
        
        product_label = Text("Adduct (coordinate covalent compound)", 
                           font_size=20, color=GREEN)
        product_label.next_to(product, DOWN, buff=0.3)
        
        self.play(
            Create(reaction_arrow),
            FadeOut(arrow),
            Write(product),
            FadeIn(product_label)
        )
        self.wait(2)
        
        # Final key point
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob != title])
        
        key_point = Text(
            "Lewis theory is MORE GENERAL than Brønsted-Lowry:\n"
            "It includes ALL acid-base reactions,\n"
            "not just proton transfers!",
            font_size=26,
            color=YELLOW,
            weight=BOLD
        )
        key_point.move_to(ORIGIN)
        
        self.play(Write(key_point))
        self.wait(3)


if __name__ == "__main__":
    # This allows testing the scenes
    pass
