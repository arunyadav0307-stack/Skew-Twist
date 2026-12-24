import sys; sys.path.insert(0,'phase51')
from f27 import *
import itertools
ZERO3=(ZERO,ZERO,ZERO); Z6=(ZERO,)*6
def addv(u,v): return tuple(add(u[i],v[i]) for i in range(len(u)))
def scalv(c,u): return tuple(mul(c,u[i]) for i in range(len(u)))
def rank_good(M):
    M=[row[:] for row in M]; rows=len(M); cols=len(M[0]); r=0
    for c in range(cols):
        piv=None
        for i in range(r,rows):
            if M[i][c]!=ZERO: piv=i; break
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        inv=pow_field(M[r][c],25)
        M[r]=[mul(v,inv) for v in M[r]]
        for i in range(rows):
            if i!=r and M[i][c]!=ZERO:
                f=M[i][c]
                M[i]=[sub(M[i][j],mul(f,M[r][j])) for j in range(cols)]
        r+=1
    return r
def basis_of(vecs):
    M=[list(v) for v in vecs]; rows=len(M); cols=len(M[0]); r=0; basis=[]
    for c in range(cols):
        piv=None
        for i in range(r,rows):
            if M[i][c]!=ZERO: piv=i; break
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        inv=pow_field(M[r][c],25)
        M[r]=[mul(v,inv) for v in M[r]]
        for i in range(rows):
            if i!=r and M[i][c]!=ZERO:
                f=M[i][c]
                M[i]=[sub(M[i][j],mul(f,M[r][j])) for j in range(cols)]
        basis.append(tuple(M[r])); r+=1
    return basis
def dot_sig(u,w): return add(mul(u[0],sigma(w[0])),mul(u[1],sigma(w[1])))
def phi1(x,y): return dot_sig(x[0:2],y[0:2])
def phi2(x,y): return dot_sig(x[2:4],y[2:4])
def phi3(x,y): return add(dot_sig(x[2:4],y[4:6]), dot_sig(x[4:6],y[2:4]))
def phi_all(x,y): return (phi1(x,y),phi2(x,y),phi3(x,y))
def Tlam(u,lam): return (mul(lam,u[1]), u[0])
def Tlam3(x,lam): return Tlam(x[0:2],lam)+Tlam(x[2:4],lam)+Tlam(x[4:6],lam)
def s_mul(p,q,lam):
    return (add(mul(p[0],q[0]),mul(lam,mul(p[1],q[1]))), add(mul(p[0],q[1]),mul(p[1],q[0])))

def run_example(e,u,lam,label):
    g1=(ZERO,ZERO)+e+(ZERO,ZERO); g2=(ZERO,ZERO)+(ZERO,ZERO)+u
    span=[g1,g2]; changed=True
    while changed:
        changed=False
        for g in list(span):
            t=Tlam3(g,lam)
            if t not in span: span.append(t); changed=True
    basis=basis_of(span); k=len(basis)
    Cset=set()
    for coeffs in itertools.product(ELEMENTS,repeat=k):
        s=Z6
        for c,b in zip(coeffs,basis): s=addv(s,scalv(c,b))
        Cset.add(s)
    inv_ok=all(Tlam3(c,lam) in Cset for c in Cset)
    G1=[[phi1(basis[a],basis[b]) for b in range(k)] for a in range(k)]
    G2=[[phi2(basis[a],basis[b]) for b in range(k)] for a in range(k)]
    G3=[[phi3(basis[a],basis[b]) for b in range(k)] for a in range(k)]
    Gamma=[G1[a]+G2[a]+G3[a] for a in range(k)]
    Gt=[[G1[b][a] for b in range(k)]+[G2[b][a] for b in range(k)]+[G3[b][a] for b in range(k)] for a in range(k)]
    rG=rank_good(Gamma); rGt=rank_good(Gt)
    H=set(); L=set()
    for t in itertools.product(ELEMENTS,repeat=k):
        z=Z6
        for c,b in zip(t,basis): z=addv(z,scalv(c,b))
        if all(phi_all(b,z)==ZERO3 for b in basis): H.add(z)
        if all(phi_all(z,b)==ZERO3 for b in basis): L.add(z)
    dh=0;q=27
    while q**dh<len(H): dh+=1
    dl=0
    while q**dl<len(L): dl+=1
    gen=set()
    for t in itertools.product(ELEMENTS,repeat=k):
        ts=tuple(sigma(x) for x in t)
        prod=[ZERO]*(3*k)
        for a in range(k):
            for cidx in range(3*k):
                prod[cidx]=add(prod[cidx],mul(ts[a],Gt[a][cidx]))
        if all(x==ZERO for x in prod):
            z=Z6
            for c,b in zip(t,basis): z=addv(z,scalv(c,b))
            gen.add(z)
    print(label)
    print("  dim C =",k,"|C| =",len(Cset),"lambda-QT:",inv_ok)
    print("  rank Gamma =",rG," rank Gamma~ =",rGt)
    print("  dim h =",dh," dim L =",dl," h==L:",H==L)
    print("  Thm3.5(a) dim h==k-rankGamma~:",dh==k-rGt," old-formula k-rankGamma==dim h:",k-rG==dh)
    print("  Thm3.5(b) genset==Phi(h):",gen==H)
    return dict(basis=basis,k=k,rG=rG,rGt=rGt,dh=dh,dl=dl,H=H,L=L)

r=(0,0,1); lam=mul(r,r)
e=((2,0,0),(1,2,2)); u=((0,0,1),(1,1,2))
print("lam =",lam,"(expect (0,2,1)); e idempotent?",s_mul(e,e,lam)==e)
print("<e,u> =",dot_sig(e,u),"<u,e> =",dot_sig(u,e))
run_example(e,u,lam,"Phase-5 example rebuilt:")
