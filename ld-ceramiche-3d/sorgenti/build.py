# LD Ceramiche – casa sospesa: geometria, luci, bake (Blender). uso: python build.py [preview]
import sys,os;sys.path.insert(0,'/tmp/claude-0/s/937815556084/scratchpad/v4')
import lib as L
from lib import *
import bmesh
OUT=R+'/ld/out';os.makedirs(OUT,exist_ok=True)
# ---- finiture piatte: colore lineare, ruvidità, metallo, emissione
FM={'plaster':((.80,.76,.70),.85,0,0),'ceil':((.86,.84,.80),.9,0,0),'frame':((.10,.085,.07),.35,1,0),'gold':((.78,.54,.24),.25,1,0),'bronze':((.34,.21,.11),.35,1,0),'slabedge':((.62,.59,.54),.7,0,0),
 'ink':((.018,.023,.045),.5,0,0),'boucle':((.74,.69,.61),.95,0,0),'sand':((.50,.39,.27),.95,0,0),'navy':((.035,.05,.11),.9,0,0),'rug':((.62,.56,.48),.98,0,0),'walnut':((.165,.103,.064),.45,0,0),'white':((.86,.85,.82),.25,0,0),'linen':((.70,.65,.57),.95,0,0),
 'led':((1,.80,.52),1,0,3.2),'lamp':((1,.84,.62),1,0,2.4),'black':((.02,.02,.022),.3,0,0),'under':((.05,.055,.08),.8,0,0),'mirror':((.9,.9,.92),.03,1,0),'green':((.10,.18,.05),.7,0,0)}
MT={}
for k,(c,r,m,e) in FM.items():MT[k]=flat('F_'+k,c,r,m,em=c if e else None,es=e*2.2 if e else 0)
SURF={'pick':'av0.png','deck':'vmiele.png','brown':'gr2.png','gold':'onixgold.png','smer':'smeraldo.png','blue':'darkblue.png'}
for k,f in SURF.items():MT['T_'+k]=tilemat('T_'+k,f,.12,0)
A={g:[] for g in 'LKBE'};EDG=[];F=[]   # quads d'architettura, spigoli per il disegno, arredi
def Q(g,O,U,V,w,h,s,m0=(0,0),lod=1):A[g].append((Vector(O),Vector(U),Vector(V),w,h,s,m0,lod))
def B(g,x0,x1,y0,y1,z0,z1,s,f={},skip='',edge=True,lod=1):
    fs={'x0':((x0,y1,z0),(0,-1,0),(0,0,1),y1-y0,z1-z0,(y0,z0)),'x1':((x1,y0,z0),(0,1,0),(0,0,1),y1-y0,z1-z0,(y0,z0)),'y0':((x0,y0,z0),(1,0,0),(0,0,1),x1-x0,z1-z0,(x0,z0)),'y1':((x1,y1,z0),(-1,0,0),(0,0,1),x1-x0,z1-z0,(x0,z0)),'z1':((x0,y0,z1),(1,0,0),(0,1,0),x1-x0,y1-y0,(x0,y0)),'z0':((x0,y1,z0),(1,0,0),(0,-1,0),x1-x0,y1-y0,(x0,y0))}
    for k,(O,U,V,w,h,m0) in fs.items():
        if k in skip.split():continue
        Q(f.get(k+'g',g),O,U,V,w,h,f.get(k,s),m0,lod)
    if edge:
        P=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]
        for a,b in((0,1),(2,3),(4,5),(6,7),(0,2),(1,3),(4,6),(5,7),(0,4),(1,5),(2,6),(3,7)):EDG.append((P[a],P[b]))
