# AI-Driven Educational Content: Manim Proof of Concept

## Project Status Update (February 2026)

### Evaluation Results: Manim Friction Points Identified

After completing 5 sections of Lewis Acid-Base Theory animations, we've identified significant workflow friction points that may limit Manim's suitability for this educational content production pipeline:

**Friction Points Discovered:**
1. **Layout complexity**: Coordinate-based positioning requires trial-and-error for element spacing
2. **No collision detection**: Manual calculations needed to prevent text overlaps
3. **Render-test-adjust cycle**: 30+ seconds per render to verify visual changes
4. **Tool-content mismatch**: Manim excels at mathematical visualizations (3D graphs, calculus, transformations), but most educational chemistry content needs simple layouts, text, and basic animations
5. **WYSIWYG absence**: Cannot see layout changes without full renders

**What Worked Well:**
- Programmatic control enables version control and reproducibility
- Python-based approach allows AI to generate complete scenes
- Final output quality is excellent (1080p60)
- Chemical formulas render accurately via LaTeX

**What Didn't Work Well:**
- Hours spent adjusting coordinates that would be seconds of drag-and-drop in PowerPoint
- Text overlap debugging required multiple render cycles
- Simple animations (FadeIn, Write, arrows) don't justify Manim's complexity
- No visual feedback until full render completes

### Alternative Workflow Exploration (Next Phase)

Given that **17 out of 18 courses** require straightforward educational content (not complex mathematical visualizations), we're evaluating Markdown-based presentation tools with better AI integration:

**Candidate Tools for Testing:**
1. **Marp** - Markdown → Slides with instant preview in VS Code
2. **Reveal.js** - HTML/CSS presentations from Markdown
3. **Slidev** - Vue-based presentations with interactive components

**Why These May Fit Better:**
- ✅ Instant visual feedback (no render time)
- ✅ AI generates Markdown, human reviews/adjusts visually
- ✅ WYSIWYG editing in VS Code
- ✅ Export to PDF, HTML, or video as needed
- ✅ Git-based version control maintained
- ✅ Lower learning curve for content creators

**Manim Reserved For:**
- The 1 University Physics course requiring calculus visualizations
- Complex 3D molecular structures needing precision
- Mathematical animation where Manim's strengths apply

### Next Experiment

Compare Section 3 (Paradigm Shift) implementation:
- **Current**: Manim version (completed, 6 render cycles)
- **Proposed**: Marp version (to be created)
- **Metrics**: Time to completion, ease of edits, stakeholder review process

**Goal**: Determine if Markdown-based workflow reduces content production friction while maintaining quality and AI collaboration benefits.

---

## Original Project Purpose

This repository represents an experimental proof-of-concept to evaluate whether AI-assisted development can produce scientifically and mathematically accurate video content for educational courses using Manim (Mathematical Animation Engine).

### Research Questions
1. Can AI (Claude Sonnet 4.5) learn Manim patterns and spatial reasoning through iterative development?
2. Can AI-generated educational content meet ADA compliance standards (WCAG 2.1 Level AA)?
3. What is the learning curve for AI to reach autonomous or semi-autonomous video production?
4. Can knowledge transfer documents enable cumulative learning across projects?

### Test Case: Lewis Acid-Base Theory

Lewis Acid-Base Theory (General Chemistry II, Learning Objective 5.1.1) served as the primary test case for this experiment, providing:
- Complex scientific concepts requiring visual representation
- Need for spatial precision (molecular structures, reaction mechanisms)
- Multiple pedagogical patterns (comparisons, step-by-step mechanisms, examples)
- Accessibility requirements (color contrast, font sizes, cognitive load management)

This project contains 5 complete animation sections developed through AI-human collaboration, documenting lessons learned for future autonomous development.

## Project Structure

