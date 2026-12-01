import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
import sys
# Upacut v4 'red survives' photo treatment: black and white, with Upacut red kept in colour.
def redkeep(src, dst_base, maxw, sat_min=0.42, val_min=0.18, crop=None):
    im = Image.open(src).convert('RGB')
    if crop: im = im.crop(crop)
    if im.width > maxw:
        im = im.resize((maxw, round(im.height*maxw/im.width)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)/255
    hsv = np.asarray(im.convert('HSV')).astype(np.float32)/255
    h,s,v = hsv[...,0],hsv[...,1],hsv[...,2]
    # red hue: near 0 or near 1
    hd = np.minimum(h, 1-h)  # distance from red
    hue_m = np.clip(1 - (hd-0.025)/0.03, 0, 1)
    sat_m = np.clip((s - sat_min)/0.15, 0, 1)
    val_m = np.clip((v - val_min)/0.1, 0, 1)
    m = hue_m*sat_m*val_m
    mi = Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    m = np.asarray(mi).astype(np.float32)[...,None]/255
    # mono: luminance with contrast
    L = (0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2])
    L = np.clip((L-0.5)*1.22+0.47, 0, 1)
    mono = np.repeat(L[...,None],3,axis=2)
    # push red toward brand red, slightly
    out = mono*(1-m) + a*m
    o = Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8))
    o.save(dst_base+'.jpg', quality=80, optimize=True, progressive=True)
    o.save(dst_base+'.webp', quality=74, method=6)
    print(dst_base, o.size)
if __name__ == "__main__":
    # Usage: python3 tools/redkeep.py <input.jpg> <output-base-without-ext> [max_width] [sat_min]
    # No args: rebuild the v4 set from assets/originals (run from the project root).
    if len(sys.argv) >= 3:
        redkeep(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1400, float(sys.argv[4]) if len(sys.argv) > 4 else 0.42)
    else:
        O='assets/originals/'
        redkeep(O+'gym-interior.jpg','assets/hero-ring', 1600)
        redkeep(O+'bag-work.jpg','assets/bag-work', 1200)
        redkeep(O+'class-ring.jpg','assets/class-ring', 1200)
        redkeep(O+'community.jpg','assets/crew', 1400, sat_min=0.62)
        redkeep(O+'red-bags.jpg','assets/red-bags', 1200)
