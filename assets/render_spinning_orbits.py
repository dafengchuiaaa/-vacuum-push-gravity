"""Add inclined planet spins to the 28-second SVG cover and cache the static art.
Usage: python render_spinning_orbits.py [nebula-orbit-loop.svg] [spinning-nebula-orbits.svg]
Optional --proof saves a local contact sheet. Uses NumPy, SciPy, Pillow and Inkscape.
The colours, orbital periods and spins are illustrative, not predictions of the model.
"""
import argparse
from base64 import b64encode
from io import BytesIO
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, spline_filter

SV="http://www.w3.org/2000/svg"
XL="http://www.w3.org/1999/xlink"
ET.register_namespace('',SV)
ET.register_namespace('xlink',XL)
CYCLE=28
GRID,SIZE=12,96
PHASES=GRID**2
# polar tilt, image roll, signed rotations in the 28-second loop, colour palette
PLANETS=[
    (.17,-.33,9,('#ffdec4','#d58978','#51334e')),
    (.31,.23,7,('#dcfaf8','#59afbe','#183e61')),
    (.24,-.22,5,('#ffebce','#d0a075','#653956')),
    (.36,.28,-6,('#eee3ff','#8c7bd9','#352e6a')),
]

def svg(name): return f'{{{SV}}}{name}'
def hx(col): return np.array([int(col[q:q+2],16) for q in (1,3,5)])
def uri(data): return 'data:image/jpeg;base64,'+b64encode(data).decode()
def jpg(img,quality,subsampling=0):
    b=BytesIO()
    img.save(b,format='JPEG',quality=quality,optimize=True,subsampling=subsampling)
    return b.getvalue()

