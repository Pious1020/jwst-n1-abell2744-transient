"""Light of the new source alone: each visit minus the July 2024 mosaic (aligned), aperture and star-profile photometry."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()): exec(open('still.py').read().split('import matplotlib')[0])
from scipy.ndimage import shift as sh
def prof(d,F):
    p=P['s205_'+F]; y,x=np.mgrid[:101,:101]; c=p*(np.hypot(x-50,y-50)<4); cx,cy=(c*x).sum()/c.sum(),(c*y).sum()/c.sum(); p=sh(p,(50-cy,50-cx),order=1); q=np.hypot(x-50,y-50)*.03; p=p-np.median(p[(q>1.3)&(q<1.48)]); p=p/p[q<1.25].sum(); return p
def psffit(d,F,x,y,r=8):
    p=prof(d,F); X,Y=int(round(x)),int(round(y)); q=np.nan_to_num(d[Y-r:Y+r+1,X-r:X+r+1]); m=sh(p,(y-Y,x-X),order=1)[50-r:50+r+1,50-r:50+r+1]; yy,xx=np.mgrid[-r:r+1,-r:r+1]; k=np.hypot(xx,yy)<=r; M=np.c_[m[k],np.ones(k.sum())]; return np.linalg.lstsq(M,q[k],rcond=None)[0][0]
for (F,v),d in sorted(S.items(),key=lambda k:k[0][1]):
    ref=M[(F,'2024')]; c1,_,_=tie(d,M[(F,'2023')],v); c2,_,_=tie(ref,M[(F,'2023')],v); a=cen(d,250,250); rr=sh(np.nan_to_num(ref),((c1[1]-c2[1])/30,-(c1[0]-c2[0])/30),order=1); D=np.nan_to_num(d)-rr; r=.12 if F=='F200W' else .18; ap1=ap(D,a[0],a[1],.03,r)[0]/ee(F,r); pf=psffit(D,F,a[0],a[1]); tot=ap(np.nan_to_num(d),a[0],a[1],.03,r)[0]/ee(F,r); rng=np.random.default_rng(4); q1=[];q2=[]
    for _ in range(200): t,z=rng.uniform(0,2*np.pi),rng.uniform(25,170); X,Y=a[0]+z*np.cos(t),a[1]+z*np.sin(t); q1.append(ap(D,X,Y,.03,r,sub=2)[0]/ee(F,r)); q2.append(psffit(D,F,X,Y))
    n=lambda q:1.48*np.nanmedian(np.abs(np.array(q)-np.nanmedian(q))); g=lambda f,e:'%.1f +- %.1f nJy = AB %.2f +- %.2f'%(f,e,31.4-2.5*np.log10(f),1.0857*e/f); print(F,v,'| total in aperture %.1f | new light: aperture'%tot,g(ap1,n(q1)),'| star profile',g(pf,n(q2)))
