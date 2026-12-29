"""Printed shading and silhouette changes for the close two-shot."""
import bpy
from math import sin,cos,pi
from mathutils import Vector

def rgb(code):
    return tuple(((int(code[i:i+2],16)/255+.055)/1.055)**2.4 for i in [0,2,4])+(1,)

def ink(name,shadow,base,light,strength):
    m=bpy.data.materials[name]
    t=m.node_tree
    grain=next(n for n in t.nodes if n.type=='MIX_RGB' and n.location.x==1290)
    # Three bands of printed colour. Keep flecks registered to the model.
    def node(typ,x,y):
        n=t.nodes.new('ShaderNode'+typ);n.location=(x,y);return n
    def connect(a,b):t.links.new(a,b)
    norm=node('NewGeometry',0,460)
    dot=node('VectorMath',220,460);dot.operation='DOT_PRODUCT'
    connect(norm.outputs['Normal'],dot.inputs[0]);dot.inputs[1].default_value=(-.82,-.24,.52)
    tooth=t.nodes['Noise Texture']
    edge=node('Math',450,440);edge.operation='MULTIPLY_ADD'
    connect(tooth.outputs['Fac'],edge.inputs[0]);edge.inputs[1].default_value=.34;edge.inputs[2].default_value=-.17
    level=node('Math',650,440);level.operation='MULTIPLY_ADD'
    connect(dot.outputs['Value'],level.inputs[0]);level.inputs[1].default_value=.5;level.inputs[2].default_value=.5
    add=node('Math',850,440);add.operation='ADD'
    connect(level.outputs[0],add.inputs[0]);connect(edge.outputs[0],add.inputs[1])
    colors=node('ValToRGB',1050,440);colors.label='Skugga · papper · ljus'
    connect(add.outputs[0],colors.inputs[0])
    ramp=colors.color_ramp;ramp.interpolation='EASE'
    ramp.elements[0].position=.35;ramp.elements[0].color=rgb(shadow)
    ramp.elements[1].position=.91;ramp.elements[1].color=rgb(light)
    ramp.elements.new(.42).color=rgb(base);ramp.elements.new(.84).color=rgb(base)
    connect(colors.outputs[0],grain.inputs[1]);grain.inputs[0].default_value=strength
    m.diffuse_color=rgb(base)
for spec in [
 ('Korall • hud','f27e6d','fa8c79','ff9e7f',.32),
 ('Näsa','f3816d','fa8c79','ff9e7f',.30),
 ('Emma • nästipp','e16c60','ee7967','fa8b75',.37),
 ('Plommon • page','2b1520','331a24','40202a',.57),
 ('Honung • hår','bd843c','d19849','dfaa56',.46),
 ('Honung • ljus','bf833e','d89f50','ecbb69',.48),
 ('Mässing','e9bf8b','ffe1ae','fff1cd',.24),
 ('Sköldpadd • acetat','59231a','702f14','88411c',.43),
 ('Sköldpadd • mörk','40191a','50201a','5e2918',.36),
 ('Sköldpadd • ljus','7e3512','944217','a75720',.4)
]:ink(*spec)
objs=bpy.data.objects
def hide(o):
    o.hide_render=True;o.hide_set(True)
