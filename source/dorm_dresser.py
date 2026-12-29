"""Where every piece of the dresser goes. Imported by build.py. Sizes are in metres. The dresser stands on Z = 0, and its front faces -Y."""
import json, math, os
import live
from live import Live, choose, derive, frame, least, most, number, when_less, whole
NAME = 'Dorm dresser'; START = json.loads(os.environ.get('DRESSER', '{}'))   # other starting settings, for the ready-made files
def control(name, letter, value, *a, **k): return live.control(name, letter, START.get(name, value), *a, **k)
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); BACK, FRONT, DOWN = (-1, 0, 0), (0, -1, 0), (0, 0, -1)
WOODS = ('Light oak', 'Honey oak', 'Brown oak'); WOOD, END = WOODS[0], WOODS[0] + ' end grain'
WIDE = control('Width', 'W', .762, .50, 1.22, tip='30 inches is a usual size'); DEEP = control('Depth', 'D', .508, .40, .80); HIGH = control('Height', 'H', .762, .45, 1.25)
ASKED = control('Drawers', 'N', 3, 2, 6, 'NONE', 'All the same size. A low dresser has room for fewer'); OPENS = [control(f'Drawer {i + 1} open', f'O{i + 1}', 0., 0., .70, tip='Counted from the top') for i in range(6)]
STYLE = control('Drawer fronts', 'F', 0, 0, 4, 'NONE', '0 has a finger groove along the whole top edge, 1 has grooves top and bottom that stop short of the ends, 2 has a scoop, 3 has wire pulls and 4 has wooden knobs'); SLIDES = control('Slides', 'S', 0, 0, 1, 'NONE', '0 has ball bearings and opens all the way, 1 has rollers and opens most of the way')
OAK = control('Wood colour', 'C', 0, 0, 2, 'NONE', '0 light, 1 honey, 2 brown'); TOPCOLOUR = control('Top finish', 'T', 0, 0, 5, 'NONE', '0 light oak, 1 brown oak, 2 maple, 3 white, 4 grey, 5 black'); WEAR = control('Wear', 'A', .35, 0., 1., 'FACTOR', 'Knocks and rubbed edges')
LAMINATES = tuple(c + ' laminate' for c in ('Light oak', 'Brown oak', 'Maple', 'White', 'Grey', 'Black')); EDGES = ('Light oak edging', 'Brown edging', 'Light oak edging', 'Black edging', 'Black edging', 'Black edging'); STEEL, PLASTIC, PULL, ZINC = 'White powder coat', 'Black textured powder coat', 'Black powder coat', 'Zinc-plated steel'
MATERIALS = {'wood-oak-varnished/Varnished oak': [w + e for w in WOODS for e in ('', ' end grain')], 'laminate/Laminate': [*LAMINATES, *sorted(set(EDGES))], 'powder-coat/Powder coat': [STEEL, PLASTIC, PULL], 'zinc-plated-steel/Zinc-plated steel': [ZINC]}
GROUPS = {'sawn-board/Sawn board': ['Sawn board'], 'drawer/Drawer': ['Drawer'], 'ball-slide/Ball slide': ['Ball slide'], 'drawer-slide/Drawer slide': ['Drawer slide'], 'metal-fastener/Metal fastener': ['Metal fastener'], 'metal-bar/Metal bar': ['Metal bar'], 'turned-part/Turned part': ['Turned part']}
OUTLINES = {'turned-part/Turned part': ['Drawer knob']}   # curves that a piece is turned from
MOVING = []
TOP, PANEL, FRONTS, RAIL = .029, .0205, .019, .019   # thicknesses of the top, the sides, the drawer fronts and the rails
FOOT, OVER, EDGE = .006, .010, .003            # the feet, how far the top sticks out, and its plastic edging
LOW, GAP = .072, .004                          # the bottom of the lowest drawer, and the gaps around the fronts
OUTER = derive('OX', WIDE / 2 - OVER); FACE = derive('FY', OVER + .002 - DEEP / 2); REAR = derive('RY', DEEP / 2 - OVER - .002)   # the outside of the sides, and their front and back edges
UNDER = derive('UZ', HIGH - TOP); COUNT = derive('CN', least(ASKED, whole((UNDER - LOW) / .100 - .5))); UNIT = derive('UH', (UNDER - LOW) / COUNT); LONG = derive('DL', REAR - FACE - .040)   # one drawer, and how deep each drawer is
HOLE = derive('HW', (OUTER - PANEL) * 2); RUN = derive('RL', LONG - FRONTS - .012); REACH = derive('RC', when_less(SLIDES, 1, RUN - .010, RUN - .100))   # the space between the sides, the length of the slides, and how far a drawer opens
is_style = lambda n, yes, no=0.: when_less(abs(STYLE - n), .5, yes, no)
FINISH = {'Wood': OAK, 'Top': TOPCOLOUR}