H=3.3
# pavimenti (quota 0)
Q('L',(0,0,0),(1,0,0),(0,1,0),9.1,8,'T_pick',(0,0),1.3);Q('K',(9.1,0,0),(1,0,0),(0,1,0),6,8,'T_brown',(9.1,0),1.3);Q('B',(15.1,0,0),(1,0,0),(0,1,0),5.4,8,'T_gold',(15.1,0),1.3)
Q('E',(-6,-1.5,0),(1,0,0),(0,1,0),6,11,'T_deck',(-6,-1.5));Q('E',(0,-1.5,0),(1,0,0),(0,1,0),20.5,1.5,'T_deck',(0,-1.5))
Q('E',(20.5,-1.5,0),(1,0,0),(0,1,0),9.5,4.7,'T_deck',(20.5,-1.5));Q('E',(20.5,3.2,0),(1,0,0),(0,1,0),2.4,6.3,'T_deck',(20.5,3.2))
# vasca della terrazza (acqua a -.08): bordo e fondo
B('E',22.9,30,3.2,9.5,-.9,-.85,'T_blue',skip='z0 x0 x1 y0 y1',edge=False,lod=.5)
Q('E',(22.9,3.2,-.9),(0,1,0),(0,0,1),6.3,.9,'T_blue',(3.2,-.9),.6);Q('E',(30,3.2,-.9),(-1,0,0),(0,0,1),7.1,.9,'T_blue',(22.9,-.9),.6)
# bordo della piattaforma
B('E',-6,30,-1.5,9.5,-1.05,0,'slabedge',{'z0':'under'},skip='z1',lod=.4)
# soffitto e tetto (sporto)
for g,x0,x1 in(('L',0,9.1),('K',9.1,15.1),('B',15.1,20.5)):Q(g,(x0,8,H),(1,0,0),(0,-1,0),x1-x0,8,'ceil',(x0,0),.8)
Q('E',(-2.4,8.6,H),(1,0,0),(0,-1,0),2.4,9.8,'ceil',(0,0),.6);Q('E',(20.5,8.6,H),(1,0,0),(0,-1,0),3.4,9.8,'ceil',(0,0),.8);Q('E',(0,0,H),(1,0,0),(0,-1,0),20.5,1.2,'ceil',(0,0),.6)
B('E',-2.4,23.9,-1.2,8.6,H,H+.42,'plaster',skip='z0',lod=.35)
# parete nord
Q('L',(0,8,0),(1,0,0),(0,0,1),9,H,'plaster',(0,0));Q('K',(9.2,8,0),(1,0,0),(0,0,1),5.8,H,'T_smer',(9.1,0));Q('B',(15.2,8,0),(1,0,0),(0,0,1),5.3,H,'T_blue',(15.1,0))
B('E',-.2,20.7,8,8.25,0,H,'plaster',skip='y0 z0 z1',lod=.4)
# parete ovest con portale (apertura y 2.2-5.0, h 2.9)
def wallx(x,t,g0,g1,ya,yb,zt,s0='plaster',s1='plaster',y0=0,y1=8):
    for a,b,c,d in((y0,ya,0,H),(yb,y1,0,H),(ya,yb,zt,H)):
        Q(g0,(x,b,c),(0,-1,0),(0,0,1),b-a,d-c,s0,(a,c));Q(g1,(x+t,a,c),(0,1,0),(0,0,1),b-a,d-c,s1,(a,c))
        P=[(X,Y,Z) for X in(x,x+t) for Y in(a,b) for Z in(c,d)]
        for i,j in((0,1),(2,3),(4,5),(6,7),(0,2),(1,3),(4,6),(5,7),(0,4),(1,5),(2,6),(3,7)):EDG.append((P[i],P[j]))
    # imbotte in bronzo
    for a,b in((ya-.0,ya+.05),(yb-.05,yb)):B(g1,x-.04,x+t+.04,a,b,0,zt,'bronze',skip='z0',edge=False,lod=.5)
    B(g1,x-.04,x+t+.04,ya,yb,zt-.05,zt,'bronze',edge=False,lod=.5)
