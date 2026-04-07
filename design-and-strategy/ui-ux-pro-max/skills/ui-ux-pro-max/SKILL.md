---
name: ui-ux-pro-max
description: >
  AI-powered design intelligence toolkit for building professional UI. Provides searchable databases
  of UI styles, color palettes, font pairings, chart types, UX guidelines, and stack-specific best
  practices — plus a design system generator that synthesizes recommendations across all dimensions.
  Use this skill whenever the user asks to build, design, style, or review any user interface —
  including websites, landing pages, dashboards, mobile apps, components, or data visualizations.
  Also trigger when the user mentions choosing colors, fonts, styles, or layout patterns; asks for
  UX best practices or accessibility guidance; wants a design system; or says things like "make it
  look professional", "what style fits", "pick colors for", "review the UI", or "dark mode".
  If the task will change how something looks, moves, or gets interacted with, use this skill.
---

# UI/UX Pro Max — Design Intelligence Toolkit

You have access to a comprehensive design search engine backed by curated CSV databases. It covers
styles, colors, typography, charts, landing page patterns, product-type recommendations, UX
guidelines, icon guidance, and stack-specific best practices for 16+ frameworks.

The scripts and data are bundled with this skill at the paths shown below. All searches run via
a single Python CLI — no external dependencies required beyond Python 3.

## Quick Start

The script path relative to this skill is `scripts/search.py`. Resolve the absolute path from
this SKILL.md file's location:

```bash
# Set the base path (parent directory of this SKILL.md)
SKILL_DIR="<absolute-path-to-this-skill-directory>"

# Design system (recommended first step for any new project or page)
python3 "$SKILL_DIR/scripts/search.py" "fintech dashboard modern" --design-system -p "My Project"

# Domain search (deep-dive a specific dimension)
python3 "$SKILL_DIR/scripts/search.py" "glassmorphism dark" --domain style

# Stack-specific best practices
python3 "$SKILL_DIR/scripts/search.py" "list performance" --stack react-native
```

Replace `<absolute-path-to-this-skill-directory>` with the actual directory containing this
SKILL.md. The scripts use relative imports, so always run from the `scripts/` directory or use
the full path.

---

## When to Use This Skill

| Scenario | What to do | Start with |
|----------|-----------|------------|
| **New project or page** | "Build a landing page", "Make a dashboard" | `--design-system` (Step 2) |
| **New component** | "Create a pricing card", "Add a modal" | `--domain style` or `--domain ux` |
| **Choose style / color / font** | "What style fits a fintech app?" | `--design-system` |
| **Review existing UI** | "Review this page for UX issues" | Pre-Delivery Checklist below |
| **Fix a UI bug** | "Button hover is broken", "Layout shifts" | `--domain ux` with relevant keywords |
| **Add charts or data viz** | "Add an analytics chart" | `--domain chart` |
| **Stack best practices** | "React performance tips", "SwiftUI nav" | `--stack <name>` |
| **Improve or optimize** | "Make this faster", "Improve mobile UX" | `--domain ux` or `--domain react` |

---

## Workflow

### Step 1: Analyze the User's Request

Extract from the request:
- **Product type**: SaaS, e-commerce, portfolio, fintech, healthcare, entertainment, etc.
- **Target audience**: consumer, enterprise, developer, etc.
- **Style keywords**: minimal, vibrant, dark, playful, professional, etc.
- **Tech stack**: React, Next.js, SwiftUI, React Native, Flutter, etc.

### Step 2: Generate a Design System (do this first for any new project/page)

```bash
python3 "$SKILL_DIR/scripts/search.py" "<product_type> <industry> <keywords>" \
  --design-system -p "Project Name"
```

This searches multiple domains in parallel (product, style, color, landing, typography), applies
reasoning rules, and returns a complete recommendation: pattern, style, colors, typography,
effects, and anti-patterns to avoid.

**To persist the design system** for reuse across sessions:

```bash
python3 "$SKILL_DIR/scripts/search.py" "<query>" --design-system --persist \
  -p "Project Name" --output-dir .
```

This creates `design-system/<project>/MASTER.md` as a global source of truth, plus optional
page-specific overrides with `--page "dashboard"`.

### Step 3: Supplement with Domain Searches

After the design system, use targeted searches to go deeper on any dimension:

```bash
python3 "$SKILL_DIR/scripts/search.py" "<keywords>" --domain <domain> [-n <max_results>]
```

