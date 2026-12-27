import json
from style import S,B
J=[]; a=lambda i,p,w,h,s:J.append(dict(id=i,prompt=p,w=w,h=h,seed=s))
W="a drowned ghost woman of an old Indian village, about twenty-five years old when she died, ash grey wet skin, wearing a soaking wet dark blue cotton sari pulled far over her head so that her whole face is lost in pure black shadow, long wet black hair hanging out of the sari like river weed, red glass bangles on her thin grey wrists"
a('n_woman',S+"One single character: "+W+". She sits upright facing the viewer, knees together, and holds a small bundle of white cloth shaped like a sleeping baby in her lap with both arms, water dripping from her elbows. Whole seated figure from head to feet visible with empty space around."+B,832,1024,301)
a('n_face',S+"Head and shoulders portrait of "+W+". Inside the black shadow of the sari only two sad glowing pale eyes and the faint outline of grey lips are visible. Facing the viewer."+B,768,896,302)
a('n_under',"Background painting for a dark hand-inked horror cartoon film: black ink outlines, ink hatching, gritty watercolour texture, near-black blues and greens, clear readable shapes. No text, no letters. Under water in a dark muddy river, looking up: the long black wooden bottom of a rowing boat floats on the bright silver-green surface above, river weed, thin beams of pale light, and from the darkness below one long grey arm with red glass bangles reaches up and knocks with its knuckles on the wood of the boat.",1024,576,303)
json.dump(J,open('g11.json','w')); print(len(J))