wallx(-.2,.2,'E','L',2.2,5.0,2.9);wallx(9,.2,'L','K',1.9,4.5,2.8);wallx(15,.2,'K','B',1.9,4.3,2.8);wallx(20.5,.2,'B','E',1.7,4.1,2.8)
# parete rivestita del salone, staccata dal muro con luce radente
B('L',2.0,7.4,7.78,7.94,.0,2.85,'T_brown',skip='y1 z0',lod=1)
B('L',2.0,7.4,7.86,7.92,2.86,2.88,'led',edge=False,lod=.3)
B('L',2.5,6.9,7.36,7.78,.32,.62,'walnut',{'z1':'black'},skip='y1');B('L',2.55,6.85,7.42,7.74,.295,.315,'led',edge=False,lod=.3)
# nicchia camino lineare
B('L',3.3,6.1,7.765,7.785,.98,1.36,'black',skip='y1',edge=False)
# vetrate sud: montanti
for a,b,g in((0,9,'L'),(9.2,15,'K')):
    n=3 if g=='L' else 2
    for i in range(n+1):
        x=a+(b-a)*i/n;B(g,x-.03,x+.03,-.05,.03,0,H,'frame',skip='z0 z1',lod=.4)
    B(g,a,b,-.05,.03,0,.04,'frame',skip='z0',edge=False,lod=.4);B(g,a,b,-.05,.03,H-.05,H,'frame',skip='z1',edge=False,lod=.4)
# bagno: sud pieno
Q('B',(20.5,0,0),(-1,0,0),(0,0,1),5.3,H,'plaster',(0,0),.8);B('E',15.1,20.7,-.25,0,0,H,'plaster',skip='y1 z0 z1',lod=.4)
# gole luminose a soffitto
for g,x0,x1 in(('L',.5,8.5),('K',9.7,14.5),('B',15.7,20)):
    for y in(1.0,7.0):B(g,x0,x1,y-.02,y+.02,H-.012,H-.001,'led',edge=False,skip='z1',lod=.2)
B('E',21.0,23.3,-.6,-.56,H-.012,H-.001,'led',edge=False,skip='z1',lod=.2);B('E',-2.0,-.4,-.6,-.56,H-.012,H-.001,'led',edge=False,skip='z1',lod=.2)
# luce sotto il bordo della piattaforma
B('E',-6.03,30.03,-1.53,-1.5,-.16,-.12,'led',edge=False,lod=.2);B('E',-6.03,-6,-1.5,9.5,-.16,-.12,'led',edge=False,lod=.2)
# cucina: isola, colonne, pensile, piano
B('K',10.3,13.9,4.9,5.95,0,.93,'T_gold',skip='z0',lod=1.3);B('K',10.5,13.7,5.0,5.85,.03,.05,'led',edge=False,lod=.1)
B('K',9.2,15,7.35,8,0,.9,'walnut',{'z1':'T_gold'},skip='z0 y1');B('K',9.2,15,7.62,8,1.62,2.5,'walnut',skip='y1');B('K',9.4,14.8,7.66,7.70,1.60,1.615,'led',edge=False,lod=.2)
for i in range(1,8):x=9.2+i*.725;B('K',x-.003,x+.003,7.343,7.352,.05,.88,'black',skip='y1',edge=False,lod=.1);B('K',x-.003,x+.003,7.613,7.622,1.63,2.49,'black',skip='y1',edge=False,lod=.1)
B('K',11.55,12.65,5.1,5.6,.931,.936,'black',skip='z0',edge=False)
# bagno: mobile, specchio, doccia
B('B',15.45,17.25,7.45,8,.42,.86,'walnut',{'z1':'T_gold'},skip='y1');B('B',15.5,17.2,7.5,7.9,.40,.418,'led',edge=False,lod=.2)
B('B',18.75,20.5,6.5,8,.0,.012,'T_brown',skip='z0',lod=1);B('B',20.44,20.5,6.55,7.95,0,H,'T_brown',skip='x1 z0 z1')
def T(o,g='L',n=None,tex=None):
    F.append((o,g,n,tex));return o
def furn(g,obs,name,loc,rot=0,n=None):
    e=par(obs,name,loc,rot)
    for o in obs:T(o,g,n)
b=MT
# ---- salone: divano basso, poltrone, tavolino, tappeto
def sofa2(Lx,g,loc,rot,m,acc):
    o=[box(-Lx/2,Lx/2,-.52,.52,.06,.16,b['walnut'],.01)];w=Lx/3
    for i in range(3):o.append(cushbox(-Lx/2+i*w+.008,-Lx/2+(i+1)*w-.008,-.54,.28,.16,.43,b[m],.012,.07,i))
    for i in range(3):o.append(cushbox(-Lx/2+i*w+.02,-Lx/2+(i+1)*w-.02,.22,.54,.36,.80,b[m],.014,.10,i+4))
    o.append(cushbox(Lx/2-.02,Lx/2+.24,-.54,.54,.10,.58,b[m],.01,.09,9))
    for k,(px,mm) in enumerate(((-Lx/2+.35,acc),(Lx/2-.35,'navy'))):
        pillow(px,.10,.66,-.30,0,.12*(1-2*k),b[mm],.48);o.append(bpy.context.object)
    furn(g,o,'sofa',loc,rot,1900)