- `section1_theory_fundamentals.py` - Theory Fundamentals (0:00-1:30): Split-screen comparison of Brønsted-Lowry vs Lewis theory
- `section2_the_players.py` - The Players (1:30-3:00): Common Lewis acids and bases
- `section3_paradigm_shift.py` - Paradigm Shift (2:45-3:45): Side-by-side comparison showing cognitive transition
- `section4_mechanism_adduct.py` - Mechanism (3:45-5:15): Curved arrow notation and adduct formation
- `section5_application_assessment.py` - Applications (5:15-5:45): Real-world examples and practice problems
- `main.py` - Combined scenes and quick demo

## Requirements

- Python 3.9+
- Manim Community Edition
- VS Code with Manim Sideview extension (for preview)

## Installation

Manim and dependencies are already installed in the virtual environment:
```bash
source .venv/bin/activate  # Activate virtual environment
```

## How to Render Animations

### Using Manim Command Line

Render a specific scene:
```bash
manim -pql section1_theory_fundamentals.py TheoryFundamentals
```

Render in high quality:
```bash
manim -pqh section1_theory_fundamentals.py TheoryFundamentals
```

### Quality Options
- `-ql` - Low quality (480p, fast rendering)
- `-qm` - Medium quality (720p)
- `-qh` - High quality (1080p)
- `-qk` - 4K quality (2160p)

### Additional Flags
- `-p` - Preview after rendering
- `-s` - Save last frame as image
- `-a` - Render all scenes in file

### Using VS Code Manim Sideview

1. Open any `.py` file containing a Scene
2. Use the Manim Sideview panel to preview animations in real-time
3. Click the play button to render the current scene

## All Available Scenes

1. **TheoryFundamentals** - Introduction comparing Brønsted-Lowry and Lewis theories
2. **ThePlayers** - Common Lewis acids and bases with structural features
3. **ParadigmShift** - Critical side-by-side comparison of reaction types
4. **MechanismAdduct** - Detailed mechanism showing electron pair movement
5. **ApplicationAssessment** - Real-world examples and practice problems
6. **QuickDemo** - Quick overview combining key visuals

## Rendering Examples

```bash
# Render all sections individually
manim -pql section1_theory_fundamentals.py TheoryFundamentals
manim -pql section2_the_players.py ThePlayers
manim -pql section3_paradigm_shift.py ParadigmShift
manim -pql section4_mechanism_adduct.py MechanismAdduct
manim -pql section5_application_assessment.py ApplicationAssessment

# Render quick demo
manim -pql main.py QuickDemo
```

## Color Coding

The animations use consistent color coding throughout:
- **Blue** - Lewis Bases (electron rich, electron donors)
- **Red** - Lewis Acids (electron poor, electron acceptors)
- **Yellow** - Protons and Brønsted-Lowry reactions
- **Green** - Products (adducts, coordinate bonds)

## Educational Features

