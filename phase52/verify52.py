# Phase 5.2 -- INDEPENDENT verification, fresh implementation (no code reused from phase51).
# F27 = F3[w]/(w^3 - w + 1). Element representation: triple (a,b,c) = a + b*w + c*w^2, coeffs in F3.
# Design choices deliberately different from phase51:
#   * inverse computed by brute-force scan over all 27 elements (no exponentiation)
#   * rank computed two independent ways: (i) largest nonzero minor via Leibniz determinants
#     (ii) column-space dimension by brute-force span enumeration
#   * hull computed by DIRECT membership tests with the A-valued pairing of Definition 2.1
#     (never through the forms phi_i)
import itertools, random
random.seed(52)
F3=(0,1,2)
def f3(x): return x%3
def add(x,y): return (f3(x[0]+y[0]),f3(x[1]+y[1]),f3(x[2]+y[2]))
def neg(x): return (f3(-x[0]),f3(-x[1]),f3(-x[2]))
def sub(x,y): return add(x,neg(y))
def mul(x,y):
    # convolution, then reduce w^3 -> w + 2  (since w^3 = w - 1 = w + 2 in char 3)
    r=[0,0,0,0,0]
    for i in range(3):
        for j in range(3):
            r[i+j]=(r[i+j]+x[i]*y[j])%3
    # r0 + r1 w + r2 w^2 + r3 w^3 + r4 w^4 ; w^3 = 2 + w ; w^4 = 2w + w^2
    c0=(r[0]+2*r[3])%3
    c1=(r[1]+r[3]+2*r[4])%3
    c2=(r[2]+r[4])%3
    return (c0,c1,c2)
ZERO=(0,0,0); ONE=(1,0,0)
ELEMS=[(a,b,c) for a in F3 for b in F3 for c in F3]
INV={}
for x in ELEMS:
    if x==ZERO: continue
    sols=[y for y in ELEMS if mul(x,y)==ONE]
    assert len(sols)==1, (x,sols)
    INV[x]=sols[0]
print(flush=True) if False else print("[field] |F27| =",len(ELEMS),"; every nonzero element has a unique inverse: OK", flush=True)
# field axioms on random samples
for _ in range(400):
    x,y,z=random.choice(ELEMS),random.choice(ELEMS),random.choice(ELEMS)
    assert mul(x,add(y,z))==add(mul(x,y),mul(x,z))
    assert mul(mul(x,y),z)==mul(x,mul(y,z)) and mul(x,y)==mul(y,x)
    assert add(add(x,y),z)==add(x,add(y,z))
print(flush=True) if False else print("[field] commutativity/associativity/distributivity on 400 random triples: OK", flush=True)
def pw(x,n):
    r=ONE
    for _ in range(n): r=mul(r,x)
    return r
assert all((x==ZERO or pw(x,26)==ONE) for x in ELEMS)   # Fermat, as a CHECK
print(flush=True) if False else print("[field] Fermat x^26=1 for all x!=0: OK (consistency of mul)", flush=True)
# irreducibility of the field polynomial w^3 - w + 1 over F3: no roots => irreducible
roots=[t for t in F3 if (t*t*t - t + 1)%3==0]
assert roots==[]
print(flush=True) if False else print("[field] w^3 - w + 1 has no root in F3 => irreducible (cubic): OK", flush=True)
# sigma: x -> x^3
def sigma(x): return mul(mul(x,x),x)
assert all(sigma(add(x,y))==add(sigma(x),sigma(y)) for x in ELEMS for y in ELEMS)
assert all(sigma(mul(x,y))==mul(sigma(x),sigma(y)) for x in ELEMS for y in ELEMS)
assert len(set(sigma(x) for x in ELEMS))==27
assert not all(sigma(sigma(x))==x for x in ELEMS)
assert all(sigma(sigma(sigma(x)))==x for x in ELEMS)
print(flush=True) if False else print("[sigma] x->x^3 is an automorphism of F27, sigma^2 != id, sigma^3 = id: OK", flush=True)
# ---- the reported code data (from PHASE_5_1_SCOPE_CLOSURE.md) ----
# profile coords: 6-tuples of field elements, blocks x=(x1,x2,x3), x^i in F27^2
w=((0,0,1),(1,2,1)); u=((0,0,1),(0,1,0))
b1=(ZERO,ZERO)+w+(ZERO,ZERO)      # (0,w,0)
b2=(ZERO,ZERO)+(ZERO,ZERO)+u     # (0,0,u)
BASIS=[b1,b2]; k=2
print(flush=True) if False else print("[code] b1 =",b1); print(flush=True) if False else print("[code] b2 =",b2, flush=True)
def addv(x,y): return tuple(add(x[i],y[i]) for i in range(6))
def scalv(c,x): return tuple(mul(c,x[i]) for i in range(6))
Z6=(ZERO,)*6
Cset=[]
for c1 in ELEMS:
    for c2 in ELEMS:
        Cset.append(addv(scalv(c1,b1),scalv(c2,b2)))