sofa2(3.3,'L',(4.9,3.65,0),math.pi,'boucle','sand') if 0 else sofa2(3.3,'L',(4.7,5.05,0),math.pi+0,'boucle','sand')
furn('L',[cushbox(-1.0,1.0,-.45,.45,.14,.42,b['boucle'],.012,.08,3),box(-.96,.96,-.41,.41,.05,.14,b['walnut'])],'chaise',(1.75,5.9,0),math.pi/2,1900)
T(cushbox(2.2,7.3,5.0,7.15,.004,.020,b['rug'],0,.004),'L',900)
def lounge(g,loc,rot,m):
    P=[];n=26
    v=[];f=[];o=[]
    for i in range(n+1):
        a=math.radians(-20+220*i/n);h=.60+.12*math.sin(math.pi*i/n)
        for (r,z) in((.42,.17),(.445,h),(.36,h+.012),(.31,.40)):v.append((r*math.cos(a),r*math.sin(a),z))
        if i<n:
            k=4*i
            for q in range(3):f.append((k+q,k+4+q,k+5+q,k+1+q))
    f+=[(0,1,2,3),(4*n+3,4*n+2,4*n+1,4*n)];s=mesh('sh',v,f,b[m]);soften(s,1);o.append(s)
    c=cyl(0,-.03,.17,.44,.335,b[m],.06,32);o.append(c);o.append(cyl(0,0,.0,.16,.03,b['gold'],0,12));o.append(cyl(0,0,0,.014,.27,b['gold'],0,40))
    furn(g,o,'lounge',loc,rot,1700)
lounge('L',(7.75,5.7,0),math.radians(-105),'sand')
# tavolini: due cilindri in lastra + metallo
for x,y,r,h in((4.35,6.35,.52,.30),(5.15,6.05,.34,.40)):
    T(cyl(x,y,h-.035,h,r,b['white'],.008,56),'L');T(cyl(x,y,.0,h-.035,r*.55,b['bronze'],0,40),'L')
# ---- cucina: sgabelli, pendenti, rubinetto, lavello
for x in(10.95,12.1,13.25):
    o=[cyl(0,0,.62,.70,.20,b['sand'],.03,32),cyl(0,0,.02,.62,.018,b['gold'],0,12),cyl(0,0,0,.02,.19,b['gold'],.004,32)];tb=[]
    v=[];f=[]
    for i in range(15):
        a=math.radians(200+140*i/14)
        for (r,z) in((.20,.70),(.215,.93),(.19,.935),(.178,.70)):v.append((r*math.cos(a),r*math.sin(a),z))
        if i<14:
            k=4*i
            for q in range(3):f.append((k+q,k+4+q,k+5+q,k+1+q))
    s=mesh('bk',v,f,b['sand']);soften(s,1);o.append(s);furn('K',o,'stool',(x,4.52,0),0,900)
    T(cyl(x,5.42,1.95,H,.004,b['gold'],0,8),'K');T(lathe([(0,.30),(.03,.30),(.05,.24),(.11,.05),(.125,0),(.118,0),(.10,.05),(.04,.22),(0,.24)],x,5.42,1.68,b['gold'],40),'K');T(ball(x,5.42,1.72,.055,b['lamp']),'K')
def tap(g,x,y,z,h,r,m,d=(0,-1),k=.012):
    P=[(x,y,z),(x,y,z+h*.6)]+[(x+d[0]*r*(1-math.cos(t)),y+d[1]*r*(1-math.cos(t)),z+h*.6+(h*.4)*math.sin(t)) for t in [math.pi*i/14 for i in range(1,15)]]
    P.append((P[-1][0],P[-1][1],P[-1][2]-.04));o=tube(P,k,b[m],6);bpy.context.view_layer.objects.active=o;return T(o,g,700)
