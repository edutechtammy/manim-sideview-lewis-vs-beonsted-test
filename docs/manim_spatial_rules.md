# Manim Spatial Rules & Positioning

## Coordinate System Fundamentals

### Screen Boundaries (16:9 aspect ratio)
```python
# Standard Manim coordinate system
# Origin (0, 0) is at screen center

# Horizontal boundaries
LEFT_EDGE = -7.0    # Absolute edge
LEFT_SAFE = -6.0    # Recommended boundary
CENTER_X = 0.0
RIGHT_SAFE = 6.0    # Recommended boundary
RIGHT_EDGE = 7.0    # Absolute edge

# Vertical boundaries
TOP_EDGE = 4.0      # Absolute edge
TOP_SAFE = 3.5      # Recommended boundary (below top margin)
CENTER_Y = 0.0
BOTTOM_SAFE = -3.0  # Recommended boundary (above bottom margin)
BOTTOM_EDGE = -4.0  # Absolute edge

# Title positioning
TITLE_Y = 3.5       # Scaled titles at top edge
HEADER_Y = 2.5      # Section headers below title
```

## Element Sizing Guidelines

### Text Elements
```python
# Width estimation (approximate)
# Character width ≈ font_size * 0.5 pixels
# Manim unit ≈ 100 pixels at 1080p

def estimate_text_width(text, font_size):
    """Rough estimate for positioning"""
    char_count = len(text)
    pixel_width = char_count * font_size * 0.5
    manim_units = pixel_width / 100
    return manim_units

# Examples:
# "Lewis Acids" at font_size=36: ~6.5 Manim units
# "Ammonia" at font_size=20: ~1.4 Manim units
```

### MathTex Elements
```python
# MathTex sizing (more compact than Text)
# Subscripts/superscripts add minimal width
# Formula width ≈ (base_chars * font_size * 0.4) / 100

# Examples at font_size=44:
# "H^+" : ~0.4 units
# "NH_3" : ~0.8 units  
# "BF_3" : ~0.8 units
# "AlCl_3" : ~1.2 units
# "Fe^{3+}" : ~1.0 units
```

### Shape Elements
```python
# Circles
small_radius = 0.15      # Width: 0.3 units
standard_radius = 0.22   # Width: 0.44 units
large_radius = 0.4       # Width: 0.8 units

# Rectangles/Boxes
# Use SurroundingRectangle with buff to auto-size
standard_buff = 0.15
emphasis_buff = 0.2
```

## Layout Patterns

### Split-Screen Layout
```python
# Equal left/right division
# Total usable width: ~12 units (-6 to +6)
# Divider: x=0

# Left content area
left_content_center = -3.5
left_content_range = (-6.0, -1.0)

# Right content area  
right_content_center = 3.5
right_content_range = (1.0, 6.0)

# Vertical divider
divider = Line(UP * 2.5, DOWN * 3, color=WHITE, stroke_width=2)
divider.move_to(0)  # x=0
```

### 2x2 Grid Layout
```python
# For displaying 4 items in organized grid
# Horizontal spacing: 2.3-2.5 units between column centers
# Vertical spacing: 2.0-2.6 units between row centers

# Example: Left side (Lewis Bases)
grid_left = {
    'top_left': (-5.5, 0.2),      # NH₃
    'top_right': (-3.2, 0.2),     # H₂O
    'bottom_center': (-4.35, -1.8) # OH⁻ (centered)
}

# Example: Right side (Lewis Acids)
grid_right = {
    'top_left': (2.5, 0.2),       # H⁺
    'top_right': (4.8, 0.2),      # BF₃
    'bottom_left': (2.5, -1.8),   # AlCl₃
    'bottom_right': (4.8, -1.8)   # Fe³⁺
}

# Column spacing
left_col_spacing = 2.3   # units between columns
right_col_spacing = 2.3  # units between columns

# Row spacing
row_spacing = 2.0 to 2.6  # units between rows (adjust based on element size)
```

