import sys
from PIL import Image
f = sys.argv[2:]; w = 800; ims = [Image.open(p).convert('RGB') for p in f]; ims = [i.resize((w, round(i.height * w / i.width))) for i in ims]; h = max(i.height for i in ims)
o = Image.new('RGB', (w * 2 + 10, (h + 10) * ((len(f) + 1) // 2)))
for k, i in enumerate(ims): o.paste(i, (k % 2 * (w + 10), k // 2 * (h + 10)))
o.save(sys.argv[1])
