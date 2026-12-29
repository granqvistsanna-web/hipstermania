"""Hipstermania • Dubbelkollen. Kör inifrån Blender, se README.md."""
import bpy, bmesh, sys, os
from pathlib import Path
from math import sin,cos,pi,radians as rad,sqrt
from mathutils import Vector, Matrix
D=Path(__file__).resolve().parent
ROOT=D.parents[2]
TMP=ROOT/'renders/3d'
TMP.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=6
sc.cycles.use_denoising=False
sc.cycles.max_bounces=0
sc.cycles.transparent_max_bounces=12
sc.render.resolution_x=1920
sc.render.resolution_y=1080
sc.render.resolution_percentage=100
sc.render.fps=24
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGB'
sc.view_settings.view_transform='Standard'
sc.render.use_persistent_data=True
sc.frame_start=1
sc.frame_end=120
sc.world=bpy.data.worlds.new('Papper')
sc.world.color=(.84,.69,.52)
V=Vector
def rgb(h):
    def lin(n):
        v=int(n,16)/255
        return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
    return tuple(lin(h[i:i+2]) for i in [0,2,4])+(1,)
def material(name,col):
    global tree,count
    m=bpy.data.materials.new(name)
    m.diffuse_color=rgb(col)
    if m.node_tree is None:m.use_nodes=True
    tree=m.node_tree
    tree.nodes.clear()
    count={}
    return m
def node(typ,x,**kw):
    n=tree.nodes.new('ShaderNode'+typ)
    y=count.get(x,0)
    n.location=(x*215,-y)
    count[x]=y+360
    for k,v in kw.items():setattr(n,k,v)
    return n
def put(n,i,v):
    if isinstance(v,bpy.types.NodeSocket):tree.links.new(v,n.inputs[i])
    else:n.inputs[i].default_value=v
    return n
def calc(op,a,b,x):
    return put(put(node('Math',x,operation=op),0,a),1,b).outputs[0]
def mix(a,b,t,x,op='MIX'):
    n=node('MixRGB',x,blend_type=op)
    put(n,0,t);put(n,1,a);put(n,2,b)
    return n.outputs[0]
def ramp(inp,stops,x):
    r=node('ValToRGB',x)
    r.color_ramp.interpolation='LINEAR'
    es=r.color_ramp.elements
    es.remove(es[1])
    for i,(p,c) in enumerate(stops):
        e=es.new(p) if i else es[0]
        e.position=p
        e.color=rgb(c) if isinstance(c,str) else (c,c,c,1)
    put(r,0,inp)
    return r.outputs[0]
def finish(c,hull=False):
    e=put(node('Emission',10),0,c).outputs[0]
    if hull:
        n=node('MixShader',11)
        put(n,0,node('NewGeometry',10).outputs['Backfacing'])
        put(n,1,node('BsdfTransparent',10).outputs[0])
        put(n,2,e)
        e=n.outputs[0]
    put(node('OutputMaterial',12),0,e)
def noise(p,scale,x,detail=2):
    n=node('TexNoise',x)
    put(n,0,p);put(n,'Scale',scale);put(n,'Detail',detail)
    return n.outputs[0]
def dot(n,d,x):
    a=node('VectorMath',x,operation='DOT_PRODUCT')
    put(a,0,n);put(a,1,d)
    return a.outputs['Value']
def paint(name,base,shade,light,grain=.28,wear=0):
    m=material(name,base)
    nor=node('NewGeometry',0).outputs['Normal']
    p=node('TexCoord',0).outputs['Object']
    k=dot(nor,(-.56,-.63,.54),1)
    v=calc('ADD',calc('MULTIPLY',k,.5,2),.5,3)
    c=ramp(v,[(0,shade),(.48,shade),(.54,base),(.82,base),(.95,light)],4)
    rim=dot(nor,(-.94,.27,.15),3)
    c=mix(c,rgb('ff9362'),ramp(rim,[(.79,0),(.9,.54),(1,.82)],4),5)
    if name=='Hals':
        z=put(node('SeparateXYZ',2),0,p).outputs['Z']
        c=mix(c,rgb('992d37'),ramp(calc('ADD',z,1.5,3),[(.24,0),(.32,.68)],4),6)
    if grain:
        fine=noise(p,99,1)
        cors=noise(p,18,1)
        paper=ramp(mix(fine,cors,.28,2),[(.24,.15),(.5,1),(.74,2.1)],3)
        c=mix(c,paper,grain,6,'MULTIPLY')
    if 'denim' in name or 'ull' in name:
        v=dot(p,(.7,.32,.49) if 'denim' in name else (1,0,0),2)
        weave=calc('MULTIPLY',v,330 if 'denim' in name else 160,3)
        threads=calc('SINE',weave,0,4)
        c=mix(c,calc('ADD',threads,1,5),.084,8,'MULTIPLY')
    if wear:
        fleck=mix(noise(p,40,1),noise(p,6,1),.29,2)
        c=mix(c,rgb('ffe1b3'),ramp(fleck,[(.635,0),(.704,wear)],3),7)
    finish(c)
    return m
