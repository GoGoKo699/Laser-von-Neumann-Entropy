"""Finite covariance/interlacing and coefficient checks for Gaussian cascades."""
import numpy as np
from scipy.integrate import quad, quad_vec
from scipy.linalg import expm, solve_continuous_lyapunov
from scipy.optimize import brentq


def h(z):
    if z == 0:
        return 0.
    n = z*z/(2*(np.hypot(1.,z)+1))
    return np.log1p(n)+n*np.log1p(1/n)


def sine_covariance(rates, D, T, N):
    m = len(rates)+1
    j = np.arange(1, N+1.)
    k = pi*j/T
    d = D/(k*k*np.prod([k*k+r*r for r in rates],axis=0))
    # All even derivative traces vanish for sine modes. Impose odd ones.
    rows = []
    for r in range(1,m,2):
        rows.extend([(-1)**((r-1)//2)*k**r,
                     (-1)**((r-1)//2)*k**r*(-1)**j])
    if rows:
        B = np.asarray(rows)*np.sqrt(d)[None,:]
        B /= np.linalg.norm(B,axis=1)[:,None]
        U,_,_ = np.linalg.svd(B.T, full_matrices=False)
        R = (np.sqrt(d)[:,None]*U)
    else:
        R = np.zeros((N,0))
    return d, np.diag(d)-R@R.T, R


pi = np.pi


def check_covariance_sums():
    for T, spec in ((1.,[((),.8),((1.1,),.7),((0.8,2.3),.4)]),
                    (3.,[((2.,),1.),((.2,1.3,4.0),.17)]),
                    (5.,[((),.02),((.8,),.9)])):
        N=100
        parts = [sine_covariance(rates,D,T,N) for rates,D in spec]
        d=sum(q[0] for q in parts)
        C=sum(q[1] for q in parts)
        R=sum(q[2].shape[1] for q in parts)
        vals,vecs=np.linalg.eigh(C)
        assert vals.min() >= -1e-12*d.max()
        vals=vals[::-1]
        if R:
            assert np.all(vals[:-R]>=d[R:]-1e-12*d.max())
        assert np.all(vals<=d+1e-12*d.max())
        for v,lam in zip(vecs[:,::-1].T[:5], vals[:5]):
            assert lam*np.sum(v*v/d)<=1+1e-7
    print("Summed multi-order covariance interlacing and eigenfunction energy verified.")


def check_stationary_cascade():
    # Order-three pinned phase with stationary derivative subsystem.
    # Direct state-space covariance from a continuous white innovation,
    # then condition endpoints without using the sine expansion.
    D=0.7; r1=0.8; r2=1.9; T=1.4
    A=np.array([[0.,1.,0.],[0.,0.,1.],[0.,-r1*r2,-r1-r2]])
    B=np.array([0.,0.,np.sqrt(D)])
    P0=np.zeros((3,3))
    P0[1:,1:]=solve_continuous_lyapunov(A[1:,1:],-np.outer(B[1:],B[1:]))
    times=np.array([0.,.17,.4,.8,1.15,T])
    Cs=[]
    for t in times:
        E=expm(A*t)
        Ito=quad_vec(lambda v: np.outer(expm(A*v)@B,expm(A*v)@B),0,t,
                      epsabs=1e-12)[0]
        Cs.append(E@P0@E.T+Ito)
    C=np.zeros((3*len(times),3*len(times)))
    for i,t in enumerate(times):
        for j,s in enumerate(times[:i+1]):
            block=expm(A*(t-s))@Cs[j]
            C[3*i:3*i+3,3*j:3*j+3]=block
            C[3*j:3*j+3,3*i:3*i+3]=block.T
    target=3*np.arange(1,len(times)-1)
    ends=np.r_[1,2,np.arange(3*(len(times)-1),3*len(times))]
    K=C[np.ix_(target,target)]-C[np.ix_(target,ends)]@np.linalg.solve(
        C[np.ix_(ends,ends)],C[np.ix_(ends,target)])
    errors=[]
    for N in (128,512,2048):
        j=np.arange(1,N+1.)
        k=pi*j/T
        d=D/(k*k*(k*k+r1*r1)*(k*k+r2*r2))
        E=np.sqrt(2/T)*np.sin(times[1:-1,None]*k)
        E=E*np.sqrt(d)
        G=np.vstack([k,k*(-1)**j])*np.sqrt(d)
        sine=E@E.T-(E@G.T)@np.linalg.solve(G@G.T,G@E.T)
        err=np.max(np.abs(sine-K))/np.max(np.abs(K))
        errors.append(err)
    assert errors[-1] < 1e-6
    assert errors[-1] < errors[0]
    print("Order-three stationary state-space bridge versus sine comparison errors:", errors)


def check_integrals():
    for m in (1,2,3,4):
        # Compare direct u integration (logarithmic variable) with transformed
        # integration by parts; use t=x**m near zero for the integrable end.
        direct=quad(lambda y: h(np.exp(-m*y))*np.exp(y),-45,40,epsabs=2e-9)[0]
        p=2-1/m
        transformed=(quad(lambda x: m*x**(2*m-1)/np.sinh(x**m)**p,0,1)[0]
                     +quad(lambda t: t/np.sinh(t)**p,1,100)[0])
        assert abs(direct-transformed) < 2e-9
        C=4**(1/(2*m))/pi*direct
        if m==1: assert abs(C-pi/2)<2e-9
        if m==2: assert abs(C-1.198140234735592)<2e-9
        print(f"m={m}: smoothness coefficient {C:.12f}")
    D=0.7; kappa=1.2
    for a in (0.,.1,1.,5.):
        target=quad(lambda y: np.exp(y)*h(np.sqrt(np.exp(-4*y)+2*a*np.exp(-2*y))),
                    -40,35,epsabs=2e-8)[0]/pi
        errors=[]
        for F in (1e4,1e8,1e12):
            lw=a*np.sqrt(D/F)
            b0=np.sqrt(2)*(F*D)**.25
            A=lambda w: lw/(w*w)+D/(w*w*(w*w+kappa*kappa))
            b=brentq(lambda x:4*F*A(x)-1,1e-7,1000*b0)
            shape=lambda u:A(b*u)/A(b)
            u=np.geomspace(.001,1000,101)
            value=shape(u)
            assert np.all(value>=np.minimum(u**-2,u**-4)*(1-1e-10))
            assert np.all(value<=np.maximum(u**-2,u**-4)*(1+1e-10))
            integral=b/b0*quad(lambda y: np.exp(y)*h(np.sqrt(shape(np.exp(y)))),
                               -40,35,epsabs=2e-8)[0]/pi
            errors.append(abs(integral-target))
        assert errors[-1] < errors[0] and errors[-1] < 0.002
        print(f"white floor a={a:g}: coefficient {target:.9f}, integral errors {errors}")
    print("Mixed Gaussian finite checks passed; asymptotic entropy equality is analytical.")


if __name__ == "__main__":
    check_covariance_sums()
    check_stationary_cascade()
    check_integrals()
