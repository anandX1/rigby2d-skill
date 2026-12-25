import sys
from PIL import Image
o=sys.argv[1]; w=int(sys.argv[2]); ims=[Image.open(f).convert('RGB') for f in sys.argv[3:]]; ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]
S=Image.new('RGB',(sum(i.width for i in ims),max(i.height for i in ims))); x=0
for i in ims: S.paste(i,(x,0)); x+=i.width
S.save(o,quality=88)
