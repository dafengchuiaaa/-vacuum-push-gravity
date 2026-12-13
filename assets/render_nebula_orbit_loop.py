"""Seamless 28-second nebula and orbit loop; visual concept, not a simulation.
Usage: python render_deep_space_orbits.py [--out nebula-orbit-loop.svg] [--still seconds]
Requires numpy, scipy and Pillow for the original procedural backdrop and textures.
"""
import argparse
from base64 import b64encode
from io import BytesIO
from math import cos, sin, pi, sqrt, exp
from pathlib import Path
from random import Random

import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates

W, H = 1440, 720
CYCLE, N = 28, 72
TAU = 2*pi
RIM = 1.76
ANG = .16
CENTER = (713, 310)
ELEV = .45
CE = sqrt(1-ELEV**2)
RNG = Random(13441)
# radius, revolutions per loop, offset phase, radius of body, depression, width, colour
ORBITS = [
    (2.98, 4, -1.71, .36, .40, .64, ('#ffdec4','#d58978','#5e2f61')),
    (4.77, 3, 2.01, .58, .78, .87, ('#dcfaf8','#5cbec1','#174669')),
    (6.91, 2, -2.73, .91, 1.34, 1.22, ('#ffebce','#d9a575','#653956')),
    (9.56, 1, .39, .68, .98, 1.02, ('#eee3ff','#9289da','#352e6a')),
]

def clamp(x, lo=0, hi=1):
    return min(hi,max(lo,x))

def smooth(x):
    x=clamp(x)
    return x*x*(3-2*x)

def proj(x,y,z=0):
    u=x*cos(ANG)-y*sin(ANG)
    v=x*sin(ANG)+y*cos(ANG)
    s=57*34/(34-CE*v-ELEV*z)
    return CENTER[0]+s*u,CENTER[1]+s*(ELEV*v-CE*z),s

def circle(a,r,z):
    return proj(r*cos(a),r*sin(a),z)

def line(points, closed=False):
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y,*_ in points)+('Z' if closed else '')

def image_data(array, bitmap='PNG'):
    b=BytesIO()
    image = Image.fromarray(array)
    if bitmap == 'JPEG':
        image.save(b,format='JPEG',quality=91,subsampling=0,optimize=True)
    else:
        image.save(b,format='PNG',optimize=True)
    return 'data:image/'+bitmap.lower()+';base64,'+b64encode(b.getvalue()).decode('ascii')

def noise(shape,seed):
    return np.random.default_rng(seed).random(shape,dtype=np.float32)

def plane_noise(x,y,seed):
    return map_coordinates(noise((96,96),seed),[y,x],order=3,mode='wrap',prefilter=True)

