"""Generate the conceptual gravity-well cover. Dimensions and depths are artistic, not scientific data."""
from math import atan2, cos, exp, hypot, pi, sin
from pathlib import Path
from random import Random
from xml.sax.saxutils import escape

rng = Random(733108)
W, H = 1320, 690
YAW = -0.17
OX, OY = 654, 359
FOCUS, DIST = 1240, 23.7
HOLE = (2.25, 0.34)
# position, illustrative depth, width, sphere radius, colors, decorative tilt
worlds = [
    (0.15, -4.75, .56, .91, .43, ('#a1e4d9','#498c93','#173949'), -14),
    (-6.75, -1.32, 1.0, 1.42, .85, ('#9cd9fc','#3e79ac','#152953'), -13),
    (6.17, -2.7, 1.56, 1.49, 1.06, ('#e9c8fa','#9b6ab5','#39214d'), 17),
    (-2.96, 1.66, 2.43, 1.78, 1.36, ('#fff0b0','#d48b54','#652d37'), -13),
]
draw=[]
defs=[]

def project(x,y,z):
    lateral=x*cos(YAW)-y*sin(YAW)
    toward=x*sin(YAW)+y*cos(YAW)
    screen_y=.52*toward-.854*z
    k=FOCUS/(DIST-.854*toward-.52*z)
    return OX+k*lateral,OY+k*screen_y,k

def hole_radius(a,r=1.54):
    return r*(1+.103*sin(5*a+.3)+.042*sin(11*a-.65)+.023*cos(23*a))

def hole_q(x,y):
    dx,dy=x-HOLE[0],y-HOLE[1]
    return hypot(dx,dy)-hole_radius(atan2(dy,dx))

def field(x,y):
    z=-sum(depth*exp(-((x-x0)**2+(y-y0)**2)/(width**2)) for x0,y0,depth,width,*_ in worlds)
    return z-.55*exp(-(hole_q(x,y)/.65)**2)

def S(x,y,z=None):
    return project(x,y,field(x,y) if z is None else z)[:2]

def pstr(coords):
    return 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in coords)

def line(pts,stroke,width=1,opacity=1,extra=''):
    return f'<path d="{pstr(pts)}" fill="none" stroke="{stroke}" stroke-width="{width}" opacity="{opacity}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def circle(x,y,r,color,opacity=1,attrs=""):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{color}" opacity="{opacity:.3f}" {attrs}/>'

def ell(x,y,rx,ry,color,opacity,attrs=""):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="{color}" opacity="{opacity:.3f}" {attrs}/>'

def label(x,y,txt,cls,extra=''):
    return f'<text x="{x}" y="{y}" class="{cls}" {extra}>{escape(txt)}</text>'

def split_mesh(coords):
    """Split every sampled grid line at the torn contour, including actual crossings."""
    p=coords[0]
    a=hole_q(*p)>=0
    seq=[p] if a else []
    for q in coords[1:]:
        b=hole_q(*q)>=0
        if a!=b:
            lo,hi=p,q
            for _ in range(12):
                mi=((lo[0]+hi[0])/2,(lo[1]+hi[1])/2)
                if (hole_q(*mi)>=0)==a: lo=mi
                else: hi=mi
            boundary=((lo[0]+hi[0])/2,(lo[1]+hi[1])/2)
            if a: 
                seq.append(boundary)
                yield seq
                seq=[]
            else: seq=[boundary,q]
        elif a: seq.append(q)
        p,a=q,b
    if len(seq)>=2:yield seq

def grid_stroke(coords,major,rim=False):
    for seg in split_mesh(coords):
        pts=[S(*p) for p in seg]
        if rim:
            draw.append(line(pts,'url(#mesh)',1.6,.91))
        else:
            draw.append(line(pts,'url(#mesh)',1.2 if major else .70,.76 if major else .48))

def glow_path(d, color, width, opacity, blur=""):
    filt=f'filter="url(#{blur})"' if blur else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" opacity="{opacity}" stroke-linecap="round" {filt}/>'