assert len(set(Cset))==27**2==729
print(flush=True) if False else print("[code] dim_F27 C = 2, |C| = 729: OK (C = span{b1,b2} in profile coords)", flush=True)
# Phi: M -> profile coords, Phi(a|d0+vd1)=(a,d0,d1). C = Phi^{-1}(span{b1,b2}); Phi F-linear by construction.
# ---- pairing DIRECTLY from Definition 2.1 (A-valued), no forms ----
def dmul(p,q):  # (p0+p1 v)(q0+q1 v), v^2=0
    return (mul(p[0],q[0]), add(mul(p[0],q[1]),mul(p[1],q[0])))
def dsigma(p): return (sigma(p[0]),sigma(p[1]))
def pairing(x,y):
    # x,y profile 6-vectors <-> (a | d0+v d1)
    a=x[0:2]; d=(x[2:4],x[4:6])  # d0,d1 in F27^2 ; treat coordinatewise
    a2=y[0:2]; e=(y[2:4],y[4:6])
    # F-part: sum a_i (a2_i)^sigma
    fpart=ZERO
    for i in range(2): fpart=add(fpart,mul(a[i],sigma(a2[i])))
    # D-part: sum (d0_i + v d1_i)((e0_i)^s + v (e1_i)^s) -> (P0, P1) with D-part = P0 + v P1
    P0=ZERO; P1=ZERO
    for i in range(2):
        t=dmul((d[0][i],d[1][i]),(sigma(e[0][i]),sigma(e[1][i])))
        P0=add(P0,t[0]); P1=add(P1,t[1])
    return (fpart,P0,P1)
def is_zero_A(p): return p==(ZERO,ZERO,ZERO)
# spot-check Lemma 2.2 properties on random pairs: left F-linear, right sigma-semilinear
for _ in range(200):
    x=random.choice(Cset); y=random.choice(Cset); al=random.choice(ELEMS)
    assert pairing(scalv(al,x),y)[0]==mul(al,pairing(x,y)[0])
    assert pairing(x,scalv(al,y))[0]==mul(sigma(al),pairing(x,y)[0])
print(flush=True) if False else print("[pairing] Definition 2.1 pairing: left F-linear, right sigma-semilinear (spot-checked on 200 pairs): OK", flush=True)
# ---- hull by DIRECT membership: h = {x in C : <c,x>_kappa = 0 in A for ALL c in C} ----
Csetset=set(Cset)
H=[]
for x in Cset:
    ok=True
    for c in Cset:
        if not is_zero_A(pairing(c,x)): ok=False; break
    if ok: H.append(x)
dimH=0
while 27**dimH < len(H): dimH+=1
assert 27**dimH==len(H)
print(flush=True) if False else print("[hull] direct membership tests over all 729x729 pairs: |h| =",len(H),"=> dim h =",dimH, flush=True)
hspan=[addv(scalv(c,b2),Z6) for c in ELEMS]
print(flush=True) if False else print("[hull] h == span{b2} ?", set(H)==set(hspan), flush=True)
# ---- the three forms DIRECTLY from eq:forms ----
def dot_sig(p,q): return add(mul(p[0],sigma(q[0])),mul(p[1],sigma(q[1])))
def phi1(x,y): return dot_sig(x[0:2],y[0:2])
def phi2(x,y): return dot_sig(x[2:4],y[2:4])
def phi3(x,y): return add(dot_sig(x[2:4],y[4:6]),dot_sig(x[4:6],y[2:4]))
# Lemma 2.5 spot-check (independent): pairing == (phi1, phi2, phi3)
for _ in range(200):
    x=random.choice(Cset); y=random.choice(Cset)
    assert pairing(x,y)==(phi1(x,y),phi2(x,y),phi3(x,y))
print(flush=True) if False else print("[forms] pairing == (phi1,phi2,phi3) on 200 random pairs: OK (Lemma 2.5)", flush=True)
# old LEFT-slot set L = {x in C : phi_i(x,c)=0 for all c in C, i=1,2,3}
L=[]
for x in Cset:
    ok=True
    for c in Cset:
        if (phi1(x,c),phi2(x,c),phi3(x,c))!=(ZERO,ZERO,ZERO): ok=False; break
    if ok: L.append(x)