def sky():
    # Broad dust in depth plus a true black, sparse star field (added separately).
    w,h=864,432
    y,x=np.mgrid[-1:1:complex(h),-1:1:complex(w)].astype(np.float32)
    u=.85*x-.53*y
    v=.53*x+.85*y
    bend=.14+.14*np.sin(3.2*u+.7)+.08*np.sin(6*u-.4)
    n1=plane_noise(3.1*u+8,4.0*v+8,120)
    n2=plane_noise(6.7*u+19,7.3*v+19,19)
    n3=plane_noise(14.5*u+33,16*v+33,51)
    n4=plane_noise(42.8*u+47,41*v+47,55)
    n5=plane_noise(93*u+20,95*v+11,9)
    cloud=.36*n1+.24*n2+.18*n3+.12*n4+.10*n5
    fold=(v-bend+.22*(n1-.5)+.07*(n2-.5))
    ribbon=np.exp(-(fold/.30)**2)*np.exp(-((u+.07)/1.14)**4)
    dust=np.clip((cloud-.235)*2.1,0,1)**1.67*ribbon
    darklane=1-.74*np.exp(-((fold+.020+.14*(n3-.5))/.054)**2)
    dust*=darklane
    hot=np.clip((cloud-.49)*2.85,0,1)**1.52*ribbon
    # Amber rim on the upper face of a warm dust cloud, cobalt on its far side.
    warm=np.clip((.34-u)*.94,0,1)
    threaded=np.exp(-((fold-.107+.062*(n3-.5))/.047)**2)*hot
    veil=np.exp(-((u-.33)/.94)**2-((v+.45)/.47)**2)
    second=np.exp(-((v+.35+.15*np.sin(3*u+1)+.23*(n2-.5))/.19)**2
                  -((u-.63)/.65)**2)*np.clip((.77*n2+.23*n4-.38)*2.1,0,1)**1.85
    veil2=np.exp(-((u+.83)/.69)**2-((v-.36)/.37)**2)
    aperture=1-.34*np.exp(-((x-.01)/.27)**2-((y+.03)/.40)**2)
    base=(.56+.44*np.exp(-(.33*x*x+.80*y*y)))[:,:,None]
    rgb=(np.array([3,7,19])+(dust[:,:,None]*(np.array([32,74,150])+warm[:,:,None]*np.array([135,-21,-34]))+
         hot[:,:,None]*(np.array([53,87,148])+warm[:,:,None]*np.array([68,-30,-31]))+
         threaded[:,:,None]*(np.array([21,73,108])+warm[:,:,None]*np.array([172,54,-42]))+
         second[:,:,None]*np.array([32,99,138]))*aperture[:,:,None]+
         veil[:,:,None]*np.array([8,15,38])+veil2[:,:,None]*np.array([23,9,28]))*base
    rgb+= (noise((h,w),330)-.5)[:,:,None]*1.85
    return image_data(np.uint8(np.clip(rgb,0,255)),'JPEG')

def stars():
    rng=Random(97103)
    d=[]
    grad='url(#starglow)'
    for i in range(940):
        x,y=rng.uniform(0,W),rng.uniform(0,H)
        r=(.19+rng.random()**4*.98)
        a=.13+.65*rng.random()**2
        c=rng.choice(['#abcdff','#e1ebff','#f7ecfa','#c5d9ff','#ffc7a2','#edb2e1','#a7e3f7'])
        d.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{c}" opacity="{a:.2f}"/>')
    for x,y,r in [(305,364,1.0),(1237,195,1.2),(1291,354,1.4),(399,517,1.4),(202,153,1.7),(1160,144,2.3),(1302,273,1.5),(105,420,1.5),(847,98,1.7),(362,89,1.5),(1086,585,1.4),(563,176,1.3)]:
        d.append(f'<circle cx="{x}" cy="{y}" r="{r*7}" fill="{grad}" opacity=".40"/>')
        d.append(f'<path d="M{x-3*r} {y}h{6*r}M{x} {y-4*r}v{8*r}" stroke="#bddbff" opacity=".26" stroke-width=".5"/>')
        d.append(f'<circle cx="{x}" cy="{y}" r="{r*.63}" fill="#e5efff" opacity=".85"/>')
    return ''.join(d)

def rgb(h):
    return np.array([int(h[k:k+2],16) for k in (1,3,5)])

def sphere(idx,col):
    size=224
    Y,X=np.mgrid[1:-1:complex(size),-1:1:complex(size)]
    pr=np.hypot(X,Y)
    Z=np.sqrt(np.maximum(0,1-pr*pr))
    if idx==2:
        a=X*.19+Y*.982
    else:
        a=X*.32+Y*.948
    def surf(s,seed):
        return map_coordinates(noise((32,)*3,seed),[10+s*Z,11+s*Y,12+s*X],order=3,mode='wrap')
    n=.48*surf(2.9,45+idx)+.27*surf(6.7,95+idx)+.17*surf(13.1,18+idx)+.08*surf(25.9,11+idx)
    if idx in (0,1):
        f=.56*np.clip((n-.40)*5,0,1)+.44*n
        cloud=np.clip((surf(11.3,50)-.60)*1.8,0,.7)
    else:
        bands=(.57+.29*np.sin((5+1.2*idx)*pi*a+3.1*n)+.14*np.sin(16*pi*a+8*n))
        f=(.52*bands+.48*n)
        cloud=np.clip((surf(10,221+idx)-.62)*1.7,0,.65)
    c0,c1,c2=map(rgb,col)
    f=np.clip(f,0,1)[:,:,None]
    rgb0=c2*(1-f)**1.68+c1*(2.1*f*(1-f))+c0*f**2
    d=np.clip(-.59*X+.51*Y+.59*Z,0,1)
    lighting=(.055+.98*d**.70)[:,:,None]
    atm=((1-Z)**4*(.04+.75*d)+.013)[:,:,None]
    img=((rgb0+cloud[:,:,None]*75)*lighting+atm*c0)*1.10
    alpha=np.clip((1-pr)*size/2,0,1)*255
    return image_data(np.uint8(np.dstack((np.clip(img,0,255),alpha))))

