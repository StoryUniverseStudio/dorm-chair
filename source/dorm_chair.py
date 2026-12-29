"""Where every piece of the chair goes. Imported by build.py. Sizes are in metres. The chair stands on Z = 0, and its front faces -Y."""
import json, math, os
import live
from live import Live, choose, derive, frame, least, most, number, when_less, whole
NAME = 'Dorm chair'; START = json.loads(os.environ.get('CHAIR', '{}'))   # other starting settings, for the ready-made files
def control(name, letter, value, *a, **k): return live.control(name, letter, START.get(name, value), *a, **k)
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); BACK, FRONT, DOWN = (-1, 0, 0), (0, -1, 0), (0, 0, -1)
WOODS = ('Light oak', 'Honey oak', 'Brown oak'); WOOD, END = WOODS[0], WOODS[0] + ' end grain'
WIDE = control('Width', 'W', .457, .38, .62); DEEP = control('Depth', 'D', .572, .50, .68, tip='Along the runners. A very tall back leans out past them'); HIGH = control('Height', 'H', .813, .72, 1.00); SEAT = control('Seat height', 'S', .457, .40, .54, tip='To the front edge of the seat')
LEAN = control('Lean', 'L', 0., 0., 1., 'FACTOR', '0 is upright. 1 rocks it back onto the sloping part of the runners'); PADS = control('Padded seat', 'P', 1, 0, 1, 'NONE', '0 is bare wood'); PADB = control('Padded back', 'B', 1, 0, 1, 'NONE', '0 is bare wood')
FABRIC = control('Fabric colour', 'F', 0, 0, 5, 'NONE', '0 green, 1 navy, 2 burgundy, 3 charcoal, 4 grey, 5 brown'); OAK = control('Wood colour', 'C', 0, 0, 2, 'NONE', '0 light, 1 honey, 2 brown'); WEAR = control('Wear', 'A', .35, 0., 1., 'FACTOR', 'Knocks, rubbed edges and a pressed-down seat')
FABRICS = tuple(c + ' woven fabric' for c in ('Green', 'Navy', 'Burgundy', 'Charcoal', 'Grey', 'Brown'))
MATERIALS = {'wood-oak-varnished/Varnished oak': [w + e for w in WOODS for e in ('', ' end grain')], 'upholstery-fabric/Upholstery fabric': list(FABRICS)}
GROUPS = {'sawn-board/Sawn board': ['Sawn board'], 'seat-pad/Seat pad': ['Seat pad']}
THICK, BAR = .028, .045            # the side frames: how thick, and how wide each stick is
RISE, BACKWARD = .19, .21          # the slope at the back of the runners, and how far the back leans, in radians
RAIL, HEAD = .055, .135            # the rails under the seat, and the back rest
cb, sb, tb, cr, sr = math.cos(RISE), math.sin(RISE), math.tan(RISE), math.cos(BACKWARD), math.sin(BACKWARD)
FRONTY = derive('FY', -(DEEP / 2)); FLAT = derive('FL', DEEP * .60); SLOPE = derive('SL', (DEEP - FLAT) / cb)       # the flat and sloping parts of the runners
PY, PZ = derive('PY', FRONTY + FLAT + (SLOPE - BAR / 2) * cb - BAR / 2 * sb), derive('PZ', BAR / 2 + (SLOPE - BAR / 2) * sb + BAR / 2 * cb)   # the bottom of a back post, standing on the slope
UNDER = derive('UZ', SEAT - when_less(PADS, .5, .022, .046)); RZ = derive('RZ', UNDER - RAIL / 2); BEND = derive('BZ', SEAT + .020)   # below the seat, the middle of the rails, and where the posts bend
post_y = lambda z: PY - (z - PZ) * tb     # the middle of a post, below its bend
TURN = derive('TY', post_y(BEND)); UPPER = derive('UL', (HIGH - BAR / 2 * sr - BEND) / cr); INSIDE = WIDE - THICK * 2
SEATY = derive('SY', FRONTY - .006); SEATDEEP = derive('SD', post_y(SEAT) - BAR / 2 / cb - .003 - SEATY)       # the front edge and depth of the seat
PIVOT = derive('VY', FRONTY + FLAT + BAR / 2 * math.tan(RISE / 2))      # the chair rocks on this line
MOVING = [('rocker', frame(X, Y, (0, PIVOT, 0)), 'rotation_euler', 0, -(LEAN * RISE))]
FINISH = {'Wood': OAK, 'Fabric': FABRIC}


