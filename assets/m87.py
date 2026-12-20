"""Screen-space M87* illustration. Artistic brightness, not ray tracing or EHT data."""
import numpy as np
from PIL import Image


def overlay_ring(im, cx, cy, r, dim=1., phase=0.):
    yy,xx=np.ogrid[:im.height,:im.width]
    dx=xx-cx; dy=yy-cy
    angle=np.arctan2(dy,dx)
    radial=np.hypot(dx,dy)
    digest=1+.035*np.sin(3*angle+phase)+.018*np.sin(7*angle-phase)
    strong=.32+.68*(.5+.5*np.cos(angle-1.52))**1.8
    ring=np.exp(-.5*((radial-r*digest)/(r*(.108+.045*strong)))**2)*strong
    flare=np.exp(-.5*((radial-r*digest)/(.26*r))**2)*strong
    texture=.88+.11*np.sin(22*angle+radial/r*18+phase)+.06*np.sin(radial/r*41-16*angle)
    emission=(ring*texture+flare*.18)*dim
    frame=np.asarray(im,dtype=float).copy()
    frame*=np.clip(.16+(radial/r)**4,.16,1)[:,:,None]
    for i,strength in enumerate((244,119,35)):
        frame[:,:,i]+=strength*emission
    return Image.fromarray(np.clip(frame,0,255).astype('uint8'))
