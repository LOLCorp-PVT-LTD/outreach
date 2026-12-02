# Outreach project

- Each preview is a separate, bespoke design. Before designing, read `DESIGN_DIRECTIVE.md`, load the Hallmark design skill (`anthropic-skills:hallmark`) and check `design-log.md` so nothing is reused.
- `tools/build_preview.py` and `tools/template.html` are legacy, kept only for Run 1. Don't use them for new previews.
- Use Pixabay for images (`PIXABAY_API_KEY`, and send a browser User-Agent header). Download the images into `previews/<slug>/img/` and credit them.
- Previews go in `previews/<slug>/index.html` and are published at https://outreach.lolcorp.co.uk/previews/<slug>/ through GitHub Pages from this branch.
- Never contact anyone or submit a form without the user's explicit go-ahead for that business. Never get around a CAPTCHA or anti-spam check. Leave email-only leads for the user.
