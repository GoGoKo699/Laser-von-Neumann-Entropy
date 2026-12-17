"""Finite diagnostics for OU phase entropy proof. No finite check proves the limit."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.linalg import null_space
from scipy.special import xlogy

def h(z):
    # Rationalized n avoids cancellation at small z.
    n = z*z / (2*(math.hypot(1.0,z)+1))
    return math.log1p(n)+float(xlogy(n,1+1/n)) if n>0 else 0.

def J(tau):
    def f(u):
        if u == 0: return 0.
        return h(1/math.sqrt(tau*u**4+(1-tau)*u*u))
    return (quad(f,0,1,epsabs=1e-10)[0]+quad(f,1,np.inf,epsabs=1e-10)[0])/math.pi

def check_galerkin():
    for K in [2.,10.,45.]:
        n=60
        j=np.arange(1,n+1)
        w=math.pi*j/K
        B=np.vstack((w,(-1.)**j*w))
        Z=null_space(B)
        assert np.max(np.abs(B@Z))<1e-10
        for tau in [0.,1e-8,.01,.5,1.]:
            ds=tau*w**4+(1-tau)*w**2
            e=np.linalg.eigvalsh(Z.T @ (ds[:,None]*Z))
            assert np.all(e>=ds[:-2]-1e-7*max(ds))
            assert np.all(e<=ds[2:]+1e-7*max(ds))
    print("Sine Galerkin/codimension-two clamped eigenvalue interlacing: PASS")

def cp(t,s,kappa,D):
    t,s=max(t,s),min(t,s)
    return D/(2*kappa)*(2*s/kappa
      -(-math.expm1(-kappa*s))/kappa**2
      -(math.exp(-kappa*(t-s))-math.exp(-kappa*t))/kappa**2)

def cf(t,s,kappa,D):
    if s>=t:return D/(2*kappa**2)*(math.exp(-kappa*(s-t))-math.exp(-kappa*s))
    if s<0:raise ValueError
    return D/(2*kappa**2)*(2-math.exp(-kappa*s)-math.exp(-kappa*(t-s)))

def check_covariance():
    # Analytic stationary-frequency covariance, conditioned on nu(0),phi(T),nu(T)
    # compared with simply supported sine covariance, conditioned on f'(0),f'(T).
    for T,kappa,D in [(1.,.5,1.),(2.,2.,.7),(1.,5.,2.)]:
        t=T*np.linspace(.05,.95,21)
        A=np.array([[cp(x,y,kappa,D) for y in t] for x in t])
        B=np.array([[cf(x,0,kappa,D),cp(x,T,kappa,D),cf(x,T,kappa,D)] for x in t])
        c=D/(2*kappa)
        E=np.array([[c,cf(T,0,kappa,D),c*math.exp(-kappa*T)],
            [cf(T,0,kappa,D),cp(T,T,kappa,D),cf(T,T,kappa,D)],
            [c*math.exp(-kappa*T),cf(T,T,kappa,D),c]])
        G=A-B@np.linalg.solve(E,B.T)
        assert np.min(np.linalg.eigvalsh(G))>0
        err=[]
        for n in [128,512,2048]:
            j=np.arange(1,n+1); w=math.pi*j/T
            u=np.sqrt(2/T)*np.sin(t[:,None]*w)
            deriv=np.sqrt(2/T)*np.vstack((w,w*(-1.)**j))
            lam=D/(w**4+kappa*kappa*w*w)
            S=u*lam
            C=S@u.T
            B2=S@deriv.T
            E2=(deriv*lam)@deriv.T
            G2=C-B2@np.linalg.solve(E2,B2.T)
            err.append(np.max(np.abs(G2-G))/np.max(np.abs(G)))
        assert err[-1]<err[0]/8 and err[-1]<0.002, err
        print(f"Bridge covariance T={T:g}, kappa={kappa:g}: relative max errors {err}")

def check_integrals():
    white=J(0.)
    colored=J(1.)
    # t=x² removes the inverse-square-root endpoint singularity.
    def f(x):
        if x==0:return 2.
        if x>20:return 0.
        return 2*x**3/math.sinh(x*x)**1.5
    other=quad(f,0,20,epsabs=1e-11)[0]/math.pi
    assert abs(white-math.pi/4)<1e-9
    assert abs(colored-other)<1e-9
    print(f"J(0)={white:.12f}; J(1)={colored:.12f}; C4={math.sqrt(2)*colored:.12f}")
    for tau in [0.,.01,.25,.5,.75,.99,1.]:
        exact=J(tau)
        # Infinite sine sums are approximated from below by a controlled (but not rigorous) finite cutoff.
        K=512.; n=200000
        j=np.arange(3,n+3); w=np.pi*j/K
        z=1/np.sqrt(tau*w**4+(1-tau)*w*w)
        nn=z*z/(2*(np.hypot(1,z)+1))
        lower=np.sum(np.log1p(nn)+xlogy(nn,1+1/nn))/K
        assert lower<exact and lower>exact-.07
        print(f"tau={tau:4.2f}: J={exact:.8f}, shifted finite sum={lower:.8f}")

if __name__=="__main__":
    check_galerkin();check_covariance();check_integrals()