def flat(name,c,hull=False):
    m=material(name,c);finish(rgb(c),hull)
    return m
skin=paint('Korall • hud','f98b77','ce5352','ffa382',.22,.06)
nose=paint('Näsa','fa8b77','e56c60','ff9878',.22,.04)
rouge=paint('Kinder','f57565','bf4546','fd8b72')
neck=paint('Hals','e66b5b','a43740','f68170')
bob=paint('Plommon • page','351928','211322','502333',.46,.105)
lock=paint('Plommon • slingor','492232','2e1522','602d36',.36)
gold=paint('Honung • hår','dc963e','ac5622','f7bd60',.38,.22)
straw=paint('Honung • ljus','efac4b','bd6829','ffcf76',.4,.08)
rye=paint('Honung • mörk','c67b32','964524','e29841',.38,.1)
wool=paint('Vinrött • ull','8b233e','53162d','ac3646',.59,.23)
rib=paint('Vinrött • resår','711b35','461326','91283c',.48,.15)
stitch=paint('Vinrött • maskor','ac3b4c','6b1c31','c2444f',.55,.14)
jean=paint('Indigo • tvättad denim','3e6389','253653','5b7e9f',.56,.64)
lapel=paint('Indigo • slag','587da0','34496a','7494ac',.52,.46)
seam=paint('Denim • söm','93a1ac','59627a','cab9a2',.34)
tee=paint('Urblekt svart','271e30','171423','3b2b39',.55,.1)
bag=paint('Oblonderad linneväv','f3cf96','bc805e','ffe2b7',.36,.1)
brass=paint('Mässing','ffc672','c16b37','fff3cb',.16)
pin=paint('Lackröd','ed3d39','a4202b','ff6947')
frame=paint('Sköldpadd • acetat','763211','39151a','a54c19',.26)
shell=paint('Sköldpadd • mörk','44191a','2e1421','602616')
amber=paint('Sköldpadd • ljus','b4581a','713219','eb873d')
ink=flat('Trycksvärta','241523')
cream=flat('Ögonvita','ffe4be')
glint=flat('Blänk','ffedca')
freck=flat('Fräknar','c34c47')
wine=flat('Stickning • skugga','511229')
outline=flat('Kontur • aubergine','261426',True)
umber=flat('Kontur • ockra','7a3a22',True)
claret=flat('Kontur • kind','912e39',True)
navy=flat('Kontur • jacka','1c2038',True)
# Geometry is built in each actor's rest space. Bone parent inverses preserve these coordinates.
def actor(name,pos):
    global group,arm,bone,objects
    group=bpy.data.collections.new(name)
    sc.collection.children.link(group)
    arm=bpy.data.objects.new(name,bpy.data.armatures.new(name))
    group.objects.link(arm)
    bpy.context.view_layer.objects.active=arm
    arm.select_set(True)
    arm.show_in_front=True
    arm.data.display_type='STICK'
    bpy.ops.object.mode_set(mode='EDIT')
    def joint(name,pt,parent=None,d=.32):
        b=arm.data.edit_bones.new(name);b.head=pt;b.tail=V(pt)+V((0,0,d))
        if parent:b.parent=arm.data.edit_bones[parent]
    joint('Kropp',(0,0,-3.65),None,2.1)
    joint('Huvud',(0,0,-.52),'Kropp',1.14)
    for s,side in zip([-1,1],['V','H']):
        joint('Axel.'+side,(s*1,0,-1.47),'Kropp',.32)
        joint('Öga.'+side,(s*eyeX,-eyeY,eyeZ),'Huvud',.15)
        if name=='Ingrid':joint('Vita.'+side,(s*eyeX,-eyeY,eyeZ),'Öga.'+side,.11)
        joint('Pupill.'+side,(s*eyeX,-eyeY,eyeZ),'Öga.'+side,.09)
    joint('Mun',(0,-.8,-.56),'Huvud',.15)
    if name=='Ingrid':
        joint('Slinga',(-.13,-.78,.86),'Huvud')
        joint('Ringar',(.79,-.08,-.32),'Huvud',.16)
    else:joint('Page',(0,.04,.65),'Huvud')
    bpy.ops.object.mode_set(mode='OBJECT')
    arm.select_set(False)
    arm.location=pos
    bone='Huvud';objects=[]
    return arm
