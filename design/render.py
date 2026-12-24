from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math
from functools import lru_cache
P=Path(__file__).resolve().parents[1]
W,H=1200,580
F='/usr/share/fonts/truetype/artifacts/'
BG='#171720'; WHITE='#fcfbff'; MUTED='#c4c4d5'; LINE='#48485c'; PANEL='#22222e'; VIOLET='#b5a5ff'; MINT='#80e6cf'; BLUE='#a0b5ff'; GOLD='#f0d099'
@lru_cache(maxsize=64)
def font(n,k='body'):
 return ImageFont.truetype(F+{'body':'inter/Inter_400Regular.ttf','bold':'space-grotesk/SpaceGrotesk_700Bold.ttf','mono':'dm-mono/DMMono_400Regular.ttf'}[k],n)
def t(d,x,y,s,n=23,c=WHITE,k='body',a='la'):
 d.text((x,y),s,fill=c,font=font(n,k),anchor=a)
def rect(d,xy,fill=PANEL,stroke=LINE,r=8,w=1):
 d.rounded_rectangle(xy,radius=r,fill=fill,outline=stroke,width=w)
def wire(d,pts,c,p=None):
 d.line(pts,fill=c,width=4,joint='curve')
 if p is not None:
  ls=[math.dist(a,b) for a,b in zip(pts,pts[1:])]; remain=p*sum(ls)
  for a,b,l in zip(pts,pts[1:],ls):
   if remain <= l:
    q=remain/l if l else 0;x=a[0]+q*(b[0]-a[0]);y=a[1]+q*(b[1]-a[1])
    d.ellipse((x-7,y-7,x+7,y+7),fill=WHITE,outline=c,width=2);break
   remain-=l
HEADER_LOGO=Image.open(P/'assets/codex-model-router-logo.png').convert('RGBA')
HEADER_LOGO.thumbnail((68,68),Image.Resampling.LANCZOS)
def frame(title,sub,index):
 im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
 im.paste(HEADER_LOGO,(42,31),HEADER_LOGO)
 t(d,126,24,'CODEX MODEL ROUTER',16,VIOLET,'mono')
 t(d,126,48,title,32,WHITE,'bold')
 t(d,126,87,sub,19,MUTED)
 t(d,1158,36,index+' / 03',17,MUTED,'mono','ra')
 d.line((42,123,1158,123),fill=LINE,width=2)
 return im,d
def caption(d,s,phase,total):
 d.line((42,509,1158,509),fill=LINE,width=2)
 t(d,42,526,s,23,WHITE,'bold')
 for i in range(total):
  x=1158-(total-i)*26
  d.rounded_rectangle((x,540,x+16,547),radius=3,fill=MINT if i<=phase else LINE)
def node(d,xy,label,desc,active=False,c=MINT):
 x,y,X,Y=xy;rect(d,xy,PANEL,c if active else LINE,8,3 if active else 1)
 if active:d.rectangle((x+1,y+10,x+5,Y-10),fill=c)
 t(d,x+16,y+15,label,24,WHITE,'bold')
 t(d,x+16,y+48,desc,19,c if active else MUTED)
def routing(tim):
 im,d=frame('From request to result','A checkout fix, split by expertise and checked before handoff.','01')
 phase=min(4,int(tim/2)); p=tim%2/2
 # precise schematic; wires are visible even in first frame
 wire(d,[(249,321),(319,321)],VIOLET if phase==0 else LINE,p if phase==0 else None)
 for j,(yy,c) in enumerate([(197,MINT),(321,BLUE),(445,GOLD)]):
  wire(d,[(552,321),(597,321),(597,yy),(663,yy)],c if phase==j+1 else LINE,p if phase==j+1 else None)
  wire(d,[(944,yy),(976,yy),(976,321),(1005,321)],MINT if phase==4 else LINE,p if phase==4 else None)
 node(d,(42,274,249,368),'Request','Fix checkout',phase==0,VIOLET)
 node(d,(319,251,552,391),'Supervisor','Assess scope',True,VIOLET)
 t(d,335,335,'Assign work',19,MUTED)
 for j,(yy,label,desc,c) in enumerate([(197,'Developer','Sol · Medium',MINT),(321,'Security analyst','Astra · High',BLUE),(445,'Senior dev / QA','Sol · Extra high',GOLD)]):
  node(d,(663,yy-46,944,yy+46),label,desc,phase==j+1,c)
 rect(d,(1005,274,1158,368),PANEL,MINT if phase==4 else LINE,8,3 if phase==4 else 1)
 t(d,1081,290,'Review',24,WHITE,'bold','ma');t(d,1081,327,'& report',19,MINT if phase==4 else MUTED,'body','ma')
 caption(d,['Read the request and establish scope','Implement the bounded change','Review access checks independently','Verify regression coverage','Reconcile evidence and deliver the result'][phase],phase,5)
 return im