tap('K',12.1,7.80,.9,.36,.11,'gold');tap('B',16.35,7.86,.86,.30,.09,'gold')
# ---- bagno: vasca, colonna vasca, lavabi, specchio tondo, soffione, vetro doccia (vetro a parte)
o=freetub(17.6,5.75,0,b['white'],0);T(o,'B',5200)
tap('B',17.6,6.45,0,1.02,.13,'bronze',(0,-1),.016);T(cyl(17.6,6.45,0,.012,.07,b['bronze'],0,32),'B')
for x in(15.95,):pass
T(lathe([(0,0),(.12,0),(.19,.10),(.205,.135),(.195,.135),(.17,.10),(.10,.025),(0,.02)],16.35,7.70,.86,b['white'],56),'B')
T(cyl(16.35,0,0,.03,.50,b['mirror'],0,72),'B');F[-1][0].rotation_euler=(math.pi/2,0,0);F[-1][0].location=(16.35,7.96,1.72)
T(L.lathe([(.505,0),(.535,0),(.535,.02),(.505,.02)],0,0,0,b['led'],72),'B');F[-1][0].rotation_euler=(math.pi/2,0,0);F[-1][0].location=(16.35,7.985,1.72)
T(cyl(19.7,7.2,2.55,2.57,.16,b['bronze'],0,48),'B');T(cyl(19.7,7.2,2.57,H,.012,b['bronze'],0,10),'B');T(cyl(20.40,7.2,1.08,1.30,.05,b['bronze'],.006,24),'B')
# sgabello con telo
furn('B',[cyl(0,0,0,.44,.17,b['walnut'],.02,40),cushbox(-.13,.13,-.10,.10,.44,.50,b['linen'],.004,.02)],'st',(18.95,5.1,0),.3,900)
# ---- terrazza: due lettini
for y in(-.15,1.55)[:1]+(9.9,)[:0]:pass
for x,y in((25.0,.2),(27.2,.2)):
    furn('E',[box(-.36,.36,-1,1,.18,.24,b['walnut'],.01),cushbox(-.35,.35,-1.0,.35,.24,.36,b['linen'],.008,.05),*( [cushbox(-.35,.35,0,.78,0,.12,b['linen'],.008,.05)] ),box(-.30,-.26,-.9,.9,0,.18,b['walnut']),box(.26,.30,-.9,.9,0,.18,b['walnut'])],'lett',(x,y,0),math.radians(-12)+math.pi,900)
    q=F[-3][0];q.location=(0,.36,.25);q.rotation_euler=(.62,0,0)
# modelli Polyhaven (CC0)
def pm(a,loc,g,rot=0,h=None,n=4000,k=None):
    if a not in info:load(a)
    b4=set(D.objects);put(a,loc,rot,h,k)
    for q in [o for o in D.objects if o not in b4 and o.type=='MESH']:T(q,g,n,a)
def pianta(v,loc,g,rot,h,nb,nl,hh=.42,rr=.24):
    if 'pachira_aquatica_01' not in info:load('pachira_aquatica_01')
    N={o.name:o for o in D.objects if o.type=='MESH'}
    bpy.context.view_layer.update();P=[N['pachira_aquatica_01_leaves_'+v].matrix_world@Vector(c) for c in N['pachira_aquatica_01_leaves_'+v].bound_box];top=max(p.z for p in P)+90
    k=(h-hh+.05)/top;bk=N['pachira_aquatica_01_bark_'+v];ox=bk.matrix_world.translation.x;oy=bk.matrix_world.translation.y
    for q,n in(('bark',nb),('leaves',nl)):
        o=N[f'pachira_aquatica_01_{q}_{v}'];c=o.copy();link(c);c.parent=None;c.matrix_world=Matrix.Translation((loc[0],loc[1],hh-.05))@Matrix.Rotation(rot,4,'Z')@Matrix.Scale(k,4)@Matrix.Translation((-ox,-oy,90))@o.matrix_world;c.name='pi_'+q;T(c,g,n,q)
    T(lathe([(0,0),(rr*.78,0),(rr*.84,.015),(rr,hh-.01),(rr*.985,hh),(rr*.93,hh),(rr*.90,hh-.05),(0,hh-.05)],loc[0],loc[1],0,b['ink'],56),g)