### 3x2 Grid (6 items)
```python
# For denser content
column_width = 4.0  # Total width per column
row_height = 2.0    # Total height per row

positions = [
    (-4.0, 1.5),   # Top-left
    (0.0, 1.5),    # Top-center
    (4.0, 1.5),    # Top-right
    (-4.0, -1.5),  # Bottom-left
    (0.0, -1.5),   # Bottom-center
    (4.0, -1.5),   # Bottom-right
]
```

### Vertical Stack
```python
# Single column, multiple items
center_x = 0.0  # or offset for left/right alignment
start_y = 2.0   # Top of stack
item_spacing = 1.5  # Distance between items

def stack_position(index, start_y, spacing):
    return (center_x, start_y - (index * spacing))

# Example for 4 items:
# Item 0: (0, 2.0)
# Item 1: (0, 0.5)
# Item 2: (0, -1.0)
# Item 3: (0, -2.5)
```

## Overlap Prevention

### Minimum Separation Rules
```python
# Between unrelated elements
min_separation = 0.5  # Manim units

# Between related elements (e.g., label and formula)
related_separation = 0.25  # Via next_to() with buff

# Between grid cells
grid_cell_margin = 0.3  # Minimum space between cells
```

### Bounding Box Calculation
```python
# Estimate element bounding box
def estimate_bounds(element_type, content, font_size):
    if element_type == "Text":
        width = len(content) * font_size * 0.5 / 100
        height = font_size / 100 * 1.2  # Include ascenders/descenders
    elif element_type == "MathTex":
        width = len(content) * font_size * 0.4 / 100
        height = font_size / 100
    elif element_type == "Circle":
        width = height = content * 2  # content is radius
    
    return (width, height)

# Check for overlap
def check_overlap(pos1, bounds1, pos2, bounds2, min_sep=0.5):
    x1, y1 = pos1
    w1, h1 = bounds1
    x2, y2 = pos2
    w2, h2 = bounds2
    
    x_dist = abs(x2 - x1) - (w1 + w2) / 2
    y_dist = abs(y2 - y1) - (h1 + h2) / 2
    
    return (x_dist < min_sep or y_dist < min_sep)
```

### Layout Strategy Decision Tree
```
1. How many primary elements? 
   - 1-2: Center or split-screen
   - 3-4: Grid 2x2 or vertical stack
   - 5-6: Grid 3x2 or two columns
   - 7+: Multiple screens or scrolling

2. Are elements related?
   - Yes: Keep closer together (0.5-1.0 units)
   - No: Separate more (1.5-2.0 units)

3. Do elements have labels?
   - Yes: Reserve vertical space (label height + 0.25 buffer)
   - No: Pack tighter vertically

4. Is there a divider?
   - Yes: Split usable space in half
   - No: Use full width
```

## Positioning Methods

### Absolute Positioning
```python
# Direct coordinate specification
element.shift(LEFT * 4.5 + UP * 0.8)
element.move_to([3.0, -1.5, 0])  # [x, y, z]

# Use when:
# - Creating grids
# - Precise control needed
# - Multiple elements don't interact
```

### Relative Positioning
```python
# Position relative to another element
element.next_to(reference, DOWN, buff=0.25)
element.next_to(reference, RIGHT, buff=0.5)

# Directions: UP, DOWN, LEFT, RIGHT, UL, UR, DL, DR

# Use when:
# - Labels below/beside formulas
# - Stacking elements
# - Responsive layouts
```

### Edge Positioning

## Optimal Centering Between Two Elements

### Problem: Position Element C Between Elements A and B

When you have two existing elements (A above, B below) and need to position a third element (C) between them with equal spacing, use this calculation:

**Scenario:** 
- Element A (e.g., main title) at top edge
- Element B (e.g., start box) at fixed position below
- Need to position Element C (e.g., subtitle) centered between them

**Step-by-Step Calculation:**

1. **Identify boundary positions:**
   ```python
   # Element A bottom boundary
   a_bottom = a_position - (a_height / 2)
   
   # Element B top boundary  
   b_top = b_position + (b_height / 2)
   ```