### Content Quality
- Progressive revelation of concepts
- Misconception prevention (e.g., emphasizing that Lewis acids don't need H atoms)
- Learning checkpoints with predict-before-reveal
- Real-world applications (hemoglobin, metal hydration)
- Decision flowcharts for identifying acids and bases
- Practice problems aligned with Learning Objective 5.1.1

### ADA Compliance
- WCAG 2.1 Level AA contrast ratios (4.5:1 for normal text, 3:1 for large text)
- Minimum font sizes: 18pt for labels, 20pt+ for primary content
- Semi-transparent backgrounds for text overlays (85% opacity)
- Color-blind friendly combinations (not relying on color alone)
- Appropriate timing for reading comprehension (3-5s per concept)

## Project Outcomes

### Iteration Analysis
- **Section 2 (The Players)**: 6 render cycles from initial draft to ADA-compliant final
  - Cycles 1-3: Spatial positioning and overlap resolution
  - Cycles 4-5: Layout redesign (2x2 grid implementation)
  - Cycle 6: Font size and contrast adjustments for accessibility

### Key Learnings
1. **Layout Strategy**: Grid layouts superior to vertical stacks for 3+ items
2. **Quality Testing**: Test at target quality (-qh) early, not just low quality (-pql)
3. **Font Sizing**: Sizes that work at 480p may fail readability at 1080p
4. **Color Contrast**: ORANGE/RED require large text (≥18pt); prefer YELLOW/WHITE/BLUE
5. **Text Overlays**: Always use semi-transparent backgrounds over complex content

### Knowledge Transfer
Five comprehensive documentation files created to enable future AI autonomy:
- `docs/manim_design_system.md` - Color palettes, typography, spacing standards
- `docs/manim_spatial_rules.md` - Coordinate system, positioning, overlap prevention
- `docs/manim_ada_compliance.md` - WCAG standards, contrast ratios, testing checklist
- `docs/manim_lessons_learned.md` - Mistakes, solutions, decision frameworks
- `docs/manim_storyboard_translation.md` - Converting educational concepts to code

### Future Improvement Path
**Estimated cycles to autonomy**: 8-12 complete projects
- Cycles 1-3: Learn patterns, develop heuristics
- Cycles 4-6: Establish templates and validation
- Cycles 7-9: Refine prediction and self-correction
- Cycles 10-12: Achieve 80-85% autonomous production

**Target metrics for next project**:
- Reduce from 6 → 2-3 render cycles per section
- First-draft ADA compliance
- Proactive spatial planning (no overlaps)
- 60-70% time reduction

## AI Learning Analysis

### Current State Assessment

**What AI Learned This Session:**
- Manim's coordinate system and spacing challenges (overlapping elements)
- Difference between repositioning strategies (incremental fixes) vs. layout restructuring (grid redesign)
- Low quality vs. high quality rendering implications for text readability
- ADA compliance requirements (4.5:1 contrast for normal text, 3:1 for large text)
- Semi-transparent backgrounds for text overlays to prevent competing visual elements
- Grid layouts (2x2) are superior to single columns for dense content

**Persistent Weaknesses Identified:**
1. **Spatial reasoning**: Initially struggled with element positioning and didn't anticipate overlaps before rendering
2. **First-principles thinking**: Attempted incremental fixes before considering fundamental redesign
3. **Visual preview blindness**: Cannot see rendered output, making the process reactive rather than proactive
4. **ADA awareness**: Did not start with accessibility-first design principles

### Path to Near-Autonomous Production

**Definition of "Autonomous":**
- AI receives a well-structured storyboard
- AI produces first draft meeting spatial, visual, and ADA requirements
- Minimal iteration (2-3 render cycles maximum)
- Human oversight limited to: pedagogical review, subject matter accuracy verification, final aesthetic approval, edge case resolution

**Realistic Autonomy Target: 80-85%** (not 100%)

#### Estimated Learning Curve: 8-12 Complete Projects

**Cycles 1-3** (Foundation Phase - *Current Stage Complete*):
- Learn basic Manim patterns and common pitfalls
- Understand spatial system through trial and error
- Develop spacing and sizing heuristics
- Create initial checklist documents
- **This project**: Completed cycle 1, documented extensively

**Cycles 4-6** (Template Development Phase):
- Establish reusable templates for common layouts (split-screen, grid, timeline, comparison)
- Build a design system with pre-validated color palettes meeting ADA standards
- Develop calculation methods for preventing overlaps before rendering
- Create validation rules that can be applied during code generation
- Begin predicting visual outcomes without rendering
- **Expected outcome**: Reduce iteration from 6 → 3-4 cycles per section

**Cycles 7-9** (Refinement Phase):
- Refine prediction accuracy for visual outcomes
- Automate ADA compliance checking in initial design phase
- Develop robust storyboard → code translation patterns
- Build comprehensive quality control checklists
- Handle increasingly complex scenarios autonomously
- **Expected outcome**: Reduce iteration to 2-3 cycles per section

**Cycles 10-12** (Mastery Phase):
- Achieve consistency in first-draft quality (80%+ success rate)
- Minimize iteration cycles through proactive design
- Self-correct issues before they manifest in renders
- Handle standard patterns fully autonomously
- Flag only genuine edge cases for human intervention
- **Expected outcome**: First draft succeeds in 80-85% of cases, 2 cycles for remaining 15-20%

### Why Not 100% Autonomy?

**Inherent Limitations:**
- **Educational judgment**: Pedagogical decisions (which concepts to emphasize, pacing, examples) require teaching expertise
- **Subject matter accuracy**: Domain knowledge verification (is this chemistry correct?) needs expert review
- **Creative aesthetics**: Subjective design choices (does it "feel right?") benefit from human sensibility
- **Edge cases**: Unusual storyboard requirements may need creative problem-solving beyond pattern matching
- **Student-centric refinement**: Understanding what resonates with learners requires classroom feedback

**Optimal Human-AI Collaboration Model:**
- **AI handles**: Layout design, spacing calculations, ADA compliance, pattern implementation, code generation
- **Human handles**: Storyboard creation, pedagogical strategy, content accuracy verification, final aesthetic judgment, student feedback integration

### Success Metrics by Project

| Project # | Expected Render Cycles/Section | ADA Compliance | First Draft Success | Time Savings |
|-----------|-------------------------------|----------------|---------------------|--------------|
| 1 (Current) | 6 | Reactive | 20% | Baseline |
| 2-3 | 4-5 | Checklist-driven | 30-40% | 20-30% |
| 4-6 | 3-4 | Template-based | 50-60% | 40-50% |
| 7-9 | 2-3 | Proactive | 70-80% | 60-70% |
| 10-12 | 2 | Automated | 80-85% | 70-75% |

### Critical Success Factors

**For AI:**
1. Access to knowledge transfer documents at session start
2. Comprehensive storyboard with clear specifications
3. Ability to reference prior project patterns
4. Feedback loop on what worked vs. what failed
5. Permission to ask clarifying questions before implementing

**For Humans:**
1. Clear, detailed storyboards (not vague descriptions)
2. Upfront specification of ADA/accessibility requirements
3. Timely feedback on renders (what's wrong and why)
4. Patience during learning curve (projects 1-6)
5. Willingness to iterate on storyboard if technically infeasible

### Assessment Validity

**User's Assessment: "Success heavily relies on AI learning and adapting"** ✅ **CORRECT**

This is fundamentally an AI capability development project. Success depends on:
- Cumulative learning across sessions (via documentation)
- Pattern recognition and application
- Spatial reasoning improvement through experience
- Building mental models of visual outcomes
- Developing decision frameworks for layout choices

**Key Insight**: Unlike traditional software development where patterns are fixed, this requires the AI to develop intuition about visual design, spatial relationships, and accessibility—skills that improve through repeated exposure and documented reflection.

### Next Steps for Acceleration

**Immediate (For Project 2):**
1. Start with all 5 knowledge transfer documents
2. Create layout sketch/wireframe before coding
3. Test one frame at high quality before animating
4. Apply ADA checklist during design (not after)
5. Use grid templates for 3+ elements

**Medium-term (Projects 3-6):**
1. Develop automated spacing calculator functions
2. Build reusable scene templates library
3. Create pre-validated color combinations database
4. Implement automated contrast checking
5. Establish storyboard → code translation patterns

**Long-term (Projects 7-12):**
1. Build predictive visual outcome models
2. Create automated layout optimization algorithms
3. Develop self-validation before rendering
4. Establish pattern recognition library
5. Implement intelligent edge case flagging

This analysis suggests that with proper knowledge transfer and systematic improvement, near-autonomous educational video production using AI + Manim is achievable within 8-12 project cycles, representing approximately 6-12 months of active development depending on project frequency.

## Customization

Each section is self-contained and can be edited independently. Feel free to modify timing, colors, or add additional examples.

## Contributing to the Research

This is an ongoing research project exploring AI capabilities in educational content production. Key areas for exploration:
- Improved spatial reasoning algorithms
- Automated ADA compliance checking
- Storyboard → code translation pipelines
- Reusable template libraries
- Quality prediction without rendering

For questions or collaboration: Review the `docs/` folder for comprehensive documentation of lessons learned and best practices.

## Target Audience

General Chemistry II students studying acid-base theory, specifically Learning Objective 5.1.1: Identifying Lewis acids and bases in chemical reactions.
