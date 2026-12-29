"""Två genomskinliga huvudlager i samma bild. 4A räknar från noll."""
import bpy,sys,json
from math import radians as r,cos
from mathutils import Vector
from pathlib import Path
D=Path(__file__).resolve().parent
tmp=D.parents[4]/'renders/3d/4a'
poses=json.loads((tmp/'poses.json').read_text())
bpy.ops.wm.open_mainfile(filepath=str(D.parent/'Papper.blend'))
sc=bpy.context.scene
sc.render.resolution_x=1008
sc.render.resolution_y=504
sc.render.film_transparent=True
sc.render.image_settings.color_mode='RGBA'
sc.render.image_settings.compression=8
sc.cycles.samples=3
sc.camera.location=(0,-15,.34)
sc.camera.data.ortho_scale=7.2
sc.frame_start=0;sc.frame_end=513
sc.timeline_markers.clear()
for f,title in [(0,'Kön'),(41,'Dubbelkoll'),(67,'Kassen'),(124,'Närbild'),(153,'Tröjan'),(221,'Investering'),(292,'Principen'),(409,'Två knäpp'),(451,'Skålen')]:
    sc.timeline_markers.new(title,frame=f)
for o in sc.objects:
    if o.type=='ARMATURE':
        o.animation_data_clear()
        o.location=((-1.8 if o.name=='Emma' else 1.8),0,0)
        for bone in o.pose.bones:bone.matrix_basis.identity()
    if o.type in ['MESH','CURVE'] and (not o.parent or o.parent_bone in ['Kropp','Axel.V','Axel.H','Mun']):
        o.hide_render=True
        o.hide_set(True)
def place(rig,b,field,xyz,f):
    p=rig.pose.bones[b]
    setattr(p,field,xyz)
    p.keyframe_insert(field,frame=f,group=b)
def turn(rig,b,x,y,z,f):
    rig.pose.bones[b].rotation_mode='XYZ'
    place(rig,b,'rotation_euler',(r(x),r(y),r(z)),f)
def cap(x):return max(-1,min(1,x))
for role,name in [('E','Emma'),('I','Ingrid')]:
    rig=bpy.data.objects[name]
    e=role=='E'
    for f,row in enumerate(poses):
        if not row:continue
        p=row[role]
        yaw=p['yaw']*16 if e else -19+14*p['yaw']
        down=p['down']
        pitch=down*4.4-1.6
        turn(rig,'Huvud',pitch,yaw,0,f)
        drag=p['drag']
        if e:turn(rig,'Page',0,drag*.64,drag*.36,f)
        else:
            turn(rig,'Ringar',drag*.85,0,drag*1.35+.53*p['angle'],f)
            turn(rig,'Slinga',0,0,-drag*.57,f)
        for s,side in [(-1,'V'),(1,'H')]:
            k=max(.015,1-p['blink'])
            dx=cap(p['look'])*(.18 if e else (.071 if s<0 else .109))
            place(rig,'Pupill.'+side,'location',(dx,0,-s*dx*(.213 if e else .325)),f)
            place(rig,'Pupill.'+side,'scale',(1,k,1),f)
            if not e:place(rig,'Vita.'+side,'scale',(1,k,1),f)
            place(rig,'Öga.'+side,'location',(0,-.038*down-.076*p['blink'],0),f)
            turn(rig,'Öga.'+side,0,0,-s*p['brow']*.78,f)
sc.frame_set(53)
sc.render.filepath='//../../../../../renders/3d/4a/'
bpy.context.preferences.filepaths.save_version=0
args=sys.argv[sys.argv.index('--')+1:]
anchors={}
for f,row in enumerate(poses):
    if not row:continue
    sc.frame_set(f)
    anchors[f]={}
    for role,actor in [('E','Emma'),('I','Ingrid')]:
        rig=bpy.data.objects[actor]
        b=rig.pose.bones['Huvud']
        point=(0,-.801,-.646) if role=='E' else (0,-.84,-.698)
        pos=b.matrix@b.bone.matrix_local.inverted()@Vector(point)
        anchors[f][role]=[pos.x,pos.z,cos(b.rotation_euler.y)**.48]
(tmp/'mouth.json').write_text(json.dumps(anchors))
if 'full' in args:
    sc.frame_set(53)
    bpy.ops.wm.save_as_mainfile(filepath=str(D/'Ansikten.blend'),compress=True)
for f in (range(514) if 'full' in args else map(int,args)):
    if not poses[f]:continue
    target=tmp/f'{f}.png'
    if 'resume' in args and target.exists():continue
    sc.frame_set(f)
    sc.render.filepath=str(target)
    bpy.ops.render.render(write_still=True)