# Slight eccentricity avoids four copies of the same circle; the hole is the shared focus.
GEOMETRY=[(.025,-.60,1.67),(.065,.75,1.51),(.078,-2.4,1.42),(.040,.45,1.19)]

def orbit(i,theta):
    semimajor=ORBITS[i][0]
    e,peri,_=GEOMETRY[i]
    r=semimajor*(1-e*e)/(1+e*cos(theta-peri))
    return r*cos(theta),r*sin(theta)

def worlds(t):
    return [orbit(i,phase+TAU*rev*t/CYCLE)
            for i,(_,rev,phase,*_) in enumerate(ORBITS)]

def well_at_radius(r):
    # Smooth drop to a machined circular lip; the interior is removed, not filled by the mesh.
    return -.58*exp(-((r-RIM)/.85)**2)-.31*exp(-((r-RIM)/2.85)**2)

def terrain(x,y,positions):
    r=sqrt(x*x+y*y)
    return well_at_radius(r)-smooth((r-RIM)/.70)*sum(
        depth*exp(-((x-x0)**2+(y-y0)**2)/(width**2))
        for (x0,y0),(_,_,_,_,depth,width,_) in zip(positions,ORBITS))

def motion(attr,values):
    return (f'<animate attributeName="{attr}" values="{";".join(values)}" '
            f'dur="{CYCLE}s" repeatCount="indefinite" calcMode="linear"/>')

def mesh(times):
    d=[]
    # Coordinates extend beyond the picture and fade, so there is no floating rectangular plate.
    for vertical in (False,True):
        bounds=(-7.9,11.7) if vertical else (-15.7,15.7)
        for k in range(-13 if vertical else -7,14 if vertical else 11):
            constant=k*1.10
            if abs(constant)<RIM:
                q=sqrt(RIM**2-constant**2)
                spans=[(bounds[0],-q),(q,bounds[1])]
            else:
                spans=[bounds]
            for lo,hi in spans:
                pts=np.linspace(lo,hi,max(12,int((hi-lo)*2.27)+1))
                xy=[(constant,p) if vertical else (p,constant) for p in pts]
                vals=[line([proj(x,y,terrain(x,y,p)) for x,y in xy]) for p in times]
                major=k%3==0
                d.append(f'<path d="{vals[0]}" stroke="{("#b1d9fc" if major else "#7899d0")}" '
                         f'stroke-opacity="{(".67" if major else ".40")}" stroke-width="{("1.21" if major else ".78")}">'
                         +(motion('d',vals) if len(vals)>1 else '')+'</path>')
    return '<g fill="none" mask="url(#plane-fade)" stroke-linejoin="round">'+''.join(d)+'</g>'

