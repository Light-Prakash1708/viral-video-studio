import json
from style import S,B
G="Background painting for a dark hand-inked horror cartoon film: black ink outlines, ink hatching, gritty watercolour texture, near-black blues and browns, one single warm light source, deep shadows, frightening and beautiful, clear readable shapes. No people, no text, no letters. "
J=[]; a=lambda i,p,w,h,s:J.append(dict(id=i,prompt=p,w=w,h=h,seed=s)); g=lambda i,p,s:a(i,G+p,1024,576,s)
g('l_house',"A lonely old two-storey stone and wood library building on a snowy Himalayan hillside at night, tall narrow windows glowing warm yellow, a carved wooden double door, bare black deodar trees, falling snow, dark mountains behind.",401)
g('l_hall',"Inside a very old library at night, one-point perspective down a long aisle between towering wooden bookshelves full of old books, one hanging brass oil lamp, a wooden reading table with an open book in the foreground, ladders, dust, the far end lost in darkness.",402)
g('l_window',"Seen through a tall frosted library window from inside at night: a snowy slope, and standing in the falling snow a crowd of many dark still silhouettes of people side by side, each with tiny pale glowing eyes and each holding a small open book.",403)
W="a dead old Indian librarian, very tall and thin, about seventy, ash grey wrinkled skin, thin white hair combed back, small round spectacles whose glasses are blank glowing white so that no eyes are visible, an old fashioned dark brown three-piece suit and long coat, a far too wide polite smile full of long yellow teeth"
a('l_old',S+"One single character: "+W+". He stands straight facing the viewer, both long bony hands offering an old thick open book. Full body from head to shoes, entire figure visible with empty space around."+B,768,1216,404)
a('l_old_face',S+"Head and shoulders portrait of "+W+". Facing the viewer, head slightly tilted."+B,768,896,405)
json.dump(J,open('g12.json','w')); print(len(J))