pianta('a',(.80,7.1,0),'L',.4,2.45,2600,7600);pianta('c',(19.95,.72,0),'B',2,1.9,1400,7000,.40,.21);pianta('a',(-.85,6.6,0),'E',1,2.3,1800,6000);pianta('b',(9.75,.7,0),'K',1.2,1.5,584,4400,.36,.19)
pm('ceramic_vase_02',(4.2,6.42,.30),'L',0,.27,2200);pm('ceramic_vase_01',(6.4,7.56,.62),'L',0,.34,2200);pm('wooden_bowl_01',(11.0,5.45,.93),'K',0,.10,1800)
pm('ceramic_vase_02',(9.6,7.7,.9),'K',1,.32,2200);pm('ceramic_vase_01',(16.95,7.72,.86),'B',1,.22,2000)
for o in list(D.objects):
    if o.name in info or (o.type=='EMPTY' and o.name in ('pachira_aquatica_01','ceramic_vase_02','ceramic_vase_01','wooden_bowl_01')):
        for c in o.children_recursive:c.hide_render=True
# ---- fusione arredi per gruppo: applica, semplifica, unisce
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
FU={}
for o,g,n,tex in F:
    ev=o.evaluated_get(dg);me=D.meshes.new_from_object(ev,preserve_all_data_layers=True,depsgraph=dg);me.transform(o.matrix_world)
    if o.matrix_world.determinant()<0:me.flip_normals()
    c=link(D.objects.new('X',me));c.data.materials.clear()
    for s in o.material_slots:c.data.materials.append(s.material)
    me.calc_loop_triangles();t=len(me.loop_triangles)
    if n and t>n:
        m=c.modifiers.new('d','DECIMATE');m.ratio=n/t;bpy.context.view_layer.update();e2=c.evaluated_get(bpy.context.evaluated_depsgraph_get());m2=D.meshes.new_from_object(e2,preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get());c.modifiers.clear();c.data=m2
    FU.setdefault((g,tex or ''),[]).append(c);o.hide_render=True;o.hide_set(True)
JO={}
for k,ob in FU.items():
    for o in ob:
        if not o.data.uv_layers:o.data.uv_layers.new(name='UVMap')
        else:o.data.uv_layers[0].name='UVMap'
    bpy.ops.object.select_all(action='DESELECT')
    for o in ob:o.select_set(True)
    bpy.context.view_layer.objects.active=ob[0]
    if len(ob)>1:bpy.ops.object.join()
    o=bpy.context.object;o.name='fu_%s_%s'%k;JO[k]=o;o.data.calc_loop_triangles();print(o.name,len(o.data.loop_triangles),flush=True)
# ---- architettura: atlante delle luci (scaffali)
SZ={'L':2048,'K':2048,'B':2048,'E':2048}
AR={}
for g,qs in A.items():
    lo,hi=5,400;N=SZ[g]
    def pack(d):
        it=sorted(range(len(qs)),key=lambda i:-min(qs[i][3],qs[i][4])*qs[i][7]);x=y=sh=0;pos={}
        for i in it:
            w,h=qs[i][3]*d*qs[i][7],qs[i][4]*d*qs[i][7];r=h>w
            if r:w,h=h,w
            w=max(2,math.ceil(w))+6;h=max(2,math.ceil(h))+6
            if w>N:return None
            if x+w>N:x=0;y+=sh;sh=0
            if y+h>N:return None
            pos[i]=(x+3,y+3,w-6,h-6,r);x+=w;sh=max(sh,h)
        return pos
    for _ in range(26):
        m=(lo+hi)/2
        if pack(m):lo=m
        else:hi=m
    pos=pack(lo);print(g,len(qs),'px/m',round(lo),flush=True)
    v=[];f=[];uv=[];lm=[];mi=[];ms=[]
    for i,(O,U,V,w,h,s,m0,_) in enumerate(qs):
        k=len(v);v+=[O,O+U*w,O+U*w+V*h,O+V*h];f.append((k,k+1,k+2,k+3))
        sg=1 if (U.x+U.y+U.z)>0 else -1
        a0=m0[0] if sg>0 else m0[0]+w
        m=[(a0,m0[1]),(a0+sg*w,m0[1]),(a0+sg*w,m0[1]+h),(a0,m0[1]+h)];uv+=[(a/.6,c/1.2) for a,c in m]
        x,y,W,Hh,r=pos[i];e=.5;c=[(x+e,y+e),(x+W-e,y+e),(x+W-e,y+Hh-e),(x+e,y+Hh-e)]
        if r:c=[(x+W-e,y+e),(x+W-e,y+Hh-e),(x+e,y+Hh-e),(x+e,y+e)]
        lm+=[(a/N,b_/N) for a,b_ in c]
        if s not in ms:ms.append(s)
        mi.append(ms.index(s))
    me=D.meshes.new('ar'+g);me.from_pydata(v,[],f);l=me.uv_layers.new(name='UVMap');l.data.foreach_set('uv',np.array(uv,'f').ravel());l=me.uv_layers.new(name='LM');l.data.foreach_set('uv',np.array(lm,'f').ravel())
    for s in ms:me.materials.append(MT[s])
    me.polygons.foreach_set('material_index',mi);AR[g]=link(D.objects.new('ar_'+g,me))
