"""Add five more regions to the meshes found in the uploaded atlas page."""
import re, base64, json, numpy as np
from scipy import ndimage as ndi
from skimage import measure
import fast_simplification
from brainglobe_atlasapi import BrainGlobeAtlas
F='/root/.claude/uploads/429af437-6d83-5f78-a163-b43980ddbef4/99b8ba78-atlas.html'
lines=open(F).read().split('\n')
b=base64.b64decode(re.search(r"atob\('([^']+)'\)",lines[46]).group(1))
pos=0; meshes=[]
for i in range(5):
    n,m=np.frombuffer(b,np.uint32,2,pos); pos+=8
    v=np.frombuffer(b,np.float32,n*3,pos).reshape(-1,3).copy(); pos+=n*12
    f=np.frombuffer(b,np.uint16,m*3,pos).reshape(-1,3).copy(); pos+=m*6
    meshes.append((v,f))
ann=BrainGlobeAtlas("whs_sd_rat_39um").annotation
NEW=[('RSC',[427,430]),('OFC',[400,401,402,403,404]),('mPFC',[405,413]),('PoS',[109]),('ACC',[411,10])]
for name,ids in NEW:
    mask=np.isin(ann,ids)
    lab,k=ndi.label(mask); sizes=ndi.sum(mask,lab,range(1,k+1))
    keep=[i+1 for i,s in enumerate(sizes) if s>0.05*sizes.max()]
    mask=np.isin(lab,keep)
    idx=np.argwhere(mask); lo=np.maximum(idx.min(0)-8,0); hi=idx.max(0)+9
    sub=ndi.gaussian_filter(mask[lo[0]:hi[0],lo[1]:hi[1],lo[2]:hi[2]].astype(np.float32),1.6)
    v,f,_,_=measure.marching_cubes(sub,0.5)
    v2,f2=fast_simplification.simplify(v.astype(np.float32),f.astype(np.uint32),target_count=13500)
    v2=v2+lo
    print(name,int(mask.sum()),len(keep),'parts',v2.shape,f2.shape,v2.min(0).round(),v2.max(0).round())
    assert len(v2)<65536
    meshes.append((v2.astype(np.float32),f2.astype(np.uint16)))
out=b''
for v,f in meshes:
    out+=np.array([len(v),len(f)],np.uint32).tobytes()+v.tobytes()+f.tobytes()
    if len(out)%4: out+=b'\0'*(4-len(out)%4)   # keep float data aligned
open('atlas_data.js','w').write('window.ATLAS_DATA="'+base64.b64encode(out).decode()+'";\n')
three='\n'.join(lines[11:37])   # licence text + library, as in the uploaded page
i=three.index('/*The MIT License'); open('three.min.js','w').write(three[i:]+'\n')
print(len(out))
