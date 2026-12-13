"""Render the README's schematic SVG. No observational data or external assets."""
from math import sin, cos, pi
from pathlib import Path
import random
rng=random.Random(60733)
W,H=1280,416
cx,cy=897,203
pitch=0.46
roll=-0.36
P=[]
def group(contents,attrs=''):
    return '<g '+attrs+'>'+''.join(contents)+'</g>'
def project(x,y,z=0):
    y0=y*sin(pitch)-z*cos(pitch)
    return (cx+x*cos(roll)-y0*sin(roll),cy+x*sin(roll)+y0*cos(roll),y*cos(pitch)+z*sin(pitch))
def path(coords,stroke,w,op,extra=''):
    d='M '+' L '.join(f'{x:.1f} {y:.1f}' for x,y,*_ in coords)
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{w}" opacity="{op}" {extra}/>'
def circ(x,y,r,paint,op=1):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{paint}" opacity="{op:.2f}"/>'
def t(x,y,value,style='',extra=''):
    return f'<text x="{x}" y="{y}" class="{style}" {extra}>{value}</text>'
# Dark background stars, deterministically sampled, not observed positions.
for _ in range(175):
    x=rng.uniform(18,W-18); y=rng.uniform(16,H-16)
    if x<510 and 64<y<356 and rng.random()<.84: continue
    P.append(circ(x,y,rng.uniform(.36,1.08),rng.choice(('#a2a8d8','#cfbfff','#ffffff','#ffc394')),rng.uniform(.10,.55)))
# Very light registration marks in the visual field, away from copy.
for x,y in ((574,51),(1214,51),(574,363),(1214,363)):
    P.append(f'<path d="M{x-5} {y}h10m-5 -5v10" stroke="#B6ABD2" opacity=".45" fill="none"/>')
P.append(f'<path d="M 559 54 V 363" stroke="url(#hairline)" opacity=".50"/>')
back=[]; front=[]
def shell_coords(radii,kind,degree):
    a,b,c=radii
    arr=[]
    for i in range(145):
        ang=i*2*pi/144
        lat,lo=(degree,ang) if kind=='lat' else (ang,degree)
        arr.append(project(a*cos(lat)*cos(lo),b*cos(lat)*sin(lo),c*sin(lat)))
    return arr
def add_shell(radii,opacity,width):
    for kind,deg in [('lat',v*pi/180) for v in [-55,-32,0,32,55]]+[('lon',v*pi/180) for v in [4,34,64,94,124,154]]:
        seq=shell_coords(radii,kind,deg)
        chunks=[]
        for pt in seq:
            key=pt[2]>=0
            if not chunks or chunks[-1][0]!=key:chunks.append((key,[pt]))
            else:chunks[-1][1].append(pt)
        for isfront,pts in chunks:
            if len(pts)<2:continue
            (front if isfront else back).append(path(pts,'#bb9aee' if isfront else '#8b6bb6',width,round(opacity*(.94 if isfront else .47),3)))
add_shell((234,227,102),.34,1.0)
add_shell((208,207,78),.16,.65)
P+=back
theta=roll*180/pi
P.append(f'<g transform="translate({cx} {cy}) rotate({theta:.3f})"><ellipse rx="207" ry="91" fill="url(#disk)" opacity=".78"/><ellipse rx="175" ry="65" fill="url(#warm)" opacity=".57"/></g>')
# Spiral-arm dust ridges and point clouds. No motion assumed for the matter.
for k in range(3):
    arm=[]
    for i in range(136):
        q=i/135
        r=13+187*q
        ang=k*2*pi/3+0.20+3.55*q
        arm.append(project(r*cos(ang),r*sin(ang),0))
    P.append(path(arm,'#f19165',12,.13,'stroke-linecap="round" filter="url(#blur)"'))
    P.append(path(arm,'#ffc096',1.4,.30,'stroke-linecap="round"'))
for _ in range(450):
    k=rng.randrange(3); q=rng.betavariate(1.26,1.85)
    r=16+182*q+rng.gauss(0,6.0+9*q)
    ang=k*2*pi/3+.20+3.55*q+rng.gauss(0,.08+.21*q)
    xpos,ypos,depth=project(r*cos(ang),r*sin(ang),rng.gauss(0,2.4+4*q))
    pick=rng.random()
    tint=('#ffe1ad' if pick<.24 else '#f29768' if pick<.66 else '#d795ee' if pick<.9 else '#f8efff')
    P.append(circ(xpos,ypos,rng.uniform(.37,1.10)*(1.35 if pick>.95 else 1),tint,rng.uniform(.22,.77)))
for _ in range(78):
    a=rng.random()*2*pi; r=abs(rng.gauss(0,19))
    x,y,_=project(r*cos(a),r*sin(a),rng.gauss(0,3.2))
    P.append(circ(x,y,rng.uniform(.45,1.58),rng.choice(('#ffda9a','#fff2d4','#ffa773')),rng.uniform(.24,.78)))
P.append(f'<g transform="translate({cx} {cy}) rotate({theta:.2f})"><ellipse rx="74" ry="29" fill="url(#core)" opacity=".76"/></g>')
P.append(circ(cx,cy,3.4,'#fff4d5',.95))
P+=front
# Two calm swept highlights trace the geometric shell, not particle trajectories.
for degree,delay,col,pattern in [(19,0,'#d3b5ff',32),(-25,-4.2,'#a589fb',23)]:
    pts=shell_coords((234,227,102),'lat',degree*pi/180)
    P.append(path(pts,col,1.8,.92,f'pathLength="1000" stroke-dasharray="{pattern} {1000-pattern}" stroke-linecap="round" class="sweep" style="animation-delay:{delay}s"'))