# ---- luci
area(4.5,4,3.22,8,.25,60);area(4.5,1.0,3.24,8,.10,50);area(4.5,7.0,3.24,8,.10,55);area(4.7,7.83,2.9,5.2,.06,26,rot=(0,0,0))
area(12.1,1.0,3.24,4.8,.10,34);area(12.1,7.0,3.24,4.8,.10,34);area(12.1,7.68,1.59,5.2,.04,16);area(12.1,3.6,3.24,4,.2,34)
area(17.9,1.0,3.24,4.4,.10,34);area(17.9,7.0,3.24,4.4,.10,40);area(17.8,4,3.24,3,.2,36)
for x in(10.95,12.1,13.25):spot(x,5.42,1.70,26,x,5.42,0,95,bl=.8,r=.06)
for x in(2.6,3.65,4.7,5.75,6.8):spot(x,7.25,3.25,34,x,7.80,0,52,bl=.7,r=.03)
for x in(15.7,16.8,17.9,19.0,20.0):spot(x,7.35,3.25,30,x,7.98,0,52,bl=.7,r=.03)
for x in(9.8,11.2,12.6,14.2):spot(x,7.1,3.25,16,x,7.9,0,60,bl=.7,r=.03)
spot(17.6,5.75,3.25,55,17.6,5.75,0,40,bl=.5);area(22,3,3.25,2.4,4,55);area(-1.3,3.5,3.25,1.8,6,50);area(4.7,7.55,.29,4.2,.3,7)
sun(0,0,0,(1,1,1)) if 0 else None
l=D.lights.new('sun','SUN');l.energy=4.2;l.angle=math.radians(1.6);l.color=(1,.86,.68);so=link(D.objects.new('sun',l));so.rotation_euler=Vector((-.42,-.78,.50)).normalized().to_track_quat('Z','Y').to_euler()
w=D.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground');bg.inputs[0].default_value=(.23,.30,.52,1);bg.inputs[1].default_value=.55
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.max_bounces=8;S.cycles.diffuse_bounces=6;S.cycles.sample_clamp_indirect=6
bpy.ops.wm.save_as_mainfile(filepath=OUT+'/casa.blend',compress=False)
import json;json.dump([[list(a),list(c)] for a,c in EDG],open(OUT+'/edges.json','w'))
if 'preview' in sys.argv:
    cam=D.cameras.new('c');co=link(D.objects.new('c',cam));S.camera=co;cam.lens=20;S.cycles.samples=24;S.cycles.use_denoising=True;S.render.resolution_x=640;S.render.resolution_y=400;S.view_settings.view_transform='AgX'
    for i,(p,t) in enumerate((((.6,1.2,1.6),(5.5,7,1)),((9.6,1.2,1.6),(12.6,7,1.1)),((15.5,1.3,1.6),(18,7.5,1)),((-14,-16,7),(10,3,1)),((21,-1,1.6),(27,6,.4)),((8.6,1,1.6),(2,6.5,.8)))):
        co.location=p;co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();S.render.filepath=f'{OUT}/p{i}.png';bpy.ops.render.render(write_still=True)
