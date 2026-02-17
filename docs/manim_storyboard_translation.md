# Manim Storyboard Translation Guide

## From Educational Concept to Manim Code

### Purpose
This guide helps translate educational storyboards and teaching objectives into Manim animation code, with focus on chemistry content but applicable to other subjects.

---

## Storyboard Element Types

### 1. Title Slides

**Storyboard:**
> "Show title: 'Lewis Acid-Base Theory' with subtitle explaining the concept"

**Manim Translation:**
```python
def construct(self):
    # Main title
    title = Text("Lewis Acid-Base Theory", font_size=44, weight=BOLD)
    self.play(Write(title))
    self.wait(1)
    
    # Scale and position
    self.play(title.animate.scale(0.7).to_edge(UP))
    
    # Subtitle
    subtitle = Text("Beyond Proton Transfer", font_size=28)
    subtitle.next_to(title, DOWN, buff=0.3)
    self.play(FadeIn(subtitle))
    self.wait(2)
```

**Key Decisions:**
- Main title: 44pt, bold
- Scale to 0.7 and move to top edge
- Subtitle: 28pt, normal weight
- Use `Write` for main title (more dramatic), `FadeIn` for subtitle

---

### 2. Side-by-Side Comparisons

**Storyboard:**
> "Compare Brønsted-Lowry theory (left) with Lewis theory (right). Show HCl + H₂O vs BF₃ + NH₃"

**Manim Translation:**
```python
# Section headers
left_header = Text("Brønsted-Lowry", font_size=36, color=YELLOW, weight=BOLD)
left_header.shift(LEFT * 3.5 + UP * 2)

right_header = Text("Lewis", font_size=36, color=BLUE, weight=BOLD)
right_header.shift(RIGHT * 3.5 + UP * 2)

# Divider
divider = Line(UP * 2.5, DOWN * 3, color=WHITE, stroke_width=2)

# Left side content
left_reaction = MathTex("HCl + H_2O", color=YELLOW, font_size=44)
left_reaction.shift(LEFT * 3.5)

# Right side content
right_reaction = MathTex("BF_3 + NH_3", color=BLUE, font_size=44)
right_reaction.shift(RIGHT * 3.5)

# Animate
self.play(Write(left_header), Write(right_header))
self.play(Create(divider))
self.wait(0.5)
self.play(Write(left_reaction), Write(right_reaction))
self.wait(2)
```

**Layout Pattern:**
- Split screen at x=0 (divider)
- Headers at y=2
- Main content at y=0 (centered vertically)
- Left content: x=-3.5, Right content: x=3.5

---

### 3. Displaying Multiple Examples

**Storyboard:**
> "Show common Lewis bases: NH₃, H₂O, OH⁻ with their lone pairs highlighted"

**Manim Translation (Grid Layout):**
```python
# Define grid positions (2x2 with bottom center for odd count)
positions = {
    'nh3': (LEFT * 5.5 + UP * 0.2),
    'h2o': (LEFT * 3.2 + UP * 0.2),
    'oh': (LEFT * 4.35 + DOWN * 1.8)  # Centered bottom
}

# Create molecules
nh3 = MathTex("NH_3", color=BLUE, font_size=56)
nh3.shift(positions['nh3'])

h2o = MathTex("H_2O", color=BLUE, font_size=56)
h2o.shift(positions['h2o'])

oh = MathTex("OH^-", color=BLUE, font_size=56)
oh.shift(positions['oh'])

# Add lone pairs (visual indicators)
nh3_lone_pair = VGroup(
    Dot(color=BLUE, radius=0.1),
    Dot(color=BLUE, radius=0.1)
).arrange(RIGHT, buff=0.15)
nh3_lone_pair.next_to(nh3, UP, buff=0.15)

# Labels
nh3_label = Text("Ammonia", font_size=20)
nh3_label.next_to(nh3, DOWN, buff=0.2)

# Progressive reveal
self.play(Write(nh3), Create(nh3_lone_pair), FadeIn(nh3_label))
self.wait(0.8)
self.play(Write(h2o), Create(h2o_lone_pairs), FadeIn(h2o_label))
self.wait(0.8)
# ... continue for each molecule
```

**Pattern Recognition:**
- 3-4 items → 2x2 grid layout
- Color code by category (BLUE for bases)
- Progressive reveal (one at a time, not all at once)
- Wait 0.8s between items for comprehension

---

### 4. Mechanism/Process Diagrams

**Storyboard:**
> "Show electron pair moving from NH₃ to BF₃ forming coordinate bond"