def ellipse_outline(rx,ry,color,w,opacity,extra=""):
    return f'<ellipse rx="{rx}" ry="{ry}" fill="none" stroke="{color}" stroke-width="{w}" opacity="{opacity}" {extra}/>'

def blackhole():
    bx,by,_=project(*HOLE,-5.20)
    # Warm underside separated visibly from the opening's cool rim.
    result=[f'<g transform="translate({bx:.1f} {by:.1f}) rotate(-10)">']
    result.append(ell(0,0,170,83,'url(#holeAura)',.79))
    result.append(ellipse_outline(114,25,'#fa6b39',19,.52,'filter="url(#wide)"'))
    result.append(ellipse_outline(104,25,'#ffc06d',5,.58,'filter="url(#soft)"'))
    result.append(ellipse_outline(129,33,'#ba627f',1.4,.54))
    for _ in range(58):
        phi=rng.uniform(0,2*pi)
        r=rng.uniform(72,134)
        result.append(circle(cos(phi)*r,sin(phi)*r*.27,rng.uniform(.26,1.25),rng.choice(('#ffd391','#f88053','#c470ad')),rng.uniform(.12,.69)))
    result.append(circle(0,-4,57,'#090413',.88,'stroke="#db6856" stroke-width="7" filter="url(#soft)"'))
    result.append(circle(0,-4,53,'#010107',1,'stroke="url(#photon)" stroke-width="2.7"'))
    result.append(glow_path("M-48,-18 C-37,-67 21,-71 43,-39", "#ffd596",2.1,.89))
    result.append(glow_path("M-113,7 C-84,41 43,44 108,-3", "#f45e39",13,.44,"soft"))
    result.append(glow_path("M-113,7 C-84,37 48,41 108,-3", "url(#hotStroke)",3.4,.95))
    result.append(glow_path("M-124,7 C-89,43 51,50 121,-4", "#ee8a75",.95,.66))
    result.append('<path class="orbit hot" d="M-111,7 C-81,38 50,42 109,-3 C130,-30 -39,-50 -110,-14 Q-124,-5 -111,7 Z" pathLength="1000" fill="none" stroke="#fff2c0" stroke-width="2.9" stroke-linecap="round" stroke-dasharray="83 917"/>')
    result.append('<path class="orbit hot slower" d="M-123,10 C-79,48 61,49 122,-1 C152,-31 -43,-59 -126,-14 Q-139,1 -123,10 Z" pathLength="1000" fill="none" stroke="#ffb16a" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="25 975"/>')
    return ''.join(result)+"</g>",(bx,by)

def planet(idx,spec):
    x0,y0,depth,width,R,cl,tilt=spec
    z0=field(x0,y0)+.67*R
    x,y,k=project(x0,y0,z0)
    r=k*R
    defs.append(f'<radialGradient id="surface{idx}" cx=".28" cy=".20" r=".81"><stop stop-color="{cl[0]}"/><stop offset=".48" stop-color="{cl[1]}"/><stop offset="1" stop-color="{cl[2]}"/></radialGradient>')
    planet_parts=[f'<g transform="translate({x:.2f} {y:.2f}) rotate({tilt}) scale({r:.2f})">']
    planet_parts.append(circle(0,0,1.09,cl[1],.43,'filter="url(#planetBlur)"'))
    planet_parts.append(circle(0,0,1,f'url(#surface{idx})'))
    planet_parts.append('<g clip-path="url(#unitplanet)">')
    # Curved photometric cloud bands, not grid rings.
    for j in range(17):
        b=-.95+j*.113
        n=rng.uniform(.03,.14); mid=b+rng.uniform(-.13,.12)
        col=rng.choice((cl[0],cl[1],cl[2]))
        planet_parts.append(f'<path d="M-1.05 {b:.3f} C-.56 {mid-.14:.3f} .32 {mid+.14:.3f} 1.06 {b+n:.3f}" fill="none" stroke="{col}" stroke-width="{n:.3f}" opacity="{rng.uniform(.16,.65):.3f}"/>')
    if idx in (1,3):
        spot=('#d57653' if idx==3 else '#8dd5fa')
        planet_parts.append(f'<ellipse cx=".27" cy=".19" rx=".27" ry=".096" transform="rotate(-10 .27 .19)" fill="{spot}" opacity=".61"/>')
        planet_parts.append(f'<ellipse cx=".23" cy=".20" rx=".18" ry=".055" transform="rotate(-10 .23 .2)" fill="{cl[0]}" opacity=".31"/>')
    for _ in range(100 if idx==3 else 60):
        u,v=rng.uniform(-1,1),rng.uniform(-1,1)
        if u*u+v*v<.99:
            planet_parts.append(circle(u,v,rng.uniform(.007,.024),rng.choice((cl[0],cl[2])),rng.uniform(.08,.31)))
    planet_parts.append('</g>')
    planet_parts.append(circle(0,0,1,'url(#terminator)',1))
    planet_parts.append(circle(0,0,1,'none',.75,f'stroke="{cl[0]}" stroke-width=".013"'))
    planet_parts.append('</g>')
    return ''.join(planet_parts)