2. **Calculate required clearance:**
   ```python
   # Element C dimensions
   c_height = font_size / 100 * 1.2  # Text height estimate
   
   # Minimum buffer space (0.3 units standard, 0.5 for comfortable)
   min_buffer = 0.3
   ```

3. **Determine safe zone boundaries:**
   ```python
   # C must be below A's bottom plus buffer
   c_max = a_bottom - min_buffer
   
   # C must be above B's top plus buffer
   c_min = b_top + min_buffer
   ```

4. **Calculate optimal center position:**
   ```python
   # Center C in the safe zone
   c_optimal = (c_max + c_min) / 2
   ```

**Real Example from Section 5 Flowchart:**

```python
# Given:
main_title_position = UP * 3.5  # Scaled title at top edge
main_title_height = 0.5         # ~44pt scaled = 0.5 units

start_box_position = UP * 1.8
start_box_height = 1.0

flowchart_title_size = 36       # Font size
flowchart_title_height = 36 / 100 * 1.2 = 0.43 units

min_buffer = 0.3  # Standard clearance

# Step 1: Boundaries
main_title_bottom = 3.5 - (0.5 / 2) = 3.25
start_box_top = 1.8 + (1.0 / 2) = 2.3

# Step 2: Safe zone
flowchart_max = 3.25 - 0.3 = 2.95
flowchart_min = 2.3 + 0.3 = 2.6

# Step 3: Optimal position
flowchart_optimal = (2.95 + 2.6) / 2 = 2.775

# Round to practical value: UP * 2.8 or UP * 2.9
flowchart_title.shift(UP * 2.9)  # Implemented value
```

**Verification:**
- Clearance above: 3.25 - 2.9 = 0.35 ✓ (> 0.3 minimum)
- Clearance below: 2.9 - 2.3 = 0.6 ✓ (> 0.3 minimum, comfortable!)
- Balanced spacing: Upper gap 0.35, lower gap 0.6 (acceptable asymmetry due to visual weight)

**When to Use This Pattern:**
1. Multiple titles/headers stacked vertically
2. Subtitle between main title and content
3. Flowchart labels between boxes
4. Any three-element vertical stack where middle element needs centering

**Pro Tip:** If equal mathematical spacing looks visually unbalanced (e.g., heavy element above, light below), adjust ±0.1-0.2 units toward the heavier element for better visual weight distribution.

**Common Mistake to Avoid:**
```python
# BAD: Guessing without calculation
subtitle.shift(UP * 2.5)  # Might overlap either element!

# GOOD: Calculate safe zone first
safe_max = upper_boundary - buffer
safe_min = lower_boundary + buffer
optimal_pos = (safe_max + safe_min) / 2
subtitle.shift(UP * optimal_pos)
```
```python
# Align to screen edges
element.to_edge(UP, buff=0.5)     # Top edge
element.to_edge(DOWN, buff=0.3)   # Bottom edge
element.to_edge(LEFT, buff=1.0)   # Left edge
element.to_edge(RIGHT, buff=1.0)  # Right edge

# Use when:
# - Titles at top
# - Notes at bottom
# - Side annotations
```

### Center Positioning
```python
# Center on screen or shift from center
element.move_to(ORIGIN)            # Exact center
element.shift(UP * 2)              # Center, moved up
element.center()                   # Re-center element

# Use when:
# - Focus on single concept
# - Main demonstrations
# - Starting positions
```

## Common Layout Mistakes & Fixes

### Mistake 1: Not Accounting for Label Height
```python
# ❌ Problem: Formula and label too close to bottom
formula.shift(DOWN * 2.5)
label.next_to(formula, DOWN)  # Label goes off screen!

# ✅ Solution: Calculate total height
total_height = formula_height + label_height + buff
formula.shift(DOWN * (2.5 - total_height/2))
label.next_to(formula, DOWN, buff=0.25)
```

### Mistake 2: Using Fixed Positions for Variable Content
```python
# ❌ Problem: Short text wastes space, long text overlaps
text1.move_to([-3, 0, 0])  # Fixed positions
text2.move_to([3, 0, 0])

# ✅ Solution: Calculate based on content width
text1_width = estimate_width(text1)
text2_width = estimate_width(text2)
spacing = 1.0
text1.move_to([-(spacing + text2_width/2), 0, 0])
text2.move_to([(spacing + text1_width/2), 0, 0])
```

