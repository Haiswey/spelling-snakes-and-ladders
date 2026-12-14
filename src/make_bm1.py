# Builds src/words_bm1.json: the Year 1 Bright Minds 2027 spelling list (Drive doc "2027 Spelling List Words"), units 1-10.
# Words already in words.json keep their sentence and picture (so audio and pictures are shared); new words are listed below.
# "ph": true = a phrase (more than one word): shown and spoken on the study flashcards, not asked in the spelling game.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
old = {x['w'].lower(): x for x in json.load(open(os.path.join(here, 'words.json'), encoding='utf8'))}

# unit -> (single words, phrases).  Colour swatches: "#hex".  p None = no picture (adjectives, verbs).
UNITS = {
 1: ("one two three four five six seven eight nine ten red blue yellow white", []),
 2: ("whiteboard window marker desk bag ruler rubber book pencil chair clean close open please", ["line up", "sit down", "pass me"]),
 3: ("kite train boat bike top plane robot doll ball new old big small long short beautiful ugly", ["teddy bear"]),
 4: ("monday tuesday wednesday thursday friday saturday sunday", ["at a park", "fly a kite", "listen to music", "ride a bike", "play football", "play with friends", "play hide-and-seek", "read a book", "busy week"]),
 5: ("bird monkey tiger elephant giraffe snake cow horse sheep chicken duck rabbit fish lion bear frog", []),
 6: ("canteen cheese eggs beans lettuce salad juice sandwich pizza bananas oranges pineapples apples grapes carrots corn tomatoes healthy yummy", []),
 7: ("head shoulder fingers leg hand arm body eye knee feet circle square triangle rectangle", []),
 8: ("skirt trousers shorts dress blouse shoes socks hat jacket black pink green orange purple", ["T-shirt"]),
 9: ("bus car motorbike seatbelt helmet stop wait angry sad happy scared tired", ["traffic light", "cross the road"]),
 10: ("beach", ["have a picnic", "go swimming", "play with a ball", "go surfing", "collect seashells", "make a sandcastle", "take a photo", "eat ice cream"]),
}
# new words: word -> (picture key or "#colour" or None, sentence)
NEW = {
 'white': ('@white', 'The clouds are ___.'), 'whiteboard': ('@whiteboard', 'The teacher writes on the ___.'), 'window': ('@window', 'I look out of the ___.'),
 'marker': ('@marker', 'The teacher has a red ___.'), 'chair': ('@chair', 'I sit on a ___.'), 'clean': (None, 'I ___ my desk.'), 'close': (None, 'Please ___ the door.'),
 'open': (None, 'Please ___ your book.'), 'boat': ('@boat', 'The ___ is on the sea.'), 'top': ('@top', 'I spin my ___.'), 'new': (None, 'I have a ___ bag.'),
 'old': (None, 'My grandpa is ___.'), 'small': (None, 'The mouse is ___.'), 'long': (None, 'The ruler is ___.'), 'short': (None, 'My pencil is ___.'),
 'beautiful': (None, 'The flower is ___.'), 'ugly': (None, 'The monster is ___.'),
 'bird': ('@bird', 'The ___ can fly.'), 'monkey': ('@monkey', 'The ___ eats a banana.'), 'tiger': ('@tiger', 'The ___ is big and strong.'), 'giraffe': ('@giraffe', 'The ___ has a long neck.'),
 'snake': ('@snake', 'The ___ has no legs.'), 'cow': ('@cow', 'The ___ gives us milk.'), 'horse': ('@horse', 'I ride a ___.'), 'sheep': ('@sheep', 'The ___ has soft wool.'),
 'rabbit': ('@rabbit', 'The ___ eats a carrot.'), 'lion': ('@lion', 'The ___ roars loudly.'), 'bear': ('@bear', 'The ___ likes honey.'),
 'canteen': ('@canteen2', 'We eat lunch in the ___.'), 'eggs': ('@eggs', 'Mum cooks ___ for breakfast.'), 'beans': ('@beans', 'I like green ___.'), 'lettuce': ('@lettuce', 'I put ___ in my sandwich.'),
 'salad': ('@salad', 'I eat a ___ for lunch.'), 'juice': ('@juice', 'I drink orange ___.'), 'bananas': ('@bananas', 'I eat yellow ___.'), 'oranges': ('@oranges', 'I peel the ___.'),
 'pineapples': ('@pineapples', 'The ___ are sweet and yellow.'), 'apples': ('@apples', 'I eat red ___.'), 'grapes': ('@grapes', 'I eat sweet ___.'), 'carrots': ('@carrots', 'I eat orange ___.'),
 'corn': ('@corn', 'I eat ___ with butter.'), 'tomatoes': ('@tomatoes', 'The ___ are red.'), 'healthy': (None, 'Fruit is ___ food.'), 'yummy': (None, 'The cake is ___!'),
 'shoulder': (None, 'I carry my bag on my ___.'), 'fingers': ('@fingers', 'I have five ___ on one hand.'), 'body': ('@body', 'My ___ is strong.'), 'eye': ('@eye', 'I see with my ___.'),
 'feet': ('@feet', 'I walk with my ___.'), 'circle': ('@circle', 'The ball is a ___.'), 'square': ('@square', 'The window is a ___.'), 'triangle': ('@triangle', 'The roof is a ___.'),
 'rectangle': ('@rectangle', 'The door is a ___.'),
 'dress': ('@dress', 'She wears a pink ___.'), 'blouse': ('@blouse', 'She wears a white ___.'), 'hat': ('@hat', 'I wear a ___ in the sun.'), 'black': ('#212121', 'The cat is ___.'), 'pink': ('#ec407a', 'The pig is ___.'),
 'bus': ('@bus', 'I go to school by ___.'), 'motorbike': ('@motorbike', 'Dad rides a ___.'), 'seatbelt': ('@seatbelt', 'I wear a ___ in the car.'), 'helmet': ('@helmet', 'I wear a ___ on my bike.'),
 'stop': ('@stop', 'Red means ___.'), 'wait': (None, 'Please ___ for me.'), 'angry': ('@angry', 'The boy is ___.'), 'sad': ('@sad', 'He is ___ and he cries.'), 'happy': ('@happy', 'I am ___ today.'),
 'scared': ('@scared', 'The boy is ___.'), 'tired': ('@tired', 'I am ___. I want to sleep.'),
}
# phrases: phrase -> (picture key, sentence with ___ where the phrase goes)
PHR = {
 'line up': ('@lineup', 'Please ___ at the door.'), 'sit down': ('@sitdown', 'Please ___ on the floor.'), 'pass me': ('@passme', 'Please ___ the ball.'),
 'teddy bear': ('@teddybear', 'I hug my ___.'), 'at a park': ('@atapark', 'I meet my friends ___.'), 'fly a kite': ('@flyakite', 'We ___ at the park.'),
 'listen to music': ('@listentomusic', 'I ___ every day.'), 'ride a bike': ('@rideabike', 'I can ___.'), 'play football': ('@playfootball', 'We ___ on the field.'),
 'play with friends': ('@playwithfriends', 'I ___ at school.'), 'play hide-and-seek': ('@hideandseek', "Let's ___!"), 'read a book': ('@readabook', 'I ___ before bed.'),
 'busy week': ('@busyweek', 'I have a ___.'), 'T-shirt': ('@tshirt', 'I wear a yellow ___.'), 'traffic light': ('@trafficlight', 'Stop at the red ___.'),
 'cross the road': ('@crosstheroad', 'Look left and right, then ___.'), 'have a picnic': ('@picnic', 'We ___ at the beach.'), 'go swimming': ('@swimming', 'I ___ in the sea.'),
 'play with a ball': ('@playball', 'We ___ on the sand.'), 'go surfing': ('@surfing', 'He likes to ___.'), 'collect seashells': ('@seashells', 'I ___ on the beach.'),
 'make a sandcastle': ('@makesandcastle', 'We ___ with sand.'), 'take a photo': ('@takephoto', "Let's ___ together."), 'eat ice cream': ('@eaticecream', 'We ___ on a hot day.'),
}
TILE = {1: 'n5', 2: 'ruler', 3: 'robot', 4: 'music', 5: 'elephant', 6: 'pizza', 7: 'hand', 8: 'jacket', 9: 'car', 10: 'beach'}
out, seen = [], set()
def tier(w): n = len(w); return 1 if n <= 4 else 2 if n <= 7 else 3
for u, (singles, phrases) in UNITS.items():
    g = f'u{u}'
    for w in singles.split():
        if w in seen: continue
        seen.add(w)
        if w in old:
            e = dict(old[w]); e['g'] = g; e.pop('hide', None)
        else:
            p, s = NEW[w]; e = {'w': w, 'p': p, 's': s, 't': tier(w), 'g': g}
        out.append(e)
    for ph in phrases:
        if ph.lower() in seen: continue
        seen.add(ph.lower()); p, s = PHR[ph]
        out.append({'w': ph, 'p': p, 's': s, 't': tier(ph), 'g': g, 'ph': True})
json.dump(out, open(os.path.join(here, 'words_bm1.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
need = sorted({e['p'][1:] for e in out if e['p'] and e['p'][0] == '@'})
print(len(out), 'entries,', sum(1 for e in out if e.get('ph')), 'phrases; unit tiles', TILE)
print('pictures still needed:', [k for k in need if k not in json.load(open(os.path.join(here, 'imgs.json')))])