def clamp(v):return max(0,min(1,v))
for o in bpy.context.scene.objects:
    if not o.parent or o.hide_render:continue
    name=o.name.split('.')[0]
    em=o.parent.name=='Emma'
    if name in ['Fräkne','Nit','Klippkant','Öra • veck']:hide(o)
    if name=='Näsa':
        # The long wedge joins the cheek just below the far eye.
        for v in o.data.vertices:
            if v.co.y<-1:v.co=(-.23,-1.88,-.59)
            elif v.co.z>0:v.co=(-.123,-.893,-.025)
            else:v.co=(v.co.x*1.25,-.833,-.456)
        o.modifiers['Rundad kant'].width=.006
    if name=='Ansikte' and not em:
        for v in o.data.vertices:
            x,y,z=v.co
            w=clamp((-z-.32)/.75)
            v.co.x=x*(1-.18*w)-.107*w*w
            v.co.z-=.055*w
    if name=='Öra' and o.name.endswith('001'):
        for v in o.data.vertices:
            v.co.y-=.148;v.co.x+=.042;v.co.z+=.04
    if name=='Creol':
        o.data.bevel_depth*=.69
        for p in o.data.splines[0].points:
            p.co.y-=.16;p.co.z+=.027;p.co.x+=.025
    if name=='Fäste':
        for v in o.data.vertices:
            v.co.y-=.16;v.co.z+=.027;v.co.x+=.025
    if name=='Slinga':
        pts=o.data.splines[0].bezier_points
        if o.name=='Slinga':
            for p,co in zip(pts,[(-.213,-.885,.881),(.25,-.966,.428),(.49,-.833,-.144),(.63,-.674,-1.09)]):
                p.co=co;p.radius*=.85
        else:pts[-1].co=(-1.04,-.66,-.53)
    if name=='Bena':
        for v in o.data.vertices:
            v.co.x*=.962
            v.co.z+=.15*clamp((v.co.x-.45)/.42)*clamp((.55-v.co.z)/.49)
    if name=='Knut':
        for v in o.data.vertices:v.co.x+=.044
    if name=='Ansikte' and em:
        for v in o.data.vertices:
            v.co.x*=.97
            v.co.z+=.052*clamp((-v.co.z-.52)/.48)
    if name in ['Page • bak','Page • sida']:
        for v in o.data.vertices:
            x,y,z=v.co
            bulge=clamp((.42-z)/.9)
            v.co.x=x*(1+.083*bulge-.057*clamp((-z-.66)/.29)**2)
            v.co.z+=.082*bulge+.017*x
    if name=='Lugg':
        for v in o.data.vertices:
            x,y,z=v.co
            if y<-.48 and z<.83:
                v.co.z+=.11*(z-.44)*clamp((.83-z)/.09)
                v.co.z-=.09*clamp(1-abs(x+.19)/.19)*clamp((.58-z)/.23)
    if name=='Pupill':
        for v in o.data.vertices:
            v.co.x-=.08*(v.co.x-(.44 if v.co.x>0 else -.44))
    if name=='Halvmåne':
        for v in o.data.vertices:v.co.z+=.032*clamp((.02-v.co.z)/.14)
    if name=='Ögonlock':
        o.data.bevel_depth*=.88
    if name=='Acetat':
        # Less regular tortoise flecks.
        idx=int(o.name.split('.')[-1]) if '.' in o.name else 0
        if idx%6 in (0,4):hide(o)
    if name=='Skalm':o.data.bevel_depth*=.8
# Two snips in the paper bob. Each wedge cuts all three hair sections in
# their common rest space so the notches turn with the Page bone.
for side in [-1,1]:
    tri=[(1.022,-.951),(1.322,-.951),(1.186,-.705)] if side==1 else [(1.035,-.985),(1.351,-.985),(1.168,-.757)]
    verts=[(x*side+.16*y,y,z) for y in [-1.12,1.34] for x,z in tri]
    faces=[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]
    m=bpy.data.meshes.new('Klipp')
    m.from_pydata(verts,[],[f if side>0 else f[::-1] for f in faces]);m.update()
    cutter=bpy.data.objects.new('Klipp',m)
    bpy.context.scene.collection.objects.link(cutter)
    cutter.parent=objs['Page • bak'].parent;cutter.parent_type='BONE';cutter.parent_bone='Page'
    cutter.matrix_parent_inverse=objs['Page • bak'].matrix_parent_inverse.copy()
    cutter.hide_render=True;cutter.hide_set(True)
    for name in ['Page • bak','Page • sida' if side<0 else 'Page • sida.001']:
        obj=objs[name];mod=obj.modifiers.new('Sax','BOOLEAN')
        mod.object=cutter;mod.operation='DIFFERENCE';mod.solver='EXACT'