ax,ay,_=min(shell_coords((234,227,102),'lat',-25*pi/180),key=lambda p:(p[0]-1064)**2+(p[1]-269)**2)
P.append(f'<path d="M {ax:.1f} {ay:.1f} L 1116 321 H 1187" fill="none" stroke="#a89abd" opacity=".65"/>')
P.append(circ(ax,ay,2.4,'#dfcbff',.85))
P.append(t(1188,345,'壳层几何示意','zh micro','text-anchor="end"'))
P.append(t(906,370,'SCHEMATIC  /  NOT A NUMERICAL SIMULATION','mono tiny','text-anchor="middle"'))
# Left side copy (actual headings retain a text counterpart in the README).
P.append('<path d="M69 71h21" stroke="#f6a77d" stroke-width="2" stroke-linecap="round"/>')
P.append(t(105,75,'VACUUM PUSH GRAVITY   /   研究主线','mono kicker'))
P.append(t(66,158,'暗物质与星系','zh headline'))
P.append(t(70,198,'DARK MATTER &amp; GALACTIC DYNAMICS','mono sub'))
P.append('<path d="M 70 227 H 486" stroke="#425070" opacity=".60"/>')
P.append(t(70,269,'01','mono idx'))
P.append(t(109,269,'星系转速留出','zh label'))
P.append(t(70,307,'02','mono idx'))
P.append(t(109,307,'三维暗晕几何','zh label'))
P.append(t(70,345,'03','mono idx'))
P.append(t(109,345,'银河系演化','zh label'))
P.append('<path d="M 70 367 H 486" stroke="#425070" opacity=".35"/>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
<title id="title">暗物质与星系 — 真空推挤引力研究</title>
<desc id="desc">暖橙色螺旋星盘与淡紫色椭球壳，沿壳层移动的微光只是几何演示。并非数值模拟或观测数据。</desc>
<defs>
 <clipPath id="frame"><rect width="{W}" height="{H}" rx="23"/></clipPath>
 <linearGradient id="bg" x2=".96" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="#11162a"/><stop offset=".57" stop-color="#131224"/><stop offset="1" stop-color="#080d18"/></linearGradient>
 <radialGradient id="violet"><stop stop-color="#674184" stop-opacity=".33"/><stop offset=".67" stop-color="#35264c" stop-opacity=".26"/><stop offset="1" stop-color="#201430" stop-opacity="0"/></radialGradient>
 <radialGradient id="disk"><stop stop-color="#3b203e"/><stop offset=".72" stop-color="#2d1b2a" stop-opacity=".56"/><stop offset="1" stop-color="#241329" stop-opacity="0"/></radialGradient>
 <radialGradient id="warm"><stop stop-color="#ed8d51" stop-opacity=".63"/><stop offset=".55" stop-color="#b14b43" stop-opacity=".32"/><stop offset="1" stop-color="#aa517f" stop-opacity="0"/></radialGradient>
 <radialGradient id="core"><stop stop-color="#ffebbf" stop-opacity=".96"/><stop offset=".19" stop-color="#ffd19c" stop-opacity=".85"/><stop offset=".56" stop-color="#f19365" stop-opacity=".38"/><stop offset="1" stop-color="#e27879" stop-opacity="0"/></radialGradient>
 <linearGradient id="hairline" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#6d6592" stop-opacity="0"/><stop offset=".14" stop-color="#74698e"/><stop offset=".87" stop-color="#8c6da0"/><stop offset="1" stop-color="#6d6592" stop-opacity="0"/></linearGradient>
 <filter id="blur" x="-.25" y="-.25" width="1.5" height="1.5"><feGaussianBlur stdDeviation="4.4"/></filter>
</defs>
<style>
 .zh{{font-family:"Noto Sans CJK SC","PingFang SC","Microsoft YaHei",sans-serif}}
 .mono{{font-family:system-ui,sans-serif}}
 .kicker{{fill:#f6b895;font-size:12px;letter-spacing:.19em;font-weight:650}}
 .headline{{fill:#faf2ec;font-size:59px;font-weight:780;letter-spacing:.035em}}
 .sub{{fill:#cbbad9;font-size:13px;letter-spacing:.20em;font-weight:550}}
 .idx{{fill:#f6b895;font-size:12px;letter-spacing:.13em}}
 .label{{fill:#e9e4ed;font-size:18px;letter-spacing:.10em}}
 .micro{{fill:#d7cee2;font-size:13px;letter-spacing:.09em}}
 .tiny{{fill:#ad9fbd;font-size:9px;letter-spacing:.18em}}
 .sweep{{animation:drift 16s linear infinite}}
 @keyframes drift{{to{{stroke-dashoffset:-1000}}}}
 @media (prefers-reduced-motion: reduce){{.sweep{{animation:none}}}}
</style>
<g clip-path="url(#frame)">
 <rect width="{W}" height="{H}" fill="url(#bg)"/>
 <ellipse cx="{cx}" cy="{cy}" rx="370" ry="232" fill="url(#violet)"/>
 {''.join(P)}
</g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="22" fill="none" stroke="#59516a" opacity=".74"/>
</svg>'''
Path(__file__).resolve().with_name('dark-matter-hero.svg').write_text(svg+'\n',encoding='utf-8')

