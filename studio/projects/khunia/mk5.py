import json; from style import *
H=" Only this hand and arm, cut off at the elbow, nothing else, no body, no face."
J=[
('wheel',S+"Two strong brown hands of an Indian taxi driver in old bottle-green jacket sleeves gripping the top half of a large thin black steering wheel, seen straight from the front as if from the windscreen, the wheel is a wide dark circle in the lower half of the picture, knuckles tense. Only the hands, sleeves and wheel, no body, no face."+B,896,640,91),
('h_tuli',S+"The small hand and forearm of a nine year old Indian child in a chunky knitted pink sweater sleeve with a white stripe, the arm rises from the bottom of the picture, index finger pointing to the upper left, other fingers curled."+H+B,576,768,92),
('h_mum',S+"The hand and forearm of an Indian woman in a teal kurta sleeve with three thin gold bangles, the arm rises from the bottom of the picture, fingers softly bent as if about to touch her own cheek in worry, seen from the back of the hand."+H+B,576,768,93),
('h_papa',S+"The hand and forearm of an Indian man in a maroon knitted sweater sleeve with a steel wrist watch, the arm rises from the bottom of the picture, open palm turned up, explaining something confidently."+H+B,576,768,94),
('h_bunty',S+"Two hands of a teenage Indian boy in bright yellow hoodie sleeves clutching the top edge of a worn brown car seat from behind, fingers digging into the seat, knuckles white with fear. Only the hands and the top edge of the seat."+B,896,512,95),
('b_tuli',S+"Head and shoulders of a nine year old Indian girl seen exactly from behind, back of the head only, messy black hair in a high ponytail with loose strands and a red hair band, chunky knitted pink sweater. The face is not visible."+B,768,832,96),
]
json.dump([dict(id=i,prompt=p,w=w,h=h,seed=s) for i,p,w,h,s in J],open('g5.json','w'))