ROLES=[('Quick operator','Simple edits'),('Developer','Implementation'),('UI/UX designer','Interface design'),('Senior dev / QA','Complex debugging'),('Idea brainstormer','Explore options'),('Research analyst','Gather evidence'),('Security analyst','Defensive review'),('Supervisor / architect','Complex planning')]
def specialists(tim):
 im,d=frame('The eight specialists','Two model families, four reasoning levels each.','02')
 sel=min(7,int(tim/1.25))
 for col,(model,c) in enumerate([('GPT-6.2 Sol',MINT),('GPT-6.2 Astra',VIOLET)]):
  x=42+col*576
  t(d,x,140,model,27,c,'bold')
  for row,eff in enumerate(['Low','Medium','High','Extra high']):
   i=col*4+row;y=187+row*76
   active=i==sel
   if active:rect(d,(x-7,y-4,x+540,y+63),PANEL,c,6,2)
   else:d.line((x,y+64,x+533,y+64),fill=LINE,width=1)
   t(d,x+7,y+1,eff,18,c,'mono')
   for k in range(4):
    d.rounded_rectangle((x+8+k*26,y+35,x+27+k*26,y+42),radius=2,fill=c if k<=row else LINE)
   t(d,x+151,y+1,ROLES[i][0],24,WHITE,'bold')
   t(d,x+151,y+33,ROLES[i][1],19,MUTED)
 caption(d,'Selected: '+ROLES[sel][0],sel,8)
 return im
def escalation(tim):
 im,d=frame('Escalate when the task needs it','A blocker should lead to a specific next step, not a blind retry.','03')
 phase=min(3,int(tim/2.5));p=tim%2.5/2.5
 steps=[('Start','Sol · Medium','Routine change',MINT),('Blocked','Missing evidence','Unclear access rule',GOLD),('Escalate','Astra · High','Read-only review',VIOLET),('Report','Check outcomes','Explain the route',MINT)]
 for i,(title,model,desc,c) in enumerate(steps):
  x=42+i*283
  if i<3:wire(d,[(x+251,227),(x+283,227)],c if phase==i+1 else LINE,p if phase==i+1 else None)
  rect(d,(x,161,x+251,295),PANEL,c if phase==i else LINE,8,3 if phase==i else 1)
  t(d,x+14,176,title,28,WHITE,'bold')
  t(d,x+14,216,model,18,c,'mono');t(d,x+14,254,desc,19,MUTED)
 # real-looking plain log, not glowing terminal or decoration
 rect(d,(42,326,1158,485),'#1c1c27',LINE,8,1)
 t(d,60,339,'Example routing log',22,WHITE,'bold')
 for j,(role,model,eff,status) in enumerate([('Developer','gpt-6.2-sol','medium','Completed'),('Security','gpt-6.2-astra','high','Review returned')]):
  yy=383+j*42
  active=phase>=j+2
  c=MINT if active else MUTED
  t(d,60,yy,role,20,c,'mono');t(d,307,yy,model,20,c,'mono');t(d,643,yy,eff,20,c,'mono');t(d,832,yy,status,20,c,'mono')
 caption(d,['Use routine effort first','Identify the missing evidence','Escalate to the right specialist','Report requested settings and observed outcomes'][phase],phase,4)
 return im
def hero():
 # large, readable original schematic, no taglines in the footer
 im=Image.new('RGB',(1200,365),BG);d=ImageDraw.Draw(im)
 d.rectangle((0,0,1199,5),fill=VIOLET)
 logo=Image.open(P/'assets/codex-model-router-logo.png').convert('RGBA');logo.thumbnail((74,74),Image.Resampling.LANCZOS)
 im.paste(logo,(40,36),logo)
 t(d,135,43,'Codex Model Router',31,WHITE,'bold')
 t(d,42,131,'Route the work.',52,WHITE,'bold')
 t(d,42,194,'Keep the context lean.',44,MINT,'bold')
 t(d,42,286,'Native agents · Adaptive reasoning · Clear handoffs',22,MUTED)
 # quiet diagram: 1 request, 2 model branches, 4 effort tiers
 d.line((742,34,742,330),fill=LINE,width=2)
 t(d,778,39,'MODEL ROUTING',16,MUTED,'mono')
 rect(d,(778,139,880,193),PANEL,VIOLET,6,2);t(d,829,150,'Task',23,WHITE,'bold','ma')
 wire(d,[(880,166),(921,166),(921,110),(956,110)],MINT)
 wire(d,[(880,166),(921,166),(921,237),(956,237)],VIOLET)
 for yy,model,c in [(110,'Sol',MINT),(237,'Astra',VIOLET)]:
  rect(d,(956,yy-37,1156,yy+37),PANEL,c,6,2);t(d,972,yy-24,model,27,WHITE,'bold')
  for k in range(4):d.rounded_rectangle((974+k*40,yy+12,1003+k*40,yy+18),radius=2,fill=c)
 t(d,956,297,'Low to extra high',19,MUTED,'mono')
 im.save(P/'assets/hero.png')
hero()
for fn,name in [(routing,'routing'),(specialists,'specialists'),(escalation,'escalation')]:
 frames=[fn(i/12) for i in range(120)]
 frames[0].save(P/'assets'/f'{name}.gif',save_all=True,append_images=frames[1:],duration=83,loop=0,optimize=True,disposal=1)
 frames[72].save(P/'design'/f'{name}-still.png')
 frames[0].save(P/'design'/f'{name}-start.png')
