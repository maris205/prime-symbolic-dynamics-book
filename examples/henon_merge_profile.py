"""Numerical diagnostics for §§12.169-175. Exact phase averaging, float64 heights."""
from math import log, sqrt, pi
import numpy as np

ZETA3 = 1.2020569031595943
C1 = ZETA3/(8*pi*pi)
METHODS = ("dyadic","flat","optimal")


def width(x, rule="optimal", nu=1.):
    if rule=="flat":
        return ((1.5+sqrt(2))/(18*C1*nu**2*log(2)))**.25 + np.zeros_like(x)
    assert rule=="optimal"
    return (x*(3+sqrt(2)-x)/(18*C1*nu**2))**.25


def constants(rule="optimal", nu=1.):
    x=1+(np.arange(100000)+.5)/100000
    a=width(x,rule,nu)
    var=np.mean((3+sqrt(2)-x)/(6*a))
    bias=np.mean(C1*nu**2*a**3/x)
    assert abs(var/bias-3)<1e-9
    assert nu*a.min()**2>2*sqrt(2)
    return var,bias,sqrt(var+bias)


def paired_blocks(stop,rule="optimal",nu=1.):
    """Entries are B (branch scale), vector h (branch sizes), and base reciprocal means."""
    assert rule in METHODS
    B=2
    x=np.linspace(1,2,65537)
    if rule!="dyadic":
        u=1/width(x,rule,nu)
        A=np.r_[0.,np.cumsum((u[1:]+u[:-1])/(2*(len(u)-1)))]
    while B-1<stop:
        if B==2:
            h=np.array([2],dtype=np.int64)
        elif rule=="dyadic":
            size=2*(1<<((B.bit_length()-2)//2))
            h=np.full(B//size,size,dtype=np.int64)
        else:
            K=min(B//4,max(1,round(sqrt(B)*A[-1]/2)))
            pts=np.interp(np.linspace(0,A[-1],K+1),A,x)
            cuts=4*np.rint(B*(pts-1)/4).astype(np.int64)
            assert cuts[0]==0 and cuts[-1]==B and np.all(np.diff(cuts)>0)
            h=np.repeat(np.diff(cuts)//2,2)
        assert h.sum()==B and np.all(h%2==0)
        assert B==2 or np.array_equal(h[::2],h[1::2])
        starts=np.r_[0,np.cumsum(h)[:-1]]
        inv=np.add.reduceat(1/np.arange(B-1,2*B-1,dtype=np.float64),starts)/h
        # Multiplicity parity on the first distance of each pair.
        p=B-1+starts[::2]
        sign=np.where((p%3==1)^(p%5==2),-1,1)
        yield B,h,inv,sign
        B*=2


def phase(y,h,t,nu):
    v=y[:,None]*t
    z=nu*h*np.sqrt(np.maximum(0.,(v-1)*(v+1)))
    q=np.floor(z)
    u=z-q
    return z, u*(1-u), np.where(q%2==0,1.,-1.)*np.minimum(u,1-u)


def diagnostics(B,rule="optimal",nu=1.,samples=2048,delta=.25):
    """Continuous window approximated by midpoint quadrature, with paired sign feedback."""
    y=B*(1+(np.arange(samples)+.5)/samples)
    raw,rawvar,mean,extra,basevar,cross=np.zeros((6,samples))
    for Q,h,t,sign in paired_blocks(2*B,rule,nu):
        forward=np.where(np.arange(len(h))%2==0,1,-1)*delta/Q**2
        batch=max(1,200000//len(h))
        for start in range(0,samples,batch):
            sl=slice(start,start+batch)
            zero,V,_=phase(y[sl],h,t,nu)
            raw[sl]+=zero.sum(axis=1)
            rawvar[sl]+=V.sum(axis=1)
            if Q==2:
                mean[sl]+=zero[:,0]
                basevar[sl]+=V[:,0]
                continue
            z0,v0,f0=phase(y[sl],h,t+forward,nu)
            z1,v1,f1=phase(y[sl],h,t-forward,nu)
            mean[sl]+=.5*(z0+z1).sum(axis=1)
            basevar[sl]+=.5*(v0+v1).sum(axis=1)
            cross[sl]+=((f0[:,::2]*f0[:,1::2]-f1[:,::2]*f1[:,1::2])*sign).sum(axis=1)
            diff=.5*(z0-z1)
            extra[sl]+=((diff[:,::2]+diff[:,1::2])**2).sum(axis=1)
    main=nu*y*(np.log(y)+np.euler_gamma+log(2)-1)
    bias=raw-main
    plain=(rawvar+bias*bias).mean()
    paired=(basevar+cross+extra+(mean-main)**2).mean()
    assert np.all(basevar+cross>=-1e-8)
    return dict(independent=sqrt(plain/sqrt(B)),feedback=sqrt(paired/sqrt(B)),
                cross=cross.mean()/sqrt(B),bias2=np.mean(bias**2)/sqrt(B),
                var=rawvar.mean()/sqrt(B))


def limiting_phase(theta,terms=4096):
    """Gamma(3/2) k^(-3/2) coefficients from §12.171."""
    k=np.arange(1,terms+1,dtype=np.float64)
    c=sqrt(pi)*(-1.)**k/(2*pi*k)**1.5
    return (np.cos(2*pi*np.outer(theta,k)-3*pi/4)*c).sum(axis=1)


def profile(B, samples=256):
    """One interior period in the dyadic schedule, including the small base error."""
    h=2*(1<<((B.bit_length()-2)//2))
    t=(np.arange(samples)+.5)/samples
    y=1.5*B-1.5+t*h
    S=np.zeros_like(y)
    for _,size,inv,_ in paired_blocks(2*B,"dyadic"):
        S+=phase(y,size,inv,1.)[0].sum(axis=1)
    main=y*(np.log(y)+np.euler_gamma+log(2)-1)
    normalized=(S-main)*np.sqrt(y)/(sqrt(2)*h**1.5)
    return t,normalized


def check_paired():
    # Check the conditional signs independently of the phase formula
    # using all midpoint shifts and all first-bit pairs, at tied grid boundaries.
    Q=32
    for e in (0,1):
        values=[]
        for a in (0,1):
            for b in (0,1):
                r=a^b^e
                z1,z2=((13,52) if r==0 else (60,9))
                for i in range(Q):
                    for j in range(Q):
                        d1,d2=(a^r)*2*Q+2*i+1,(b^r)*2*Q+2*j+1
                        def G(z,d):
                            return 1+(2*z+d)//(8*Q)+(2*z-d)//(8*Q)
                        values.append(G(z1,d1)+G(z2,d2))
        z=np.array([[13,52],[60,9]],dtype=float)/(2*Q)
        f=np.floor(z)
        frac=z-f
        phi=(-1.)**f*np.minimum(frac,1-frac)
        expected=((z.sum(axis=1))**2+(frac*(1-frac)).sum(axis=1)
                  +2*(-1.)**(np.arange(2)+e)*phi.prod(axis=1)).mean()
        assert np.mean(np.square(values))==expected
    for rule in ("flat","optimal"):
        assert constants(rule)[2]>0
    assert constants("optimal")[2]<constants("flat")[2]


if __name__=="__main__":
    check_paired()
    for method in ("flat","optimal"):
        print(method,"width at x=1,2",width(np.array([1.,2.]),method),
              "limits var,bias2,rms",constants(method))
    for B in (4096,16384,65536,262144):
        theta,curve=profile(B)
        print("profile",B,"RMS distance",np.mean((curve-limiting_phase(theta))**2)**.5)
        for method in METHODS:
            print(B,method,diagnostics(B,method))
    for method in METHODS:
        print(65536,"8192 midpoints",method,diagnostics(65536,method,samples=8192))
