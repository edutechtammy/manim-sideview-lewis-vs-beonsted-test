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
