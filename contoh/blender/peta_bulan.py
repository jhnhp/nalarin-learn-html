# Peta Bulan buatan program: warna + arah permukaan. Letak lautan dan kawah besar mengikuti koordinat aslinya.
import numpy as np, base64, io, sys, time
from PIL import Image
t0=time.time(); W,H=2048,1024; rng=np.random.default_rng(11)
lon=(np.arange(W)+.5)/W*2*np.pi-np.pi; lat=np.pi/2-(np.arange(H)+.5)/H*np.pi; LO,LA=np.meshgrid(lon,lat); X=(np.cos(LA)*np.cos(LO)).astype('f4'); Y=np.sin(LA).astype('f4'); Z=(-np.cos(LA)*np.sin(LO)).astype('f4')
def h3(a,b,c):
    n=(a*374761393+b*668265263+c*1440662683)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; return ((n^(n>>16))&0xffffffff)/4294967296
def nz(x,y,z):
    a,b,c=[np.floor(v).astype('i8') for v in (x,y,z)]; u,v,w=[(lambda t:t*t*(3-2*t))(p-q) for p,q in ((x,a),(y,b),(z,c))]; r=0
    for i in (0,1):
        for j in (0,1):
            for k in (0,1): r=r+h3(a+i,b+j,c+k)*(u if i else 1-u)*(v if j else 1-v)*(w if k else 1-w)
    return r
def lapis(f,n,s=0):
    r=0;t=0;a=1
    for i in range(n): r=r+a*nz(X*f+s,Y*f+s*1.7,Z*f+s*.3); t+=a; a*=.5; f*=2.03
    return (r/t).astype('f4')
jj=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
kabur=lapis(2.7,6,3)-.5; halus=lapis(26,4,9)-.5; kasar=lapis(9,5,21)-.5
# lautan (mare): lintang, bujur, jari-jari dalam derajat
MARE=[(33,-16,17.5),(28,17,11),(8.5,31,13),(17,59,7.6),(-4,51,8),(-13,53,6),(-15,35,5.2),(-21,-17,10),(-24,-39,6.6),(20,-56,15),(2,-46,12),(40,-60,9),(-10,-23,6.5),(7,-31,9),(13,4,4.6),(2,1,4),(55,-42,4.6),(56,-32,4.8),(57,-22,5),(58,-11,5),(58,0,5),(57.5,11,5),(56,21,4.8),(54,31,4.6),(51,40,4),(18,42,5),(20,-33,9),(45,-42,6),(-5,-55,8),(38,30,4)]
def arah(la,lo): la,lo=np.radians([la,lo]); return np.cos(la)*np.cos(lo),np.sin(la),-np.cos(la)*np.sin(lo)
gelap=np.zeros((H,W),'f4')
for la,lo,r in MARE:
    a=arah(la,lo); d=np.degrees(np.arccos(np.clip(X*a[0]+Y*a[1]+Z*a[2],-1,1))); gelap=np.maximum(gelap,1-jj(.58,1.20,(d+kabur*r*1.9+kasar*4+halus*2.4)/r))
warna=.74+.20*kasar+.12*halus; warna=warna*(1-gelap*np.clip(.36+.45*kabur+.12*kasar,.2,.52)); tinggi=.0045*kasar*(1-.8*gelap)+.0012*halus*(1-.6*gelap)-.004*gelap
# kawah: profil mangkuk + bibir, sebaran ukuran mengikuti pangkat
def kawah(la,lo,r,kuat=1,segar=0,lantai=None):
    a=arah(la,lo); R=3.2*r; y0=max(0,int((90-la-R)/180*H)); y1=min(H,int((90-la+R)/180*H)+2); lb=R/max(.05,np.cos(np.radians(min(89,abs(la)+R)))); 
    kol=np.arange(W) if lb>170 else np.arange(int((lo-lb+180)/360*W),int((lo+lb+180)/360*W)+2)%W; ix=np.ix_(np.arange(y0,y1),kol)
    d=np.degrees(np.arccos(np.clip(X[ix]*a[0]+Y[ix]*a[1]+Z[ix]*a[2],-1,1)))/r; dalam=np.radians(r)*.20*kuat*(1 if r<1.2 else (1.2/r)**.55)
    p=np.where(d<1,np.maximum(d*d-1,-.72)*.85+.34*np.exp(-((1-d)*5)**2),.34*np.exp(-((d-1)*2.6))*(d<3)); 
    if r>1: p=p+.30*np.exp(-(d*6)**2)
    tinggi[ix]+=(dalam*p).astype('f4'); warna[ix]+=((.05*np.exp(-((d-1)*5)**2)-.03*(d<.85)+segar*.30*np.exp(-(d/1.5)**2))*min(1,kuat)).astype('f4')
    if lantai is not None: warna[ix]=np.where(d<.82,warna[ix]*lantai,warna[ix])
