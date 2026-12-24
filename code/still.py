"""Did it move? Each visit stacked on one grid, positions measured against galaxies of the August 2023 mosaic. Earlier images measured at the same place. Picture."""
import runpy,numpy as np,glob,sys,io,contextlib
src=open('check.py').read().split('# reference positions')[0]; exec(src)
from scipy.ndimage import map_coordinates
W=WCS(naxis=2); W.wcs.ctype=['RA---TAN','DEC--TAN']; W.wcs.crval=[RA,DE]; W.wcs.cdelt=[-.03/3600,.03/3600]; W.wcs.crpix=[251,251]; yy,xx=np.mgrid[:501,:501]; sky=W.all_pix2world(xx.ravel(),yy.ravel(),0)
def warp(d,w,px,dq=None):
    q=d.copy(); 
    if dq is not None: q[(dq&1)>0]=np.nan
    x,y=w.all_world2pix(sky[0],sky[1],0); bad=~np.isfinite(q); v=map_coordinates(np.where(bad,0,q),[y,x],order=1,cval=np.nan); b=map_coordinates(bad.astype(float),[y,x],order=1,cval=1.); v[b>.25]=np.nan; return (v/np.maximum(1-b,.7)*(.03/px)**2).reshape(501,501)
S={}
for f in sorted(glob.glob(A+'cut/n1/*.npz')):
    d,e,dq,m,w=rd(f); d=d-np.nanmedian(d); S.setdefault((m['filt'],'2026-11-07' if m['expstart']<61355 else '2026-11-13'),[]).append(warp(d,w,m['px'],dq))
S={k:np.nanmedian(v,0) for k,v in S.items()}; M={}
for f in sorted(glob.glob(A+'l3/n1/*.npz')):
    d,e,_,m,w=rd(f); M[(m['filt'],'2023' if 'o002' in f else '2024')]=warp(d-np.nanmedian(d),w,m['px'])
def cen(d,x,y,r=.2): return gfit(np.nan_to_num(d),x,y,.03,r)
def tie(D,R,lab):
    X,Y=peaks(R,.03,None,200,8); o=[]
    for x,y in zip(X,Y):
        if np.hypot(x-250,y-250)*.03<.5: continue
        a=cen(R,x,y); 
        if not(np.hypot(a[0]-x,a[1]-y)<3 and a[2]<.7): continue
        b=cen(D,a[0],a[1]); n=1.48*np.nanmedian(np.abs(D-np.nanmedian(D))); 
        if b[3]>5*n and np.hypot(a[0]-b[0],a[1]-b[1])<4 and .6<b[2]/a[2]<1.6: o.append(((a[0]-b[0])*30,(b[1]-a[1])*30,b[3]/n))   # mas east, north of visit minus reference
    o=np.array(o); w=np.minimum(o[:,2],25); 
    for _ in range(4): c=np.array([np.average(o[:,i],weights=w) for i in(0,1)]); r=np.hypot(*(o[:,:2]-c).T); k=r<max(3*np.median(r),12); o,w=o[k],w[k]
    c=np.array([np.average(o[:,i],weights=w) for i in(0,1)]); s=np.array([np.sqrt(np.average((o[:,i]-c[i])**2,weights=w)/max(len(o)-1,1)) for i in(0,1)]); return c,s,len(o)
R=M[('F200W','2023')]; pos={}
for v in('2026-11-07','2026-11-13'):
    for F in('F200W','F444W','F356W'):
        if (F,v) not in S: continue
        c,s,n=tie(S[(F,v)],M[(F,'2023')],v); a=cen(S[(F,v)],250,250); E,N=(250-a[0])*30-c[0],(a[1]-250)*30-c[1]; pos[(F,v)]=(E,N,*s); print(F,v,'frame offset from 2023 mosaic E %.1f N %.1f mas (+-%.1f %.1f, %d galaxies); source at E %.1f N %.1f mas from 3.615001 -30.499414; width %.3f'%(*c,*s,n,E,N,a[2]))
a,b=pos[('F200W','2026-11-07')],pos[('F200W','2026-11-13')]; dt=61357.87657-61351.03062; dE,dN=b[0]-a[0],b[1]-a[1]; se=np.hypot(a[2],b[2]),np.hypot(a[3],b[3]); print('moved E %.1f +- %.1f, N %.1f +- %.1f mas in %.2f d: below %.2f mas per hour (3 sigma)'%(dE,se[0],dN,se[1],dt,(np.hypot(dE,dN)+3*max(se))/dt/24))
g=np.array([a,b]); E,N=np.mean(g[:,0]),np.mean(g[:,1]); cd=np.cos(np.radians(DE)); r0,d0=RA+E/3.6e6/cd,DE+N/3.6e6; print('position on the 2023 mosaic frame: %.6f %.6f'%(r0,d0)); from astropy.coordinates import SkyCoord; import astropy.units as u; print(SkyCoord(r0*u.deg,d0*u.deg).to_string('hmsdms',sep=':',precision=3))
x0,y0=250-E/30,250+N/30; print('light at that place, nJy (aperture radius 0.12 or 0.18 arcsec, star-corrected; local background removed)')
for k in sorted(M,key=lambda k:(k[1],k[0])):
    d=np.nan_to_num(M[k]); r=.12 if k[0] in('F090W','F115W','F150W','F200W') else .18; c=ee(k[0],r) if 's205_'+k[0] in P.files else ee('F115W' if k[0]=='F090W' else 'F444W',r); F=ap(d,x0,y0,.03,r)[0]/c; rng=np.random.default_rng(3); q=[]
    for _ in range(160): t,z=rng.uniform(0,2*np.pi),rng.uniform(25,150); q.append(ap(d,x0+z*np.cos(t),y0+z*np.sin(t),.03,r,sub=2)[0]/c)
    q=np.array(q); s=1.48*np.median(np.abs(q-np.median(q))); print(' ',k[1],k[0],'%.1f +- %.1f   5 sigma limit AB %.2f'%(F,s,31.4-2.5*np.log10(5*s)))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
f,ax=plt.subplots(2,4,figsize=(12.4,6.6)); T=[(M[('F200W','2023')],'31 Jul 2023, F200W'),(M[('F200W','2024')],'31 Jul 2024, F200W'),(S[('F200W','2026-11-07')],'7 Nov 2026, F200W'),(S[('F200W','2026-11-13')],'13 Nov 2026, F200W'),(M[('F444W','2023')],'31 Jul 2023, F444W'),(M[('F444W','2024')],'31 Jul 2024, F444W'),(S[('F444W','2026-11-07')],'7 Nov 2026, F444W'),(S[('F356W','2026-11-13')],'13 Nov 2026, F356W')]
for a_,(d,t) in zip(ax.ravel(),T):
    d=gaussian_filter(np.nan_to_num(d),.8); a_.imshow(d,origin='lower',cmap='gray_r',vmin=-.25,vmax=2.2,extent=(7.5,-7.5,-7.5,7.5)); a_.set_xlim(3,-3); a_.set_ylim(-3,3); a_.plot([.9,.35],[0,0],color='#f47230',lw=1.6); a_.plot([0,0],[-.9,-.35],color='#f47230',lw=1.6); a_.set_title(t,fontsize=11,color='#191919'); a_.set_xticks([]); a_.set_yticks([])
ax[0,0].plot([2.6,1.6],[-2.6,-2.6],color='#191919',lw=2); ax[0,0].text(2.1,-2.45,'1 arcsec',ha='center',fontsize=9); f.tight_layout(); f.savefig('../out/n1.png',dpi=110)