def bind(o):
    group.objects.link(o)
    o.parent=arm
    o.parent_type='BONE';o.parent_bone=bone
    b=arm.data.bones[bone]
    o.matrix_parent_inverse=(b.matrix_local@Matrix.Translation((0,b.length,0))).inverted()
    objects.append(o)
    return o
def mesh(name,verts,faces,m,edge=None,smooth=True,closed=True,bevel=0):
    data=bpy.data.meshes.new(name)
    data.from_pydata(verts,[],faces)
    data.materials.append(m)
    if closed:
        bm=bmesh.new();bm.from_mesh(data)
        bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
        bm.to_mesh(data);bm.free()
    for f in data.polygons:f.use_smooth=smooth
    o=bind(bpy.data.objects.new(name,data))
    if bevel:
        b=o.modifiers.new('Rundad kant','BEVEL');b.width=bevel;b.segments=3;b.harden_normals=True
    o.color=m.diffuse_color
    if edge:
        data.materials[0]=edge[0];data.materials.append(m)
        mod=o.modifiers.new('Tusch','SOLIDIFY')
        mod.thickness=edge[1];mod.offset=1;mod.material_offset=1
    return o
def signed(v,k):return (-1 if v<0 else 1)*abs(v)**k
def loft(name,rs,m,edge=None,n=64,expo=1):
    vs=[]
    for z,rx,ry,*at in rs:
        x,y=at or (0,0)
        for i in range(n):
            t=2*pi*i/n
            vs.append((x+rx*signed(sin(t),expo),y-ry*signed(cos(t),expo),z))
    fs=[(j+i,j+(i+1)%n,j+(i+1)%n+n,j+i+n) for j in range(0,len(vs)-n,n) for i in range(n)]
    fs.extend([tuple(range(n)),tuple(range(len(vs)-n,len(vs)))])
    return mesh(name,vs,fs,m,edge)
