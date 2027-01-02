import sys; sys.path.insert(0,'phase51')
from f27 import *
import random, itertools
ZERO3=(ZERO,ZERO,ZERO); Z6=(ZERO,)*6
def addv(u,v): return tuple(add(u[i],v[i]) for i in range(len(u)))
def scalv(c,u): return tuple(mul(c,u[i]) for i in range(len(u)))
def is_zero_v(u): return all(x==ZERO for x in u)
def rref_rank_and_basis(vecs):
    # vecs: list of row tuples over F27 -> return (rank, basis_rows)
    M=[list(v) for v in vecs]; rows=len(M); cols=len(M[0]) if rows else 0; r=0; basis=[]
    for c in range(cols):
        piv=None
        for i in range(r,rows):
            if M[i][c]!=ZERO: piv=i; break
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        inv=pow_field(M[r][c],26)
        M[r]=[mul(v,inv) for v in M[r]]
        for i in range(rows):
            if i!=r and M[i][c]!=ZERO:
                f=M[i][c]
                M[i]=[sub(M[i][j],mul(f,M[r][j])) for j in range(cols)]
        basis.append(tuple(M[r])); r+=1
    return r,basis
def in_span(v,basis):
    r,_=rref_rank_and_basis(basis+[v]); return r==len(basis)
def dot_sig(u,w): return add(mul(u[0],sigma(w[0])),mul(u[1],sigma(w[1])))
def phi1(x,y): return dot_sig(x[0:2],y[0:2])
def phi2(x,y): return dot_sig(x[2:4],y[2:4])
def phi3(x,y): return add(dot_sig(x[2:4],y[4:6]), dot_sig(x[4:6],y[2:4]))
def Tlam(u,lam): return (mul(lam,u[1]), u[0])
def Tlam3(x,lam): return Tlam(x[0:2],lam)+Tlam(x[2:4],lam)+Tlam(x[4:6],lam)
def S_closure_basis(gens,lam):
    # basis (RREF) of S-span of gens under blockwise T_lambda; S=F27[x]/(x^2-lam)
    span=list(gens); changed=True
    while changed:
        changed=False
        for g in list(span):
            t=Tlam3(g,lam)
            if not in_span(t,span):
                span.append(t); changed=True
    _,basis=rref_rank_and_basis(span)
    return basis
def all_combos(basis):
    out=[]
    for coeffs in itertools.product(ELEMENTS,repeat=len(basis)):
        s=(ZERO,)*len(basis[0])
        for c,b in zip(coeffs,basis): s=addv(s,scalv(c,b))
        out.append(s)
    return out
def rank(M):
    return rref_rank_and_basis(M)[0]
def analyze(basis):
    k=len(basis)
    G1=[[phi1(basis[a],basis[b]) for b in range(k)] for a in range(k)]
    G2=[[phi2(basis[a],basis[b]) for b in range(k)] for a in range(k)]
    G3=[[phi3(basis[a],basis[b]) for b in range(k)] for a in range(k)]
    Gamma=[G1[a]+G2[a]+G3[a] for a in range(k)]
    Gt=[[G1[b][a] for b in range(k)]+[G2[b][a] for b in range(k)]+[G3[b][a] for b in range(k)] for a in range(k)]
    return G1,G2,G3,rank(Gamma),rank(Gt),k
def hull_and_L(basis):
    # brute force over t in F27^k ; z = sum t_a b_a
    k=len(basis); H=set(); L=set()
    for t in itertools.product(ELEMENTS,repeat=k):
        z=Z6
        for c,b in zip(t,basis): z=addv(z,scalv(c,b))
        if t==(ZERO,)*k: continue
        if all((phi1(b,z),phi2(b,z),phi3(b,z))==ZERO3 for b in basis): H.add(z)   # right slot
        if all((phi1(z,b),phi2(z,b),phi3(z,b))==ZERO3 for b in basis): L.add(z)   # left slot
    return H,L