def planet_atlas(i):
    tilt,roll,turns,c=PLANETS[i]
    n=SIZE
    xx=(np.arange(n,dtype=np.float64)+.5)*2/n-1
    X,Y=np.meshgrid(xx,-xx)
    Z=np.sqrt(np.maximum(0,1-X*X-Y*Y))
    r=np.hypot(X,Y)
    # The atmosphere completes the terminator; dots themselves are advected on a sphere.
    d=np.clip(-.54*X+.48*Y+.66*Z,0,1)
    lighting=(.041+1.03*d**.64)[:,:,None]
    limb=np.clip(.17+.72*d,0,1)*(1-Z)**4
    c0,c1,c2=map(hx,c)
    X0=X*np.cos(roll)+Y*np.sin(roll)
    Y0=-X*np.sin(roll)+Y*np.cos(roll)
    X1=X0; Y1=Y0*np.cos(tilt)+Z*np.sin(tilt); Z1=Z*np.cos(tilt)-Y0*np.sin(tilt)
    lat=np.arcsin(np.clip(Y1,-1,1))
    lattices=[spline_filter(np.random.default_rng(732+31*i+7*j).random((44,44,44))) for j in range(3)]
    atlas=Image.new('RGB',(n*GRID,n*GRID))
    for q in range(PHASES):
        phi=2*np.pi*q/PHASES
        xp=np.cos(phi)*X1+np.sin(phi)*Z1
        zp=np.cos(phi)*Z1-np.sin(phi)*X1
        lon=np.arctan2(xp,zp)
        nv=[map_coordinates(l,[20+scale*xp,20+scale*Y1,20+scale*zp],order=3,prefilter=False)
            for l,scale in zip(lattices,(3.8,8.4,17.2))]
        noise=.51*nv[0]+.29*nv[1]+.20*nv[2]
        storm=0
        if i in (2,3):
            # Bands have a latitude; irregular vortices and streaks have a longitude as well.
            arg=lat*(12.2 if i==2 else 9.7)+1.35*nv[0]+.42*np.sin(3*lon+1)
            bands=.44+.30*np.sin(arg)+.09*np.sin(arg*2.3+nv[1])
            cell=np.exp(-((lat-(-.17 if i==2 else .23))/.096)**2
                        -2*(1-np.cos(lon-(.04 if i==2 else .45)))/(.23**2))
            detail=.68*bands+.32*noise
            storm=cell[:,:,None]*np.array([32,-36,-43] if i==2 else [-15,12,34])
        elif i==1:
            continents=np.clip((nv[0]-.42)*2.4,0,1)
            clouds=np.clip((.44*nv[0]+.56*nv[1]-.55)*2.5,0,1)
            detail=.15+.34*continents+.23*noise+.31*clouds
        else:
            detail=.15+.57*noise+.22*np.clip((nv[1]-.49)*5,0,1)
        a=np.clip(detail,0,1)[:,:,None]
        color=c2*(1-a)**1.48+c1*(2.0*a*(1-a))+c0*a**1.65
        color=((color+storm)*lighting+limb[:,:,None]*c0*.27)*1.075
        # Keep the last edge texels coloured so the SVG's circular clip stays clean.
        img=Image.fromarray(np.uint8(np.clip(color,0,255)))
        atlas.paste(img,((q%GRID)*n,(q//GRID)*n))
    return atlas

def flattened_background(doc):
    # Stars, nebula, and drain are static. Baking them once avoids repainting
    # roughly a thousand stationary SVG elements on every browser refresh.
    w,h=doc.get('width'),doc.get('height')
    tmp=ET.Element(svg('svg'),{'viewBox':doc.get('viewBox'),'width':w,'height':h})
    content=[e for e in doc if e.tag not in (svg('title'),svg('desc'),svg('style')) and e.get('class') not in ('play','still')]
    for e in content:
        tmp.append(e)
    with TemporaryDirectory(prefix='orbit-background-') as td:
        s=Path(td)/'still.svg'; p=Path(td)/'still.png'
        ET.ElementTree(tmp).write(s,encoding='utf-8',xml_declaration=True)
        run(['inkscape',str(s),'--export-width',w,'-o',str(p)],check=True,
            capture_output=True,timeout=40)
        with Image.open(p) as im:
            static=jpg(im.convert('RGB'),94)
    for e in content:
        if e.tag!=svg('defs'):
            doc.remove(e)
    doc.insert(list(doc).index(doc.find(svg('defs')))+1,
               ET.Element(svg('image'),{'width':w,'height':h,f'{{{XL}}}href':uri(static)}))

def offset(q): return f'{-2*(q%GRID)} {-2*(q//GRID)}'

def main():
    cli=argparse.ArgumentParser()
    cli.add_argument('source',nargs='?',type=Path,default=Path('nebula-orbit-loop.svg'))
    cli.add_argument('output',nargs='?',type=Path,default=Path('spinning-nebula-orbits.svg'))
    cli.add_argument('--proof',type=Path)
    a=cli.parse_args()
    root=ET.parse(a.source).getroot()
    flattened_background(root)
    defs=root.find(svg('defs'))
    clip=ET.SubElement(defs,svg('clipPath'),{'id':'spin-clip','clipPathUnits':'userSpaceOnUse'})
    ET.SubElement(clip,svg('circle'),{'r':'.994'})
    proof=Image.new('RGB',(SIZE*6,SIZE*4),'#02040a') if a.proof else None
    for i,(_,_,turns,_) in enumerate(PLANETS):
        old=next(d for d in defs if d.get('id')==f'body{i}')
        defs.remove(old)
        atlas=planet_atlas(i)
        ET.SubElement(defs,svg('image'),{'id':f'atlas{i}','x':'-1','y':'-1','width':str(GRID*2),
                      'height':str(GRID*2),f'{{{XL}}}href':uri(jpg(atlas,82,1))})
        if proof:
            for j,k in enumerate((0,14,28,42,56,72)):
                x,y=(k%GRID)*SIZE,(k//GRID)*SIZE
                proof.paste(atlas.crop((x,y,x+SIZE,y+SIZE)),(j*SIZE,i*SIZE))
        for layer in [part for part in root if part.get('class') in ('play','still')]:
            for container in layer.iter():
                old=next((e for e in container if e.tag==svg('use') and
                         e.get(f'{{{XL}}}href')==f'#body{i}'),None)
                if old is None: continue
                pos=list(container).index(old)
                container.remove(old)
                mask=ET.Element(svg('g'),{'clip-path':'url(#spin-clip)'})
                container.insert(pos,mask)
                sheet=ET.SubElement(mask,svg('g'),{'transform':'translate(0 0)'})
                if layer.get('class')=='play':
                    period=PHASES*abs(turns)
                    qseq=[(j if turns>0 else -j)%PHASES for j in range(period)]
                    ET.SubElement(sheet,svg('animateTransform'),
                       {'attributeName':'transform','type':'translate','calcMode':'discrete',
                        'values':';'.join(offset(q) for q in qseq),
                        'dur':f'{CYCLE}s','repeatCount':'indefinite'})
                ET.SubElement(sheet,svg('use'),{'href':f'#atlas{i}',f'{{{XL}}}href':f'#atlas{i}'})
                break
            else: raise ValueError(f'Planet {i} not found in {layer.get("class")}')
    if proof:
        proof.save(a.proof)
    root.find(svg('title')).text='Deep space: an orbital and planetary spin loop'
    root.find(svg('desc')).text=('Concept art, not a numerical simulation. Four planets rotate about individual axes and '
        'follow separate orbits through a nebula and grid. The scene repeats every 28 seconds.')
    ET.ElementTree(root).write(a.output,encoding='utf-8')

if __name__=='__main__':
    main()