draw.append('<rect width="1320" height="690" fill="url(#sky)"/>')
draw.append(ell(555,332,685,340,'url(#nebula)',.94,'transform="rotate(-15 555 332)"'))
draw.append(ell(986,442,429,190,'url(#mist)',.56,'transform="rotate(-25 986 442)"'))
for _ in range(336):
    x,y=rng.uniform(6,W-6),rng.uniform(6,H-6)
    if (x<390 and y<129) or y>648:
        if rng.random()<.75:continue
    k=rng.random()
    r=rng.uniform(.36,1.09)*(2 if k>.987 else 1)
    ww=rng.choice(('#b2a9e9','#d2dfff','#ece9ff','#eac3ff','#ffdaaf'))
    draw.append(circle(x,y,r,ww,rng.uniform(.19,.78)))
    if k>.985:
        draw.append(line([(x-r*4,y),(x+r*4,y)],ww,.6,.46))
        draw.append(line([(x,y-r*4),(x,y+r*4)],ww,.65,.46))

xA,xB,yA,yB=-10.5,10.5,-5.85,4.75
n=81
xs=[xA+(xB-xA)*i/(n-1) for i in range(n)]
ys=[yA+(yB-yA)*i/(n-1) for i in range(n)]
boundary=[S(x,yA) for x in xs]+[S(xB,y) for y in ys[1:]]+[S(x,yB) for x in xs[-2::-1]]+[S(xA,y) for y in ys[-2::-1]]
points=[]
for i in range(180):
    ang=2*pi*i/180
    rad=hole_radius(ang)
    points.append((HOLE[0]+rad*cos(ang),HOLE[1]+rad*sin(ang)))
rim=[S(*p) for p in points]
rim_under=[S(HOLE[0]+.78*(x-HOLE[0]),HOLE[1]+.78*(y-HOLE[1]),field(x,y)-.52) for x,y in points]
black, loc=blackhole()
# Put light under the grid; the jagged aperture stays on the upper surface.
draw.append(black)
draw.append(f'<path d="{pstr(boundary)}Z {pstr(rim)}Z" fill-rule="evenodd" fill="url(#sheet)" opacity=".42"/>')
for i in range(21):
    xx=xA+(xB-xA)*i/20
    grid_stroke([(xx,y) for y in ys],i%2==0)
for i in range(13):
    yy=yA+(yB-yA)*i/12
    grid_stroke([(x,yy) for x in xs],i%2==0)
draw.append(line(boundary,'url(#mesh)',1.6,.76))
origin=S(xA,yA,0)
for txt,end,tint in (('x',S(xA+1.67,yA,0),'#e8b1a7'),
                     ('y',S(xA,yA+1.60,0),'#91c0e6'),
                     ('z',S(xA,yA,1.00),'#e6bcff')):
    ux,uy=end[0]-origin[0],end[1]-origin[1]
    norm=hypot(ux,uy)
    dx,dy=ux/norm,uy/norm
    tip=(end[0]-6*dx,end[1]-6*dy)
    draw.append(line([origin,end],tint,1.1,.83))
    draw.append(line([(tip[0]-2.5*dy,tip[1]+2.5*dx),end,(tip[0]+2.5*dy,tip[1]-2.5*dx)],tint,1.05,.83))
    draw.append(label(end[0]+10*dx-1,end[1]+10*dy+3,txt,'sub'))