**Manim Translation:**
```python
# Starting molecules
nh3 = MathTex("NH_3", color=BLUE, font_size=56)
nh3.shift(LEFT * 2)

bf3 = MathTex("BF_3", color=RED, font_size=56)
bf3.shift(RIGHT * 2)

# Electron pair (dots)
electron_pair = VGroup(
    Dot(color=BLUE, radius=0.12),
    Dot(color=BLUE, radius=0.12)
).arrange(RIGHT, buff=0.1)
electron_pair.next_to(nh3, UP)

# Show reactants
self.play(Write(nh3), Write(bf3), Create(electron_pair))
self.wait(1)

# Curved arrow showing electron movement
arrow = CurvedArrow(
    nh3.get_top() + UP * 0.3,
    bf3.get_top() + UP * 0.3,
    color=GREEN,
    stroke_width=6
)
self.play(Create(arrow))
self.wait(1)

# Move electron pair
self.play(electron_pair.animate.move_to(bf3.get_top() + UP * 0.3))
self.wait(0.5)

# Form product
product = MathTex("NH_3\\!-\\!BF_3", color=GREEN, font_size=56)
product.move_to(ORIGIN)

self.play(
    FadeOut(nh3),
    FadeOut(bf3),
    FadeOut(arrow),
    FadeOut(electron_pair),
    Write(product)
)
self.wait(2)
```

**Key Elements:**
- Starting state (reactants)
- Visual indicator (arrow, electron pair)
- Motion (animate.move_to)
- Ending state (product)
- Color change (reactants → product)

---

### 5. Emphasis and Callouts

**Storyboard:**
> "Highlight BF₃ and note that it doesn't need hydrogen atoms"

**Manim Translation:**
```python
# Main content already on screen
bf3 = MathTex("BF_3", color=RED, font_size=44)
# ... (positioned earlier)

# Emphasis box
emphasis_box = SurroundingRectangle(
    bf3,  # or VGroup(bf3, label, orbital) for multiple elements
    color=YELLOW,
    buff=0.2,
    stroke_width=3
)

# Callout text with background
emphasis_text = Text(
    "No H atoms needed!",
    font_size=22,
    color=YELLOW,
    weight=BOLD
)
emphasis_text.next_to(emphasis_box, UP, buff=0.3)

emphasis_bg = SurroundingRectangle(
    emphasis_text,
    color=YELLOW,
    fill_color=BLACK,
    fill_opacity=0.85,
    buff=0.15,
    stroke_width=2
)

# Animate emphasis
self.play(
    Create(emphasis_box),
    FadeIn(emphasis_bg),
    Write(emphasis_text)
)
self.wait(2)

# Remove emphasis
self.play(
    FadeOut(emphasis_box),
    FadeOut(emphasis_bg),
    FadeOut(emphasis_text)
)
```

**Pattern:**
- SurroundingRectangle for emphasis box
- Text with semi-transparent background
- YELLOW for high contrast emphasis
- Hold for 2+ seconds
- Clean up afterward

---

### 6. Questions and Checkpoints

**Storyboard:**
> "Ask: Can you predict if CO₂ is an acid or base?"

**Manim Translation:**
```python
checkpoint = Text(
    "Can you predict: Is CO₂ an acid or base?",
    font_size=24,
    color=YELLOW
)
checkpoint.to_edge(DOWN, buff=0.3)

self.play(Write(checkpoint))
self.wait(5)  # Longer wait for thinking time

# Optional: Show answer after pause
answer = Text("Answer: Acid (electron deficient carbon)", font_size=20, color=GREEN)
answer.next_to(checkpoint, DOWN, buff=0.3)
self.play(FadeIn(answer))
self.wait(3)
```

**Pattern:**
- Questions at bottom of screen (to_edge(DOWN))
- YELLOW for attention
- Longer wait time (5s for thinking)
- Optional answer reveal

---

## Common Storyboard Phrases → Manim Patterns

### "Show X appearing"
```python
self.play(Write(x))  # Text
self.play(FadeIn(x))  # Objects
self.play(Create(x))  # Shapes/lines
```

### "Highlight X"
```python
emphasis = SurroundingRectangle(x, color=YELLOW, stroke_width=3)
self.play(Create(emphasis))
```

### "Compare X and Y"
```python
# Split screen layout
x.shift(LEFT * 3.5)
y.shift(RIGHT * 3.5)
divider = Line(UP * 2.5, DOWN * 3)
```

### "Transform X into Y"
```python
self.play(Transform(x, y))
# OR for clean replacement:
self.play(FadeOut(x), FadeIn(y))
```

### "Show multiple examples of X"
```python
# Use grid layout for 3+ items
# See grid pattern above
```

### "Emphasize this concept"
```python
self.play(Indicate(concept))  # Quick flash
# OR
self.play(concept.animate.scale(1.2))  # Grow slightly
self.wait(1)
self.play(concept.animate.scale(1/1.2))  # Return to normal
```