def board(name, length, width, thick, x, y, at, seed, **k):   # `at` is the middle of its near end
    return dict(name=name, group='Sawn board', set=dict(dict(Length_1=length, Width=width, Thickness=thick, Seed=seed, Edge_radius=.0025, Edge_wear=WEAR * .4, Knocks=WEAR * .5, Point_spacing=2.), **k), mat={'Wood': WOOD, 'End grain': END}, at=frame(x, y, at))
def metal(name, group, x, y, at, seed, mat, **k): return dict(name=name, group=group, set=dict(k, Seed=seed, Edge_wear=WEAR), mat={'Metal': mat}, at=frame(x, y, at))


def drawer(name, z, high, pull, seed, on):   # a drawer, both kinds of slide, and every kind of handle. Only the chosen ones show
    y = FACE + .0008; width = HOLE - GAP; low = z + .012; shown = lambda v: v if on == 1 else on * v; ball = shown(1 - SLIDES); roller = shown(SLIDES)
    out = [dict(name=name, group='Drawer', set=dict(Width=width, Height=high, Depth=LONG, Front_thickness=FRONTS, Side_gap=.0135 - GAP / 2, Bottom_gap=.012, Top_gap=.025, Finger_bevel=is_style(0, .012), Groove_depth=is_style(1, .012), Finger_scoop=is_style(2, .024), Scoop_width=.150, Seed=seed, Edge_wear=WEAR * .5), mat={'Front': WOOD, 'Front end grain': END, 'Box': WOOD, 'Box end grain': END, 'Bottom': WOOD}, at=frame(X, Y, (0, y - pull, z)), show=on)]
    for s, side in ((-1, 'left'), (1, 'right')):
        for part, move in (('Cabinet half', 0), ('Drawer half', pull)):
            at = lambda up: frame(X, Y, (HOLE / 2 * s, y + FRONTS + .001 - move, low + up)); half = part.split()[0].lower(); both = dict(Part=part, Left=s < 0, Length=RUN, Gap=.0133, Seed=seed + s, Edge_wear=WEAR)
            out.append(dict(name=f'{name} {side} ball slide, {half}', group='Ball slide', set=dict(both, Height=.0455, Open=pull if half == 'cabinet' else 0.), mat={'Metal': ZINC, 'Balls': ZINC, 'Plastic': PLASTIC}, at=at(.004), show=ball)); out.append(dict(name=f'{name} {side} roller slide, {half}', group='Drawer slide', set=dict(both, Height=.036), mat={'Metal': STEEL, 'Roller': STEEL}, at=at(0.), show=roller))
        x = width * .27 * s; out.append(dict(metal(f'{name} {side} pull', 'Metal bar', X, DOWN, (x, y - pull, z + high / 2), seed + 5 + s, PULL, Shape='Bow', Length=.096, Height=.030, Corner_radius=.010, Bar_width=.008, Section='Round', Unevenness=0., Hammer_marks=0., Pitting=0.), show=shown(is_style(3, 1, 0))))
        out.append(dict(name=f'{name} {side} knob', group='Turned part', set=dict(Outline='Drawer knob', Width=.038, Unevenness=0., Out_of_round=0., Turning_marks=.05, Knocks=WEAR * .3, Edge_wear=WEAR * .5, Dirt=WEAR * .4, Seed=seed + 7 + s), mat={'Sides': WOOD, 'Ends': END}, at=frame(X, Z, (x, y - pull, z + high / 2)), show=shown(is_style(4, 1, 0))))
    return out