def board(name, length, width, thick, x, y, at, seed, **k):   # `at` is the middle of its near end
    return dict(name=name, group='Sawn board', set=dict(dict(Length_1=length, Width=width, Thickness=thick, Seed=seed, Edge_radius=.004, Edge_wear=WEAR * .5, Knocks=WEAR * .6, Point_spacing=1.4), **k), mat={'Wood': WOOD, 'End grain': END}, at=frame(x, y, at), on='rocker')
def pad(name, width, depth, x, y, at, seed, **k): return dict(name=name, group='Seat pad', set=dict(dict(Width=width, Depth=depth, Seed=seed, Edge_wear=WEAR, Dirt=WEAR * .8), **k), mat={'Cover': FABRICS[0], 'Underside': FABRICS[3]}, at=frame(x, y, at), on='rocker')


def pieces():
    out = []; up, lean, leg = (0, -sb, cb), (0, -cb, -sb), BAR   # a post first runs up and forwards
    for s, n in ((-1, 'left'), (1, 'right')):
        x = (WIDE / 2 - THICK / 2) * s
        out.append(board(f'{n} runner', FLAT, BAR, THICK, Y, Z, (x, FRONTY, BAR / 2), 11 + s, Bend_1=RISE, Length_2=SLOPE, Grain_angle=RISE * .4))
        out.append(board(f'{n} front leg', UNDER - BAR, leg, THICK, Z, FRONT, (x, FRONTY + leg / 2, BAR), 21 + s))
        out.append(board(f'{n} back post', (BEND - PZ) / cb, BAR, THICK, up, lean, (x, PY, PZ), 31 + s, Bend_1=-(RISE + BACKWARD), Length_2=UPPER, Grain_angle=-.2))
        out.append(board(f'{n} seat rail', post_y(RZ) - BAR / 2 / cb - FRONTY - leg, RAIL, THICK - .006, Y, Z, (x, FRONTY + leg, RZ), 41 + s, Cut_2=-RISE, Edge_radius=.003))
    out.append(board('front rail', INSIDE, RAIL, .020, X, Z, (-INSIDE / 2, FRONTY + leg / 2, RZ), 51, Edge_radius=.003)); out.append(board('back seat rail', INSIDE, RAIL, .020, X, Z, (-INSIDE / 2, post_y(RZ), RZ), 52, Edge_radius=.003)); out.append(board('stretcher', INSIDE, .070, .019, X, Y, (-INSIDE / 2, FRONTY + FLAT * .55, BAR / 2 + .002), 53, Edge_radius=.003))
    # the seat reaches from just past the front legs to the back posts
    front, deep, wood = SEATY, SEATDEEP, when_less(PADS, .5, .022, .012)
    slim = PADS * .012   # a cover wraps round the edges of its base
    out.append(board('seat', WIDE - slim * 2, deep - slim * 2, wood, X, Y, (slim - WIDE / 2, front + deep / 2, UNDER + wood / 2), 61, Strips=7, Edge_radius=when_less(PADS, .5, .006, .002), Point_spacing=2.5)); out.append(dict(pad('seat pad', WIDE, deep, X, Y, (0, front + deep / 2, UNDER + .002), 62, Thickness=.044, Fullness=.014, Dip=.002 + WEAR * .010), show=PADS))
    # the back rest curves backwards between the tops of the posts
    along = UPPER - HEAD / 2 - .012; y, z = TURN + along * sr, BEND + along * cr; rest, tilt = (0, sr, cr), (0, -cr, sr); curve = -.014
    out.append(board('back rest', INSIDE + .002, HEAD, .018, X, rest, (-(INSIDE + .002) / 2, y, z), 71, Bow=curve, Edge_radius=.005)); out.append(dict(pad('back pad', INSIDE - .003, HEAD + .004, X, rest, (0, y + .0085 * tilt[1], z + .0085 * tilt[2]), 72, Thickness=.020, Corner_radius=.012, Edge_radius=.011, Fullness=.006, Dip=0., Bow=curve), show=PADB))
    return [dict(p, then=[('Chair finish', FINISH)]) for p in out]


def own_groups(got, mats):
    import finish; return [finish.build('Chair finish', mats, [('Wood', WOODS), ('Wood', [w + ' end grain' for w in WOODS]), ('Fabric', FABRICS)])]
