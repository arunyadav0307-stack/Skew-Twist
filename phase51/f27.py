# F27 = F3[w]/<w^3 - w + 1>, elements (a,b,c) = a + bw + cw^2, coeffs in F3.
# w^3 = w - 1 (mod 3: w^3 = w + 2). sigma: x -> x^3 (kappa=1, p=3, m=3).
def add(x,y): return ((x[0]+y[0])%3,(x[1]+y[1])%3,(x[2]+y[2])%3)
def sub(x,y): return ((x[0]-y[0])%3,(x[1]-y[1])%3,(x[2]-y[2])%3)
def mul(x,y):
    a,b,c = x; d,e,f = y
    # (a+bw+cw^2)(d+ew+fw^2) = ad + (ae+bd)w + (af+be+cd)w^2 + (bf+ce)w^3 + cf*w^4
    # w^3 = w-1 = 2+w ; w^4 = w^2 - w = 2w + w^2
    r0 = a*d
    r1 = a*e + b*d
    r2 = a*f + b*e + c*d
    r3 = b*f + c*e
    r4 = c*f
    # reduce: w^3 -> (2,1,0); w^4 -> (0,2,1)
    return ((r0 + 2*r3)%3, (r1 + r3 + 2*r4)%3, (r2 + r4)%3)
def scal(c,x): return ((c*x[0])%3,(c*x[1])%3,(c*x[2])%3)
ZERO=(0,0,0); ONE=(1,0,0); W=(0,1,0)
def sigma(x): return mul(mul(x,x),x)          # x -> x^3
def sigma2(x): return sigma(sigma(x))
def pow_field(x,n):
    r=ONE
    for _ in range(n): r=mul(r,x)
    return r
ELEMENTS=[(a,b,c) for a in range(3) for b in range(3) for c in range(3)]
def rank(M):
    # rank over F27 of matrix M (list of rows, each row list of field elements)
    M=[row[:] for row in M]; rows=len(M); cols=len(M[0]); r=0
    for c in range(cols):
        piv=None
        for i in range(r,rows):
            if M[i][c]!=ZERO: piv=i; break
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        inv=pow_field(M[r][c],26)   # x^26 = 1/x in F27*
        M[r]=[mul(v,inv) for v in M[r]]
        for i in range(rows):
            if i!=r and M[i][c]!=ZERO:
                f=M[i][c]
                M[i]=[sub(M[i][j],mul(f,M[r][j])) for j in range(cols)]
        r+=1
    return r
