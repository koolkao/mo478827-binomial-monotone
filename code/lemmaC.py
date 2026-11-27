# Lemma C check: integers k>=2, 0<=c<=k-1, 1<=w, 2w<=c.  N1=c+1,N2=k-c,A=w(k-w)/(N1N2), s=c//w, H=1/N1+1/N2,
# X=sqrt(2/H), m0=min(max(1,s//2),N1,N2).  Check: (a) A>=1/(s+1), A>=wH/2; (d) proof's M choice is <= m0 and the
# analytic lower bound >=1; (e) the true sum 2sqrt(A)sum_{i<=m0} sqrt(P_i) >= 1.
import sys, numpy as np, random
from math import floor, sqrt
th1=None
# roots of 2t-2t^3/3=1
import mpmath as mp
th1=float(mp.findroot(lambda t:2*t-2*t**3/3-1,0.55)); th2=float(mp.findroot(lambda t:2*t-2*t**3/3-1,1.38))
print("theta1,theta2",th1,th2)
def check(k,c,w,Psq=None):
    N1=c+1;N2=k-c;A=w*(k-w)/(N1*N2);s=c//w;H=1/N1+1/N2;X=sqrt(2/H)
    m0=min(max(1,s//2),N1,N2)
    assert A>=1/(s+1)-1e-12 and A>=w*H/2-1e-12
    if s//2<=floor(X):
        M=max(1,s//2)
        bound=2*sqrt(A) if M==1 else 2*(2*M/3)/sqrt(s+1)
        assert M==1 or H*M*M<=2+1e-12
    else:
        Xf=floor(X); M=Xf if Xf/X>=th1 else Xf+1
        th=M/X; assert th1-1e-12<=th<=th2+1e-12
        bound=2*th-2*th**3/3
    assert M<=m0,(k,c,w,M,m0)
    assert bound>=1-1e-9,(k,c,w,bound)
    return M,m0
def truesum(k,c,w,m0):
    N1=c+1;N2=k-c;A=w*(k-w)/(N1*N2)
    j=np.arange(1,m0); fac=(N1-j)*(N2-j)/((N1+j)*(N2+j))
    P=np.concatenate([[1.0],np.cumprod(fac)])
    return 2*sqrt(A)*np.sqrt(P).sum()
mode=sys.argv[1]
if mode=="full":
    K=int(sys.argv[2]); worst=9; cnt=0
    for k in range(2,K+1):
        for c in range(2,k):
            for w in range(1,c//2+1):
                M,m0=check(k,c,w); cnt+=1
                if k<=200:
                    v=truesum(k,c,w,m0); worst=min(worst,v); assert v>=1
    print("full ok",K,cnt,"worst true sum (k<=200)",worst)
else:
    random.seed(5); worst=9
    for _ in range(int(sys.argv[2])):
        k=random.choice([10**3,10**4,10**5,10**6,10**8,random.randint(3,10**7)])
        c=random.randint(2,k-1); 
        wmax=c//2
        w=random.choice([1,2,3,random.randint(1,wmax),wmax,max(1,int(sqrt(c))),max(1,c//random.randint(2,50))])
        w=min(max(1,w),wmax)
        M,m0=check(k,c,w)
        if m0<=20000:
            v=truesum(k,c,w,m0); worst=min(worst,v); assert v>=1
    print("random ok, worst true sum",worst)
