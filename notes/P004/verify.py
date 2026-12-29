"""Exact interval certificate for P004. All accepted comparisons are rational."""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt

D = 10**24


def require(condition, label):
    if not condition:
        raise ValueError(label)


def root_bounds(x):
    y = isqrt(int(x*D*D))
    return Q(y,D), Q(y+1,D)


@lru_cache(None)
def tanh(x):
    # Enclose exp(x/16) in units 1/D, then raise the bounds to power 32.
    require(0 <= x <= 64, "tanh domain")
    u, v = x.numerator, 16*x.denominator
    lo = hi = a = b = D
    for j in range(1,49):
        a = a*u//(v*j)
        b = -((-b*u)//(v*j))
        lo += a
        hi += b
    hi += 2*((b*u+49*v-1)//(49*v))
    def transform(z):
        return Q(z**32-D**32, z**32+D**32)
    return (Q(int(D*transform(lo)),D), Q(int(D*transform(hi))+1,D))


L, H = root_bounds(Q(6))


def functions(x):
    lo, hi = tanh(x)
    a = root_bounds(1+3*lo*lo)[0]
    b = root_bounds(1+3*hi*hi)[1]
    return (L*lo+a, H*hi+b), (L*lo-b, H*hi-a)


def K(s,z):
    f = functions(z)[0]
    g = functions(s*z)[1]
    return s*g[0]-f[1], s*g[1]-f[0]


def bracket():
    low, high = Q("5.0252659047"), Q("5.0252659048")
    left, right = Q("0.125"), Q("0.47")
    require(functions(low*left)[1][1] < 0, "left tail")
    require(low*(H-2) < functions(right)[0][0], "right tail")
    bound = 12*(low**3+1)

    def cover(a,b,fa,fb,depth):
        require(fa < 0 and fb < 0, "endpoint sign")
        if max(fa,fb) + bound*(b-a)**2/8 < 0:
            return 1
        require(depth < 50, "insufficient precision")
        m = (a+b)/2
        fm = K(low,m)[1]
        return cover(a,m,fa,fm,depth+1)+cover(m,b,fm,fb,depth+1)

    count = cover(left,right,K(low,left)[1],K(low,right)[1],0)
    require(K(high,Q("0.3427823795"))[0] > 0, "upper witness")
    print(f"Lower certificate: both tails and {count} subintervals")
    print("5.0252659047 < threshold < 5.0252659048")


if __name__ == "__main__":
    bracket()


def cycle(s, neg, pos, large, gamma, offset):
    require(all(type(i) is int and i > 0 for i in (s, neg, pos, large, offset))
            and s > 1, "positive integer sample parameters")
    require(isinstance(gamma, Q) and 0 < gamma < 2, "normalized step")
    # Use the unnormalised gradient. The common factor cancels in T.
    def grad(w):
        t, u = tanh(w/2), tanh(s*w/2)
        return tuple(((neg+pos)*t[i]+neg-pos+large*s*(u[i]-1))/2 for i in (0,1))

    def curvature(w):
        t, u = tanh(w/2), tanh(s*w/2)
        return tuple(((neg+pos)*(1-t[i]**2)+large*s*s*(1-u[i]**2))/4 for i in (1,0))

    a,b = Q(0),Q(1)
    require(grad(a)[1]<0<grad(b)[0], "root bracket")
    for _ in range(44):
        m=(a+b)/2
        lo,hi=grad(m)
        if hi<0:
            a=m
        elif lo>0:
            b=m
        else:
            raise ValueError("root precision")
    # h decreases on the positive axis.
    rate=(gamma/curvature(a)[1], gamma/curvature(b)[0])

    def step(l,r):
        lower,upper=grad(l)[0],grad(r)[1]
        products=[g*h for g in (lower,upper) for h in rate]
        return l-max(products),r-min(products)

    def twice(w):
        l,r=step(*step(w,w))
        return l-w,r-w

    left,right=a-Q(offset,2500),a-Q(offset-1,2500)
    require(0<left<right<a and twice(left)[1]<0<twice(right)[0], "two-cycle")
    print(f"ratio {s}: cycle at gamma={float(gamma):.5f}")


if __name__ == "__main__":
    for s,neg,pos,large,units,offset in [
        (6,332929,629316,37756,198431,806),
        (7,339087,621442,39471,194983,931),
        (8,345735,614184,40080,190914,961),
        (10,358530,601788,39682,182810,934),
        (16,387913,576925,35162,164542,768),
        (32,426986,547654,25360,142151,499),
    ]:
        cycle(s,neg,pos,large,Q(units,100000),offset)
