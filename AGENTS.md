# Outreach project

- Each preview is a separate, bespoke design. Before designing, read `DESIGN_DIRECTIVE.md` and check `design-log.md` so nothing is reused.
- Design skills to load for every preview, in this order:
  1. `anthropic-skills:hallmark`: art direction and the build.
  2. `anthropic-skills:emil-design-eng`: polish and component detail.
  3. `anthropic-skills:apple-design`: typography, depth and fluid, physical motion.
  4. `anthropic-skills:animate`: decide and build each animation. Add `anthropic-skills:animation-performance` if anything janks.
  5. `anthropic-skills:mobile-native`: phone feel (tap highlight, 100svh, safe areas, input zoom).
  6. `anthropic-skills:break-ui`: stress-test with worst-case content (long names, missing fields) and fix what breaks.
  7. `anthropic-skills:review-animations` (if listed): a final motion pass.
- `tools/build_preview.py` and `tools/template.html` are legacy, kept only for Run 1. Don't use them for new previews.
- Use Pixabay for images (`PIXABAY_API_KEY`, and send a browser User-Agent header). Download the images into `previews/<slug>/img/` and credit them.
- Previews go in `previews/<slug>/index.html` and are published at https://outreach.lolcorp.co.uk/previews/<slug>/ through GitHub Pages from this branch.
- Never contact anyone or submit a form without the user's explicit go-ahead for that business. Never get around a CAPTCHA or anti-spam check. Leave email-only leads for the user.