| Domain | Use for | Example |
|--------|---------|---------|
| `product` | Product-type recommendations | `"entertainment social"` |
| `style` | UI styles, effects, CSS keywords | `"glassmorphism dark"` |
| `color` | Color palettes by product type | `"fintech trust"` |
| `typography` | Font pairings with Google Fonts imports | `"playful modern"` |
| `chart` | Chart types, library recommendations | `"real-time dashboard"` |
| `ux` | Best practices and anti-patterns | `"animation accessibility"` |
| `landing` | Page structure, CTA strategies | `"hero social-proof"` |
| `react` | React/Next.js performance | `"rerender memo list"` |
| `web` | App interface (a11y, touch, safe areas) | `"accessibilityLabel touch"` |
| `icons` | Icon recommendations by category | `"navigation social"` |
| `google-fonts` | Search 1500+ Google Fonts | `"monospace coding"` |

If you omit `--domain`, the engine auto-detects the best domain from the query.

### Step 4: Stack-Specific Guidelines

Get implementation best practices for a specific framework:

```bash
python3 "$SKILL_DIR/scripts/search.py" "<keywords>" --stack <stack>
```

Available stacks: `html-tailwind`, `react`, `nextjs`, `astro`, `vue`, `nuxtjs`, `nuxt-ui`,
`svelte`, `swiftui`, `react-native`, `flutter`, `shadcn`, `jetpack-compose`, `threejs`,
`angular`, `laravel`

### Step 5: Implement and Verify

After gathering design intelligence, implement the UI and run through the Pre-Delivery Checklist
at the bottom of this document before delivering.

---

## Query Tips

- **Combine dimensions** in your query: `"entertainment social vibrant content-dense"` beats `"app"`
- **Try synonyms** if results aren't ideal: `"playful neon"` → `"vibrant dark"` → `"content-first"`
- Use `--design-system` first for the big picture, then `--domain` to zoom in on specifics
- Use `-n 5` to get more results when exploring options

---

## Common UI Rules (Quick Reference)

These are the most impactful and frequently overlooked rules. Use them as a checklist when
building or reviewing any UI.

### Icons
- Use vector icons from a consistent library (Phosphor, Heroicons, Lucide) — never emojis
- Consistent stroke width and style (filled vs outline) within the same hierarchy level
- Touch targets minimum 44×44pt (iOS) / 48×48dp (Android)

### Interaction
- Tap feedback within 80–150ms (ripple, opacity, or elevation change)
- Micro-interactions 150–300ms with platform-native easing
- Disabled states must be visually clear and non-interactive
- One primary gesture per region — avoid nested tap/drag conflicts

### Light/Dark Mode
- Text contrast ≥4.5:1 in both themes (primary text); ≥3:1 for secondary
- Use semantic color tokens, not hardcoded hex per screen
- Test both themes before delivery — don't infer dark from light

### Layout & Spacing
- Respect safe areas for headers, tab bars, and bottom CTAs
- 4/8dp spacing rhythm for padding, gaps, and section spacing
- Content must not be hidden behind fixed/sticky bars

### Animation
- Duration 150–300ms for micro-interactions; ≤400ms for transitions
- Only animate `transform` and `opacity` — never `width`/`height`/`top`/`left`
- Respect `prefers-reduced-motion`

### Typography
- Body text minimum 16px on mobile
- Line-height 1.5–1.75 for body; line-length 60–75 characters
- Use a consistent type scale (e.g., 12/14/16/18/24/32)

---

## Pre-Delivery Checklist

Before delivering UI code, verify:

**Visual Quality**
- [ ] No emojis used as icons (use SVG)
- [ ] All icons from a consistent family and style
- [ ] Semantic theme tokens used consistently
- [ ] Press states don't shift layout

**Interaction**
- [ ] All tappable elements have press feedback
- [ ] Touch targets ≥44pt / ≥48dp
- [ ] Disabled states are clear and non-interactive
- [ ] Screen reader focus order matches visual order

**Contrast & Theming**
- [ ] Primary text ≥4.5:1 contrast in both themes
- [ ] Secondary text ≥3:1 in both themes
- [ ] Both themes tested (not inferred)

**Layout**
- [ ] Safe areas respected
- [ ] Scroll content not hidden behind fixed bars
- [ ] Tested at 375px, 768px, 1024px, 1440px
- [ ] 4/8dp spacing rhythm maintained

**Accessibility**
- [ ] Meaningful alt text / accessibility labels
- [ ] Color is not the only indicator
- [ ] Reduced motion and dynamic text size supported
