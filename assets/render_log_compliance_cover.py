"""Draw the README cover from the published bounded-K relation. Not fitted data."""
from math import exp, log
from pathlib import Path

W,H=1280,554
O,V="#ffb378","#d3b0ff"
fontzh="Noto Sans CJK SC, PingFang SC, Microsoft YaHei, sans-serif"
E=[]

def t(x,y,s,cls,paint=None,anchor="start"):
    color=f' fill="{paint}"' if paint else ''
    return f'<text x="{x:.2f}" y="{y:.2f}" class="{cls}" text-anchor="{anchor}"{color}>{s}</text>'

def shape(points,fill,stroke="none",opacity=1):
    p=' '.join(f"{x:.2f},{y:.2f}" for x,y in points)
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" opacity="{opacity}"/>'

def seg(a,b,color,w=.9,opacity=1,dash=""):
    return f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" fill="none" stroke="{color}" stroke-width="{w}" opacity="{opacity}" {dash}/>'

def dot(x,y,r,fill,stroke="none",w=1):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'

k_sub='<tspan baseline-shift="sub" font-size="67%">K</tspan>'
lam='λ'+k_sub
nk='n'+k_sub
E+=['<rect x="66" y="47" width="29" height="2" rx="1" fill="#ffb378"/>',
    t(109,53,"真空推挤引力 · 研究公式","kicker"),
    t(64,118,"K 的对数曲线","header"),
    t(66,157,"同一条关系，两种坐标。","subtitle"),
    t(1214,82,"λ = "+lam+"   →   K = ½","formula hero",anchor="end"),
    t(1212,115,"特征负载 · 50% 拐点","soft",anchor="end")]

def panel(px,palette,name,formula,subtitle,xb,yb,xticks,yticks,mid,func,note):
    w=555; ytop=191
    E.append(f'<rect x="{px}" y="{ytop}" width="{w}" height="310" rx="17" fill="#14162b" fill-opacity=".90" stroke="#514863"/>')
    E.append(f'<path d="M{px+22} {ytop+22}h23" stroke="{palette}" stroke-width="1.8"/>')
    E.append(t(px+57,ytop+27,name,"paneltitle"))
    E.append(t(px+w-23,ytop+26,subtitle,"soft small",anchor="end"))
    E.append(t(px+24,ytop+66,formula,"formula"))
    a,b=xb; c,d=yb
    ox,oy=px+65,ytop+267
    def plane(u,v): return ox+418*u+54*v,oy-168*v
    def ab(x,y): return plane((x-a)/(b-a),(y-c)/(d-c))
    fl,fr,br,bl=[plane(*uv) for uv in ((0,0),(1,0),(1,1),(0,1))]
    off=lambda p:(p[0]+7,p[1]+11)
    E.append(shape((fl,fr,off(fr),off(fl)),"#221c37","#453c5e",.9))
    E.append(shape((fr,br,off(br),off(fr)),"#302646","#5e4c77",.83))
    E.append(shape((fl,fr,br,bl),"url(#deck)","#6f6486",.95))
    for x,s in xticks:
        u=(x-a)/(b-a); p=plane(u,0); q=plane(u,1)
        E.append(seg(p,q,"#9484ac",.78,.31))
        E.append(t(p[0]+4,p[1]+17,s,"tick",anchor="middle"))
    for y,s in yticks:
        v=(y-c)/(d-c); p=plane(0,v); q=plane(1,v)
        E.append(seg(p,q,"#aba0bb",.78,.31))
        E.append(t(p[0]-8,p[1]+4,s,"tick",anchor="end"))
    mx,my=mid
    m=ab(mx,my); mxpt=ab(mx,c); mypt=ab(a,my)
    E.append(seg(mxpt,m,palette,1,.62,'stroke-dasharray="3 5"'))
    E.append(seg(mypt,m,palette,1,.62,'stroke-dasharray="3 5"'))
    points=[ab(a+(b-a)*i/160,func(a+(b-a)*i/160)) for i in range(161)]
    pts='M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in points)
    # Same affine map for data, grid, and label guides; the shadow is just styling.
    E.append(f'<path d="{pts}" transform="translate(0 6)" fill="none" stroke="#0a0916" opacity=".52" stroke-width="5" stroke-linecap="round"/>')
    E.append(f'<path d="{pts}" fill="none" stroke="{palette}" opacity=".22" stroke-width="9" filter="url(#glow)"/>')
    E.append(f'<path d="{pts}" fill="none" stroke="{palette}" stroke-width="3.3" stroke-linecap="round"/>')
    E.append(dot(*m,10,"#171426",palette,1.4))
    E.append(dot(*m,4.4,palette))
    E.append(t(m[0]+15,m[1]-14,note,"note",palette))
    E.append(f'<g class="trace" opacity="0"><circle r="15" fill="{palette}" opacity=".38" filter="url(#glow)"/><circle r="4.5" fill="#fff6e5"/>'
             f'<animateMotion path="{pts}" dur="10s" repeatCount="indefinite" calcMode="paced"/>'
             '<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.09;.84;1" dur="10s" repeatCount="indefinite"/></g>')