def accretion():
    # Under the opening, ember-lit lower lens and a narrow accretion band.
    cx,cy,s=proj(0,0,-2.23)
    d=[f'<ellipse cx="{cx:.2f}" cy="{cy+11:.2f}" rx="171" ry="87" fill="url(#disk-glow)"/>']
    rng=Random(61)
    for i in range(132):
        r=rng.uniform(41,119)
        start=rng.uniform(-pi,pi)
        span=rng.uniform(.32,3.65)
        x0,y0=cx+rng.uniform(-2,2),cy+rng.uniform(4,11)
        rad=rng.uniform(.147,.211)
        # Accretion plane is almost edge-on and distinct from the wide cold lip above.
        def pt(a):
            a=a+start
            xx=r*cos(a)
            yy=rad*r*sin(a)-.095*xx
            return x0+xx,y0+yy
        points=[pt(span*j/34) for j in range(35)]
        c=rng.choice(['#f39f68','#ffe0a0','#ed693b','#a24041','#ffd797','#ff954c'])
        d.append(f'<path d="{line(points)}" stroke="{c}" stroke-width="{rng.uniform(.25,1.7):.2f}" '
                 f'stroke-opacity="{rng.uniform(.075,.40):.2f}" fill="none"/>')
    d.append(f'<circle cx="{cx:.2f}" cy="{cy-5:.2f}" r="42" fill="url(#hole-edge)"/>')
    d.append(f'<ellipse cx="{cx}" cy="{cy}" rx="37.7" ry="38.3" fill="#020308"/>')
    for j in range(9):
        r=38.1+j*.7
        a=-2.97+j*.054
        b=-.24-j*.007
        pts=[(cx+r*cos(a+(b-a)*q/48), cy-2+(r*.98)*sin(a+(b-a)*q/48)) for q in range(49)]
        d.append(f'<path d="{line(pts)}" fill="none" stroke="#ffd7a0" stroke-opacity="{(.74/(1+j*.50)):.2f}" stroke-width="{(1.1/(1+j*.15)):.2f}"/>')
    for j in range(13):
        r=44+j*4.0
        a=.03-j*.016
        b=pi+.055
        pts=[(cx+r*cos(a+(b-a)*q/48),cy+5+.195*r*sin(a+(b-a)*q/48)-.106*r*cos(a+(b-a)*q/48)) for q in range(49)]
        d.append(f'<path d="{line(pts)}" fill="none" stroke="{["#ffbb79","#f99652","#ffdfb2"][j%3]}" opacity="{(.52/(1+j*.19)):.2f}" stroke-width="{(1.04-j*.035):.2f}"/>')
    return ''.join(d)

def funnel(front):
    # Circular annular cross-sections descend below the plane; front/back split occludes the disk.
    d=[]
    sl=1 if front else -1
    def ring(r,z):
        return [circle(-ANG+sl*pi*j/84,r,z) for j in range(85)]
    if not front:
        outline=[circle(TAU*j/128,RIM,-.89) for j in range(128)]
        d.append(f'<path d="{line(outline,True)}" fill="url(#opening)" />')
    for i in range(6):
        z=-.89-i*.133
        r=RIM-i*.112
        width=1.37 if i==0 else .67
        a=(.76 if front else .55)*exp(-i*.38)
        d.append(f'<path d="{line(ring(r,z))}" fill="none" stroke="{("#c1e1ff" if i<2 else "#728fb8")}" stroke-opacity="{a:.2f}" stroke-width="{width}"/>')
    for angle in [(-ANG+sl*pi*j/14) for j in range(1,14)]:
        p=[circle(angle,RIM-j*.113,-.89-j*.134) for j in range(6)]
        d.append(f'<path d="{line(p)}" fill="none" stroke="#8fb4d7" opacity=".19" stroke-width=".68"/>')
    if front:
        d.append(f'<path d="{line(ring(RIM,-.89))}" fill="none" stroke="#9fcafa" opacity=".27" stroke-width="3.4"/>')
    return ''.join(d)

