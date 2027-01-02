import bpy,numpy as np,json,sys,os,math
sys.path.insert(0,'/tmp/claude-0/s/937815556084/scratchpad/v4')
O='/tmp/claude-0/s/937815556084/scratchpad/ld/out/';W='/tmp/claude-0/s/937815556084/scratchpad/ld/site/a/'
src=open('build.py').read();i=src.index("FM={");j=src.index("MT={}");exec(src[i:j])
bpy.ops.wm.open_mainfile(filepath=O+'casa.blend');D=bpy.data
R=5.0;blob=bytearray();H={'R':R,'m':[]}
enc=lambda a:np.clip((np.clip(a,0,R)/R)**(1/2.2)*255+.5,0,255).astype('u1')
srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,1)**(1/2.4)-.055)
def put(a):
    while len(blob)%4:blob.append(0)
    o=len(blob);blob.extend(a.tobytes());return o
def ax(a):return np.stack([a[:,0],a[:,2],-a[:,1]],1)
def fl(names):
    c=np.array([[*FM[n][0]] for n in names]);mr=np.array([[FM[n][2],FM[n][1],FM[n][3]/4,0] for n in names]);return np.c_[srgb(c),np.ones(len(c))],mr
def emit(info,P,N,cols,IDX):
    # dedup
    n=len(P);P=ax(P).astype('f4');N=ax(N);Nq=np.c_[np.clip(np.round(N*127),-127,127),np.zeros(n)].astype('i1')
    rows=np.concatenate([np.round(P*2000).astype('i4').view('u1').reshape(n,-1),Nq.view('u1').reshape(n,-1)]+[c[1].reshape(n,-1).view('u1').reshape(n,-1) for c in cols],1);rows=np.ascontiguousarray(rows)
    _,ix,inv=np.unique(rows.view(np.dtype((np.void,rows.shape[1]))).ravel(),return_index=True,return_inverse=True);inv=inv.ravel()
    idx=inv[IDX].astype('u4');order=np.full(len(ix),-1,'i8');seen,first=np.unique(idx,return_index=True);o2=np.argsort(first);order[seen[o2]]=np.arange(len(seen));idx=order[idx].astype('u2' if len(ix)<65536 else 'u4');rx=np.empty(len(seen),'i8');rx[order[seen]]=ix[seen]
    info['n']=len(rx);info['i']=[put(idx),len(idx),2 if idx.dtype.itemsize==2 else 4];info['p']=put(P[rx]);info['N']=put(Nq[rx]);info['a']={}
    for k,c,sz,ty in cols:info['a'][k]=[put(np.ascontiguousarray(c[rx])),sz,ty]
    info['lo']=[round(float(v),2) for v in P.min(0)];info['hi']=[round(float(v),2) for v in P.max(0)];H['m'].append(info);print(info['g'],info.get('s'),info.get('tex'),len(rx),len(idx)//3)
def geo(o):
    me=o.data;me.calc_loop_triangles();t=np.zeros(len(me.loop_triangles)*3,'i4');me.loop_triangles.foreach_get('loops',t);tm=np.zeros(len(me.loop_triangles),'i4');me.loop_triangles.foreach_get('material_index',tm)
    v=np.zeros(len(me.vertices)*3,'f');me.vertices.foreach_get('co',v);v=v.reshape(-1,3);li=np.zeros(len(me.loops),'i4');me.loops.foreach_get('vertex_index',li)
    n=np.zeros(len(me.loops)*3,'f');me.corner_normals.foreach_get('vector',n)
    lm=np.zeros(len(me.loops),'i4')
    for p in me.polygons:lm[p.loop_start:p.loop_start+p.loop_total]=p.material_index
    return me,t.reshape(-1,3),tm,v[li],n.reshape(-1,3),lm
def uvs(me,n):
    a=np.zeros(len(me.loops)*2,'f');me.uv_layers[n].data.foreach_get('uv',a);return a.reshape(-1,2)
SOFT={'white','boucle','sand','navy','rug','linen'}
def liscia(P,T,soft,lm,L,tex):  # luce morbida sui tessuti: media per punto e poi tra vicini
    if tex or not any(soft):return L
    m=np.array(soft)[lm];key=np.round(P*1000).astype('i4');_,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();n=inv.max()+1
    w=np.bincount(inv[m],minlength=n).astype('f8');q=np.stack([np.bincount(inv[m],L[m,c],n) for c in range(3)],1)/np.maximum(w,1)[:,None]
    t=inv[T[m[T].all(1)]];e=np.r_[t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]];e=np.r_[e,e[:,::-1]];d=np.maximum(np.bincount(e[:,0],minlength=n),1)[:,None]
    for _ in range(6):q=.35*q+.65*np.stack([np.bincount(e[:,0],q[e[:,1],c],n) for c in range(3)],1)/d
    L=L.copy();ok=m&(np.bincount(e[:,0],minlength=n)[inv]>0);L[ok]=q[inv[ok]];return L
for g in 'LKBE':
    o=D.objects['ar_'+g];me,T,tm,P,N,lm=geo(o);U=uvs(me,'UVMap');M=uvs(me,'LM');M[:,1]=1-M[:,1];Mq=np.clip(np.round(M*65535),0,65535).astype('u2');nm=[m.name for m in me.materials]
    for k,s in enumerate(nm):
        if s.startswith('T_'):emit({'g':g,'s':s[2:],'k':'t'},P,N,[('uv',U.astype('f4'),2,'f'),('lm',Mq,2,'H')],T[tm==k].ravel())
    fk=[k for k,s in enumerate(nm) if s.startswith('F_')];C,MR=fl([nm[k][2:] if k in fk else 'black' for k in range(len(nm))]);C=(C*255+.5).astype('u1');MR=(MR*255+.5).astype('u1')
    emit({'g':g,'k':'f'},P,N,[('lm',Mq,2,'H'),('col',C[lm],4,'B'),('mr',MR[lm],4,'B')],T[np.isin(tm,fk)].ravel())
for o in D.objects:
    if not o.name.startswith('fu_'):continue
    _,g,tex=o.name.split('_',2);me,T,tm,P,N,lm=geo(o);nm=[m.name for m in me.materials];L_=enc(liscia(P,T,[n[2:] in SOFT for n in nm],lm,np.load(O+o.name+'.npy'),tex));L_=np.c_[L_,np.full(len(L_),255,'u1')]
    if tex:
        U=uvs(me,'UVMap').copy();U[:,1]=1-U[:,1];emit({'g':g,'k':'x','tex':tex},P,N,[('uv',U.astype('f4'),2,'f'),('li',L_,4,'B')],T.ravel())
    else:
        C,MR=fl([s[2:] for s in nm]);C=(C*255+.5).astype('u1');MR=(MR*255+.5).astype('u1');emit({'g':g,'k':'v'},P,N,[('li',L_,4,'B'),('col',C[lm],4,'B'),('mr',MR[lm],4,'B')],T.ravel())
E_=json.load(open(O+'edges.json'));E_=np.array(E_,'f4').reshape(-1,3);E_=ax(E_).astype('f4');H['e']=[put(E_),len(E_)]
import base64;json.dump({'b64':base64.b64encode(bytes(blob)).decode()},open(W+'villa.json','w'));json.dump(H,open(W+'casa.json','w'),separators=(',',':'));print(len(blob)/1e6,'MB')