### "Pause to let students think"
```python
self.wait(3)  # Complex concept
self.wait(5)  # Question or problem
```

---

## Chemistry-Specific Patterns

### Drawing Molecular Structures
```python
# Simple formula
molecule = MathTex("H_2O", color=BLUE, font_size=44)

# With charge
ion = MathTex("OH^-", color=BLUE, font_size=44)
cation = MathTex("H^+", color=RED, font_size=44)

# Multiple charges
metal_ion = MathTex("Fe^{3+}", color=RED, font_size=44)
```

### Showing Lone Pairs
```python
lone_pair = VGroup(
    Dot(color=BLUE, radius=0.1),
    Dot(color=BLUE, radius=0.1)
).arrange(RIGHT, buff=0.15)
lone_pair.next_to(molecule, UP, buff=0.15)
```

### Showing Empty Orbitals
```python
orbital = Circle(radius=0.22, color=RED, stroke_width=3, fill_opacity=0)
orbital.next_to(molecule, UP, buff=0.2)
```

### Reaction Arrows
```python
# Simple arrow
arrow = Arrow(start=LEFT, end=RIGHT, color=WHITE, buff=0.5)
arrow.move_to(ORIGIN)

# With label
arrow_label = Text("heat", font_size=18)
arrow_label.next_to(arrow, UP, buff=0.1)

# Equilibrium arrows
forward_arrow = Arrow(LEFT * 2, RIGHT * 2, color=WHITE)
forward_arrow.shift(UP * 0.2)
backward_arrow = Arrow(RIGHT * 2, LEFT * 2, color=WHITE)
backward_arrow.shift(DOWN * 0.2)
```

### Curved Arrows (Mechanisms)
```python
curved_arrow = CurvedArrow(
    start_point=molecule1.get_top(),
    end_point=molecule2.get_top(),
    color=GREEN,
    stroke_width=6
)
```

---

## Timing Guidelines

### Reading Time Calculation
```python
def calculate_wait_time(text_object):
    """
    Formula: (word_count / 3) + base_time
    3 words per second is comfortable reading
    """
    text = text_object.text
    word_count = len(text.split())
    
    # Add base time for comprehension
    if word_count <= 3:
        base_time = 1.0
    elif word_count <= 8:
        base_time = 1.5
    else:
        base_time = 2.0
    
    wait_time = (word_count / 3) + base_time
    return wait_time

# Usage
title = Text("Lewis Acids & Bases")
self.play(Write(title))
self.wait(calculate_wait_time(title))
```

### Animation Speed Standards
```python
# Quick transitions
run_time=0.5   # Simple fades, small movements

# Standard animations
run_time=1.0   # Most transitions

# Slow, detailed animations  
run_time=2.0   # Complex transformations

# Very slow
run_time=3.0   # Only for special emphasis
```

---

## Scene Structure Template

```python
class MyScene(Scene):
    def construct(self):
        # 1. TITLE (3-5 seconds)
        title = self.create_title("Scene Title")
        
        # 2. SETUP (5-10 seconds)
        # Introduce main elements
        
        # 3. MAIN CONTENT (20-40 seconds)
        # Core teaching, demonstrations
        
        # 4. EMPHASIS (5-10 seconds)
        # Highlight key takeaway
        
        # 5. CHECKPOINT (5-8 seconds)
        # Question or summary
        
        # Total: 38-73 seconds per scene
        # Target: ~60 seconds (1 minute) per major concept
        
    def create_title(self, text):
        """Reusable title pattern"""
        title = Text(text, font_size=44, weight=BOLD)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.scale(0.7).to_edge(UP))
        return title
```

---

## Storyboard Analysis Checklist

When given a storyboard, ask:

### Content Questions
- [ ] What's the main concept being taught?
- [ ] How many distinct elements need to appear?
- [ ] Are there comparisons (side-by-side) or examples (grid)?
- [ ] What needs emphasis or highlighting?
- [ ] Are there any questions or checkpoints?

### Visual Questions
- [ ] What colors represent different concepts?
- [ ] What layout pattern fits the content? (split, grid, stack, center)
- [ ] Do any elements need special indicators? (arrows, dots, circles)
- [ ] Where should text labels go?
- [ ] What's the hierarchy? (title > header > content > annotations)

### Timing Questions
- [ ] How long should each element be visible?
- [ ] What's the appropriate wait time for reading?
- [ ] Should elements appear progressively or all at once?
- [ ] When should emphasis happen?
- [ ] How long for questions/thinking time?

### Accessibility Questions
- [ ] Are all text sizes adequate? (18pt+ preferred)
- [ ] Do colors have sufficient contrast?
- [ ] Are text overlays needed for any complex backgrounds?
- [ ] Is information conveyed through multiple channels (not color alone)?

