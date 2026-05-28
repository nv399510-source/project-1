---
name: Haute Couture Minimalist
colors:
  surface: '#f9f9f9'
  surface-dim: '#dadada'
  surface-bright: '#f9f9f9'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f3f3'
  surface-container: '#eeeeee'
  surface-container-high: '#e8e8e8'
  surface-container-highest: '#e2e2e2'
  on-surface: '#1a1c1c'
  on-surface-variant: '#4c4546'
  inverse-surface: '#2f3131'
  inverse-on-surface: '#f1f1f1'
  outline: '#7e7576'
  outline-variant: '#cfc4c5'
  surface-tint: '#5e5e5e'
  primary: '#000000'
  on-primary: '#ffffff'
  primary-container: '#1b1b1b'
  on-primary-container: '#848484'
  inverse-primary: '#c6c6c6'
  secondary: '#735c00'
  on-secondary: '#ffffff'
  secondary-container: '#fed65b'
  on-secondary-container: '#745c00'
  tertiary: '#000000'
  on-tertiary: '#ffffff'
  tertiary-container: '#1a1c1c'
  on-tertiary-container: '#838484'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#e2e2e2'
  primary-fixed-dim: '#c6c6c6'
  on-primary-fixed: '#1b1b1b'
  on-primary-fixed-variant: '#474747'
  secondary-fixed: '#ffe088'
  secondary-fixed-dim: '#e9c349'
  on-secondary-fixed: '#241a00'
  on-secondary-fixed-variant: '#574500'
  tertiary-fixed: '#e2e2e2'
  tertiary-fixed-dim: '#c6c6c7'
  on-tertiary-fixed: '#1a1c1c'
  on-tertiary-fixed-variant: '#454747'
  background: '#f9f9f9'
  on-background: '#1a1c1c'
  surface-variant: '#e2e2e2'
typography:
  display-lg:
    fontFamily: Montserrat
    fontSize: 64px
    fontWeight: '700'
    lineHeight: 72px
    letterSpacing: -0.02em
  display-lg-mobile:
    fontFamily: Montserrat
    fontSize: 40px
    fontWeight: '700'
    lineHeight: 48px
    letterSpacing: -0.01em
  headline-lg:
    fontFamily: Montserrat
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: 0.05em
  headline-md:
    fontFamily: Montserrat
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: 0.05em
  body-lg:
    fontFamily: Hanken Grotesk
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Hanken Grotesk
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-uppercase:
    fontFamily: Hanken Grotesk
    fontSize: 12px
    fontWeight: '700'
    lineHeight: 16px
    letterSpacing: 0.15em
spacing:
  unit: 8px
  container-max-width: 1440px
  gutter: 24px
  margin-desktop: 64px
  margin-mobile: 20px
  section-gap: 120px
---

## Brand & Style
The design system is engineered for a high-end fashion experience that balances the stark authority of luxury editorial with the fluidity of modern e-commerce. The brand personality is prestigious, exclusive, and uncompromisingly clean.

The visual style is a hybrid of **Minimalism** and **High-Contrast Modernism**. It leverages expansive white space to let high-fidelity photography serve as the primary visual driver. Gold accents are used surgically as a "prestige layer"—signifying interactive elements and premium value without cluttering the interface. The emotional response should be one of aspiration, calm, and absolute confidence in the quality of the curation.

## Colors
The palette is rooted in a traditional luxury triad. 

- **Deep Black (#000000):** Used for primary typography, structural borders, and high-emphasis backgrounds to create a sense of weight and permanence.
- **Elegant Gold (#D4AF37):** Reserved exclusively for calls to action, active states, and delicate ornamental borders. It represents the "gold standard" of the shopping experience.
- **Crisp White (#FFFFFF):** The primary canvas. It must dominate the screen real estate to ensure the UI feels airy and expensive.
- **Neutral Silver/Grey (#F9F9F9):** Used sparingly for subtle container backgrounds to differentiate product sections without breaking the monochrome aesthetic.

## Typography
The typography strategy utilizes **Montserrat** for headlines to provide a bold, geometric, and architectural feel. **Hanken Grotesk** is used for body copy and labels, offering a sharp, contemporary legibility that feels more technical and precise.

For luxury impact, large display titles should use tight letter-spacing, while small labels and utility text (like "Add to Cart" or "New Arrival") should use generous letter-spacing and uppercase styling to evoke high-fashion boutique labeling.

## Layout & Spacing
This design system employs a **Fixed Grid** model for desktop to maintain strict control over photographic aspect ratios, transitioning to a fluid model for mobile.

- **Desktop (1440px):** 12-column grid with a significant 64px outer margin to frame the content like a gallery piece. 
- **Section Gaps:** Vertical rhythm is intentionally loose. Use large 120px gaps between major sections to prevent the UI from feeling crowded.
- **Horizontal Alignment:** Align text and images strictly to the grid edges. Minimalist design relies on the "invisible lines" of the grid to feel sophisticated.

## Elevation & Depth
Depth is achieved through **Tonal Layering** and **Low-Contrast Outlines** rather than heavy shadows. 

- **Surfaces:** Product cards and containers should appear flat on the background, using 1px solid black or light grey borders to define shape.
- **Interactions:** When an element is hovered, use a subtle "lift" effect—either a very soft, high-diffusion ambient shadow (5% opacity black) or a transition to a thin gold border.
- **Overlays:** Use semi-transparent white backdrops (85% opacity) with a light blur for navigation menus and modals to maintain a sense of space and context.

## Shapes
The shape language is **Sharp (0)**. 

In luxury fashion, hard edges convey a sense of precision, architectural strength, and high-end tailoring. All buttons, input fields, images, and containers must have 0px corner radii. This creates a cohesive, "editorial" look that mirrors the layout of a premium print magazine.

## Components
- **Buttons:** Primary buttons are solid Black (#000000) with White text, transitioning to a Gold (#D4AF37) border on hover. Tertiary "ghost" buttons use a thin 1px gold border and gold text.
- **Input Fields:** Bottom-border only (1px Black) with Hanken Grotesk placeholder text. On focus, the border transitions to Gold.
- **Product Cards:** No borders or shadows by default. The image should be full-width. Product name and price are centered below the image using `label-uppercase` and `body-md` respectively.
- **Chips/Tags:** Used for "New In" or "Limited Edition." Small, rectangular boxes with Black backgrounds and White uppercase text, positioned in the top-left corner of product images.
- **Navigation:** A centered, minimal header. Links use `label-uppercase` with a 1px gold underline that animates from the center on hover.
- **Lists:** Clean dividers using 1px `#EEEEEE` lines. High vertical padding (24px+) between list items to maintain the premium, unhurried feel.