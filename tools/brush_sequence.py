from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "art"
POSES = json.loads((ROOT / "tools/brush-samples.json").read_text(encoding="utf-8"))
PAPER = "#fffdf8"
INK = "#242622"
BLUE = "#11649a"
MUTED = "#596159"
RULE = "#d9d9ce"
SCALE = 2
FONT_FILES = {
    "georgia": ("georgia.ttf", "DejaVuSerif.ttf"),
    "segoeui": ("segoeui.ttf", "DejaVuSans.ttf"),
    "segoeuib": ("segoeuib.ttf", "DejaVuSans-Bold.ttf"),
}
FONT = {k: {} for k in ("georgia", "segoeui", "segoeuib")}
CUES = [
    ("Settle", ["Spread the weight", "across the base."]),
    ("Flinch", ["Hook the left tip down.", "Widen the belly."]),
    ("Peek right", ["Lift the rear corner.", "Press under the front."]),
    ("Test the puddle", ["Keep the weight left.", "Hover over the water."]),
]

def page(w, h):
    return Image.new("RGB", (w*SCALE, h*SCALE), PAPER)

def text(draw, xy, words, size, family="segoeui", fill=INK, anchor=None):
    if size not in FONT[family]:
        for filename in FONT_FILES[family]:
            try:
                FONT[family][size] = ImageFont.truetype(filename, size*SCALE)
                break
            except OSError:
                continue
        else:
            raise RuntimeError(f"Install one of the following font files: {', '.join(FONT_FILES[family])}")
    draw.text(tuple(round(v*SCALE) for v in xy), words, fill=fill,
              font=FONT[family][size], anchor=anchor)

def rule(d,x1,y,x2):
    d.line((x1*SCALE,y*SCALE,x2*SCALE,y*SCALE),fill=RULE,width=1*SCALE)

def stroke(draw, points, center_x, floor_y, size, center_model, fill, amount=1, start=False):
    if amount <= 0:
        return
    spine = points[:max(2, min(len(points), round(1+amount*(len(points)-1))))]
    def transform(x,y):
        return ((center_x+(x-center_model)*size)*SCALE,(floor_y+(y-250)*size)*SCALE)
    sides = [[],[]]
    for x,y,dx,dy,r in spine:
        for side, sign in enumerate((1,-1)):
            sides[side].append(transform(x-sign*dy*r,y+sign*dx*r))
    draw.polygon(sides[0]+list(reversed(sides[1])),fill=fill)
    if start:
        x,y=transform(*points[0][:2])
        rad=3.7*SCALE
        draw.ellipse((x-rad,y-rad,x+rad,y+rad),fill=PAPER,outline=BLUE,width=2*SCALE)

def middle(pose):
    xs=[p[0] for s in pose["strokes"] for p in s]
    return (max(xs)+min(xs))/2

def shrink(im):
    return im.resize((im.width//SCALE,im.height//SCALE),Image.Resampling.LANCZOS)

def make_sheet():
    im=page(1090,1100)
    d=ImageDraw.Draw(im)
    text(d,(36,20),"Flour sack in two brush strokes",41,"georgia")
    text(d,(38,83),"Blue shows the stroke just added. The small ring marks where the pen touches down.",20)
    rule(d,36,130,1054)
    cols=[362,647,925]
    for x,label in zip(cols,["1   Crown and right side","2   Left side and belly","Finish"]):
        text(d,(x,144),label,19,"segoeuib",anchor="mt")
    for i,pose in enumerate(POSES):
        y=184+i*222
        if i: rule(d,36,y-4,1054)
        title,notes=CUES[i]
        text(d,(37,y+72),title,22,"georgia")
        for j,note in enumerate(notes):
            text(d,(38,y+111+22*j),note,16,fill=MUTED)
        for col,x in enumerate(cols):
            n=min(col+1,len(pose["strokes"]))
            for j,pts in enumerate(pose["strokes"][:n]):
                active=j==col
                stroke(d,pts,x,y+192,.83,middle(pose),BLUE if active else INK,start=active)
        if i==3: text(d,(cols[2],y+202),"3   Waterline",17,"segoeuib",BLUE,"mt")
    shrink(im).save(OUT/"flour-sack-stroke-order.png",optimize=True)

def make_animation():
    frames=[]
    times=[]
    def append(im,ms):
        frames.append(shrink(im).quantize(palette=palette,dither=Image.Dither.NONE))
        times.append(ms)
    from PIL import ImageColor
    colors=[]
    for hex_color in [INK,BLUE,MUTED,RULE]:
        a=ImageColor.getrgb(PAPER); b=ImageColor.getrgb(hex_color)
        for i in range(64): colors.extend(round(x+(y-x)*i/63) for x,y in zip(a,b))
    palette=Image.new("P",(1,1));palette.putpalette(colors)
    for i,pose in enumerate(POSES):
        base=page(720,470)
        d=ImageDraw.Draw(base)
        text(d,(26,15),CUES[i][0],32,"georgia")
        rule(d,25,70,695)
        def draw_stage(j,amount,finished=False):
            im=base.copy();d=ImageDraw.Draw(im)
            action=["Crown and right side","Left side and belly","Waterline"][j]
            label="Finished" if finished else f"Stroke {j+1} of {len(pose['strokes'])}   ·   {action}"
            text(d,(26,405),label,21,"segoeuib",INK if finished else BLUE)
            text(d,(26,439)," ".join(CUES[i][1]) if finished else
                 ["Begin at the upper-left tip and finish at the lower-right tip.",
                  "Lift. Start again at the upper-left tip and sweep under the belly.",
                  "Lift. Draw a shallow loop just below the hovering tip."][j],16,fill=MUTED)
            for k in range(j+1):
                active=k==j and not finished
                stroke(d,pose["strokes"][k],360,382,1.34,middle(pose),BLUE if active else INK,
                       amount if k==j else 1,start=active)
            return im
        for j,pts in enumerate(pose["strokes"]):
            append(draw_stage(j,.003),380)
            count=round(len(pts)/31)
            for k in range(1,count+1):
                append(draw_stage(j,k/count),85 if k<count else 780)
        append(draw_stage(len(pose["strokes"])-1,1,True),1000)
    frames[0].save(OUT/"flour-sack-stroke-replay.gif",save_all=True,append_images=frames[1:],
                   duration=times,loop=0,optimize=False,disposal=1)
    print("Animation frames",len(frames),"duration",sum(times)/1000)

if __name__=="__main__":
    make_sheet()
    make_animation()