---

## Example: Full Storyboard Translation

### Storyboard Input
```
Section: "The Players - Acids vs Bases"
Duration: ~90 seconds

1. Show title "Common Lewis Acids & Bases"
2. Split screen: "Lewis Bases" (left, blue) vs "Lewis Acids" (right, red)
3. Left side: Show NH₃, H₂O, OH⁻ with lone pairs
   - Label each compound
   - Add note "Look for: Lone pairs!"
4. Right side: Show H⁺, BF₃, AlCl₃, Fe³⁺ with empty orbitals
   - Label each compound
   - Add note "Look for: Empty orbitals & electron deficiency!"
5. Emphasize BF₃ with yellow box
   - Callout: "No H atoms needed!"
6. End with question: "Can you predict: Is CO₂ an acid or base?"
```

### Manim Code Structure
```python
class ThePlayers(Scene):
    def construct(self):
        # 1. Title (5s)
        title = Text("Common Lewis Acids & Bases", font_size=44, weight=BOLD)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.scale(0.7).to_edge(UP))
        
        # 2. Split screen headers (5s)
        bases_header = Text("Lewis Bases", font_size=36, color=BLUE, weight=BOLD)
        bases_header.shift(LEFT * 3.5 + UP * 2)
        
        acids_header = Text("Lewis Acids", font_size=36, color=RED, weight=BOLD)
        acids_header.shift(RIGHT * 3.5 + UP * 2)
        
        divider = Line(UP * 2.5, DOWN * 3, color=WHITE, stroke_width=2)
        
        self.play(Write(bases_header), Write(acids_header), Create(divider))
        self.wait(0.5)
        
        # 3. Left side bases (25s)
        # [Grid layout code for NH₃, H₂O, OH⁻]
        # Progressive reveal with wait(0.8) between each
        
        # Key feature label
        bases_key = Text("Look for: Lone pairs!", font_size=24, color=BLUE, weight=BOLD)
        bases_key.shift(LEFT * 3.5 + DOWN * 2.8)
        self.play(Write(bases_key))
        self.wait(0.5)
        
        # 4. Right side acids (30s)
        # [Grid layout code for H⁺, BF₃, AlCl₃, Fe³⁺]
        # Progressive reveal with wait(0.8) between each
        
        # Key feature label
        acids_key = Text("Look for: Empty orbitals\\n& electron deficiency!", 
                        font_size=20, color=RED, weight=BOLD)
        acids_key.shift(RIGHT * 3.5 + DOWN * 2.75)
        self.play(Write(acids_key))
        self.wait(0.5)
        
        # 5. Emphasis (10s)
        emphasis_box = SurroundingRectangle(bf3_group, color=YELLOW, buff=0.2, stroke_width=3)
        emphasis_text = Text("No H atoms needed!", font_size=22, color=YELLOW, weight=BOLD)
        emphasis_text.next_to(emphasis_box, UP, buff=0.3)
        emphasis_bg = SurroundingRectangle(emphasis_text, color=YELLOW, 
                                          fill_color=BLACK, fill_opacity=0.85)
        
        self.play(Create(emphasis_box), FadeIn(emphasis_bg), Write(emphasis_text))
        self.wait(2)
        
        # 6. Checkpoint (8s)
        checkpoint = Text("Can you predict: Is CO₂ an acid or base?",
                         font_size=24, color=YELLOW)
        checkpoint.to_edge(DOWN, buff=0.3)
        
        self.play(
            FadeOut(emphasis_box), FadeOut(emphasis_bg), FadeOut(emphasis_text),
            Write(checkpoint)
        )
        self.wait(3)
        
        # Total: ~83 seconds (within target)
```

---

## Quick Reference: Storyboard Keywords

| Keyword | Manim Pattern | Notes |
|---------|---------------|-------|
| "Show", "Display" | `Write()`, `FadeIn()` | Text vs objects |
| "Compare", "vs" | Split screen layout | Divider at x=0 |
| "Examples", "List" | Grid layout | 2x2 for 3-4 items |
| "Highlight", "Emphasize" | `SurroundingRectangle` | YELLOW, stroke_width=3 |
| "Transform", "Becomes" | `Transform()` or `FadeOut`+`FadeIn` | Clean replacement often better |
| "Step", "Then" | Progressive reveal | `wait()` between steps |
| "Question", "Checkpoint" | Text at bottom, long wait | 5s wait time |
| "Note", "Label" | `next_to()` with buff | Font size 18-20 |
| "Arrow", "Flow" | `Arrow()` or `CurvedArrow()` | Mechanisms use curved |
| "Pause", "Wait" | `self.wait()` | 3-5s for comprehension |

---

This translation guide will improve with each project. Add patterns as you discover them!
