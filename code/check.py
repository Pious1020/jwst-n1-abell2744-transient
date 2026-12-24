"""Independent check of the November 2026 source at 3.615001 -30.499414, from single calibrated JWST exposures. Own centroids, apertures, flags, neighbours; no code shared with the agent's photometry except file reading."""
import numpy as np,glob,json,pandas as pd,warnings; warnings.simplefilter('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time; from scipy.optimize import least_squares; from scipy.ndimage import gaussian_filter,maximum_filter
A='/Users/piousvir/Documents/math/space/front/agents/jwst/data/'; RA,DE=3.615001,-30.499414
def rd(f):
    z=np.load(f); m=json.loads(str(z['meta'])); d=z['SCI']*m['pixar_sr']*1e15; return d,(z['ERR']*m['pixar_sr']*1e15),(z['DQ'] if 'DQ' in z.files else None),m,WCS(fits.Header.fromstring(str(z['wcs'])))
P=np.load(A+'psf/A2744/psf_stacks.npz')
def ee(filt,r):   # share of a star's light inside radius r (arcsec), from the field star stack (0.03 arcsec pixels), out to 1.4 arcsec
    p=P['s205_'+filt]; y,x=np.mgrid[:101,:101]; c=(p*(np.hypot(x-50,y-50)<4)); cx,cy=(c*x).sum()/c.sum(),(c*y).sum()/c.sum(); q=np.hypot(x-cx,y-cy)*.03; b=np.median(p[(q>1.3)&(q<1.48)]); p=p-b; return p[q<r].sum()/p[q<1.25].sum()
def gfit(d,x,y,px,r=.16):
    R=max(3,int(round(r/px))); x0,y0=int(round(x)),int(round(y)); q=d[y0-R:y0+R+1,x0-R:x0+R+1]; yy,xx=np.mgrid[-R:R+1,-R:R+1]; k=np.isfinite(q); f=lambda p:(p[0]*np.exp(-((xx-p[1])**2+(yy-p[2])**2)/2/p[3]**2)+p[4]-q)[k]; o=least_squares(f,[np.nanmax(q),0,0,1.1,0],bounds=([0,-3,-3,.4,-9e9],[9e9,3,3,5,9e9]),loss='soft_l1',f_scale=max(np.nanstd(q)*.3,1e-6)); return x0+o.x[1],y0+o.x[2],2.355*o.x[3]*px,o.x[0]
def ap(d,x,y,px,r,rin=.5,rout=.9,sub=5):
    yy,xx=np.mgrid[:d.shape[0],:d.shape[1]]; q=np.hypot(xx-x,yy-y)*px; an=(q>rin)&(q<rout)&np.isfinite(d); b=d[an]; b=b[np.abs(b-np.median(b))<3*1.48*np.median(np.abs(b-np.median(b)))]; n=int(r/px)+3; x0,y0=int(round(x)),int(round(y)); s=0; ar=0
    o=(np.arange(sub)+.5)/sub-.5
    for j in range(y0-n,y0+n+1):
        for i in range(x0-n,x0+n+1):
            w=np.mean([np.hypot(i+a-x,j+c-y)*px<r for a in o for c in o])
            if w and np.isfinite(d[j,i]): s+=w*(d[j,i]-np.median(b)); ar+=w
    return s,ar,b.std(),np.median(b)
def peaks(d,px,w,n=40,thr=5):
    g=gaussian_filter(np.nan_to_num(d,nan=np.nanmedian(d)),1.); s=1.48*np.median(np.abs(g-np.median(g))); p=(g==maximum_filter(g,9))&(g>np.median(g)+thr*s); y,x=np.nonzero(p); k=(x>12)&(y>12)&(x<d.shape[1]-13)&(y<d.shape[0]-13); o=np.argsort(-g[y[k],x[k]])[:n]; return x[k][o],y[k][o]
FL={1:'DO_NOT_USE',2:'SATURATED',4:'JUMP_DET',8:'DROPOUT',16:'OUTLIER',1024:'NON_SCIENCE',2048:'DEAD',4096:'HOT',8192:'WARM',2097152:'BAD_REF'}
# reference positions: F200W mosaic of July 2024 (source absent)
dr,_,_,mr,wr=rd(A+'l3/n1/jw02561-o002_t001_nircam_clear-f200w_i2d.npz'); X,Y=peaks(dr,mr['px'],wr,150,9); ref=[]
for x,y in zip(X,Y):
    a=gfit(dr,x,y,mr['px'],.2)
    if a[2]<.6 and np.hypot(a[0]-x,a[1]-y)<3: s=wr.all_pix2world(a[0],a[1],0); ref.append((float(s[0]),float(s[1])))
ref=np.array(ref); cd=np.cos(np.radians(DE)); rows=[]
for f in sorted(glob.glob(A+'cut/n1/*.npz')):
    d,e,dq,m,w=rd(f); px=m['px']; x,y=w.all_world2pix(RA,DE,0); g=gfit(d,float(x),float(y),px); s=w.all_pix2world(g[0],g[1],0); r={'F200W':.12}.get(m['filt'],.18); F,ar,sd,b=ap(d,g[0],g[1],px,r); c=ee(m['filt'],r); er=sd*np.sqrt(ar)*1.15/c
    Xp,Yp=peaks(d,px,w,80,5); off=[]
    for a_,b_ in zip(Xp,Yp):
        h=gfit(d,a_,b_,px,.2); q=w.all_pix2world(h[0],h[1],0); D=np.hypot((ref[:,0]-q[0])*cd,ref[:,1]-q[1])*3600; j=D.argmin()
        if D[j]<.12 and np.hypot((q[0]-RA)*cd,q[1]-DE)*3600>.5 and h[2]<.6: off.append(((q[0]-ref[j,0])*cd*3.6e6,(q[1]-ref[j,1])*3.6e6))
    off=np.array(off).reshape(-1,2); o=np.median(off,0) if len(off)>=3 else [np.nan,np.nan]; oe=1.25*off.std(0)/np.sqrt(len(off)) if len(off)>=3 else [np.nan]*2
    ix,iy=int(round(g[0])),int(round(g[1])); core=dq[iy-1:iy+2,ix-1:ix+2]; fl={n:int(((core&b_)>0).sum()) for b_,n in FL.items() if ((core&b_)>0).any()}
    st=lambda:None
    rows.append(dict(exposure=m['file'][:-9],filt=m['filt'],det=m['det'],mid=Time((m['expstart']+m['expend'])/2,format='mjd').isot[:19],mjd=(m['expstart']+m['expend'])/2,xdet=round(m['x_det']+g[0]-float(x),1),ydet=round(m['y_det']+g[1]-float(y),1),flux=F/c,err=er,fwhm=g[2],dE=(s[0]-RA)*cd*3.6e6,dN=(s[1]-DE)*3.6e6,oE=o[0],oN=o[1],sE=oe[0],sN=oe[1],nref=len(off),flags=' '.join(f'{k}:{v}' for k,v in fl.items())))
T=pd.DataFrame(rows).sort_values(['filt','mjd']); T['AB']=31.4-2.5*np.log10(T.flux); T['sn']=T.flux/T.err; pd.set_option('display.width',260); print(T[['exposure','filt','det','mid','xdet','ydet','flux','err','sn','AB','fwhm','flags']].round(3).to_string())
for F in('F200W','F356W','F444W'): p=P['s205_'+F]; h=gfit(p,50,50,.03); print(F,'field star width %.3f arcsec (stack), source %.3f to %.3f'%(h[2],T[T.filt==F].fwhm.min(),T[T.filt==F].fwhm.max()))
print('\nmean per visit'); 
for (F,day),g in T.groupby(['filt',T.mid.str[:10]]): g=g[~g['flags'].str.contains('NOT_USE')]; w=1/g.err**2; mu=(g.flux*w).sum()/w.sum(); print(F,day,'%.1f +- %.1f nJy, AB %.2f +- %.2f, chi2 between exposures %.1f / %d, MJD %.5f'%(mu,w.sum()**-.5,31.4-2.5*np.log10(mu),1.0857*w.sum()**-.5/mu,(((g.flux-mu)/g.err)**2).sum(),len(g)-1,g.mjd.mean()))
print('\nposition against the neighbours of the 2023 mosaic (mas), F200W'); g=T[(T.filt=='F200W')].copy(); g['E']=g.dE-g.oE; g['N']=g.dN-g.oN; print(g[['mid','dE','dN','oE','oN','nref','E','N']].round(1).to_string()); a=g[g.mjd<61355]; b=g[g.mjd>61355]; dt=b.mjd.mean()-a.mjd.mean()
for q in 'EN': da=b[q].mean()-a[q].mean(); s=np.hypot(a[q].std(ddof=1)/2,b[q].std(ddof=1)/2); print(q,'moved %.1f +- %.1f mas in %.2f days'%(da,s,dt))
E_,N_=g.E.mean(),g.N.mean(); print('best position (2023 mosaic frame): RA %.6f Dec %.6f'%(RA+E_/3.6e6/cd,DE+N_/3.6e6)); T.to_csv('../out/exposures.csv',index=False)
print('\nearlier images: light at the same place'); o=[]
for f in sorted(glob.glob(A+'l3/n1/*.npz')):
    d,e,_,m,w=rd(f); px=m['px']; x,y=w.all_world2pix(RA+E_/3.6e6/cd,DE+N_/3.6e6,0); r=.12 if m['filt'] in('F090W','F115W','F150W','F200W') else .18; F,ar,sd,b=ap(d,float(x),float(y),px,r); c=ee(m['filt'],r) if 's205_'+m['filt'] in P.files else (.72 if px<.04 and r<.15 else .72)
    # noise from empty apertures around
    rng=np.random.default_rng(2); q=[]
    for _ in range(140):
        t,u=rng.uniform(0,2*np.pi),rng.uniform(.8,3.5); q.append(ap(d,float(x)+u/px*np.cos(t),float(y)+u/px*np.sin(t),px,r,sub=2)[0])
    q=np.array(q); s=1.48*np.median(np.abs(q-np.median(q))); o.append((Time(m['expstart'],format='mjd').isot[:10],m['filt'],round(F/c,1),round(s/c,1),round(31.4-2.5*np.log10(5*s/c),2)))
print(pd.DataFrame(o,columns=['date','filter','nJy (host galaxy)','noise','5-sigma limit AB']).to_string())
