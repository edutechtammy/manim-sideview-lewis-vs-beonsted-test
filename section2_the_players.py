from manim import *

class ThePlayers(Scene):
    """
    Section 2: The Players - Acids vs Bases (1:30 - 3:00)
    Dynamic table showing common Lewis bases and acids with structural features
    """
    
    def construct(self):
        # Title
        title = Text("Common Lewis Acids & Bases", font_size=44, weight=BOLD)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.scale(0.7).to_edge(UP))
        
        # Create section headers
        bases_header = Text("Lewis Bases", font_size=36, color=BLUE, weight=BOLD)
        bases_header.shift(LEFT * 3.5 + UP * 2)
        
        acids_header = Text("Lewis Acids", font_size=36, color=RED, weight=BOLD)
        acids_header.shift(RIGHT * 3.5 + UP * 2)
        
        bases_subtitle = Text("(Electron Pair Donors)", font_size=20, color=BLUE)
        bases_subtitle.next_to(bases_header, DOWN, buff=0.1)
        
        acids_subtitle = Text("(Electron Pair Acceptors)", font_size=20, color=RED)
        acids_subtitle.next_to(acids_header, DOWN, buff=0.1)
        
        self.play(
            Write(bases_header),
            Write(acids_header),
            FadeIn(bases_subtitle),
            FadeIn(acids_subtitle)
        )
        self.wait(0.5)
        
        # Vertical divider
        divider = Line(UP * 2.5, DOWN * 3, color=WHITE, stroke_width=2)
        self.play(Create(divider))
        
        # ===== LEWIS BASES (LEFT SIDE) - 2 ROWS =====
        
        # TOP ROW LEFT: NH₃ (Ammonia)
        nh3 = MathTex("NH_3", color=BLUE, font_size=56)
        nh3.shift(LEFT * 5.5 + UP * 0.2)
        
        # Lone pair representation
        nh3_lone_pair = VGroup(
            Dot(color=BLUE, radius=0.1),
            Dot(color=BLUE, radius=0.1)
        ).arrange(RIGHT, buff=0.15)
        nh3_lone_pair.next_to(nh3, UP, buff=0.15)
        
        nh3_label = Text("Ammonia", font_size=20)
        nh3_label.next_to(nh3, DOWN, buff=0.2)
        
        # TOP ROW RIGHT: H₂O (Water)
        h2o = MathTex("H_2O", color=BLUE, font_size=56)
        h2o.shift(LEFT * 3.2 + UP * 0.2)
        
        # Two lone pairs on oxygen
        h2o_lone_pair1 = VGroup(
            Dot(color=BLUE, radius=0.1),
            Dot(color=BLUE, radius=0.1)
        ).arrange(RIGHT, buff=0.15)
        h2o_lone_pair1.next_to(h2o, UP + LEFT * 0.3, buff=0.1)
        
        h2o_lone_pair2 = VGroup(
            Dot(color=BLUE, radius=0.1),
            Dot(color=BLUE, radius=0.1)
        ).arrange(RIGHT, buff=0.15)
        h2o_lone_pair2.next_to(h2o, UP + RIGHT * 0.3, buff=0.1)
        
        h2o_label = Text("Water", font_size=20)
        h2o_label.next_to(h2o, DOWN, buff=0.2)
        
        # BOTTOM ROW CENTERED: OH⁻ (Hydroxide)
        oh = MathTex("OH^-", color=BLUE, font_size=56)
        oh.shift(LEFT * 4.35 + DOWN * 1.8)
        
        oh_lone_pairs = VGroup(
            VGroup(
                Dot(color=BLUE, radius=0.1),
                Dot(color=BLUE, radius=0.1)
            ).arrange(RIGHT, buff=0.15),
            VGroup(
                Dot(color=BLUE, radius=0.1),
                Dot(color=BLUE, radius=0.1)
            ).arrange(RIGHT, buff=0.15)
        ).arrange(DOWN, buff=0.15)
        oh_lone_pairs.next_to(oh, RIGHT, buff=0.2)
        
        oh_label = Text("Hydroxide", font_size=20)
        oh_label.next_to(oh, DOWN, buff=0.2)
        
        # Progressive revelation - bases
        self.play(
            Write(nh3),
            Create(nh3_lone_pair),
            FadeIn(nh3_label)
        )
        self.wait(0.8)
        
        self.play(
            Write(h2o),
            Create(h2o_lone_pair1),
            Create(h2o_lone_pair2),
            FadeIn(h2o_label)
        )
        self.wait(0.8)
        
        self.play(
            Write(oh),
            Create(oh_lone_pairs),
            FadeIn(oh_label)
        )
        self.wait(0.8)
        
        # Key feature label for bases
        bases_key = Text("Look for: Lone pairs!", font_size=24, color=BLUE, weight=BOLD)
        bases_key.shift(LEFT * 3.5 + DOWN * 2.8)
        self.play(Write(bases_key))
        self.wait(0.5)
        
        # ===== LEWIS ACIDS (RIGHT SIDE) - 2x2 GRID =====
        
        # TOP ROW LEFT: H⁺ (Proton)
        h_plus = MathTex("H^+", color=RED, font_size=44)
        h_plus.shift(RIGHT * 2.5 + UP * 0.2)
        
        h_plus_orbital = Circle(radius=0.22, color=RED, stroke_width=3, fill_opacity=0)
        h_plus_orbital.next_to(h_plus, UP, buff=0.2)
        
        h_plus_label = Text("Proton", font_size=20)
        h_plus_label.next_to(h_plus, DOWN, buff=0.25)
        
        # TOP ROW RIGHT: BF₃ (Boron trifluoride)
        bf3 = MathTex("BF_3", color=RED, font_size=44)
        bf3.shift(RIGHT * 4.8 + UP * 0.2)
        
        bf3_orbital = Circle(radius=0.22, color=RED, stroke_width=3, fill_opacity=0)
        bf3_orbital.next_to(bf3, UP, buff=0.2)
        
        bf3_label = Text("Boron trifluoride", font_size=18)
        bf3_label.next_to(bf3, DOWN, buff=0.25)
        
        bf3_note = Text("(incomplete octet)", font_size=16, color=YELLOW)
        bf3_note.next_to(bf3_label, DOWN, buff=0.12)
        
        # BOTTOM ROW LEFT: AlCl₃ (Aluminum chloride)
        alcl3 = MathTex("AlCl_3", color=RED, font_size=44)
        alcl3.shift(RIGHT * 2.5 + DOWN * 1.8)
        
        alcl3_orbital = Circle(radius=0.22, color=RED, stroke_width=3, fill_opacity=0)
        alcl3_orbital.next_to(alcl3, UP, buff=0.2)
        
        alcl3_label = Text("Aluminum chloride", font_size=18)
        alcl3_label.next_to(alcl3, DOWN, buff=0.25)
        
        # BOTTOM ROW RIGHT: Fe³⁺ (Iron(III) cation)
        fe3 = MathTex("Fe^{3+}", color=RED, font_size=44)
        fe3.shift(RIGHT * 4.8 + DOWN * 1.8)
        
        fe3_orbital = Circle(radius=0.22, color=RED, stroke_width=3, fill_opacity=0)
        fe3_orbital.next_to(fe3, UP, buff=0.2)
        
        fe3_label = Text("Metal cation", font_size=18)
        fe3_label.next_to(fe3, DOWN, buff=0.25)
        
        # Progressive revelation - acids
        self.play(
            Write(h_plus),
            Create(h_plus_orbital),
            FadeIn(h_plus_label)
        )
        self.wait(0.8)
        
        self.play(
            Write(bf3),
            Create(bf3_orbital),
            FadeIn(bf3_label),
            FadeIn(bf3_note)
        )
        self.wait(0.8)
        
        self.play(
            Write(alcl3),
            Create(alcl3_orbital),
            FadeIn(alcl3_label)
        )
        self.wait(0.8)
        
        self.play(
            Write(fe3),
            Create(fe3_orbital),
            FadeIn(fe3_label)
        )
        self.wait(0.8)
        
        # Key feature label for acids
        acids_key = Text("Look for: Empty orbitals\n& electron deficiency!", 
                        font_size=20, color=RED, weight=BOLD)
        acids_key.shift(RIGHT * 3.5 + DOWN * 2.75)
        self.play(Write(acids_key))
        self.wait(1)
        
        # Emphasis box for BF₃
        emphasis_box = SurroundingRectangle(
            VGroup(bf3, bf3_orbital, bf3_label, bf3_note),
            color=YELLOW,
            buff=0.2,
            stroke_width=3
        )
        
        emphasis_text = Text(
            "No H atoms needed!",
            font_size=22,
            color=YELLOW,
            weight=BOLD
        )
        emphasis_text.next_to(emphasis_box, UP, buff=0.3)
        
        # Add background rectangle for emphasis text
        emphasis_bg = SurroundingRectangle(
            emphasis_text,
            color=YELLOW,
            fill_color=BLACK,
            fill_opacity=0.85,
            buff=0.15,
            stroke_width=2
        )
        
        self.play(
            Create(emphasis_box),
            FadeIn(emphasis_bg),
            Write(emphasis_text)
        )
        self.wait(2)
        
        # Learning checkpoint
        checkpoint = Text(
            "Can you predict: Is CO₂ an acid or base?",
            font_size=24,
            color=YELLOW
        )
        checkpoint.to_edge(DOWN, buff=0.3)
        
        self.play(
            FadeOut(emphasis_box),
            FadeOut(emphasis_bg),
            FadeOut(emphasis_text),
            Write(checkpoint)
        )
        self.wait(3)
