import json; from style import *
P="Close head-and-shoulders picture, facing the viewer: "; W1,H1=768,896
K="Keep the same person, same hair, same clothes, same head position, same framing, same ink outlines and the same plain grey background. "
J=[
('him_up',S+full("Facing the viewer: "+HIM+", "+VOID+", both extremely long arms stretched straight up above the head with fingers spread, head tilted sharply to the other side.")+B,704,1152,61,None),
('raj',S+P+RAJ+". Serious, calm and tired, mouth closed, looking straight at the viewer."+B,W1,H1,62,None),
('raj_dead',K+"But now he is a drowned dead man: ash grey wet skin with dark veins, water running down his face, hair dripping, both eyes completely blank glowing white with no iris, blue cracked lips slightly open, a deep old crack across the forehead. Sad and terrifying.",W1,H1,63,'raw/raj.png'),
('her_face',S+"Extreme close-up of a ghost face pressed close to the viewer, face filling the picture: a drowned woman, ash grey wet skin with dark veins, soaking wet black hair ropes falling across the face, eyes are deep black hollows with tiny glowing white pinpoints, mouth stretched impossibly wide open in a scream, black inside. Both long bony grey hands with dark nails pressed flat beside her face."+B,W1,H1,64,None),
('shawl',S+"Close waist-up picture, facing the viewer: an old stranger with a coarse dark brown village blanket draped loosely over his head and wrapped around his body. His whole face is lost in pure black shadow, nothing of it is visible except two tiny glowing white pinpoint eyes. Very long jointed grey bony fingers with dark nails rest on his knees. Sitting perfectly still."+B,W1,H1,65,None),
('shawl_teeth',K+"Now his grey dead face leans out of the black shadow of the blanket: skin like wet paper stretched over a skull, tiny glowing white pinpoint eyes in deep black sockets, and a smile that is far too wide, reaching the ears, with dozens of long thin teeth. Extremely frightening.",W1,H1,66,'raw/shawl.png'),
('papa',S+P+PAPA+". Cheerful and confident, slight closed-mouth smile under the moustache."+B,W1,H1,67,None),
('papa_s',K+"But now he is terrified: eyes wide open behind the glasses, eyebrows high, sweat drops on the forehead, mouth slightly open, face pale.",W1,H1,68,'raw/papa.png'),
('dadi',S+P+DADI+". Stern, wise and completely fearless, mouth closed."+B,W1,H1,69,None),
('bunty',S+P+BUNTY+". Cheeky half smile, one eyebrow up, mouth closed."+B,W1,H1,70,None),
('bunty_s',K+"But now he is terrified: eyes extremely wide with small pupils, eyebrows high, face pale and sweating, mouth slightly open, shoulders pulled up.",W1,H1,71,'raw/bunty.png'),
('tuli_scream',K+"But now she screams with all her strength: mouth wide open showing upper teeth and tongue, eyes squeezed half closed with tears, eyebrows down.",W1,H1,72,'raw/tuli.png'),
('couple_hitch',S+"Full body picture from head to feet of two people standing side by side at the edge of a road, seen from some distance, facing the viewer: "+HER+"; next to her "+HIM+". Both faces are lost in black shadow with tiny white pinpoint eyes. Each of them holds one very long thin arm out to the side with an open hand, asking a car to stop. Entire figures visible with empty space around."+B,832,896,73,None),
('couple_alive',S+"Full body picture from head to feet of a young married Indian couple, both about twenty-eight years old, alive and human, standing close together in heavy rain, soaked and shivering, gentle worried faces: she wears an ivory white salwar kameez with a long dupatta and has long wet black hair, he wears a pale blue shirt and dark trousers and holds a broken umbrella over her. Each raises one hand to ask for a lift. Entire figures visible with empty space around."+B,832,896,74,None),
('hand',S+"A single long dead grey hand pressed flat against glass, palm facing the viewer, five extremely long jointed bony fingers spread wide, dark nails, water drops, wrist and tattered white wet sleeve at the bottom."+B,640,832,75,None),
('gud',S+"Two old wrinkled brown hands of an Indian grandmother with a white sari border and a brown wool cardigan sleeve, holding out an open round red tin box full of golden brown lumps of jaggery, offering it to the viewer."+B,832,640,76,None),
('claw',S+"A very long thin dead grey arm in a coarse dark brown blanket sleeve reaching in from the right side, with an extremely long jointed bony hand delicately picking up a lump with two fingers, side view."+B,832,512,77,None),
('tuli_smile',K+"But now she is calm and relieved, a small brave smile with closed lips, soft eyes, tears drying on the cheeks.",W1,H1,78,'raw/tuli.png'),
]
json.dump([dict(id=i,prompt=p,w=w,h=h,seed=s,**({'ref':r} if r else {})) for i,p,w,h,s,r in J],open('g4.json','w')); print(len(J))
g=json.load(open('g3.json')); json.dump([x for x in g if x['id']!='road'],open('g3.json','w'))