def tracks(times,ts,defs,tag):
    # Draw only a short curved ribbon behind each planet. Both the line and the
    # taper move with the planet; an ellipse never appears as a permanent guide.
    d=[]
    for i,(_,rev,phase,size,_,_,col) in enumerate(ORBITS):
        _,_,span=GEOMETRY[i]
        paths=[]; glows=[]; vectors=[]
        for positions,t in zip(times,ts):
            angle=phase+TAU*rev*t/CYCLE
            # Keep a conic silhouette even as the plane flexes underneath it.
            x0,y0=positions[i]
            z=terrain(x0,y0,positions)+size*.85
            pts=[]
            for j in range(37):
                q=j/36
                x,y=orbit(i,angle-span*(1-q))
                pts.append(proj(x,y,z)[:2])
            vectors.append([*pts[0],*pts[-1]])
            def ribbon(width):
                edges=[[],[]]
                for j,(x,y) in enumerate(pts):
                    a,b=pts[max(0,j-1)],pts[min(j+1,len(pts)-1)]
                    dx,dy=b[0]-a[0],b[1]-a[1]
                    norm=sqrt(dx*dx+dy*dy)
                    q=j/36
                    w=width*(.015+.985*q**1.49)
                    for side in (0,1):
                        sign=1-2*side
                        edges[side].append((x-sign*w*dy/norm,y+sign*w*dx/norm))
                return line(edges[0]+edges[1][::-1],True)
            paths.append(ribbon(.96 if i<2 else 1.10))
            glows.append(ribbon(3.6 if i<2 else 4.4))
        if len(ts)>1:
            paths[-1]=paths[0];glows[-1]=glows[0];vectors[-1]=vectors[0]
        pid=f'track-{tag}-{i}'
        keys=('x1','y1','x2','y2')
        coords=' '.join(f'{k}="{vectors[0][j]:.2f}"' for j,k in enumerate(keys))
        animate=''.join(motion(k,[f'{v[j]:.2f}' for v in vectors]) for j,k in enumerate(keys)) if len(ts)>1 else ''
        defs.append(f'<linearGradient id="{pid}" gradientUnits="userSpaceOnUse" {coords}>{animate}'
                    f'<stop stop-color="{col[1]}" stop-opacity="0"/>'
                    f'<stop offset=".28" stop-color="{col[1]}" stop-opacity=".22"/>'
                    f'<stop offset=".69" stop-color="{col[0]}" stop-opacity=".50"/>'
                    f'<stop offset="1" stop-color="{col[0]}" stop-opacity=".90"/></linearGradient>')
        for shape,opacity in [(glows,.26),(paths,1)]:
            animation=motion('d',shape) if len(ts)>1 else ''
            d.append(f'<path d="{shape[0]}" fill="url(#{pid})" opacity="{opacity}">{animation}</path>')
    return ''.join(d)

