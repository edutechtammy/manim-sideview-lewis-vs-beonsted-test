# Manim ADA Compliance Guide

## WCAG 2.1 Standards for Educational Video

### Contrast Ratio Requirements

**WCAG AA Standards (Minimum for educational institutions):**
- Normal text (< 18pt or < 14pt bold): **4.5:1** minimum
- Large text (≥ 18pt or ≥ 14pt bold): **3:1** minimum

**WCAG AAA Standards (Enhanced, recommended):**
- Normal text: **7:1** minimum
- Large text: **4.5:1** minimum

### Testing Color Contrast

#### Approved Manim Colors on Black Background

| Color | Hex | Contrast Ratio | Status | Use Case |
|-------|-----|----------------|--------|----------|
| WHITE | #FFFFFF | 21:1 | ✅ AAA | All text sizes |
| YELLOW | #FFFF00 | 19.56:1 | ✅ AAA | All text sizes, emphasis |
| GREEN | #83C167 | 9.13:1 | ✅ AAA | All text sizes |
| BLUE | #58C4DD | 7.54:1 | ✅ AAA | All text sizes |
| RED | #FC6255 | 4.71:1 | ✅ AA | Large text only (≥18pt) |
| ORANGE | #FF8C00 | 3.08:1 | ⚠️ AA | Large bold only (≥14pt), avoid for critical info |

#### Color Usage Rules
```python
# ✅ GOOD: WHITE, YELLOW, GREEN, BLUE for all text
title = Text("Main Title", color=WHITE, font_size=44)
label = Text("Ammonia", color=BLUE, font_size=20)
emphasis = Text("Important!", color=YELLOW, font_size=22)

# ⚠️ CAUTION: RED only for large text
header = Text("Lewis Acids", color=RED, font_size=36)  # OK
small_note = Text("note", color=RED, font_size=14)  # ❌ FAIL

# ❌ AVOID: ORANGE for important information
critical = Text("Warning", color=ORANGE, font_size=16)  # FAIL
decorative = Text("(optional note)", color=ORANGE, font_size=18, weight=BOLD)  # Borderline
```

### Font Size Requirements

#### Minimum Sizes by Content Type
```python
# Critical teaching content
TEACHING_CONTENT_MIN = 20  # Never go below 20pt for primary info

# Supporting labels
LABEL_MIN = 18  # Compound names, descriptions

# Annotations and notes
ANNOTATION_MIN = 16  # Secondary information

# Absolute minimum (avoid if possible)
ABSOLUTE_MIN = 14  # Use only for non-critical decorative text
```

#### Font Size Impact on Contrast
- **Font size ≥ 18pt**: Can use colors with 3:1 contrast (RED, ORANGE)
- **Font size < 18pt**: Requires 4.5:1 contrast (WHITE, YELLOW, GREEN, BLUE only)
- **Bold text ≥ 14pt**: Treated as "large text" (3:1 acceptable)

### Text Readability Best Practices

#### Background Techniques
```python
# 1. Semi-transparent black background
bg_rect = SurroundingRectangle(
    text,
    color=YELLOW,           # Border for emphasis
    fill_color=BLACK,       # Solid background
    fill_opacity=0.85,      # Mostly opaque (85%)
    buff=0.15,
    stroke_width=2
)

# 2. Full opacity for critical information
critical_bg = SurroundingRectangle(
    text,
    color=WHITE,
    fill_color=BLACK,
    fill_opacity=1.0,       # 100% opaque
    buff=0.2,
    stroke_width=3
)

# 3. No background only when on clear, solid black areas
# Avoid overlaying text on complex graphics without backgrounds
```

#### Text Weight and Clarity
```python
# Use bold for emphasis and headers
title = Text("Section Title", weight=BOLD, font_size=36)

# Use normal weight for body content (better readability)
content = Text("Explanation text", weight=NORMAL, font_size=20)

# Avoid thin/light weights entirely
# ❌ text = Text("Hard to read", weight=THIN)
```

### Color Blindness Considerations

#### Types of Color Blindness
1. **Deuteranopia** (Red-Green, most common ~5% of males)
2. **Protanopia** (Red-Green, ~1% of males)
3. **Tritanopia** (Blue-Yellow, rare ~0.01%)

#### Safe Color Combinations
```python
# ✅ SAFE: Differentiable by all types
contrast_pairs = [
    (BLUE, YELLOW),      # Excellent for all types
    (BLUE, WHITE),       # Excellent for all types
    (RED, BLUE),         # Good distinction
    (GREEN, YELLOW),     # Good distinction
    (RED, YELLOW),       # Good distinction
]

# ⚠️ CAUTION: May be problematic
risky_pairs = [
    (RED, GREEN),        # Deuteranopia/Protanopia confusion
    (BLUE, GREEN),       # Moderate risk
]

# SOLUTION: Never rely on color alone
# - Use shapes (circles vs squares)
# - Use labels (text descriptions)
# - Use position (left vs right, top vs bottom)
# - Use patterns (solid vs dashed)
```

#### Multi-sensory Information Design
```python
# ❌ BAD: Color only
blue_molecule = MathTex("NH_3", color=BLUE)  # Only color indicates it's a base

# ✅ GOOD: Color + Label + Position
blue_molecule = MathTex("NH_3", color=BLUE)
label = Text("Base (electron donor)", color=BLUE)
label.next_to(blue_molecule, DOWN)
# Plus positioned on "Bases" side of screen
```

