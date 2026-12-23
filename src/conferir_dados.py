import h5py, numpy as np, cv2, glob, json, imageio
from cena import RAIZ
D=RAIZ/"dados/fase2"
for p in sorted(D.glob("?.json")):
    i=p.stem; j=json.loads(p.read_text()); z=np.load(D/f"{i}.npz"); V=np.load(D/f"{i}_img.npy",mmap_mode="r")
    nome=j["instrucao"].replace(" ","_")
    f=h5py.File(glob.glob(str(RAIZ/f"dados/libero/libero_object/*{j['objeto']}*"))[0])["data"]
    o=f["demo_0/obs/agentview_rgb"][0][::-1,::-1]; m=cv2.resize(V[0,0],(128,128),interpolation=cv2.INTER_AREA)
    e=z["fechos"][:,:2]-z["fechos"][:,3:5]; w,v=np.linalg.eigh(np.cov(e.T))
    print(i,j["objeto"],V.shape,"dif media p/ original %.1f"%np.abs(o.astype(int)-m).mean(),"| demo: erro medio cm",(e.mean(0)*100).round(1),"along %.1f eixo %.0f"%((w[1]/w[0])**.5,np.degrees(np.arctan2(v[1,1],v[0,1]))%180))
    if i=="0": imageio.imwrite(RAIZ/"runs/fase2/0_preparar/vistas.png",np.concatenate([cv2.resize(o,(224,224)),*V[60]],1))
