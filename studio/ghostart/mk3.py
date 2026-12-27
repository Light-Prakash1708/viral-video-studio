import json; from style import *
BGS="Background painting for a dark hand-inked horror cartoon film: black ink outlines, ink hatching, gritty watercolour texture, near-black blues and greens, thick fog, one single warm light source, deep shadows, frightening and beautiful, clear readable shapes. No people, no text, no letters. "
TR="One single tree cut out for a dark hand-inked horror cartoon film: black ink outlines, dense ink hatching, gritty watercolour texture, deep blue-green night colours, lit from the front by car headlights. The entire object is visible from the ground to the top with empty space around it. The background behind is one flat even plain light grey, nothing else. No text. "
J=[
# backgrounds
('cab_back',BGS+"Inside an old Indian Tata Sumo jeep at night, looking from the dashboard towards the back: two rows of empty worn brown rexine seats with headrests, dark side windows on both sides showing black forest, a small rear window at the end with faint blue moonlight, a tiny dim yellow ceiling lamp. Symmetrical view.",1024,576,31),
('cab_front',BGS+"Inside an old Indian Tata Sumo jeep at night, seen from the middle of the back seat looking forward: dark silhouettes of two front seat backs with headrests on the left and right edges, a dashboard with small glowing dials, a steering wheel on the right side, a rear-view mirror at the top centre. The whole windscreen area is filled with one flat plain light grey colour with nothing in it.",1024,576,32),
('cab_side',BGS+"Inside an old jeep at night, close view of the side door and its large closed window seen straight from the front: dark door panel with window winder at the bottom, thin black window frame, a small torn curtain at the left edge. The whole window glass area is one flat plain light grey colour with nothing in it.",1024,576,33),
('road',BGS+"A narrow old tar road at night runs straight into a dense dark sal forest, huge twisted trees with hanging roots close over the road like a tunnel, fog, cold blue moonlight, a pool of warm yellow headlight on the road in front.",1024,576,34),
('stone',BGS+"Close view of a small old Indian kilometre stone at the edge of a forest road at night, the rounded top painted yellow and the lower part white and completely blank, wet grass around it, lit by warm car headlights from the left, black forest and fog behind.",1024,576,35),
('crossing',BGS+"An abandoned railway level crossing in a dark forest at night: rusty rails across a cracked road, a broken red and white striped barrier hanging down, an old iron signal post with one lamp glowing deep red in the fog, plants growing over everything.",1024,576,36),
('bridge',BGS+"A road ends in the air: an old concrete bridge in a forest at night has collapsed, broken edge with bent iron rods in the foreground, a deep black gorge with white mist and a river far below, the other half of the bridge far away on the other side, moonlight.",1024,576,37),
('rain12',BGS+"A forest road bend at night in very heavy rain, water streaming on the tar, a single old yellow street lamp, dark huge trees, puddles with reflections.",1024,576,38),
('morning',BGS+"Early misty morning in a quiet green forest, soft golden sunlight through the trees, a rusted wreck of an old Tata Sumo jeep standing at the side of a road, windows broken, grass and creepers growing through it, moss on the roof. Peaceful and sad.",1024,576,39),
('top',BGS+"Seen straight from above, bird's eye view: dense black-green forest tree tops at night with one narrow grey road winding through it, thin fog drifting over the trees, moonlight.",1024,576,40),
('gorge_down',BGS+"Looking straight down from the edge of a broken bridge into a deep gorge at night: far below in the mist and shallow water lies a small rusted wreck of a jeep, rocks, moonlight on the water.",1024,576,41),
# road sprites
('tr1',TR+"A huge old banyan tree with a very thick twisted trunk and many hanging roots.",640,832,51),
('tr2',TR+"A tall straight dark sal tree with a rough trunk and a heavy leafy crown.",640,832,52),
('tr3',TR+"A dead leaning tree with bare claw-like branches and a hollow in the trunk that looks almost like a screaming face.",640,832,53),
('tr4',TR+"An old gnarled tree with a split trunk, thick roots above the ground and ragged leaves.",640,832,54),
('bu1',TR.replace('One single tree','One wide wild bush')+"A dense wide thorny jungle bush with ferns at its foot.",832,512,55),
('bu2',TR.replace('One single tree','One wide clump of tall grass')+"A wide clump of tall wild elephant grass and big taro leaves.",832,512,56),
('sumo_r',S+"An old dark blue Tata Sumo jeep seen exactly from behind at night, two glowing red tail lamps, dirty rear window, spare wheel on the back door, luggage tied on the roof rack, blank white number plate. No people."+B,832,704,57),
('sumo_f',S+"An old dark blue Tata Sumo jeep seen exactly from the front at night, both round headlamps shining bright warm yellow, dark windscreen, luggage tied on the roof rack, blank white number plate. No people."+B,832,704,58),
]
json.dump([dict(id=i,prompt=p,w=w,h=h,seed=s) for i,p,w,h,s in J],open('g3.json','w')); print(len(J))