def jejak(la,lo,r,pjg,n,kuat,benih):   # pancaran terang di sekitar kawah muda
    q=np.random.default_rng(benih); a=np.array(arah(la,lo)); d=np.arccos(np.clip(X*a[0]+Y*a[1]+Z*a[2],-1,1)); u=np.cross(a,[0,1,0]); u/=np.linalg.norm(u); v=np.cross(u,a); az=np.arctan2(X*v[0]+Y*v[1]+Z*v[2],X*u[0]+Y*u[1]+Z*u[2]); s=np.zeros((H,W),'f4'); dd=np.degrees(d)
    for i in range(n):
        t=q.uniform(-np.pi,np.pi); L=pjg*q.uniform(.45,1); w=q.uniform(.012,.035); b=np.abs((az-t+np.pi)%(2*np.pi)-np.pi); s=np.maximum(s,np.exp(-(b/(w+.25*r/np.maximum(dd,r)*.1))**2)*np.clip(1-dd/L,0,1)**.7*q.uniform(.5,1))
    return s*(dd>r*.9)*kuat*(.55+.9*np.clip(kasar+.5,0,1))
n=0
for r0,jml in ((3.2,26),(1.9,70),(1.1,200),(.62,620),(.36,1700),(.22,3400)):
    for _ in range(jml):
        la=np.degrees(np.arcsin(rng.uniform(-.985,.985))); lo=rng.uniform(-180,180); g=gelap[min(H-1,int((90-la)/180*H)),min(W-1,int((lo+180)/360*W))]
        if g>.4 and rng.random()<(.95 if r0>1 else .72): continue
        kawah(la,lo,r0*rng.uniform(.75,1.35),rng.uniform(.45,1),.25*(rng.random()<.10)); n+=1
for la,lo,r,k,s,f in ((-43,-11,1.5,1.2,.8,None),(10,-20,1.6,1.1,.75,None),(8,-38,.75,1,.8,None),(24,-47,.8,1.1,1.1,None),(51.6,-9.4,1.7,.7,0,.62),(-9,61,2.1,1,.2,None),(16,47,.6,1,.9,None),(-58,-14,3.8,.8,0,None),(-9,-2,2.5,.8,0,None),(-13.4,-3,1.8,.9,.05,None),(-18,-2,1.6,.9,.05,None),(-11.5,26.4,1.7,1,.1,None),(-17.6,-40,1.9,.7,0,None),(-5,-68,3.4,.5,0,.72)): kawah(la,lo,r,k,s,f)
sinar=jejak(-43,-11,1.5,62,26,.26,1)+jejak(10,-20,1.6,17,30,.20,2)+jejak(8,-38,.75,11,22,.20,3)+jejak(24,-47,.8,8,18,.20,4)+jejak(16,47,.6,9,10,.16,5); warna=warna+sinar.astype('f4')
warna=np.clip(warna,.12,1.0)**1.12
# arah permukaan (tangent space): u ke timur, v ke utara
dl=np.pi/H; du=(np.roll(tinggi,-1,1)-np.roll(tinggi,1,1))/(2*dl*np.maximum(.06,np.cos(LA))); dv=-(np.vstack([tinggi[1:],tinggi[-1:]])-np.vstack([tinggi[:1],tinggi[:-1]]))/(2*dl); K=1.5; N=np.dstack([-du*K,-dv*K,np.ones_like(du)]); N/=np.linalg.norm(N,axis=2,keepdims=True)
rgb=np.dstack([warna*.985,warna*.965,warna*.925]); a=Image.fromarray((np.clip(rgb,0,1)*235).astype('u1')); b=Image.fromarray(((N*.5+.5)*255).round().astype('u1'))
def b64(im,q): f=io.BytesIO(); im.save(f,'WEBP',quality=q,method=6); return base64.b64encode(f.getvalue()).decode()
w,m=b64(a,80),b64(b,84); T=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../aset/model/ipa.js')
open(T,'w',encoding='utf8',newline='\n').write('/* Peta permukaan Bulan buatan program (bukan foto): letak lautan dan kawah besarnya mengikuti Bulan asli. */\nwindow.PETA_BULAN = {warna: "data:image/webp;base64,'+w+'", arah: "data:image/webp;base64,'+m+'"};\n')
print(n,'kawah', f'{len(w)//1024} + {len(m)//1024} KB, {time.time()-t0:.0f} dtk')
# pratinjau sisi yang menghadap Bumi, disinari dari kanan atas
S=640; q=(np.arange(S)+.5)/S*2-1; QX,QY=np.meshgrid(q,-q); r2=QX**2+QY**2; QZ=np.sqrt(np.clip(1-r2,0,1)); la=np.arcsin(np.clip(QY,-1,1)); lo=np.arctan2(QX,QZ); ix=np.clip(((lo/np.pi+1)/2*W).astype(int),0,W-1); iy=np.clip(((.5-la/np.pi)*H).astype(int),0,H-1)
nn=N[iy,ix]; e=np.dstack([np.cos(lo),np.zeros_like(lo),-np.sin(lo)]); u=np.dstack([-np.sin(la)*np.sin(lo),np.cos(la),-np.sin(la)*np.cos(lo)]); o=np.dstack([QX,QY,QZ]); P=nn[...,:1]*e+nn[...,1:2]*u+nn[...,2:]*o; out=[]
for L in ((.25,.2,.95),(.97,.1,.2)): L=np.array(L)/np.linalg.norm(L); c=np.clip(P@L,0,1)*rgb[iy,ix][...,0]*(r2<1); out.append((np.clip(c*1.15,0,1)**(1/2.2)*255 if False else np.clip(c*1.15,0,1)*255))
Image.fromarray(np.hstack(out).astype('u1')).save('bulan_uji.png')
