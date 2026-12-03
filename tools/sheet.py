import sys, glob
from PIL import Image
d, slug, tag, out = sys.argv[1:5]
fs = [f'{d}/{slug}-{tag}-intro.jpg'] + sorted(glob.glob(f'{d}/{slug}-{tag}-[0-9].jpg'), key=lambda x: int(x.rsplit('-',1)[1][:-4]))
ims = [Image.open(f) for f in fs]; sc = 0.3 if tag == 'd' else 0.42
ims = [i.resize((int(i.width*sc), int(i.height*sc))) for i in ims]
cols = 3 if tag == 'd' else 6; w, h = ims[0].size; rows = -(-len(ims)//cols)
S = Image.new('RGB', (cols*w + (cols-1)*6, rows*h + (rows-1)*6), 'white')
for k, im in enumerate(ims): S.paste(im, ((k%cols)*(w+6), (k//cols)*(h+6)))
S.save(out, quality=72)