draw.append(circle(*origin,1.8,'#f3ebfb',.79))
draw.append(f'<path d="{pstr(rim)}Z {pstr(rim_under)}Z" fill="url(#lip)" fill-rule="evenodd" opacity=".78"/>')
draw.append(f'<path d="{pstr(rim_under)}Z" fill="none" stroke="#9a63b9" stroke-width=".9" opacity=".55"/>')
draw.append(f'<path d="{pstr(rim)}Z" fill="none" stroke="#a478e2" stroke-width="8" opacity=".37" filter="url(#soft)"/>')
draw.append(f'<path d="{pstr(rim)}Z" fill="none" stroke="#d2b7fb" stroke-width="1.8" opacity=".91"/>')
draw.append(f'<path class="orbit edge" d="{pstr(rim)}Z" pathLength="1000" fill="none" stroke="#f4d4fe" stroke-width="2.1" stroke-linecap="round" stroke-dasharray="46 954"/>')
# A handful of short tears splay away from the border.
for ang_l in (.23,1.23,2.4,3.37,4.64,5.54):
    rr=hole_radius(ang_l)
    pts=[]
    for j in range(5):
        t=j/4
        a=ang_l+.052*sin(j*3)*t
        rad=rr+t*(.36+.12*sin(ang_l*3))
        px,py=HOLE[0]+rad*cos(a),HOLE[1]+rad*sin(a)
        pts.append(S(px,py,field(px,py)+.012))
    draw.append(line(pts,'#c09be9',1.05,.68))
for idx,spec in enumerate(worlds):
    draw.append(planet(idx,spec))
# Editorial overlay, separate from the geometry.
draw.append('<path d="M66 58h25" stroke="#f4a36d" stroke-width="2.2" stroke-linecap="round"/>')
draw.append(label(103,63,'真空推挤引力 / 空间场','kicker'))
draw.append(label(65,118,'宇宙的深浅与断面','title'))
draw.append(label(67,153,'WELLS, GRID & TEAR','sub'))
draw.append(label(1249,66,'场形概念图','right','text-anchor="end"'))
draw.append(label(1249,90,'CONCEPT  /  NOT SIMULATION','right tiny','text-anchor="end"'))
draw.append(label(66,651,'网面为概念示意，凹陷深度不是实测，也不代表度规求解。','foot'))
bx,by=loc
sx,sy=rim[17]
draw.append(line([(sx+2,sy+1),(sx+54,sy-22),(sx+107,sy-22)],'#d9b8f4',.8,.7))
draw.append(label(sx+116,sy-18,'网面破口','call'))
draw.append(line([(bx+85,by+9),(bx+139,by+32),(bx+211,by+32)],'#ffc390',.8,.72))
draw.append(label(bx+222,by+36,'黑洞 · 网面下方','call'))

svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ttl detail">
<title id="ttl">空间场概念封面：星球、深浅不同的网格陷落与破口下的黑洞</title>
<desc id="detail">透视坐标网在不同星球周围形成深浅不同的凹陷。网格线在一处破口真正中断；橙色发光黑洞位于破口下方。仅为艺术概念图，不是度规求解或模拟。</desc>
<defs>
 <clipPath id="wrap"><rect width="1320" height="690" rx="20"/></clipPath>
 <clipPath id="unitplanet"><circle r="1"/></clipPath>
 <linearGradient id="sky" x2="1" y2="1"><stop stop-color="#090c1c"/><stop offset=".56" stop-color="#19142c"/><stop offset="1" stop-color="#090d1a"/></linearGradient>
 <radialGradient id="nebula"><stop stop-color="#614c98" stop-opacity=".36"/><stop offset=".55" stop-color="#414570" stop-opacity=".27"/><stop offset="1" stop-color="#2d294e" stop-opacity="0"/></radialGradient>
 <radialGradient id="mist"><stop stop-color="#86536e" stop-opacity=".48"/><stop offset="1" stop-color="#86536e" stop-opacity="0"/></radialGradient>
 <linearGradient id="mesh" gradientUnits="userSpaceOnUse" x1="145" y1="166" x2="1160" y2="550"><stop stop-color="#6576a9" stop-opacity=".58"/><stop offset=".38" stop-color="#a697ef"/><stop offset=".76" stop-color="#b796d9"/><stop offset="1" stop-color="#72abd6" stop-opacity=".55"/></linearGradient>
 <linearGradient id="sheet" x2=".9" y2="1"><stop stop-color="#322655"/><stop offset=".49" stop-color="#41325c" stop-opacity=".72"/><stop offset="1" stop-color="#393167" stop-opacity=".13"/></linearGradient>
 <linearGradient id="lip" x2=".2" y2="1"><stop stop-color="#a571c0" stop-opacity=".25"/><stop offset=".68" stop-color="#482e66"/><stop offset="1" stop-color="#2b1a44"/></linearGradient>
 <radialGradient id="holeAura"><stop stop-color="#e84930" stop-opacity=".78"/><stop offset=".5" stop-color="#9f3f48" stop-opacity=".45"/><stop offset="1" stop-color="#7f3745" stop-opacity="0"/></radialGradient>
 <linearGradient id="photon" x2=".68" y2="1"><stop stop-color="#ffe0aa"/><stop offset=".52" stop-color="#f49a61"/><stop offset="1" stop-color="#9d467d"/></linearGradient>
 <linearGradient id="hotStroke" x2=".96" y2="1"><stop stop-color="#ffa25f"/><stop offset=".6" stop-color="#ffe0a1"/><stop offset="1" stop-color="#e6764c"/></linearGradient>
 <radialGradient id="terminator" cx=".30" cy=".22" r=".83"><stop stop-color="#10102b" stop-opacity="0"/><stop offset=".42" stop-color="#14142e" stop-opacity=".02"/><stop offset=".76" stop-color="#0c0f2a" stop-opacity=".44"/><stop offset="1" stop-color="#050715" stop-opacity=".95"/></radialGradient>
 <filter id="soft" x="-.48" y="-.55" width="1.96" height="2.1"><feGaussianBlur stdDeviation="4.1"/></filter>
 <filter id="wide" x="-.55" y="-.65" width="2.1" height="2.3"><feGaussianBlur stdDeviation="10.3"/></filter>
 <filter id="planetBlur" x="-.3" y="-.3" width="1.6" height="1.6"><feGaussianBlur stdDeviation=".06"/></filter>
 {''.join(defs)}
</defs>
<style>
 text{{font-family:"Noto Sans CJK SC","PingFang SC","Microsoft YaHei",system-ui,sans-serif}}
 .title{{font-size:43px;font-weight:720;letter-spacing:.05em;fill:#f6f0fc}}
 .kicker{{font-size:13px;font-weight:650;letter-spacing:.14em;fill:#ffc5a0}}
 .sub{{font-size:13px;font-weight:560;letter-spacing:.19em;fill:#c8b6d7}}
 .right{{font-size:14px;letter-spacing:.10em;fill:#dbc8ec}}
 .tiny{{font-size:9px;letter-spacing:.15em}}
 .foot{{font-size:13px;fill:#cdbbd9;letter-spacing:.04em}}
 .call{{font-size:13px;font-weight:680;fill:#fae7fb}}
 .orbit{{animation:circulate 10.5s linear infinite}}
 .slower{{animation-duration:17s;animation-delay:-5s}}
 .edge{{animation-duration:13.5s;animation-delay:-1s}}
 @keyframes circulate{{to{{stroke-dashoffset:-1000}}}}
 @media(prefers-reduced-motion:reduce){{.orbit{{animation:none}}}}
</style>
<g clip-path="url(#wrap)">{''.join(draw)}</g>
<rect x=".65" y=".65" width="1318.7" height="688.7" rx="20" fill="none" stroke="#6e5a79" opacity=".74"/>
</svg>
'''
Path(__file__).resolve().with_name("gravity-well-cover.svg").write_text(svg,encoding="utf-8")