def body(i,frames):
    _,_,_,size,_,_,col=ORBITS[i]
    pos=[]
    scales=[]
    for p in frames:
        x,y=p[i]
        z=terrain(x,y,p)+size*1.05
        a,b,s=proj(x,y,z)
        pos.append(f'{a:.2f} {b:.2f}')
        scales.append(f'{size*s:.3f}')
    tr=lambda typ,vs:f'<animateTransform attributeName="transform" type="{typ}" values="{";".join(vs)}" dur="{CYCLE}s" repeatCount="indefinite"/>'
    halo=f'<circle r="1.22" opacity=".17" fill="url(#halo{i})"/>'
    # Only the farther gas giant has rings; they are an object detail, not an extra orbit.
    behind=fore=''
    if i==2:
        behind='<g transform="rotate(-17)"><ellipse rx="1.59" ry=".34" fill="none" stroke="#e0bd9a" opacity=".25" stroke-width=".12"/><ellipse rx="1.72" ry=".37" fill="none" stroke="#dcb494" opacity=".21" stroke-width=".06"/></g>'
        fore='<g transform="rotate(-17)" fill="none"><path d="M-1.59 0a1.59 .34 0 0 0 3.18 0" stroke="#e0bd9a" opacity=".38" stroke-width=".12"/><path d="M-1.72 0a1.72 .37 0 0 0 3.44 0" stroke="#dfad87" opacity=".40" stroke-width=".06"/></g>'
    return (f'<g transform="translate({pos[0]})">'+(tr('translate',pos) if len(pos)>1 else '')+
            f'<g transform="scale({scales[0]})">'+(tr('scale',scales) if len(scales)>1 else '')+
            halo+behind+f'<use href="#body{i}" xlink:href="#body{i}"/>'+fore+'</g></g>')

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',default='nebula-orbit-loop.svg')
    parser.add_argument('--still',type=float)
    p=parser.parse_args()
    frames=[worlds(p.still)] if p.still is not None else [worlds(CYCLE*j/N) for j in range(N)]
    if p.still is None:
        frames=frames+[frames[0]]
    defs=['''<radialGradient id="plane-alpha" cx=".50" cy=".53" r=".61"><stop offset=".23" stop-color="white"/><stop offset=".60" stop-color="white" stop-opacity=".81"/><stop offset=".84" stop-color="white" stop-opacity=".18"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient>
    <linearGradient id="height-alpha" x2="0" y2="1"><stop offset="0" stop-color="black"/><stop offset=".21" stop-color="black"/><stop offset=".40" stop-color="white"/><stop offset=".83" stop-color="white"/><stop offset="1" stop-color="#292929"/></linearGradient>
    <mask id="height-fade"><rect width="1440" height="720" fill="url(#height-alpha)"/></mask>
    <mask id="plane-fade"><rect width="1440" height="720" fill="url(#plane-alpha)" mask="url(#height-fade)"/></mask>
    <radialGradient id="opening" cy=".60"><stop stop-color="#01020a"/><stop offset=".8" stop-color="#030817"/><stop offset="1" stop-color="#10223a"/></radialGradient>
    <radialGradient id="disk-glow"><stop stop-color="#fa8743" stop-opacity=".41"/><stop offset=".50" stop-color="#ec673a" stop-opacity=".14"/><stop offset="1" stop-color="#aa335e" stop-opacity="0"/></radialGradient>
    <radialGradient id="hole-edge"><stop offset=".80" stop-color="#08040e"/><stop offset=".92" stop-color="#ffad6d"/><stop offset="1" stop-color="#f19968" stop-opacity="0"/></radialGradient>
    <radialGradient id="starglow"><stop stop-color="#abcfff"/><stop offset="1" stop-color="#8d9bda" stop-opacity="0"/></radialGradient>''']
    for i,o in enumerate(ORBITS):
        c=o[-1]
        defs.append(f'<radialGradient id="halo{i}"><stop offset=".75" stop-color="{c[1]}" stop-opacity="0"/><stop offset=".86" stop-color="{c[0]}"/><stop offset="1" stop-color="{c[1]}" stop-opacity="0"/></radialGradient>')
        defs.append(f'<image id="body{i}" x="-1" y="-1" width="2" height="2" xlink:href="{sphere(i,c)}"/>')
    background=sky()
    fixed=f'<image width="{W}" height="{H}" xlink:href="{background}"/>'+stars()+funnel(False)+accretion()+funnel(True)
    def live(fs,ts,tag):
        return mesh(fs)+tracks(fs,ts,defs,tag)+''.join(body(i,fs) for i in (3,2,1,0))
    times=[p.still] if p.still is not None else [CYCLE*j/N for j in range(N+1)]
    moving=live(frames,times,'live')
    static=live([frames[0]],[0],'poster') if p.still is None else ''
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">'
         '<title>Nebula and orbital light arcs, seamless loop</title><desc>Concept art, not a numerical simulation. Tapered light arcs follow four planets on independent orbits around a circular opening in the spatial grid.</desc>'
         '<style>.still{display:none}@media(prefers-reduced-motion:reduce){.play{display:none}.still{display:inline}}</style>'
         '<defs>'+''.join(defs)+'</defs>'+fixed+'<g class="play">'+moving+'</g>'+
         ('<g class="still">'+static+'</g>' if static else '')+'</svg>')
    Path(p.out).write_text(svg,encoding='utf-8')

if __name__=='__main__':
    main()


