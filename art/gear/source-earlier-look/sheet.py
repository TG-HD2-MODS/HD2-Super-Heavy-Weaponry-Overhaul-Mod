import sys
from PIL import Image
n=sys.argv[1].split(','); suf=sys.argv[2].split(',') if len(sys.argv)>2 else ['_d0','_d1']
W=Image.new('RGB',(800*len(suf),500*len(n)))
for i,k in enumerate(n):
  for j,s in enumerate(suf): W.paste(Image.open(f'out/{k}{s}.jpg').resize((800,500)),(j*800,i*500))
W.save('out/sheet.jpg',quality=88)
