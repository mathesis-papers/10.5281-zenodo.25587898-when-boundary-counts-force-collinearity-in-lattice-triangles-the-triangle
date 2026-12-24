"""Run with Python 3.9 or later. All calculations are over the integers."""
from math import gcd

def interior(b, a, h):
    # Strict inequalities a*j < h*i < a*j + b*(h-j).
    return [(i, j) for j in range(1, h)
            for i in range(a*j//h + 1, (a*j + b*(h-j)-1)//h + 1)]

def collinear(points):
    if len(points) < 3:
        return True
    (u,v),(s,t) = points[:2]
    return all((s-u)*(y-v) == (t-v)*(x-u) for x,y in points[2:])

def predicted(n,k):
    if n % 2:
        return (n,k) == (9,1)
    return n//2-k in (1,2,3) and (n,k) not in {(8,3),(12,3),(12,4)}

def hull(points):
    ordered = sorted(set(points))
    def half(seq):
        row = []
        for x,y in seq:
            while len(row) >= 2:
                (a,b),(c,d) = row[-2:]
                if (c-a)*(y-b) > (d-b)*(x-a):
                    break
                row.pop()
            row.append((x,y))
        return row[:-1]
    return half(ordered) + half(reversed(ordered))

def polygons():
    count = 0
    for k in range(3,51):
        for n in range(3,2*k+7):
            if n == 3:
                points = [(0,-1),(1,1),(k+1,0)]
            else:
                u = min(n-4,k+1)
                v = n-4-u
                points = [(0,0),(k+1,0),(0,-1),(u,-1),(0,1),(v,1)]
            vertices = hull(points)
            edges = list(zip(vertices,vertices[1:]+vertices[:1]))
            boundary = sum(gcd(a-c,b-d) for (a,b),(c,d) in edges)
            inside = [i for i in range(k+2)
                      if all((c-a)*(-b) > (d-b)*(i-a) for (a,b),(c,d) in edges)]
            if boundary != n or inside != list(range(1,k+1)):
                raise ArithmeticError((n,k,vertices,boundary,inside))
            count += 1
    print("Convex polygon constructions for 3 <= k <= 50:",count)

def main():
    count = 0
    mixed = []
    for n in range(6,51):
        for k in range(1,51):
            d = 2*k+n-2
            outcomes = set()
            forms = set()
            # A largest edge has content b. An integral shear reduces a modulo h.
            for b in range((n+2)//3,n-1):
                h,rem = divmod(d,b)
                if rem:
                    continue
                for a in range(h):
                    x,y = gcd(a,h),gcd(a-b,h)
                    if b+x+y != n or max(x,y)>b:
                        continue
                    p = interior(b,a,h)
                    if len(p)!=k:
                        raise ArithmeticError((b,a,h,p))
                    outcomes.add(collinear(p))
                    forms.add((b,min(a,(b-a)%h),h))
                    count += 1
            if (outcomes == {True}) != predicted(n,k):
                raise ArithmeticError((n,k,outcomes))
            if True in outcomes and len(forms) != len(outcomes):
                raise ArithmeticError((n,k,forms))
            if n==6 and (bool(outcomes)!=(k%2==0 or k%3==1) or (k>=3 and True in outcomes)):
                raise ArithmeticError((n,k,outcomes))
            if len(outcomes)==2:
                mixed.append((n,k))
    if mixed != [(8,3),(12,3),(12,4)]:
        raise ArithmeticError(mixed)
    print("6 <= n <= 50, 1 <= k <= 50. Normalized triangles counted with multiplicity:", count)
    print("Pairs admitting both kinds of interior configuration:", mixed)

if __name__ == "__main__":
    main()
    polygons()
