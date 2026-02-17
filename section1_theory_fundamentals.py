from manim import *

class TheoryFundamentals(Scene):
    """
    Section 1: Theory Fundamentals Foundation (0:00 - 1:30)
    Split-screen comparison: Brønsted H⁺ transfer vs Lewis electron pair movement
    """
    
    def construct(self):
        # Title
        title = Text("Lewis Acid-Base Theory", font_size=48, weight=BOLD)
        subtitle = Text("vs Brønsted-Lowry Theory", font_size=32)
        subtitle.next_to(title, DOWN)
        
        self.play(Write(title))
        self.play(FadeIn(subtitle, shift=UP))
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))
        
        # Create split screen divider
        divider = Line(UP * 3.5, DOWN * 3.5, color=WHITE, stroke_width=2)
        
        # Left side label: Brønsted-Lowry
        left_label = Text("Brønsted-Lowry", font_size=36, color=YELLOW)
        left_label.to_edge(UP).shift(LEFT * 3.5)
        
        # Right side label: Lewis Theory
        right_label = Text("Lewis Theory", font_size=36, color=BLUE)
        right_label.to_edge(UP).shift(RIGHT * 3.5)
        
        self.play(
            Create(divider),
            Write(left_label),
            Write(right_label)
        )
        self.wait(0.5)
        
        # LEFT SIDE: Brønsted-Lowry (H⁺ transfer)
        # HCl donating H⁺ to H₂O
        hcl_left = MathTex("HCl", color=WHITE).scale(1.2)
        hcl_left.shift(LEFT * 5 + UP * 1)
        
        h2o_left = MathTex("H_2O", color=WHITE).scale(1.2)
        h2o_left.shift(LEFT * 2 + UP * 1)
        
        # Proton representation
        proton = Circle(radius=0.2, color=YELLOW, fill_opacity=1)
        proton_label = MathTex("H^+", font_size=24, color=BLACK)
        proton_label.move_to(proton.get_center())
        proton_group = VGroup(proton, proton_label)
        proton_group.move_to(hcl_left.get_right() + RIGHT * 0.3)
        
        # Products on left
        cl_minus = MathTex("Cl^-", color=WHITE).scale(1.2)
        cl_minus.shift(LEFT * 5 + DOWN * 1.5)
        
        h3o_plus = MathTex("H_3O^+", color=WHITE).scale(1.2)
        h3o_plus.shift(LEFT * 2 + DOWN * 1.5)
        
        # Plus signs
        plus_left = MathTex("+").scale(1.2)
        plus_left.shift(LEFT * 3.5 + UP * 1)
        
        arrow_left = Arrow(LEFT * 3.5 + UP * 0.2, LEFT * 3.5 + DOWN * 0.8, buff=0.1, color=YELLOW)
        
        plus_left_bottom = MathTex("+").scale(1.2)
        plus_left_bottom.shift(LEFT * 3.5 + DOWN * 1.5)
        
        self.play(
            Write(hcl_left),
            Write(plus_left),
            Write(h2o_left)
        )
        self.wait(0.5)
        
        # Animate proton transfer
        self.play(FadeIn(proton_group))
        self.wait(0.3)
        self.play(
            proton_group.animate.move_to(h2o_left.get_right() + RIGHT * 0.5),
            run_time=1.5
        )
        self.wait(0.5)
        
        self.play(
            Create(arrow_left),
            FadeOut(proton_group),
            Write(cl_minus),
            Write(plus_left_bottom),
            Write(h3o_plus)
        )
        
        # Label for left side
        left_description = Text("Focus: H⁺ movement", font_size=24, color=YELLOW)
        left_description.shift(LEFT * 3.5 + DOWN * 2.8)
        self.play(Write(left_description))
        
        # RIGHT SIDE: Lewis Theory (electron pair donation)
        # NH₃ with lone pair
        nh3_right = MathTex("NH_3", color=BLUE).scale(1.2)
        nh3_right.shift(RIGHT * 2 + UP * 1)
        
        # Draw lone pair on nitrogen
        lone_pair = VGroup(
            Dot(color=BLUE, radius=0.08),
            Dot(color=BLUE, radius=0.08)
        ).arrange(RIGHT, buff=0.1)
        lone_pair.next_to(nh3_right, UP, buff=0.2)
        
        # BF₃ with empty orbital
        bf3_right = MathTex("BF_3", color=RED).scale(1.2)
        bf3_right.shift(RIGHT * 5 + UP * 1)
        
        # Empty orbital representation
        empty_orbital = Circle(radius=0.25, color=RED, stroke_width=3, fill_opacity=0)
        empty_orbital.next_to(bf3_right, UP, buff=0.15)
        
        plus_right = MathTex("+").scale(1.2)
        plus_right.shift(RIGHT * 3.5 + UP * 1)
        
        self.play(
            Write(nh3_right),
            Write(plus_right),
            Write(bf3_right)
        )
        self.play(
            Create(lone_pair),
            Create(empty_orbital)
        )
        self.wait(0.5)
        
        # Animate electron pair movement
        arrow_electrons = CurvedArrow(
            lone_pair.get_center(),
            empty_orbital.get_center(),
            color=BLUE,
            stroke_width=4
        )
        
        self.play(Create(arrow_electrons), run_time=1.5)
        self.wait(0.5)
        
        # Product: adduct
        arrow_right = Arrow(RIGHT * 3.5 + UP * 0.2, RIGHT * 3.5 + DOWN * 0.8, buff=0.1, color=BLUE)
        adduct = MathTex("H_3N{-}BF_3", color=GREEN).scale(1.2)
        adduct.shift(RIGHT * 3.5 + DOWN * 1.5)
        
        self.play(
            Create(arrow_right),
            FadeOut(arrow_electrons),
            FadeOut(lone_pair),
            FadeOut(empty_orbital),
            Write(adduct)
        )
        
        # Label for right side
        right_description = Text("Focus: Electron pair movement", font_size=24, color=BLUE)
        right_description.shift(RIGHT * 3.5 + DOWN * 2.8)
        self.play(Write(right_description))
        
        self.wait(1)
        
        # Key message
        key_message = Text(
            "Lewis: NO proton transfer required!",
            font_size=32,
            color=YELLOW,
            weight=BOLD
        )
        key_message.to_edge(DOWN)
        
        self.play(Write(key_message))
        self.wait(2)
        
        # Color legend
        legend = VGroup(
            VGroup(
                Circle(radius=0.2, color=BLUE, fill_opacity=0.7),
                Text("Electron Rich (Base)", font_size=20)
            ).arrange(RIGHT, buff=0.2),
            VGroup(
                Circle(radius=0.2, color=RED, fill_opacity=0.7),
                Text("Electron Poor (Acid)", font_size=20)
            ).arrange(RIGHT, buff=0.2)
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        legend.to_corner(UL).shift(DOWN * 0.5)
        
        self.play(FadeIn(legend))
        self.wait(3)
