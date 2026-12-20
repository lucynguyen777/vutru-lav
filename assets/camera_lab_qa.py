"""CPU camera presets: controlled subject staging and fixed-horizon compositions."""
from engine.canvas import Stage, Prop
from assets.hardware import hardware
from assets.space import rubble

PRESETS = {
    1: 'Toàn cảnh định vị · Khung tĩnh',
    2: 'Trung cảnh bám chủ thể · Chừa khoảng đón hướng',
    3: 'Cận cảnh · Tiến máy, không zoom',
    9: 'Nâng máy · Tách các lớp tiền cảnh và hậu cảnh',
    22: 'Góc xiên thấp · Tôn đường chân trời',
}


def track(u):
    return (-.9 + 1.88*u, .24 + .14*u*(1-u), .41 - .24*u)


def pose_parameters(n, u):
    if n == 1:
        return (3.2, 2.4, 7.5), (.10, .20, -.15), 49
    if n == 2:
        x,y,z = track(u)
        return (x*.72 + .75, 1.45, 5.3), (x+.35,y,z), 38
    if n == 3:
        return (1.51-.80*u, 1.01-.15*u, 4.94-.81*u), (-.31,.25,.30), 31
    if n == 9:
        return (1.48, .76+2.05*u, 6.9), (.08,.06+.17*u,-.12), 43
    if n == 22:
        return (3.27,.68,5.7), (-.02,.30,-.26), 42
    raise ValueError(n)


def build_stage(n, size, t, view):
    u=t*t*(3-2*t)
    s = Stage(size, eye=view.eye, target=view.target, fov=view.fov,
              up=view.up, near=view.near, far=view.far,
              seed=8100+n, backdrop='ice' if n==22 else 'space', time=t)
    if n==2:
        center=track(u)
        hardware(Prop(s,center,.78),3)
        # Preserve an inert point of reference so tracking doesn't look like a freeze.
        s.sphere((-2.16,.93,-4.25),.61,((39,66,91),(145,179,196)),'crater',722)
    else:
        center=(-.32,.25,.29) if n==3 else (.21,.27,-.22)
        hardware(Prop(s,center,.91 if n==3 else 1.06),3)
        s.sphere((1.36,1.36,-4.90),.92,((44,73,98),(166,203,226)),'crater',722)
        if n in (1,9,22):
            for p,r,seed in [((-1.67,-.69,1.57),.58,12),((1.55,-.74,1.03),.42,23),
                              ((-1.36,-.75,-1.72),.28,44),((1.70,-.78,-2.03),.24,35)]:
                rubble(Prop(s),p,r,((56,75,97),(162,188,210)),seed)
        if n==22:
            # A restrained horizon grid, kept below the spacecraft to check occlusion.
            for x in (-3,-2,-1,0,1,2,3):
                s.line([(x,-.94,2.65),(x,-.94,-3.9)],(31,61,79),1)
            for z in (2.2,1.2,.2,-.9,-2.1,-3.5):
                s.line([(-3,-.94,z),(3,-.94,z)],(31,61,79),1)
    s.finish()
    return s
