"""Soft glow around bright lights; saves a phone-friendly JPEG."""
import sys
from PIL import Image, ImageFilter, ImageChops
for src, dst in zip(sys.argv[1::2], sys.argv[2::2]):
    im = Image.open(src).convert("RGB"); q = im.resize((im.width // 4, im.height // 4), Image.LANCZOS)
    hot = q.point(lambda v: max(0, v - 185) * 3)
    g = ImageChops.add(hot.filter(ImageFilter.GaussianBlur(3)).point(lambda v: v * .5), hot.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * .45))
    ImageChops.screen(im, g.resize(im.size, Image.BICUBIC)).save(dst, quality=90)
