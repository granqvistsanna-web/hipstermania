"""Små rörelser med platta tryckfärger. Utgå från den sparade 3D-scenen."""
import bpy,sys,math
from pathlib import Path
from mathutils import Matrix
from math import sin,cos,pi,radians
D=Path(__file__).resolve().parent
tmp=D.parents[3]/'renders/3d/papper'
tmp.mkdir(exist_ok=True,parents=True)
bpy.ops.wm.open_mainfile(filepath=str(D.parent/'Dubbelkollen.blend'))
sc=bpy.context.scene
def rgb(h):
    return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in [0,2,4])+(1,)
# Replace lighting upstream of the grain so printing follows the meshes.
colors={'Korall • hud':'fc8e7e','Näsa':'f27b6b','Hals':'ed7466','Plommon • page':'321825','Plommon • slingor':'3c1b2b',
        'Honung • hår':'d69541','Honung • ljus':'e3a34a','Honung • mörk':'c68235','Vinrött • ull':'8c2339',
        'Vinrött • resår':'721b32','Vinrött • maskor':'50102a','Indigo • tvättad denim':'3e5e82',
        'Indigo • slag':'49688a','Denim • söm':'929ba1','Mässing':'ffda92','Sköldpadd • acetat':'77300c'}
def repaint(m,c):
    tree=m.node_tree
    inp=next(n for n in tree.nodes if n.type=='MIX_RGB' and n.blend_type=='MULTIPLY' and n.location.x==1290).inputs[1]
    for link in list(inp.links):tree.links.remove(link)
    inp.default_value=c
    m.diffuse_color=c
    # Remove inactive lighting nodes, retaining texture and emission.
    live=set()
    def visit(n):
        live.add(n)
        for i in n.inputs:
            for l in i.links:
                if l.from_node not in live:visit(l.from_node)
    visit(next(n for n in tree.nodes if n.type=='OUTPUT_MATERIAL'))
    for n in list(tree.nodes):
        if n not in live:tree.nodes.remove(n)
for m in list(bpy.data.materials):
    if not m.node_tree:continue
    if not any(n.type=='MIX_RGB' and n.blend_type=='MULTIPLY' and n.location.x==1290 for n in m.node_tree.nodes):continue
    repaint(m,rgb(colors[m.name]) if m.name in colors else tuple(m.diffuse_color))
for o in sc.objects:
    if 'Tusch' in o.modifiers:
        o.modifiers.remove(o.modifiers['Tusch'])
        o.data.materials[0]=o.data.materials[1]
        o.data.materials.pop(index=1)
    if o.type in ['CURVE','MESH'] and o.active_material:o.color=o.active_material.diffuse_color
    if o.name.startswith('Brygga'):o.data.bevel_depth=.027
    if o.name.startswith(('Båge','Acetat')):o.data.bevel_depth*=.84
    if o.name.startswith(('Reflex','Pin • glans','Knut • strå','Glans')):
        o.hide_render=True
        o.hide_set(True)
# A warm printed edge marks the underside of Emma's short nose.
emma=bpy.data.objects['Emma']
def feature(name,data,mat):
    data.materials.append(mat)
    o=bpy.data.objects.new(name,data)
    bpy.data.collections['Emma'].objects.link(o)
    o.color=mat.diffuse_color
    o.parent=emma;o.parent_type='BONE';o.parent_bone='Huvud'
    b=emma.data.bones['Huvud']
    o.matrix_parent_inverse=(b.matrix_local@Matrix.Translation((0,b.length,0))).inverted()
    return o
def emma_nose():
    m=bpy.data.materials['Korall • hud'].copy()
    m.name='Emma • nästipp'
    repaint(m,rgb('ed7061'))
    rows=[(-.342,.022,.038,-.882),(-.332,.079,.095,-.908),(-.307,.109,.138,-.942),(-.276,.116,.169,-.956),(-.24,.104,.159,-.95),(-.188,.071,.133,-.907),(-.10,.038,.105,-.857),(-.044,.026,.076,-.8)]
    n=48
    vs=[(1.13*w*sin(2*pi*i/n),y-d*cos(2*pi*i/n),z-.038) for z,w,d,y in rows for i in range(n)]
    fs=[(a+i,a+(i+1)%n,a+n+(i+1)%n,a+n+i) for a in range(0,len(vs)-n,n) for i in range(n)]
    fs.extend([tuple(reversed(range(n))),tuple(range(len(vs)-n,len(vs)))])
    data=bpy.data.meshes.new('Nästipp');data.from_pydata(vs,[],fs)
    for p in data.polygons:p.use_smooth=True
    feature('Emma • näsa',data,m)
    cv=bpy.data.curves.new('Näsvinge','CURVE');cv.dimensions='3D';cv.bevel_depth=.012;cv.bevel_resolution=3
    sp=cv.splines.new('BEZIER');sp.bezier_points.add(3)
    for p,co,r in zip(sp.bezier_points,[(-.112,-1.038,-.338),(-.07,-1.06,-.368),(.036,-1.055,-.38),(.081,-1.03,-.369)],[.08,.87,.75,.03]):
        p.co=co;p.handle_left_type=p.handle_right_type='AUTO';p.radius=r
    feature('Emma • näsvinge',cv,bpy.data.materials['Fräknar'])
emma_nose()
# Smaller head arc and shoulders. Keep the original rapid eye direction changes.
def transform(fc,factor,offset=0):
    for k in fc.keyframe_points:
        for v in (k.co,k.handle_left,k.handle_right):v.y=v.y*factor+offset
    fc.update()
for rig in [emma,bpy.data.objects['Ingrid']]:
    em=rig==emma
    action=rig.animation_data.action
    for fc in action.layers[0].strips[0].channelbags[0].fcurves:
        b=fc.data_path.split('"')[1]
        i=fc.array_index
        if fc.data_path.endswith('rotation_euler'):
            if b=='Kropp':transform(fc,[.24,.19,.33][i],radians(2 if em else -4) if i==1 else 0)
            elif b=='Huvud':transform(fc,[.39,.362 if em else .43,.55][i],radians(2 if em else -19) if i==1 else 0)
            elif b.startswith('Öga.'):transform(fc,.42)
            else:transform(fc,.46)
        if b.startswith('Pupill.') and fc.data_path.endswith('location'):
            transform(fc,1.22 if em else .93)
for key in bpy.data.shape_keys:
    if key.animation_data:
        for fc in key.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:transform(fc,.59)
bg=bpy.data.materials['Pustervik • kö'].node_tree
tex=next(n for n in bg.nodes if n.type=='TEX_IMAGE')
tex.image=bpy.data.images.load(str(tmp/'kuliss.png'));tex.image.pack()
sc.camera.data.ortho_scale=8.23
sc.frame_set(84)
sc.cycles.samples=4
def render(frame,path):
    sc.frame_set(frame)
    sc.render.filepath=str(path)
    bpy.ops.render.render(write_still=True)
sc.render.resolution_percentage=100
sc.render.filepath='//../../../../renders/3d/papper/film/'
sc.render.image_settings.compression=15
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(D/'Papper.blend'),compress=True)
if 'film' in sys.argv:
    (tmp/'film').mkdir(exist_ok=True)
    for f in range(1,121):
        target=tmp/'film'/f'{f:04d}.png'
        if 'resume' not in sys.argv or not target.exists():render(f,target)