dimL=0
while 27**dimL < len(L): dimL+=1
assert 27**dimL==len(L)
print(flush=True) if False else print("[L] old left-slot set: |L| =",len(L),"=> dim L =",dimL,"; h == L ?",set(H)==set(L), flush=True)
# ---- Gram matrices ----
G1=[[phi1(BASIS[a],BASIS[b]) for b in range(k)] for a in range(k)]
G2=[[phi2(BASIS[a],BASIS[b]) for b in range(k)] for a in range(k)]
G3=[[phi3(BASIS[a],BASIS[b]) for b in range(k)] for a in range(k)]
print(flush=True) if False else print("[Gram] G1 =",G1); print(flush=True) if False else print("[Gram] G2 =",G2); print(flush=True) if False else print("[Gram] G3 =",G3, flush=True)
Gamma=[G1[a]+G2[a]+G3[a] for a in range(k)]
Gt=[[G1[b][a] for b in range(k)]+[G2[b][a] for b in range(k)]+[G3[b][a] for b in range(k)] for a in range(k)]
print(flush=True) if False else print("[Gram] Gamma (rows) =",Gamma); print(flush=True) if False else print("[Gram] Gamma~ (rows) =",Gt, flush=True)
# ---- rank, TWO independent methods ----
def det2(m):
    return sub(mul(m[0][0],m[1][1]),mul(m[0][1],m[1][0]))
def rank_minors(M):
    # rank = largest r such that some r x r minor has nonzero determinant (Leibniz/brute force)
    rows=len(M); cols=len(M[0]); best=0
    for r in range(1,min(rows,cols)+1):
        found=False
        for ri in itertools.combinations(range(rows),r):
            for ci in itertools.combinations(range(cols),r):
                minor=[[M[a][b] for b in ci] for a in ri]
                # determinant by Leibniz formula, brute force over permutations
                det=ZERO
                for perm in itertools.permutations(range(r)):
                    term=ONE
                    for idx in range(r): term=mul(term,minor[idx][perm[idx]])
                    # sign of permutation
                    inv=0
                    for i in range(r):
                        for j in range(i+1,r):
                            if perm[i]>perm[j]: inv+=1
                    if inv%2: term=neg(term)
                    det=add(det,term)
                if det!=ZERO: found=True; break
            if found: break
        if found: best=r
    return best
def rank_span(M):
    # column-space dimension by INCREMENTAL closure of the span of columns
    rows=len(M); cols=len(M[0])
    cols_list=[[M[a][b] for a in range(rows)] for b in range(cols)]
    span={tuple(ZERO for _ in range(rows))}
    for col in cols_list:
        newset=set(span)
        for v in span:
            for c in ELEMS:
                newset.add(tuple(add(v[i],mul(c,col[i])) for i in range(rows)))
        span=newset
    d=0
    while 27**d < len(span): d+=1
    assert 27**d==len(span)
    return d
print(flush=True) if False else print("[rank] Gamma : minors =",rank_minors(Gamma)," span-enum =",rank_span(Gamma), flush=True)
print(flush=True) if False else print("[rank] Gamma~: minors =",rank_minors(Gt)," span-enum =",rank_span(Gt), flush=True)
assert rank_minors(Gamma)==rank_span(Gamma)==2
assert rank_minors(Gt)==rank_span(Gt)==1
print(flush=True) if False else print("[rank] rank Gamma = 2 != 1 = rank Gamma~ : CONFIRMED by two independent methods", flush=True)
print(flush=True) if False else print("[theorem] dim h =",dimH,"== k - rank Gamma~ =",k-rank_minors(Gt),":",dimH==k-rank_minors(Gt), flush=True)
print(flush=True) if False else print("[old form] k - rank Gamma =",k-rank_minors(Gamma),"== dim h ?",k-rank_minors(Gamma)==dimH, flush=True)
print(flush=True) if False else print("[L-formula] dim L =",dimL,"== k - rank Gamma =",k-rank_minors(Gamma),":",dimL==k-rank_minors(Gamma), flush=True)
# ---- lambda and QT invariance ----
def Tlam(p,lam): return (mul(lam,p[1]),p[0])
def Tlam3(x,lam): return Tlam(x[0:2],lam)+Tlam(x[2:4],lam)+Tlam(x[4:6],lam)
inv_lams=[]
for lam in ELEMS:
    if lam==ZERO: continue
    if all(Tlam3(z,lam) in Csetset for z in Cset): inv_lams.append(lam)
print(flush=True) if False else print("[QT] lambda in F27^* making C T_lambda-invariant:",inv_lams if inv_lams else "NONE", flush=True)
# deterministic eigenvector criterion (derived by hand): need lam=(w0/w1)^2=(u0/u1)^2
w0,w1=w; u0,u1=u
lam_w=mul(mul(w0,INV[w1]),mul(w0,INV[w1]))
lam_u=mul(mul(u0,INV[u1]),mul(u0,INV[u1]))
print(flush=True) if False else print("[QT] candidate lambda from w-eigenvector criterion:",lam_w,"; from u:",lam_u,"; equal?",lam_w==lam_u, flush=True)
# T_lambda-invariance of the three reported values from Phase 5.1, for the record
for lam in [(1,0,0),(0,2,1),(1,1,0)]:
    print(flush=True) if False else print("[QT]   direct test lambda =",lam,": invariant?",all(Tlam3(z,lam) in Csetset for z in Cset), flush=True)
