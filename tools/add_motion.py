"""Wire a preview to the shared motion kit. Usage: python3 tools/add_motion.py previews/<slug>/index.html"""
import sys
f = sys.argv[1]; s = open(f).read()
HEAD = """<script>(r=>{r.classList.add('js','m-wait');setTimeout(()=>{if(!r.classList.contains('m-on'))r.classList.add('m-off');r.classList.remove('m-wait')},2500)})(document.documentElement)</script>
<link rel="stylesheet" href="../kit/motion.css">
<script defer src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/SplitText.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/lenis@1.1.20/dist/lenis.min.js"></script>
<script defer src="../kit/motion.js"></script>"""
old = "<script>document.documentElement.classList.add('js')</script>"
if old in s: s = s.replace(old, HEAD)
elif '../kit/motion.js' not in s: s = s.replace('</head>', HEAD + '\n</head>')
open(f, 'w').write(s); print('wired', f)