panel(64,O,"01　对数赔率","ln[(1 − K)/K] / "+nk+" = ln(λ/"+lam+")","横轴  λ / "+lam,
      (.17,4.4),(-2,1.6),[(.25,"0.25"),(1,"1"),(2,"2"),(4,"4")],
      [(-2,"−2"),(0,"0"),(1,"1")],(1,0),log,"λ = "+lam)
panel(660,V,"02　场顺应率","K = 1 / (1 + eˣ)","横轴  x = "+nk+" ln(λ/"+lam+")",
      (-4.8,4.8),(0,1),[(-4,"−4"),(0,"0"),(4,"4")],
      [(0,"0%"),(.5,"50%"),(1,"100%")],(0,.5),lambda x:1/(1+exp(x)),"K = 50%")
E.append(t(67,529,"局域候选关系 · 模型原式绘图 · 非观测拟合","soft small"))
E.append(t(1216,529,"FIELD COMPLIANCE  /  VACUUM PUSH GRAVITY","soft small",anchor="end"))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="tit txt">
<title id="tit">K 的对数曲线：对数赔率、场顺应率和 50% 拐点</title>
<desc id="txt">左板画归一化对数赔率随线性相对负载的自然对数，右板画 K 随归一化对数负载的有界曲线。K 在特征负载处为二分之一。两板的立体倾斜是共用的几何投影，不是新增物理量。</desc>
<defs>
  <linearGradient id="background" x2="1" y2="1"><stop stop-color="#171a31"/><stop offset=".61" stop-color="#1e142f"/><stop offset="1" stop-color="#0b1120"/></linearGradient>
  <linearGradient id="deck" x2=".95" y2="1"><stop stop-color="#372c50"/><stop offset="1" stop-color="#181b31"/></linearGradient>
  <radialGradient id="violet"><stop stop-color="#9658bf" stop-opacity=".28"/><stop offset="1" stop-color="#9658bf" stop-opacity="0"/></radialGradient>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3.8"/></filter>
</defs>
<style>
 text{{font-family:{fontzh};fill:#f4eaf5}}
 .kicker{{font-size:13px;letter-spacing:.14em;fill:#ffb892;font-weight:620}}
 .header{{font-size:62px;font-weight:750;letter-spacing:.018em}}
 .subtitle{{font-size:21px;fill:#d3bfdc}}
 .formula{{font:600 20px system-ui,sans-serif}}
 .hero{{font-size:32px;fill:#ffe1cd}}
 .paneltitle{{font-size:19px;font-weight:720}}
 .soft{{font-size:16px;fill:#d7bfdc}}
 .small{{font-size:13px}}
 .tick{{font:12px system-ui,sans-serif;fill:#dbcbe7}}
 .note{{font:700 14px system-ui,sans-serif}}
 @media (prefers-reduced-motion: reduce){{.trace{{display:none}}}}
</style>
<rect x=".6" y=".6" width="1278.8" height="552.8" rx="22" fill="url(#background)" stroke="#675775"/>
<ellipse cx="1038" cy="115" rx="224" ry="133" fill="url(#violet)"/>
{''.join(E)}
</svg>
'''
assert log(1)==0 and 1/(1+exp(0))==0.5
Path(__file__).resolve().with_name("log-compliance-cover.svg").write_text(svg, encoding="utf-8")

