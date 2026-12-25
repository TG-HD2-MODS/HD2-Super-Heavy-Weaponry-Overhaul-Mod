import sys
from PIL import Image
o,*n=sys.argv[1:]; a=Image.new('RGB',(1600,500*((len(n)+1)//2)))
for i,p in enumerate(n): a.paste(Image.open(p).convert('RGB').resize((800,500)),((i%2)*800,(i//2)*500))
a.save(o)
