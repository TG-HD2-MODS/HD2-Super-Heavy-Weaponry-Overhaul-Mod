import json
from PIL import Image,ImageDraw,ImageFont
im=Image.open('fin/cutaway.jpg').convert('RGB'); W,H=im.size; d=ImageDraw.Draw(im)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
P={'bridge':(70,225),'briefing':(75,440),'war_council':(185,75),'firing_range':(110,540),'armory':(290,345),'cryo_bay':(250,600),'barracks':(505,560),'concourse':(690,235),'workshop':(400,50),'engineering':(560,80),'broadcast':(690,130),'trophy_hall':(700,185),'hellpod_bay':(560,620),'hangar':(960,250),'gun_deck_starboard':(1110,300),'gun_deck_port':(740,730)}
NEW={'briefing':'Briefing hall','war_council':'War council','firing_range':'Firing range','cryo_bay':'Cryo and medical','workshop':'Stratagem workshop','broadcast':'Broadcast studio'}
L=json.load(open('fin/labels.json'))
for k,(x,y) in P.items():
    t={'hellpod_bay':'Hellpod bay','trophy_hall':'Trophy hall','gun_deck_starboard':'Gun deck','gun_deck_port':'Gun deck'}.get(k,NEW.get(k,k.capitalize()))
    tx,ty=L[k][0]*W,(1-L[k][1])*H
    if k=='concourse': tx,ty=475,338
    if k=='gun_deck_starboard': tx,ty=1060,345
    d.line((x,y,tx,ty),fill=(236,190,60),width=2); d.ellipse((tx-4,ty-4,tx+4,ty+4),fill=(236,190,60))
    b=d.textbbox((x,y),t,font=f,anchor='mm'); d.rectangle((b[0]-9,b[1]-6,b[2]+9,b[3]+6),fill=(236,190,60) if k in NEW else (24,26,30),outline=(236,190,60)); d.text((x,y),t,font=f,anchor='mm',fill=(24,26,30) if k in NEW else (245,243,236))
im.save('fin/cutaway_labeled.jpg',quality=92)
