---
name: Techno-Classical Excellence
colors:
  surface: '#f8f9fa'
  surface-dim: '#d9dadb'
  surface-bright: '#f8f9fa'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f4f5'
  surface-container: '#edeeef'
  surface-container-high: '#e7e8e9'
  surface-container-highest: '#e1e3e4'
  on-surface: '#191c1d'
  on-surface-variant: '#5a413d'
  inverse-surface: '#2e3132'
  inverse-on-surface: '#f0f1f2'
  outline: '#8e706c'
  outline-variant: '#e2bfb9'
  surface-tint: '#b22b1d'
  primary: '#570000'
  on-primary: '#ffffff'
  primary-container: '#800000'
  on-primary-container: '#ff8371'
  inverse-primary: '#ffb4a8'
  secondary: '#705d00'
  on-secondary: '#ffffff'
  secondary-container: '#fcd400'
  on-secondary-container: '#6e5c00'
  tertiary: '#0a2747'
  on-tertiary: '#ffffff'
  tertiary-container: '#243d5e'
  on-tertiary-container: '#8fa8cf'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#ffdad4'
  primary-fixed-dim: '#ffb4a8'
  on-primary-fixed: '#410000'
  on-primary-fixed-variant: '#8f0f07'
  secondary-fixed: '#ffe16d'
  secondary-fixed-dim: '#e9c400'
  on-secondary-fixed: '#221b00'
  on-secondary-fixed-variant: '#544600'
  tertiary-fixed: '#d4e3ff'
  tertiary-fixed-dim: '#afc8f0'
  on-tertiary-fixed: '#001c3a'
  on-tertiary-fixed-variant: '#2f486a'
  background: '#f8f9fa'
  on-background: '#191c1d'
  surface-variant: '#e1e3e4'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '800'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '700'
    lineHeight: '1.2'
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.3'
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.5'
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '600'
    lineHeight: '1'
    letterSpacing: 0.05em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 8px
  container-max: 1280px
  gutter: 24px
  margin: 32px
  stack-sm: 8px
  stack-md: 16px
  stack-lg: 32px
  stack-xl: 64px
---

## Brand & Style

The design system is built on the "Techno-Classical" identity of Universitas Teknokrat Indonesia. It bridges the gap between traditional academic prestige and modern technological innovation. The UI should feel **authoritative, monumental, and high-performance**, evoking the "Champion's University" spirit.

The visual style is a hybrid of **Minimalism** and **SaaS Modernity**. It leverages the structural stability of Greco-Roman architecture—represented by generous white space, vertical alignment, and clean lines—and infuses it with tech-forward elements like subtle mesh gradients and refined rounded corners. The interface must communicate excellence through high contrast and intentional gold highlights that signify achievement and leadership.

## Colors

This design system utilizes a high-contrast palette to establish a "Champion" aesthetic. 

- **Primary (Maroon):** Used for key branding elements, primary buttons, and headers to maintain institutional authority.
- **Secondary (Gold):** Applied sparingly as an accent for highlights, "Champion" milestones, and interactive states to represent excellence.
- **Tertiary (Navy Blue):** Used for deep backgrounds or alternate UI sections to add a tech-forward, professional layer.
- **Neutral/Surface:** A foundation of clean whites and cool grays ensures the "Classical" architectural feel remains uncluttered.

Apply subtle linear gradients (Maroon to a slightly darker shade) on large surfaces to prevent a flat, dated appearance.

## Typography

The typography strategy focuses on the **Inter** typeface for its utilitarian precision and modern legibility. 

- **Headlines:** Use heavy weights (700-800) and tight letter spacing to create a sense of strength and "Champion" impact.
- **Body Text:** Prioritize readability with generous line heights (1.5 - 1.6) and standard weights.
- **Labels:** Use uppercase with increased tracking (letter spacing) for a sophisticated, institutional look reminiscent of classical stone inscriptions.

## Layout & Spacing

The layout philosophy follows a **Fixed Grid** model to mirror the stability of classical architecture. 

- Use a 12-column grid for desktop views with a maximum container width of 1280px.
- Spacing is strictly based on an 8px scale to ensure mathematical harmony.
- **Classical Whitespace:** Use large vertical stacks (stack-xl) between major sections to allow content to "breathe," mimicking the airy feel of a modern campus or monument.

## Elevation & Depth

To balance the "Classical" and "Tech" elements, depth is conveyed through **Tonal Layers** and **Ambient Shadows**:

- **Surface Tiers:** Use white surfaces on light gray backgrounds to define content areas without heavy borders.
- **Shadows:** Apply very soft, diffused shadows (0px 4px 20px rgba(0,0,0,0.05)) to primary cards.
- **The "Gold Glow":** Interactive elements or featured "Champion" cards may use a very subtle gold outer glow instead of a standard shadow to highlight achievement.
- **Glassmorphism:** Use background blurs (backdrop-filter: blur(10px)) on navigation bars to maintain a tech-forward SaaS aesthetic.

## Shapes

The shape language utilizes **Rounded (0.5rem)** corners to soften the authoritative nature of the maroon and gold palette, making the software feel modern and accessible.

- **Standard Elements:** Buttons and input fields use a consistent 8px (0.5rem) radius.
- **Large Containers:** Cards and modals use `rounded-xl` (1.5rem) to emphasize a friendly, contemporary SaaS feel.
- **Icons:** Should be encased in a circular "medal" shape or a rounded-square frame when used as primary navigational touchpoints.

## Components

### Buttons
- **Primary:** Solid Maroon with white text. High-contrast, bold weight.
- **Secondary:** Gold border with Maroon text or Gold solid with Maroon text for "Victory/Champion" actions.
- **Ghost:** Transparent background with Maroon text and no border for tertiary actions.

### Cards
- Clean white backgrounds with `rounded-xl` corners and a 1px soft gray border. 
- Headers within cards should use a Gold accent line (2px height) at the top to denote importance.

### Input Fields
- Subtle gray backgrounds (#F1F3F5) with a 2px Maroon bottom border that animates to full focus on click.

### Chips & Badges
- Used for categories or status. Utilize the Navy Blue palette for "Technical" tags and Gold for "Achievement/Award" tags.

### Navigation
- A top-fixed navigation bar with a frosted glass effect and a Maroon bottom-border accent (2px) to ground the header.