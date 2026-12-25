# draft many models, 2 at a time, then make a contact sheet
n=$1; echo $n | tr , '\n' | xargs -P4 -I{} sh -c '../v/bin/python build.py {} draft 2>&1 | grep -E "size|Error|line [0-9]"'
../v/bin/python - $n <<'P'
import sys,os
from PIL import Image
n=sys.argv[1].split(','); c=2 if len(n)<=4 else 3; w=1900//c; h=w*5//8
W=Image.new('RGB',(w*c,h*-(-len(n)//c)))
for i,k in enumerate(n):
    if os.path.exists(f'out/{k}_d0.jpg'): W.paste(Image.open(f'out/{k}_d0.jpg').resize((w,h)),(i%c*w,i//c*h))
W.save('out/sheet.jpg',quality=90)
P
