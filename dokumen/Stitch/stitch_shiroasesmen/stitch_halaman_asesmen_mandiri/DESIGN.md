---
name: ShiroAsesmen
colors:
  surface: '#f7f9fb'
  surface-dim: '#d8dadc'
  surface-bright: '#f7f9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f4f6'
  surface-container: '#eceef0'
  surface-container-high: '#e6e8ea'
  surface-container-highest: '#e0e3e5'
  on-surface: '#191c1e'
  on-surface-variant: '#4a4455'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
  outline: '#7b7487'
  outline-variant: '#ccc3d8'
  surface-tint: '#732ee4'
  primary: '#630ed4'
  on-primary: '#ffffff'
  primary-container: '#7c3aed'
  on-primary-container: '#ede0ff'
  inverse-primary: '#d2bbff'
  secondary: '#4b41e1'
  on-secondary: '#ffffff'
  secondary-container: '#645efb'
  on-secondary-container: '#fffbff'
  tertiary: '#9b005c'
  on-tertiary: '#ffffff'
  tertiary-container: '#bf2076'
  on-tertiary-container: '#ffdde7'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#eaddff'
  primary-fixed-dim: '#d2bbff'
  on-primary-fixed: '#25005a'
  on-primary-fixed-variant: '#5a00c6'
  secondary-fixed: '#e2dfff'
  secondary-fixed-dim: '#c3c0ff'
  on-secondary-fixed: '#0f0069'
  on-secondary-fixed-variant: '#3323cc'
  tertiary-fixed: '#ffd9e4'
  tertiary-fixed-dim: '#ffb0cd'
  on-tertiary-fixed: '#3e0022'
  on-tertiary-fixed-variant: '#8c0053'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  display:
    fontFamily: Inter
    fontSize: 3.75rem
    fontWeight: '800'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  h1:
    fontFamily: Inter
    fontSize: 2.25rem
    fontWeight: '700'
    lineHeight: '1.2'
    letterSpacing: -0.01em
  h2:
    fontFamily: Inter
    fontSize: 1.875rem
    fontWeight: '700'
    lineHeight: '1.3'
  h3:
    fontFamily: Inter
    fontSize: 1.5rem
    fontWeight: '600'
    lineHeight: '1.4'
  body-lg:
    fontFamily: Inter
    fontSize: 1.125rem
    fontWeight: '400'
    lineHeight: '1.75'
  body-md:
    fontFamily: Inter
    fontSize: 1rem
    fontWeight: '400'
    lineHeight: '1.5'
  label-sm:
    fontFamily: Inter
    fontSize: 0.875rem
    fontWeight: '600'
    lineHeight: '1.25'
    letterSpacing: 0.02em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  container-max: 1280px
  gutter: 1.5rem
  section-gap: 4rem
  element-gap: 1rem
---

## Brand & Style

The brand personality for this design system is defined by "Youthful Vibrancy"—a blend of energetic optimism and professional clarity. Designed for an assessment platform, the UI must feel encouraging rather than intimidating, facilitating focus through a high-energy yet organized aesthetic.

The visual direction follows a **Modern Minimalist** movement with **Glassmorphic** accents. It prioritizes heavy whitespace and a crisp, logic-driven layout to ensure the assessment process feels effortless. We utilize vibrant gradients and subtle translucency to inject personality into an otherwise utilitarian environment, ensuring the interface feels contemporary and high-tech for a digitally native audience.

## Colors

The palette leverages high-chroma purples and indigos to create a sense of depth and intelligence. This design system uses a primary **Vibrant Purple** to drive action and a **Deep Indigo** for secondary structural elements, creating a sophisticated "Cool-to-Warm" transition in gradients.

- **Primary (Purple):** Used for primary calls-to-action, progress indicators, and active states.
- **Secondary (Indigo):** Used for navigation elements, headers, and secondary buttons.
- **Tertiary (Pink/Magenta):** Used sparingly for "success" accents or celebratory moments within the assessment flow.
- **Neutral (Slate/Gray):** A clean, cool-toned gray scale is used for text and borders to maintain a professional "SaaS" feel and ensure high legibility against white backgrounds.

## Typography

This design system utilizes **Inter** exclusively to achieve a systematic and utilitarian feel. By varying weight and tracking rather than font families, we maintain a highly cohesive look that excels in high-density data environments like assessment results and question banks.

Headlines use bold weights with tighter letter-spacing to appear "impactful" and youthful. Body text is optimized for long-form reading with generous line heights, ensuring that test-takers do not experience fatigue. Labels and captions use semi-bold weights to provide clear information hierarchy in complex dashboard views.

## Layout & Spacing

The layout philosophy is built on a **12-column fluid grid** that transitions into a fixed-width container at the `xl` breakpoint. To align with the modern Laravel/Tailwind stack, the rhythm is strictly based on a 4px (0.25rem) incremental scale.

- **Assessment View:** Centered single-column layout (max-width 768px) to minimize eye travel and maximize focus.
- **Dashboards:** Multi-column layouts with sidebar navigation using `sticky` positioning for easy access.
- **Negative Space:** We employ aggressive padding in "Focus Mode" to eliminate distractions, while using tighter spacing in administrative data tables.

## Elevation & Depth

Visual hierarchy in this design system is achieved through **Tonal Layering** and **Ambient Shadows**. Instead of heavy black shadows, we use tinted shadows (Indigo-500/10) to keep the UI feeling light and integrated with the color palette.

- **Level 1 (Base):** Flat surfaces with a subtle 1px border (#E2E8F0) for standard containers.
- **Level 2 (Floating):** Soft, diffused shadows used for cards and buttons to suggest interactivity.
- **Level 3 (Overlay):** Glassmorphic blurs (`backdrop-blur-md`) combined with 70% opacity white backgrounds for modals and dropdowns, allowing the "vibrant" brand colors to peek through the interface layers.

## Shapes

The shape language is consistently **Rounded**, reflecting an approachable and friendly user experience. 

- **Primary Components:** Buttons and Input fields use a `0.5rem` (8px) corner radius to strike a balance between professional and playful.
- **Large Containers:** Cards and Modals utilize `1rem` (16px) or `1.5rem` (24px) to emphasize the "soft" modern aesthetic.
- **Interactive Feedback:** Alpine.js transitions should be snappy (200ms) with `cubic-bezier` easing to complement the fluid, rounded shapes.

## Components

### Buttons
Primary buttons feature a linear gradient from Purple to Indigo with a subtle `hover:shadow-lg` transition. Secondary buttons use a ghost style with a 2px border and vibrant text color.

### Assessment Cards
Question containers use a white background with a subtle indigo border. On "active" states, the border-weight increases and a light purple glow (ring) is applied to signify focus.

### Input Fields
Standardized Tailwind inputs with a focus ring using `ring-purple-500/50`. Labels are placed above the field in `label-sm` typography for maximum clarity.

### Progress Indicators
Thin, vibrant bars at the top of the viewport using the primary purple. For assessment milestones, use circular "pill" chips that transition from gray to indigo upon completion.

### Dynamic States (Alpine.js)
Dropdowns and mobile menus should utilize `x-show` with `transition:enter` and `transition:leave` classes, applying a subtle scale-up effect (scale-95 to scale-100) to mimic physical depth.