### Animation Timing for Cognitive Load

#### Reading Time Formulas
```python
# Basic formula: (word_count / 3) + 1 second
# 3 words per second is comfortable reading speed

def calculate_reading_time(text, complexity="normal"):
    word_count = len(text.split())
    
    if complexity == "simple":
        wps = 4  # Words per second
        base_time = 0.5
    elif complexity == "normal":
        wps = 3
        base_time = 1.0
    elif complexity == "complex":
        wps = 2
        base_time = 1.5
    
    reading_time = (word_count / wps) + base_time
    return reading_time

# Examples:
# "Lewis Acids" (2 words, simple): 1.0 seconds
# "Electron pair acceptors" (3 words, normal): 2.0 seconds
# "Incomplete octet structure" (3 words, complex): 3.0 seconds
```

#### Wait Time Guidelines
```python
# After presenting new concept
self.wait(3)  # Minimum for complex chemistry concepts

# After simple label
self.wait(1)  # Sufficient for "Ammonia"

# After question or checkpoint
self.wait(5)  # Allow thinking time

# During transformation (give context)
self.play(Transform(mol1, mol2))
self.wait(2)  # Let viewer understand what changed
```

### Seizure and Motion Safety

#### Flashing Content
- **Never flash** between colors more than 3 times per second
- **Avoid** rapid color transitions (< 0.3 seconds between changes)
- **Limit** intense strobing effects

```python
# ❌ DANGEROUS: Rapid flashing
self.play(FadeIn(obj), run_time=0.1)
self.play(FadeOut(obj), run_time=0.1)
# Repeating this creates flashing

# ✅ SAFE: Smooth transitions
self.play(FadeIn(obj), run_time=0.5)
self.wait(1)
self.play(FadeOut(obj), run_time=0.5)
```

#### Animation Speed
```python
# Comfortable animation speeds
slow_animation = 2.0      # Detailed demonstrations
normal_animation = 1.0    # Standard transitions
quick_animation = 0.5     # Simple fades

# Avoid
too_fast = 0.1           # Jarring, hard to follow
```

### Testing Checklist

#### Pre-Production
- [ ] Color palette selected from approved high-contrast colors
- [ ] Font sizes meet minimum standards (18pt+ for labels, 20pt+ for content)
- [ ] Layout tested for element overlap
- [ ] Text backgrounds planned for complex areas

#### During Development (Low Quality Renders)
- [ ] All text readable at 480p
- [ ] No overlapping elements
- [ ] Timing allows for reading comprehension
- [ ] Color-blind simulation tested (use online tools)

#### Final Review (High Quality Render)
- [ ] All text readable at 1080p on various screen sizes
- [ ] Contrast ratios verified with checker tool
- [ ] Font sizes measured in final output (export frame, check actual size)
- [ ] Text backgrounds sufficiently opaque (85%+ for overlays)
- [ ] No flashing or rapid motion issues
- [ ] Timing appropriate for target audience

### Contrast Checking Tools

#### Online Tools (Export frame as PNG)
1. **WebAIM Contrast Checker**: https://webaim.org/resources/contrastchecker/
2. **Coolors Contrast Checker**: https://coolors.co/contrast-checker
3. **Color Review**: https://color.review/

#### How to Test
```bash
# 1. Export a frame from rendered video
ffmpeg -i video.mp4 -ss 00:00:05 -vframes 1 frame.png

# 2. Use color picker to get hex values from text and background

# 3. Enter values into contrast checker

# 4. Verify ratio meets standards:
#    - 4.5:1 for normal text
#    - 3:1 for large text
```

### Quick Reference: ADA-Compliant Defaults

```python
# Safe defaults for all content
DEFAULT_TEXT_COLOR = WHITE
DEFAULT_TEXT_SIZE = 20
DEFAULT_TITLE_SIZE = 44
DEFAULT_HEADER_SIZE = 36

# Color coding with adequate contrast
CATEGORY_COLORS = {
    'primary': WHITE,      # 21:1 - Main text
    'emphasis': YELLOW,    # 19.56:1 - Highlights
    'positive': GREEN,     # 9.13:1 - Products, correct answers
    'neutral': BLUE,       # 7.54:1 - Bases, neutral concepts
    'large_only': RED,     # 4.71:1 - Headers only (36pt+)
}

# Background overlay settings
OVERLAY_BG = {
    'color': BLACK,
    'opacity': 0.85,       # Minimum 85%
    'buff': 0.15,
    'stroke_width': 2,
    'stroke_color': YELLOW  # Or match text color
}

# Reading time multipliers
READING_TIME = {
    'simple': 1.0,         # Familiar terms
    'normal': 2.0,         # Standard concepts
    'complex': 3.0,        # New/difficult concepts
    'problem': 5.0,        # Questions requiring thought
}
```

### Legal Compliance Notes

#### Section 508 (US Federal Standard)
- Electronic content must be accessible to people with disabilities
- Applies to educational institutions receiving federal funding
- Requires equivalent access to information

#### ADA Title II (US Public Entities)
- Public schools and universities must provide accessible materials
- Digital content included under ADA as of 2010 DOJ guidance

#### WCAG 2.1 Level AA (International Standard)
- Adopted by many countries (EU, Canada, Australia)
- Level AA is minimum for educational compliance
- Level AAA recommended but not always required

#### Best Practice
When in doubt, aim for WCAG AAA standards (7:1 contrast, 18pt+ text) for educational content. This provides the widest accessibility and reduces legal risk.
