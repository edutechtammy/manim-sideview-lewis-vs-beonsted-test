# Manim Design System

## Color Palette (ADA Compliant)

### Primary Colors
- **Background**: `BLACK` (#000000)
- **Primary Text**: `WHITE` (#FFFFFF) - Contrast ratio: 21:1 ✓
- **Lewis Bases/Electron Donors**: `BLUE` (#58C4DD) - Contrast ratio: 7.5:1 ✓
- **Lewis Acids/Electron Acceptors**: `RED` (#FC6255) - Contrast ratio: 4.7:1 ✓
- **Brønsted/Protons**: `YELLOW` (#FFFF00) - Contrast ratio: 19.6:1 ✓
- **Products/Adducts**: `GREEN` (#83C167) - Contrast ratio: 9.1:1 ✓
- **Emphasis/Highlights**: `YELLOW` (#FFFF00) - Contrast ratio: 19.6:1 ✓

### Avoid
- **ORANGE** on black background - Poor contrast (~3:1), fails ADA for normal text
- Dark blues, dark reds below 4.5:1 contrast ratio

### Contrast Requirements
- **Normal text (< 18pt)**: Minimum 4.5:1 contrast ratio
- **Large text (≥ 18pt)**: Minimum 3:1 contrast ratio
- **Target for educational content**: Aim for 7:1 or higher when possible

## Typography Scale

### Hierarchy
```python
# Titles
title_size = 44          # Main scene titles
header_size = 36         # Section headers
subheader_size = 28      # Subsection headers

# Body Content
body_large = 24          # Primary content text
body_standard = 20       # Standard labels and descriptions
body_small = 18          # Secondary information

# Annotations
annotation_large = 16    # Important notes
annotation_small = 14    # Minimal use, only for non-critical info

# Chemical Formulas (MathTex)
formula_large = 56       # Main molecules in focus
formula_standard = 44    # Supporting molecules
formula_small = 36       # Minimal context
```

### Font Weights
- **BOLD**: Titles, headers, emphasis text
- **Normal**: Body text, labels, annotations

### Minimum Sizes
- Never use text smaller than 14pt in final high-quality renders
- Prefer 16pt+ for accessibility
- 20pt+ for primary teaching content

## Layout Templates

### 1. Split Screen (Left/Right Comparison)
```python
# Left side content
left_x = -3.5 to -4.5
# Right side content  
right_x = 3.5 to 4.5
# Vertical divider
divider_x = 0
```

### 2. 2x2 Grid Layout
```python
# Top row
top_y = 0.2 to 0.8
# Bottom row
bottom_y = -1.2 to -1.8
# Left column
left_x = -5.5 to -4.5 (bases) or 2.5 (acids)
# Right column
right_x = -3.2 to -3.0 (bases) or 4.8 (acids)
```

### 3. Vertical Stack

## Visual Isolation: Background Rectangles for Complex Elements

### Critical Rule: Always Provide Background Isolation for Overlapping Content

**Problem:** Tables, text boxes, and complex elements placed over other content (reactions, formulas, animations) create visual noise that makes the foreground content difficult or impossible to read, even if font sizes are correct.

**Solution:** Create opaque or semi-transparent background rectangles behind any element that might overlap with other content.

### When to Use Background Isolation

Use background rectangles in these scenarios:
1. **Tables** - Always, as they typically contain multiple rows/columns of text
2. **Text overlays** - Emphasis boxes, callouts, annotations over animations
3. **Multi-line text blocks** - Any paragraph or list over complex visuals
4. **Comparison boxes** - Side-by-side text that sits over reactions or diagrams

### Pattern: Dynamic Background Creation

**Step 1: Create the foreground element first**
```python
# Example: Table
table = Table(
    table_data,
    include_outer_lines=True,
    line_config={"stroke_width": 2, "color": WHITE}
).scale(0.55)
table.to_edge(DOWN).shift(UP * 0.5)
```

**Step 2: Measure its dimensions**
```python
table_width = table.width
table_height = table.height
```

**Step 3: Create background with padding**
```python
table_bg = Rectangle(
    width=table_width + 0.4,   # Add 0.2 padding per side
    height=table_height + 0.4,  # Add 0.2 padding top/bottom
    fill_color=BLACK,
    fill_opacity=0.85,          # 85% opaque blocks underlying content
    stroke_width=0              # No border (element has its own)
)
table_bg.move_to(table.get_center())
```

**Step 4: Animate background before foreground**
```python
self.play(FadeIn(table_bg))   # Background first
self.play(Create(table))       # Then foreground element
```

### Opacity Guidelines

**For different background scenarios:**
- **85% opacity (0.85)**: Standard for blocking text/reactions underneath
- **90-95% opacity**: When you need complete isolation (very busy backgrounds)
- **70-80% opacity**: When you want slight hint of underlying content visible
- **15-30% opacity**: DO NOT USE - insufficient isolation, creates visual confusion

### Padding Guidelines

**Recommended padding around elements:**
- **Tables**: 0.3-0.5 units on all sides
- **Text boxes**: 0.4-0.6 units horizontal, 0.2-0.4 units vertical
- **Emphasis boxes**: Larger padding (0.5-1.0 units) for visual breathing room
- **Compact annotations**: Minimal padding (0.2 units) when space is tight

### Why This Matters

**Without background isolation:**
- Table text competes with reaction equations behind it
- "What to watch" overlaps with "H⁺ movement"
- Color-coded columns blend with underlying colored formulas
- Cognitive load increases - students must mentally separate layers

**With background isolation:**
- Clean visual hierarchy - foreground is clearly distinct from background
- No competing text or visual elements
- Professional appearance
- Reduced cognitive load - information is clearly presented

### Common Mistake: Forgetting Background When Content Changes

```python
# ❌ Problem: Added table without considering what's underneath
self.play(Create(table))  # Table appears over reactions - unreadable

# ✅ Solution: Always ask "What's beneath this element?"
# If answer is "other content", add background first
table_bg = Rectangle(...)
self.play(FadeIn(table_bg))
self.play(Create(table))
```

### Design Checklist Before Implementing

Before coding any table, text box, or overlay element, ask:
1. ✓ Is there other content beneath this position?
2. ✓ Will the foreground element be readable with background showing through?
3. ✓ Do I need a background rectangle for isolation?
4. ✓ What opacity level provides complete isolation?
5. ✓ How much padding creates comfortable visual separation?

**Default assumption:** If in doubt, add background. Better to have clean isolation than discover readability issues after rendering.

### 3. Vertical Stack
```python
# Title area
title_y = 3.0 to 3.5
# Content sections (evenly spaced)
section_spacing = 1.5 to 2.0 units between elements
```

### 4. Center Focus
```python
# Main content
center_x = 0
center_y = 0
# Supporting elements
support_distance = 3.0 to 4.0 units from center
```

## Spacing Standards

### Buffers
```python
# Between elements
small_buff = 0.15       # Dots, small symbols
medium_buff = 0.25      # Labels to formulas
large_buff = 0.5        # Between major sections

# Edge margins
edge_margin = 0.5       # Minimum distance from screen edge
safe_margin = 1.0       # Recommended distance from edge
```

### Element Sizing
```python
# Circles (orbitals, emphasis)
small_circle = 0.15     # Decorative
standard_circle = 0.22  # Orbital representation
large_circle = 0.4      # Major emphasis

# Dots (lone pairs, electrons)
dot_radius = 0.1        # Standard electron representation
dot_spacing = 0.15      # Between paired dots
```

## Animation Standards

### Timing
```python
# Transitions
quick_transition = 0.5   # Simple fades
standard_transition = 1.0 # Most animations
emphasis_hold = 2.0      # Important concepts
reading_time = 3.0       # Complex information
```

### Common Patterns
1. **Write** - For text appearing
2. **FadeIn** - For objects appearing softly
3. **Create** - For drawing shapes/lines
4. **Transform** - For morphing between states
5. **Wait** - Strategic pauses for comprehension

## Quality Settings

### Development (Quick Preview)
```bash
-pql  # 480p15 - Fast rendering for testing
```

### Production (Final Delivery)
```bash
-qh   # 1080p60 - Standard high quality
-qk   # 2160p60 - 4K for premium content
```

### When to Use Each
- **-pql**: All initial development, layout testing, overlap checking
- **-qh**: Final review, ADA compliance testing, delivery for most platforms
- **-qk**: Premium content, large screen displays, archival quality

## Text Overlay Best Practices

### Background Rectangles
```python
# For text over complex backgrounds
bg_rect = SurroundingRectangle(
    text_object,
    color=YELLOW,           # Border color
    fill_color=BLACK,       # Background color
    fill_opacity=0.85,      # Semi-transparent
    buff=0.15,              # Padding around text
    stroke_width=2          # Border thickness
)
```

### Positioning Strategy
1. **Prefer clear space** - Position text where nothing else exists
2. **Use backgrounds** - Add semi-transparent backgrounds when overlaps unavoidable
3. **Increase font size** - Larger text is always more readable than smaller text on busy backgrounds

## Responsive Design Principles

### 16:9 Safe Zones
```python
# Horizontal safe zone
x_min = -6.5
x_max = 6.5

# Vertical safe zone  
y_min = -3.5
y_max = 3.5

# Critical content zone (always visible)
x_critical = -6.0 to 6.0
y_critical = -3.0 to 3.0
```

### Element Density Rules
- Maximum 8-10 distinct elements per screen
- Minimum 1.0 unit separation between unrelated elements
- Use grid layouts when displaying 4+ similar items

## Accessibility Checklist

Before final render:
- [ ] All text is 16pt or larger (14pt absolute minimum)
- [ ] Color contrast ratios meet WCAG AA standards (4.5:1 normal, 3:1 large)
- [ ] Important text has semi-transparent backgrounds if over complex visuals
- [ ] No reliance on color alone to convey information
- [ ] Text is readable at 1080p resolution
- [ ] Animation timing allows for reading comprehension (3-5 seconds for complex concepts)
- [ ] Color combinations tested for colorblind accessibility

## Common Color Combinations (Approved)

### On Black Background
- ✅ WHITE text (21:1)
- ✅ YELLOW text (19.6:1)
- ✅ GREEN text (9.1:1)
- ✅ BLUE text (7.5:1)
- ✅ RED text (4.7:1) - use for headers/large text only
- ⚠️ ORANGE text (3:1) - large text only, avoid for critical info
- ❌ Dark colors - avoid

### Color Pairing Rules
- Blue + Red: Good contrast, use for comparing opposing concepts
- Yellow + Blue: Excellent contrast, use for emphasis on bases
- Yellow + Red: Excellent contrast, use for emphasis on acids
- Green + Yellow: Good contrast, use for products with emphasis

## Flowchart and Directional Arrow Guidelines

### Critical Pedagogical Rule: Arrow Endpoints Must Be Visually Clear

**Problem:** When arrows terminate directly ON TOP OF text or pierce through text elements, students cannot clearly trace the logical flow. The visual relationship between decision points and outcomes becomes ambiguous.

**Why This Matters:**
- Students need to follow visual pathways to understand sequences and logic
- Arrow endpoints indicate "what happens next" or "where to look"
- Overlapping arrows and text break the narrative thread

### Arrow Termination Rules

1. **Arrows TO text elements:**
   - Terminate ABOVE the text with clear spacing (0.3-0.5 unit buffer minimum)
   - OR connect to a container (box/rectangle) that surrounds the text
   - Never have arrowhead overlap the first line of text

2. **Arrows FROM text elements:**
   - Originate from clear anchor points (edges of boxes, not middle of text)
   - Use container rectangles around decision text for professional appearance

3. **Arrow spacing verification:**
   ```python
   # BAD: Arrow pierces through text
   arrow = Arrow(start, text_element.get_center())  # Overlaps text
   
   # GOOD: Arrow terminates above text with spacing
   arrow = Arrow(start, text_element.get_top() + UP * 0.3)  # Clear endpoint
   
   # BETTER: Arrow points to container
   text_box = Rectangle(around text)
   arrow = Arrow(start, text_box.get_top())  # Points to box, not text
   ```

### Flowchart-Specific Patterns

**Decision Diamonds/Boxes:**
- Always put decision text inside a container (rectangle or diamond shape)
- Arrows should connect to container edges, not floating text
- Use `.get_left()`, `.get_right()`, `.get_bottom()` for clean connection points

**Path Labels (YES/NO):**
- Position labels BESIDE arrows, not on top of them
- Use `.next_to(arrow.get_start(), direction, buff=0.2)` for consistent spacing

**Outcome Boxes:**
- If an arrow points to an outcome, ensure the outcome text is in a box/rectangle
- Arrow should terminate at box edge or slightly above with spacing

### Before-Implementation Checklist for Flowcharts

Ask yourself:
1. Can a student clearly trace each arrow from start to endpoint?
2. Is there visual space between arrowheads and text?
3. Are decision points clearly distinguished from outcomes?
4. Do arrows connect to box edges rather than floating text?
5. Can you follow the "YES" and "NO" paths without confusion?

### Common Mistake: Arrow-Text Overlap

**Symptom:** Arrowhead appears to pierce through or sit on top of text
**Diagnosis:** Arrow endpoint position set to text center or insufficient buffer
**Fix:** 
```python
# Instead of:
arrow = Arrow(start, text.get_center())

# Use:
arrow = Arrow(start, text.get_top() + UP * 0.4)  # Terminates above with spacing
# Or create a container first:
container = Rectangle(width=text.width + 1.0, height=text.height + 0.6)
container.move_to(text.get_center())
arrow = Arrow(start, container.get_top())  # Points to container
```

### Debugging Arrow Positioning

If you see arrow-text overlap in screenshots:
1. Identify WHERE the arrow endpoint is (get_center, get_top, etc.)
2. Measure visual spacing - should see 0.3-0.5 units of black space
3. Adjust endpoint position HIGHER (add UP * X) or connect to container
4. Re-render and verify with close-up screenshot

**Pattern Recognition Trigger:** Any time you write `Arrow(..., text_element.get_X())` where X puts the arrow near text, verify spacing in rendered output.