def ball(name,loc,r,m,edge=None,n=32):
    x,y,z=loc;a,b,c=r
    return loft(name,[(z+c*sin(t),a*cos(t),b*cos(t),x,y) for t in [(i/(n//2)*2-1)*1.569 for i in range(n//2+1)]],m,edge,n)
def panel(name,pts,depth,m,edge=None,bevel=.012):
    n=len(pts)
    vs=pts+[(x,y+depth,z) for x,y,z in pts]
    fs=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    return mesh(name,vs,fs,m,edge,False,True,bevel)
def line(name,pts,r,m,curve=False,loop=False):
    cv=bpy.data.curves.new(name,'CURVE')
    cv.dimensions='3D';cv.bevel_depth=r;cv.bevel_resolution=3;cv.resolution_u=10
    cv.use_fill_caps=True
    sp=cv.splines.new('BEZIER' if curve else 'POLY')
    seq=sp.bezier_points if curve else sp.points
    seq.add(len(pts)-1)
    for p,co in zip(seq,pts):
        p.co=co[:3] if curve else (*co[:3],1)
        if curve:p.handle_left_type=p.handle_right_type='AUTO'
        if len(co)>3:p.radius=co[3]
    sp.use_cyclic_u=loop
    cv.materials.append(m)
    o=bind(bpy.data.objects.new(name,cv));o.color=m.diffuse_color
    return o
def arc(name,pt,r,m,a=0,b=2*pi,steps=64):
    return line(name,[pt(a+(b-a)*i/steps) for i in range(steps+1)],r,m)
def strand(name,pts,m):
    return line(name,pts,1,m,True)
def tilt(o,axis,angle,pt):
    o.matrix_basis=Matrix.Translation(pt)@Matrix.Rotation(rad(angle),4,axis)@Matrix.Translation(-V(pt))
    return o
def face(em):
    global bone
    if em:
        loft('Ansikte',[(-1,.11,.14,0,-.24),(-.98,.25,.35,0,-.19),(-.91,.43,.54,0,-.14),(-.78,.6,.67,0,-.08),(-.55,.76,.77,0,-.04),(-.28,.89,.83),(0,.926,.84),(.38,.908,.82),(.7,.74,.72),(.92,.44,.49),(1,.12,.19)],skin,(claret,.012),expo=.77)
    else:
        loft('Ansikte',[(-1.07,.08,.14,0,-.37),(-1.04,.235,.32,0,-.29),(-.92,.38,.53,0,-.21),(-.73,.505,.64,0,-.16),(-.44,.654,.747,0,-.08),(-.17,.76,.82),(0,.79,.83),(.36,.8,.82),(.68,.68,.67),(.95,.4,.46),(1,.12,.14)],skin,(claret,.012),expo=.88)
        mesh('Näsa',[(-.095,-.784,-.415),(.105,-.784,-.415),(0,-.815,.075),(0,-1.47,-.485)],[(0,1,3),(1,2,3),(0,3,2),(0,2,1)],nose,(claret,.007),False,True,.012)
    for s,side in zip([-1,1],['V','H']):
        bone='Huvud'
        if not em:
            ball('Öra',(s*.763,-.032,-.214),(.182,.13,.237),skin,(claret,.01))
            line('Öra • veck',[(s*.84,-.16,-.238,.22),(s*.868,-.152,-.165,.8),(s*.79,-.157,-.155,.13)],.024,rouge,True)
        x,y,z=s*eyeX,-eyeY,eyeZ
        pivot=(x,y,z)
        def sl(o):return tilt(o,'Z',s*(12 if em else 18),pivot)
        bone='Öga.'+side
        w=.309 if em else .202
        if not em:
            bone='Vita.'+side
            pts=[(x+w*cos(t),y-.003,z-.145*sin(t)) for t in (pi*i/24 for i in range(25))]
            sl(panel('Halvmåne',pts,.051,cream,None,.002))
        bone='Öga.'+side
        sl(line('Ögonlock',[(x-w,y-.035,z),(x+w,y-.035,z)],.023 if em else .022,ink))
        bone='Pupill.'+side
        sl(ball('Pupill',(x,y-.029,z-.046),(.043,.024,.073 if em else .06),ink))
        bone='Huvud'
        # Small printed cheek dots follow the round of the cheek.
        for j,(u,v,r) in enumerate([(.43,-.393,.014),(.49,-.375,.021),(.54,-.414,.012),(.46,-.44,.013)]):
            if em:
                cy=-.024-.802*(1-(u/.84)**2.59)**(1/2.59)
            else:
                u-=.033;v+=.085
                cy=-.04-.788*(1-(u/.705)**2.27)**(1/2.27)
            ball('Fräkne',(s*u,cy-.005,v),(r,.02,r),freck,n=12)
    bone='Mun'
    y,z=(-.806,-.625) if em else (-.822,-.674)
    o=line('Mungipa',[(-.112,y,z,.82),(-.075,y-.004,z,1),(0,y-.006,z,1),(.078,y-.004,z,1),(.112,y,z,.82)],.022,ink,True)
    o.shape_key_add(name='Vila')
    sk=o.shape_key_add(name='Snett leende')
    for p,delta in zip(sk.data,[.028,-.003,-.012,.013,.055]):
        for key in ['co','handle_left','handle_right']:getattr(p,key).z+=delta
    for f,val in ([(1,0),(57,0),(68,.25),(76,1),(96,.85),(112,0),(120,0)] if em else [(1,0),(75,0),(86,.92),(96,.59),(107,0),(120,0)]):
        sk.value=val;sk.keyframe_insert('value',frame=f)
    bone='Huvud'
def glasses():
    line('Brygga',[(-.09,-1.012,.05),(0,-1.02,.08),(.09,-1.012,.05)],.045,frame,True)
    for s in [-1,1]:
        def loop(t):return (s*(.44+.396*cos(t)),-.958+.092*cos(t),.012+.401*sin(t))
        arc('Båge',loop,.055,frame,steps=96)
        for i in range(17):
            t=i*2*pi/17+sin(i*4+s)*.046
            arc('Acetat',loop,.056,shell if i%3 else amber,t,t+.135+.052*sin(6.7*i),6)
        arc('Reflex',lambda t:(loop(t)[0],loop(t)[1]-.052,loop(t)[2]+.012),.009,brass,1.72,2.18,13)
        line('Skalm',[(s*.825,-.88,.046),(s*.997,-.87,.046),(s*1.005,-.7,.04),(s*.912,-.008,-.024)],.046,frame,True)
        ball('Nit',(s*.946,-.926,.052),(.024,.014,.024),brass,n=16)
def cap(em):
    # The low edge is the haircut. Each column climbs continuously into the crown.
    path=([(-1.57,-.39),(-1.06,.31),(-.81,.439),(-.765,.702),(-.69,.438),(-.335,.535),(-.199,.331),(-.162,.512),(.113,.532),(.117,.762),(.262,.551),(.546,.523),(.736,.363),(.754,.488),(1.24,-.181),(1.57,-.46)] if em else
          [(-1.57,-.063),(-1.23,.023),(-.89,.178),(-.53,.52),(-.233,.827),(-.118,.67),(.34,.345),(.802,.048),(1.23,-.045),(1.57,-.062)])
    path=[(-pi,-.41)]+path+[(pi,-.41)]
    samples=[]
    for (a,z),(b,w) in zip(path,path[1:]):
        n=int((b-a)*23)+1
        for i in range(n):samples.append((a+(b-a)*i/n,z+(w-z)*i/n))
    vs=[];fs=[]
    n=len(samples)
    for t,z in samples:
        fac=1 if em else .985
        x=sin(t)*fac;y=-cos(t)*fac
        r=1-.12*max(z,0)**2 if em else 1-.335*max(z,0)**2
        for k in range(13):
            h=k/12
            rr=r*cos(h*1.56)
            if em:
                rr=cos(h*1.56)*(1.02-.09*h)
            zz=z+((1.197 if em else 1.106)-z)*sin(h*1.56)
            if em:zz=.45+.771*sin(h*1.56)+(z-.45)*(1-h)**5
            vs.append((x*rr,y*rr+.09*h,zz))
    for j in range(n):
        for i in range(12):
            a=j*13+i;b=((j+1)%n)*13+i
            fs.append((a,b,b+1,a+1))
    fs.append(tuple(j*13+12 for j in range(n)))
    for j in range(n):
        x,y,z=vs[j*13]
        vs.append((x*.69,y*.69,z+.036))
        k=(j+1)%n
        fs.append((j*13,j+13*n,k+13*n,k*13))
    fs.append(tuple(j+13*n for j in reversed(range(n))))
    mesh('Lugg' if em else 'Bena',vs,fs,bob if em else gold,(outline if em else umber,.011))
def hair_emma():
    global bone
    bone='Page'
    loft('Page • bak',[(-.971,1.208,.48,0,.33),(-.944,1.253,.62,0,.32),(-.73,1.349,.73,0,.29),(-.43,1.403,.79,0,.255),(-.175,1.31,.84,0,.23),(.25,1.067,.89,0,.174),(.63,.91,.8,0,.12),(.94,.655,.685,0,.1),(1.132,.32,.38,0,.06),(1.16,.11,.15,0,.05)],bob,(outline,.016))
    for s in [-1,1]:
        loft('Page • sida',[(-.968,.264,.337,s*1.015,.002),(-.921,.286,.376,s*1.027,0),(-.56,.315,.43,s*1.079,0),(-.34,.353,.474,s*1.04,0),(.05,.293,.485,s*.953,0),(.467,.234,.445,s*.795,-.06),(.82,.135,.29,s*.629,-.025)],bob,(outline,.012))
        strand('Klippkant',[(s*1.09,-.255,.047,.09),(s*1.274,-.213,-.448,.135),(s*1.262,-.135,-.971,.005)],bob)
        strand('Glans',[(s*.82,-.474,.374,.001),(s*1.139,-.461,-.086,.024),(s*1.254,-.406,-.481,.001)],lock)
    bone='Huvud'
    cap(True)
def hair_ingrid():
    global bone
    cap(False)
    ball('Snodd',(.073,.096,1.028),(.332,.39,.099),shell)
    ball('Knut',(.118,.18,1.396),(.531,.512,.522),gold,(umber,.013),64)
    for i in range(3):
        strand('Knut • strå',[(.18+i*.068,-.184,1.049,.001),(-.209+i*.073,-.261,1.362,.012),(-.155+i*.087,-.216,1.745,.001)],straw if i==0 else rye)
    strand('Test',[(.212,-.247,.941,.071),(.89,-.308,.79,.055),(1.238,-.25,.398,.001)],gold)
    strand('Test',[(.032,-.248,1.011,.052),(.677,-.374,.908,.05),(.98,-.38,.568,.001)],straw)
    strand('Test',[(-.172,-.415,.944,.053),(-.845,-.235,.808,.057),(-1.145,-.169,.48,.001)],gold)
    strand('Test',[(-.145,-.395,.976,.06),(-.426,-.36,1.112,.045),(-.655,-.179,1.414,.001)],straw)
    bone='Slinga'
    strand('Slinga',[(-.17,-.794,.886,.07),(.34,-.906,.50,.051),(.621,-.695,-.073,.04),(.652,-.564,-.85,.001)],straw)
    strand('Slinga',[(-.155,-.774,.875,.062),(-.795,-.723,.344,.054),(-1.004,-.624,-.382,.001)],gold)
    bone='Ringar'
    for i in range(2):
        arc('Creol',lambda t:(.766+i*.104+.048*cos(t),-.095+.107*cos(t),-.47+.052*i+.137*sin(t)),.019,brass)
        ball('Fäste',(.772+.101*i,-.104,-.342+i*.052),(.03,.03,.03),glint,n=12)
    bone='Huvud'
def clothes(em):
    global bone
    bone='Kropp'
    loft('Hals',[(-1.75,.299,.34),(-1.42,.258,.288),(-.78,.245,.31),(-.46,.29,.34)],neck,(claret,.014))
    base=wool if em else jean
    edge=outline if em else navy
    loft('Tröja' if em else 'Jeansjacka',[(-4.3,1.08,.629),(-3,1.067,.665),(-2.256,1.114,.662),(-1.809,1.158,.598),(-1.602,1.118,.53),(-1.458,.896,.479),(-1.362,.551,.374),(-1.36,.293,.255)],base,(edge,.016),expo=.84)
    for s,side in zip([-1,1],['V','H']):
        bone='Axel.'+side
        loft('Ärm',[(-4.14,.323,.34,s*1.25,0),(-2.958,.362,.422,s*1.231,-.028),(-2.208,.366,.426,s*1.143,-.04),(-1.776,.317,.377,s*1.056,-.014),(-1.604,.265,.288,s*.982,0),(-1.496,.158,.17,s*.913,0),(-1.477,.051,.056,s*.905,0)],base,(edge,.015))
        if em:
            for i in range(-3,4):
                t=i*.33
                line('Resårmaska',[(s*(1.12+.365*sin(t)),-.045-.421*cos(t),-2.067+.053*sin(t)),(s*(1.165+.37*sin(t)),-.046-.431*cos(t),-2.288+.053*sin(t))],.012,wine)
        else:
            line('Ärmsöm',[(s*.975,-.211,-1.57),(s*1.126,-.445,-2.066),(s*1.323,-.435,-2.95),(s*1.386,-.369,-4)],.023,seam,True)
            arc('Ärmsöm',lambda t:(s*(1.143+.37*sin(t)),-.04-.43*cos(t),-2.22+.04*sin(t)),.023,seam)
    bone='Kropp'
    if em:
        loft('Halsmudd',[(-1.693,.687,.69),(-1.652,.705,.703),(-1.471,.585,.63),(-1.32,.455,.423),(-1.303,.378,.359),(-1.35,.302,.288),(-1.459,.282,.276)],rib,(outline,.008))
        for i in range(-10,11):
            a=i*.164
            line('Resår',[(sin(a)*x,-cos(a)*y,z) for z,x,y in [(-1.308,.415,.398),(-1.38,.522,.533),(-1.519,.633,.661),(-1.67,.708,.701)]],.018,stitch,True)
        path=[(-.861,.328,-1.5),(-.86,.1,-1.412),(-.854,-.15,-1.412),(-.835,-.358,-1.479),(-.815,-.541,-1.612),(-.804,-.598,-1.86),(-.804,-.633,-2.135),(-.797,-.658,-3.48)]
        def strap(x):
            return [(a+x,b,c) for a,b,c in path]
        vs=strap(-.093)+strap(.093)
        mesh('Tygkasse • band',vs,[(i,i+1,i+9,i+8) for i in range(7)],bag,None,True,False)
        for i in [-1,1]:line('Kantband',strap(.093*i),.012,bag)
    else:
        loft('T-shirt',[(-4,.241,.707),(-2.2,.25,.704),(-1.59,.316,.617),(-1.4,.345,.534),(-1.336,.297,.391),(-1.369,.25,.288)],tee,expo=.55)
        for s in [-1,1]:
            def mir(p):return [(s*x,y,z) for x,y,z in p]
            pts=mir([(.27,-.294,-1.195),(.68,-.587,-1.83),(.448,-.738,-1.855),(.612,-.742,-1.995),(.15,-.762,-2.68),(.205,-.744,-1.824)])
            panel('Slag',pts,.124,lapel,(navy,.012))
            line('Kantstickning',pts[:5],.022,seam)
            line('Framkant',mir([(.159,-.687,-2.561),(.18,-.687,-3.99)]),.034,seam)
            pocket=mir([(.442,-.67,-2.36),(.963,-.47,-2.248),(.925,-.487,-2.881),(.67,-.583,-2.989),(.44,-.67,-2.924)])
            panel('Bröstficka',pocket,.132,jean)
            line('Ficksöm',pocket,.019,seam,False,True)
            line('Lock',mir([(.433,-.688,-2.505),(.951,-.497,-2.408)]),.026,seam)
            ball('Tryckknapp',(s*.723,-.616,-2.386),(.052,.031,.053),brass,(navy,.008))
        ball('Pin • kant',(.415,-.745,-1.981),(.122,.047,.122),ink)
        ball('Pin • emalj',(.415,-.772,-1.972),(.106,.049,.106),pin)
        line('Pin • glans',[(.342,-.812,-1.942),(.371,-.816,-1.911),(.408,-.814,-1.905)],.008,glint,True)
eyeX,eyeY,eyeZ=.421,.825,.023
emma=actor('Emma',(-1.55,0,-.04))
face(True);hair_emma();glasses();clothes(True)
eyeX,eyeY,eyeZ=.322,.798,.025
ingrid=actor('Ingrid',(1.476,.16,.207))
face(False);hair_ingrid();clothes(False)
def pose(rig,b,keys):
    p=rig.pose.bones[b];p.rotation_mode='XYZ'
    for f,yaw,pitch,roll in keys:
        p.rotation_euler=(rad(pitch),rad(yaw),rad(-roll))
        p.keyframe_insert('rotation_euler',frame=f,group=b)
def track(rig,b,field,keys):
    p=rig.pose.bones[b]
    for f,xyz in keys:
        setattr(p,field,xyz)
        p.keyframe_insert(field,frame=f,group=b)
pose(emma,'Kropp',[(1,9,0,1),(14,10,0,1),(28,-5,-1,-1.7),(38,-4,0,-1.3),(48,-4,0,-1.3),(62,12,-2,2),(73,10,-1,1.3),(93,11,0,1.6),(115,9,0,1),(121,9,0,1)])
pose(ingrid,'Kropp',[(1,-8,0,0),(41,-8,-1,0),(56,-12,0,-2),(72,-11,0,-1.2),(87,-13,1,-1.8),(111,-8,0,0),(121,-8,0,0)])
pose(emma,'Huvud',[(1,10,3,-2),(12,10,3,-2),(15,13,5,-2.5),(24,-34,-2,-4),(29,-30,-4,-1),(39,-29,-3,-1),(44,-33,-2,-2),(48,-34,1,-1),(58,24,-4,5),(64,19,-7,3),(72,20,-7,3),(80,22,-9,5),(97,21,-8,4),(109,9,4,-3),(116,10,3,-2),(121,10,3,-2)])
pose(ingrid,'Huvud',[(1,-10,2,2),(28,-10,1,2),(36,-7,2,2),(46,-21,6,-3),(52,-18,5,-2),(68,-18,4,-2),(76,-25,0,-7),(81,-22,2,-5),(90,-21,2,-5),(98,-20,9,-3),(104,-17,3,-2),(116,-10,2,2),(121,-10,2,2)])
pose(emma,'Page',[(1,0,0,0),(16,0,0,0),(21,6,0,2),(27,-3,0,-3),(34,0,0,0),(48,0,0,0),(55,-6,0,-2),(62,2,0,3),(70,0,0,0),(104,1,0,-1),(114,0,0,0),(121,0,0,0)])
pose(ingrid,'Slinga',[(1,0,0,0),(37,0,0,0),(45,2,0,3),(52,0,0,-2),(61,0,0,0),(75,1,0,3),(83,0,0,-2),(92,0,0,0),(99,2,0,2),(107,0,0,-2),(118,0,0,0),(121,0,0,0)])
pose(ingrid,'Ringar',[(1,0,0,0),(36,0,0,0),(43,7,9,13),(49,0,-8,-9),(55,0,4,6),(62,0,-2,0),(68,0,0,0),(75,0,9,16),(82,0,-4,-5),(88,0,0,6),(93,0,0,3),(98,0,12,1),(104,0,-9,-9),(111,0,6,5),(118,0,0,0),(121,0,0,0)])
for rig,sg in [(emma,1),(ingrid,-1)]:
    em=rig==emma
    for s,side in zip([-1,1],['V','H']):
        pose(rig,'Axel.'+side,[(1,0,0,0),(25 if em else 42,0,-1,1.3*s),(47 if em else 60,0,0,0),(73 if em else 86,0,1,1.9*s),(109,0,0,0),(121,0,0,0)])
        # Local Y is up and local Z faces the lens. Pupils run parallel to their planes.
        looks=([(1,.57),(9,.57),(12,-1),(22,-1),(31,-.67),(39,-.67),(41,-.98),(46,-.98),(49,1),(59,.92),(68,.75),(94,.78),(100,.83),(106,.57),(121,.57)] if em else
               [(1,-.28),(27,-.28),(30,-.95),(45,-.91),(55,-.77),(68,-.78),(73,-.98),(92,-.92),(102,-.83),(111,-.28),(121,-.28)])
        d=(.138 if s<0 else .13) if em else (.063 if s<0 else .103)
        track(rig,'Pupill.'+side,'location',[(f,(d*v,0,-s*d*v*(.213 if em else .325))) for f,v in looks])
        blinks=[16,51,106] if em else [39,96]
        if em:act=[(1,0,0),(12,.01,0),(24,.026,0),(35,.012,0),(43,.027,.02),(59,.046,.017),(70,.031,.023),(81,.019,.012),(97,.018,.012),(114,0,0),(121,0,0)]
        else:act=[(1,0,0),(28,0,0),(32,.012,.02),(50,-.006,.013),(66,0,.013),(74,.026,.031),(87,.001,.018),(103,-.012,0),(116,0,0),(121,0,0)]
        def raised(f):
            for (a,y,h),(b,z,k) in zip(act,act[1:]):
                if a<=f<=b:return (y+h*s)+(z+k*s-y-h*s)*(f-a)/(b-a)
        poses=[]
        for f in sorted(set([f for f,_,_ in act]+[i+j for i in blinks for j in [-2,0,1,4]])):
            w=1 if any(f in [i,i+1] for i in blinks) else 0
            poses.append((f,(0,raised(f)*(1-w)-(.074 if em else .096)*w,0)))
        track(rig,'Öga.'+side,'location',poses)
        scales=[(1,(1,1,1))]
        for f in blinks:
            scales.extend([(f-2,(1,1,1)),(f,(1,.018,1)),(f+1,(1,.018,1)),(f+4,(1,1,1))])
        track(rig,'Pupill.'+side,'scale',scales)
        if not em:track(rig,'Vita.'+side,'scale',scales)
        pose(rig,'Öga.'+side,[(1,0,0,0),(30,0,0,0),(44,0,0,s*(2 if em else -4)),(62,0,0,s*2),(76,0,0,-s*(4 if em else 6)),(93,0,0,-s*3),(114,0,0,0),(121,0,0,0)])
for f,name in [(1,'Väntan'),(10,'Kön'),(29,'Ingrid ser'),(47,'Tillbaka'),(65,'Ögonkontakt'),(78,'Samförstånd'),(96,'Nick')]:
    sc.timeline_markers.new(name,frame=f)
def make_obj(name,data):
    o=bpy.data.objects.new(name,data)
    sc.collection.objects.link(o)
    return o
camera=make_obj('Dubbelkollen',bpy.data.cameras.new('Porträtt'))
camera.location=(0,-15,.103)
camera.rotation_euler.x=pi/2
camera.data.type='ORTHO';camera.data.ortho_scale=7.92
sc.camera=camera
def set_background():
    w=9.09;h=w*9/16
    data=bpy.data.meshes.new('Kakel')
    data.from_pydata([(-w/2,3,-h/2),(w/2,3,-h/2),(w/2,3,h/2),(-w/2,3,h/2)],[],[(0,1,2,3)])
    uv=data.uv_layers.new()
    for i,pt in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=pt
    mat=material('Pustervik • kö','503241')
    tex=node('TexImage',5)
    tex.image=bpy.data.images.load(str(TMP/'kuliss.png'));tex.image.pack()
    finish(mix(mix(tex.outputs[0],rgb('917080'),.65,7,'MULTIPLY'),rgb('281329'),.25,8))
    data.materials.append(mat)
    return make_obj('Pustervik',data)
bg=set_background()

def render(frame,path):
    sc.frame_set(frame)
    sc.render.filepath=str(path)
    bpy.ops.render.render(write_still=True)
sc.frame_set(83)
sc.render.filepath='//../../../renders/3d/film/'
sc.cycles.samples=6
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            v=area.spaces.active
            v.region_3d.view_perspective='CAMERA'
            v.region_3d.view_camera_zoom=10
            v.shading.color_type='OBJECT'
            v.shading.light='STUDIO'
            v.overlay.show_overlays=False
            v.shading.show_backface_culling=False
bpy.context.view_layer.objects.active=emma
emma.select_set(True)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(D/'Dubbelkollen.blend'),compress=True)
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if 'gpu' in args:
    pref=bpy.context.preferences.addons['cycles'].preferences
    pref.compute_device_type='METAL'
    for d in pref.get_devices_for_type('METAL'):d.use=(d.type=='METAL')
    sc.cycles.device='GPU'
if 'film' in args:
    (TMP/'film').mkdir(exist_ok=True)
    for f in range(1,121):
        target=TMP/'film'/f'{f:04d}.png'
        if 'resume' not in args or not target.exists():render(f,target)
if 'poster' in args:
    sc.cycles.samples=14
    render(84,D/'Blick.png')
    bg.hide_render=True
    sc.render.film_transparent=True
    sc.render.image_settings.color_mode='RGBA'
    render(84,TMP/'ink.png')
    for o in bpy.data.objects:
        for mod in o.modifiers:
            if mod.name=='Tusch':
                mod.show_render=False
                o.data.materials[0]=o.data.materials[1]
    render(84,TMP/'color.png')
    for mat in list(bpy.data.materials):
        if mat.node_tree is None or mat in [ink,cream,glint]:continue
        tree=mat.node_tree
        tree.nodes.clear()
        count={}
        g=node('NewGeometry',1)
        v=dot(g.outputs['Normal'],(-.62,-.54,.567),2)
        c=ramp(calc('ADD',calc('MULTIPLY',v,.5,3),.5,4),[(0,'463741'),(.48,'86717a'),(.79,'d5bba8'),(1,'ffe8c9')],5)
        finish(c)
    render(84,TMP/'clay.png')