### Mistake 3: Not Testing at Different Quality Levels
```python
# ❌ Problem: Looks good at 480p, overlaps at 1080p
# Text rendering varies slightly by resolution

# ✅ Solution: Always test final layout at target quality (-qh)
# Use conservative spacing (add 10-20% extra buffer)
conservative_buff = 0.3  # Instead of 0.25
```

### Mistake 4: Ignoring Title/Header Space
```python
# ❌ Problem: Content positioned without considering title
content.to_edge(UP)  # Overlaps with title!

# ✅ Solution: Reserve space for title
title.scale(0.7).to_edge(UP)  # Title at top
content_start_y = 2.0  # Below title
content.shift(UP * content_start_y)
```

## Quick Reference: Common Positions

```python
# Title area
TITLE_POS = UP * 3.5 (then scale 0.7 and to_edge(UP))

# Split screen headers
LEFT_HEADER = LEFT * 3.5 + UP * 2
RIGHT_HEADER = RIGHT * 3.5 + UP * 2

# Split screen content
LEFT_CONTENT = LEFT * 4.5 + (UP/DOWN * y_value)
RIGHT_CONTENT = RIGHT * 4.5 + (UP/DOWN * y_value)

# Bottom text (checkpoints, questions)
BOTTOM_TEXT = DOWN * 3.0 (via to_edge(DOWN, buff=0.3))

# Centered demonstration
CENTER_DEMO = ORIGIN or slight shifts (UP * 0.5)
```

## Dynamic Box Sizing for Text Overlays

### Problem: Fixed Box Dimensions Don't Scale
When creating emphasis boxes or text overlays, manually setting width/height often results in:
- Text cramped against edges (insufficient padding)
- Text overflow beyond box boundaries
- Need for constant manual adjustment when text changes

### Solution: Calculate Box from Text Dimensions

**Pattern: Create text first, measure it, then build box around it**

```python
# Step 1: Create the text object
emphasis = Text(
    "Notice: NO hydrogen in BF₃! This is ONLY explained by Lewis theory.",
    font_size=28,
    color=YELLOW,
    weight=BOLD
)

# Step 2: Get actual rendered text dimensions
text_width = emphasis.width
text_height = emphasis.height

# Step 3: Create box with calculated padding
emphasis_bg = Rectangle(
    width=text_width + 1.0,   # Add 0.5 padding on each side
    height=text_height + 0.6,  # Add 0.3 padding top/bottom
    fill_color=BLACK,
    fill_opacity=0.85,
    stroke_width=3,
    stroke_color=YELLOW
)

# Step 4: Center text in box
emphasis.move_to(emphasis_bg.get_center())
```

**Padding Guidelines:**
- **Horizontal padding:** Add 0.8–1.2 units total width (0.4–0.6 per side)
- **Vertical padding:** Add 0.4–0.8 units total height (0.2–0.4 top/bottom)
- **Larger padding for emphasis boxes:** Use upper range for important callouts
- **Tighter padding for labels:** Use lower range for compact annotations

**Why This Works:**
- Text dimensions are calculated by Manim after font rendering
- Box automatically scales with text length/size changes
- Consistent padding regardless of content
- No guesswork about character width or line height

**When to Use:**
- Emphasis boxes with semi-transparent backgrounds
- Callout boxes for important information
- Any text overlay that needs visual isolation
- Subtitle or caption containers

**Fallback for Estimation (if text not yet created):**
```python
# Rough calculation when designing before implementation
estimated_width = len(text) * (font_size * 0.015)  # ~0.015 units per char at given font
estimated_height = (font_size / 40) * 1.5  # Base height for single line

# Add padding
box_width = estimated_width + 1.0
box_height = estimated_height + 0.6
```

**Critical Rule:** Always create box AFTER text object exists, or render will fail with undefined dimensions.