def pieces():
    # the top: a laminated board with plastic edging all round
    mid = UNDER + TOP / 2; edge = {'Wood': EDGES[0], 'End grain': EDGES[0]}; strip = dict(Edge_radius=.0012, Edge_wear=WEAR * .5, Knocks=WEAR * .3, Point_spacing=1.5)
    out = [dict(board('top', WIDE - EDGE * 2, DEEP - EDGE * 2, TOP, X, Y, (EDGE - WIDE / 2, 0, mid), 1, Edge_radius=.0003, Edge_wear=WEAR * .3, Knocks=0., Point_spacing=5.), mat={'Wood': LAMINATES[0], 'End grain': LAMINATES[0]})]
    for s, n in ((-1, 'front'), (1, 'back')): out.append(dict(board(f'top {n} edging', WIDE, TOP, EDGE, X, Z, (-WIDE / 2, (DEEP / 2 - EDGE / 2) * s, mid), 2 + s, **strip), mat=edge))
    for s, n in ((-1, 'left'), (1, 'right')): out.append(dict(board(f'top {n} edging', DEEP - EDGE * 2, TOP, EDGE, Y, Z, ((WIDE / 2 - EDGE / 2) * s, EDGE - DEEP / 2, mid), 5 + s, **strip), mat=edge))
    # two solid sides, standing on plastic feet
    tall, wide = UNDER - FOOT, REAR - FACE
    for s, n in ((-1, 'left'), (1, 'right')):
        x = (OUTER - PANEL / 2) * s; out.append(board(f'{n} side', tall, wide, PANEL, Z, Y, (x, 0, FOOT), 12 + s, Strips=6, Point_spacing=3.5))
        for e, k in ((-1, 'front'), (1, 'back')): out.append(metal(f'{n} {k} foot', 'Metal fastener', X, FRONT, (x, (REAR - .035) * e, FOOT), 3, PLASTIC, Length=.012, Shaft_width=.004, Shaft_shape='Round', Taper=0., End_1='Domed', Size_1=.019, Height_1=FOOT, End_2='None', Unevenness=0., Hammer_marks=0., Pitting=0.))
    # a rail at the front and back of every gap between drawers, counted from the top. The fronts overlap them
    front, rear = FACE + FRONTS + .022, REAR - .040
    for i in range(7):
        on = 1 if i < 3 else choose(i, COUNT + 1, 1, 0); z = UNDER - RAIL / 2 if i == 0 else UNDER - UNIT * i - GAP / 2
        for y, n, seed in ((front, 'front', 40), (rear, 'back', 50)): out.append(dict(board(f'{n} rail {i + 1}', HOLE, .038, RAIL, X, Y, (-HOLE / 2, y, z), seed + i, Edge_radius=.0012), show=on))
    # the back, with a rail under it, and the board you kick
    out.append(board('back', HOLE, UNDER - LOW - .001, .006, X, Z, (-HOLE / 2, REAR - .014, (UNDER + LOW) / 2), 21, Edge_radius=.0006, Strips=3, Point_spacing=5.)); out.append(board('back bottom rail', HOLE, .064, .019, X, Z, (-HOLE / 2, REAR - .012, LOW - .033), 22)); out.append(board('kick board', HOLE, LOW - FOOT - .012, .019, X, Z, (-HOLE / 2, FACE + .060, (LOW + FOOT - .012) / 2), 23))
    # the drawers
    for i in range(6): out += drawer(f'drawer {i + 1}', UNDER - UNIT * (i + 1), UNIT - GAP, least(OPENS[i], REACH), 101 + 20 * i, choose(i, COUNT, 1, 0) if i > 1 else 1)
    return [dict(p, then=[('Dresser finish', FINISH)]) for p in out]


def own_groups(got, mats):
    import finish; return [finish.build('Dresser finish', mats, [('Wood', WOODS), ('Wood', [w + ' end grain' for w in WOODS]), ('Top', LAMINATES), ('Top', EDGES)])]
