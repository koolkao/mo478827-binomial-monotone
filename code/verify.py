# Verification of the AM-GM proof for MO 478827 (exact arithmetic where it matters).
import sys, random
from fractions import Fraction as F
from math import comb, isqrt, sqrt, floor
def u_of(k,g,l):
    # u(y)=max{w: gk+ly-(1+g)w>0}  (exact, Fractions)
    res=[]
    for y in range(k+1):
        x=(g*k+l*y)/(1+g); w=x.numerator//x.denominator
        if F(w)==x: w-=1
        res.append(w)
    return res
def fpoly(k,g,l):
    # f(p)=sum_{y,w in R} C(k,y)C(k,w)p^{y+w}q^{2k-y-w}: return coefficient list in Bernstein-free monomial form via
    # evaluation function
    R=[(y,w) for y in range(k+1) for w in range(k+1) if g*k+l*y-(1+g)*w>0]
    def f(p):
        q=1-p; return sum(comb(k,y)*comb(k,w)*p**(y+w)*q**(2*k-y-w) for y,w in R)
    def fp(p):
        q=1-p; s=F(0)
        for y,w in R:
            d=y+w; e=2*k-d; c=comb(k,y)*comb(k,w)
            s+=c*((d*p**(d-1) if d>0 else 0)*q**e - (e*q**(e-1) if e>0 else 0)*p**d)
        return s
    return f,fp
def Ppoly(k,g,l):
    u=u_of(k,g,l)
    steps=[c for c in range(k) if u[c+1]==u[c]+1]
    pos=[((k-u[y])*comb(k,y)*comb(k,u[y]), y+u[y]) for y in range(k+1)]
    neg=[((k-c)*comb(k,c)*comb(k,u[c]+1), c+u[c]+1) for c in steps]
    return u,steps,pos,neg
def check_identity(k,g,l,p):
    f,fp=fpoly(k,g,l); u,steps,pos,neg=Ppoly(k,g,l); q=1-p; a=p/q
    P=sum(cf*a**d for cf,d in pos)-sum(cf*a**d for cf,d in neg)
    return -fp(p)/k == q**(2*k-1)/k*P
def check_structure_and_amgm(k,g,l):
    u,steps,pos,neg=Ppoly(k,g,l)
    degs=[d for _,d in pos]; ndeg=[d for _,d in neg]
    assert all(0<=x<=k-1 for x in u)
    assert all(u[y+1]-u[y] in (0,1) for y in range(k))
    assert all(steps[i+1]-steps[i]>=2 for i in range(len(steps)-1))
    assert not (set(degs)&set(ndeg)) and len(set(degs))==len(degs)
    worst=9.0
    for idx,c in enumerate(steps):
        w=u[c]+1; L=(k-c)*comb(k,c)*comb(k,w)
        prev=steps[idx-1] if idx>0 else None; nxt=steps[idx+1] if idx+1<len(steps) else None
        nl = (c-prev)//2 if prev is not None else c+1
        nr = (nxt-c+1)//2 if nxt is not None else k-c
        m=min(nl,nr); assert m>=1
        # check neighbours are in the right rows and allotments disjoint
        for i in range(1,m+1):
            assert u[c-i+1]==w-1 and u[c+i]==w
        S=0.0
        for i in range(1,m+1):
            Rm=(k-u[c-i+1])*comb(k,c-i+1)*comb(k,w-1); Rp=(k-w)*comb(k,c+i)*comb(k,w)
            S+=2*sqrt(Rm*Rp/L**2) if L<10**300 else 2*sqrt(float(F(Rm*Rp,L*L)))
        # also the parameter-free bound m0
        s=c//w; m0=min(max(1,s//2),c+1,k-c)
        if 2*w<=c: assert m>=m0,(m,m0)
        worst=min(worst,S)
    return worst
if __name__=="__main__":
    random.seed(int(sys.argv[1])); N=int(sys.argv[2]); worst=9
    for it in range(N):
        k=random.choice(list(range(1,30))+[40,60,100,150])
        den=random.choice([7,10,12,30,97,1000])
        g=F(random.randint(1,den-1),den); lmax=(1+g)/2
        l=F(random.randint(1,int(lmax*den*3)),den*3)
        if l>lmax or l<=0: continue
        if k<=25 and it%5==0:
            assert check_identity(k,g,l,F(random.randint(1,99),100)), (k,g,l)
        w=check_structure_and_amgm(k,g,l)
        if w<worst: worst=w; print("worst AMGM sum",w,k,g,l,flush=True)
    print("ok",N,"worst",worst)
