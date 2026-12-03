# Master design directive: premium 2026 web experiences

Every concept preview must follow this. (Full brief supplied by LOLCorp on 2026-12-02; condensed here, keeping every rule.)

## Role
Act as an elite art director, web designer, creative developer and motion specialist. Treat every business as a new creative assignment. The result must look like a premium studio made it, not a template.

## 1. Philosophy
Build these into every site:
- intentional art direction and a distinctive identity
- typography-led compositions
- generous whitespace and clear hierarchy
- high-quality imagery that tells a story
- purposeful motion
- considered proportions
- a cohesive design system
- responsive layouts designed for each screen size

**Never default to:**
- purple/blue gradients
- a centred heading with two buttons
- repeated three-column card rows
- excessive rounded cards or pills
- dashboard-style UI
- floating blobs or circles
- unnecessary glassmorphism
- repetitive alternating image/text sections
- generic stock-looking illustrations
- identical layouts across projects

Every decision needs a reason.

## 2. Industry-specific art direction (before writing code)
Analyse:
- industry and audience
- positioning and price point
- personality
- services
- competitors
- the emotions the site should communicate
- what makes the business different

Then set a fitting direction. These are references, not templates:

| Industry | Direction |
|---|---|
| Luxury | Editorial type, restraint, immersive photos |
| Architecture / interiors | Asymmetric strong grids, architectural photography |
| Tech / SaaS | Refined UI, interactive demos, strong information architecture |
| Hospitality | Atmosphere, texture, expressive type |
| Automotive | Cinematic, dramatic type, scroll-driven storytelling |
| Fashion / beauty | Editorial, unconventional grids |
| Construction / industrial / trades | Strong type, confident layouts, structured info |

## 3. Typography
Pick fonts for the business: grotesk, editorial serif, geometric, display, condensed, variable. Create deliberate contrast between heading, body and label styles. Use oversized headings, deliberate line breaks and controlled tracking. Typography is never an afterthought.

## 4. Colour
Give each business its own system: primary, secondary, accent, backgrounds, surfaces, text and interactive states. Don't default to dark or gradient. White, cream, charcoal or monochrome is often best. The palette must fit the brand's positioning.

## 5. Motion
Motion is fundamental, but follow a hierarchy: don't animate everything. Options:
- scroll-triggered reveals and parallax
- masked or staggered text reveals
- image clip and expand
- magnetic buttons and hover states
- animated navigation
- sticky storytelling sections
- horizontal scroll (only where justified)
- galleries and SVG path drawing
- subtle background movement
- entrance and exit transitions

Keep it fluid and usable.

## 6. Hero
The most important moment, and never the same structure twice. Options:
- cinematic full-bleed
- typography-led
- asymmetric editorial
- split-screen or layered images
- oversized type interacting with imagery
- unconventional grids

Communicate what the business does immediately. No "Welcome to our website" or similar generic lines.

## 7. Layout
Mix:
- asymmetric and editorial grids
- full-width sections
- overlaps and layering
- large type and controlled negative space
- unexpected transitions
- image-led storytelling

Sections can differ in structure while the language stays cohesive.

## 8. Imagery
Use high-quality, relevant images (Pixabay, royalty-free) with no irrelevant placeholders and no emoji as visuals. Never fake product UIs or misleading imagery. If a fitting asset isn't available, use a clearly specified placeholder rather than inventing brand assets.

## 9. Micro-interactions
Every interactive element responds: buttons, nav indicators, accordions, image hovers, tabs, form states, loading transitions. Use counters only where meaningful, and never with invented numbers.

## 10. Responsive
Desktop, tablet and mobile are distinct experiences, each with its own:
- type scales and navigation
- image placement
- touch interactions
- animation adjustments
- mobile network performance

## 11. Technical
- Semantic, accessible, SEO-friendly HTML.
- Optimised, lazy-loaded images and efficient 60 fps animation.
- Support prefers-reduced-motion.
- Use CSS where it's enough. Use GSAP or Motion only if needed, from a CDN with a pinned version.
- Avoid unnecessary dependencies.

## 12. Conversion
Every page needs:
- a clear purpose and strong messaging
- obvious navigation
- the right calls to action
- trust built from real facts only
- relevant services
- a clear contact path

## 13. Originality
Never reuse a previous preview's:
- layout or hero composition
- colour combination
- section sequence
- animation concepts
- font pairing

Log each preview's choices in `design-log.md` and check them before starting a new one.

## 14. Quality check (answer all 10 before finishing; if any is "no", improve it)
1. Premium?
2. Distinctive identity?
3. Right for the industry?
4. Hero makes an immediate impression?
5. Type and imagery work together?
6. Motion purposeful?
7. Every section has a reason to exist?
8. Mobile equally polished?
9. Avoids AI-generic patterns?
10. Competitive with Awwwards-level agencies?

## Outreach rules (still apply, override nothing above except content)
- Use only real facts from the business's own site. No invented reviews, prices, awards, years or numbers.
- Don't use their logo or photos. Show the business name as text.
- Keep the top banner: "Concept preview made by LOLCorp PVT LTD. Not the official website of <business>."
- Include `<meta name="robots" content="noindex, nofollow">`.
- Credit stock photos and say they don't show the business's own work.

## The $10k bar (added 2026-12-03, applies to every preview)
Every preview must look and move like a premium agency build, not a template. Minimum for each page:
- Wire the shared motion kit: `python3 tools/add_motion.py previews/<slug>/index.html` (GSAP + ScrollTrigger + SplitText + Lenis smooth scroll, `previews/kit/`). Motion only moves things; the visual design stays bespoke.
- An intro curtain with the business name (`data-intro`), a scroll progress bar, and a custom cursor on desktop.
- Hero: oversized type (headline set to fill the measure) over or beside a big photograph with parallax; headline lines rise in (`data-split` in `data-hero`).
- At least one signature scroll scene: a pinned horizontal run (`data-horizontal`), a pinned image stack (`data-stack`), a photo that grows to full bleed (`data-grow`), or a scroll-lit list.
- A marquee strip, split-text reveals on every section head, staggered reveals, magnetic primary buttons, hover-image rows where a list allows.
- A giant wordmark in the footer that assembles on scroll.
- Check with `node tools/motion_check.js <slug> <outdir>` (zero console errors) and `node tools/wide.js <slug> 360` (nothing wider than the screen), then look at the frames.
- Reduced motion and no-JS must still show the whole page.
