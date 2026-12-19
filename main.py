
import os
import sys

sys.setrecursionlimit(10000)
PEERS = {}
UNITS = {}
# Domain masks fit in a byte (N <= 8): popcount / bit-length by table
# lookup instead of a method call in the propagation hot loop.
POP = [i.bit_count() for i in range(256)]
LEN = [i.bit_length() for i in range(256)]

def setup(n):
    if n in PEERS:
        return
    peers = []
    units = []
    for r in range(n):
        units.append(tuple(r * n + c for c in range(n)))
        units.append(tuple(rr * n + r for rr in range(n)))
    for i in range(n * n):
        r, c = divmod(i, n)
        peers.append(tuple(
            [r * n + cc for cc in range(n) if cc != c]
            + [rr * n + c for rr in range(n) if rr != r]))
    PEERS[n] = peers
    UNITS[n] = units

def solve(n, giv, ineq):
    setup(n)
    peers = PEERS[n]
    units = UNITS[n]
    m = n * n
    full = (1 << n) - 1
    less = [[] for _ in range(m)]     # less[a]: cells that must exceed a
    greater = [[] for _ in range(m)]  # greater[b]: cells that must stay below b
    deg = [0] * m
    for a, b in ineq:
        less[a].append(b)
        greater[b].append(a)
        deg[a] += 1
        deg[b] += 1
    factor = [1.0 / (1 + d) for d in deg]
    dom = [full] * m
    seed = []
    for i, v in enumerate(giv):
        if v:
            dom[i] = 1 << (v - 1)
            seed.append(i)
    for a, b in ineq:
        seed.append(a)
        seed.append(b)

    def prop(dom, sing, stack, peers=peers, less=less, greater=greater,
             LEN=LEN, n=n, m=m):
        
        inq = bytearray(m)
        for i in stack:
            inq[i] = 1
        while stack:
            i = stack.pop()
            inq[i] = 0
            d = dom[i]
            if not d:
                return False
            if d & (d - 1) == 0 and not sing[i]:
                sing[i] = 1
                for p in peers[i]:
                    if dom[p] & d:
                        dom[p] &= ~d
                        if not dom[p]:
                            return False
                        if not inq[p]:
                            stack.append(p)
                            inq[p] = 1
            lo = LEN[d & -d]  # smallest value still possible
            if lo > 1:
                cut = (1 << lo) - 1     # partners must exceed lo
                for b in less[i]:
                    if dom[b] & cut:
                        dom[b] &= ~cut
                        if not dom[b]:
                            return False
                        if not inq[b]:
                            stack.append(b)
                            inq[b] = 1
            hi = LEN[d]                 # largest value still possible
            if hi < n:
                keep = (1 << (hi - 1)) - 1  # partners must stay below hi
                for a in greater[i]:
                    if dom[a] & ~keep:
                        dom[a] &= keep
                        if not dom[a]:
                            return False
                        if not inq[a]:
                            stack.append(a)
                            inq[a] = 1
        return True

    def hidden(dom, units=units, full=full):
        
        changed = None
        for unit in units:
            ones = 0
            twos = 0
            sing = 0
            for i in unit:
                d = dom[i]
                twos |= ones & d
                ones ^= d
                if d & (d - 1) == 0:
                    if sing & d:
                        return False
                    sing |= d
            if ones | twos != full:
                return False
            hb = ones & ~twos & ~sing  # values with exactly one home
            while hb:
                b = hb & -hb
                hb ^= b
                for i in unit:
                    if dom[i] & b:
                        if dom[i] != b:
                            dom[i] = b
                            if changed is None:
                                changed = [i]
                            else:
                                changed.append(i)
                        break
        return changed

    def dfs(dom, sing, stack):
        while True:
            if not prop(dom, sing, stack):
                return None
            h = hidden(dom)
            if h is False:
                return None
            if h is None:
                break
            stack = h
        best = -1
        best_score = None
        for i in range(m):
            c = POP[dom[i]]
            if c > 1:
                s = c * factor[i]
                if best_score is None or s < best_score:
                    best = i
                    best_score = s
        if best < 0:
            return dom
        d = dom[best]
        vals = []
        while d:
            b = d & -d
            d ^= b
            vals.append(b)
        # Values ascending, no least-constraining scoring: profiling the
        # local suite showed the peer-scoring pass cost ~30% of total CPU
        # and did not shrink the search tree enough to pay for itself
        # (suite total 3.07s -> 2.25s with it removed, same solutions).
        for b in vals:
            nd = dom[:]
            ns = bytearray(sing)
            nd[best] = b
            r = dfs(nd, ns, [best])
            if r is not None:
                return r
        return None

    sol = dfs(dom, bytearray(m), seed)
    return [LEN[d] for d in sol]

def main():
    try:
        names = os.listdir('/input')
    except OSError:
        names = []
    if names:
        name = names[0]
        with open('/input/' + name, 'rb') as f:
            data = f.read()
        outpath = '/output/' + name.rsplit('.', 1)[0] + '.out'
    else:
        data = sys.stdin.buffer.read()
        outpath = None
    nums = list(map(int, data.split()))
    pos = 1
    lines = []
    for _ in range(nums[0]):
        n = nums[pos]
        k = nums[pos + 1]
        pos += 2
        giv = nums[pos:pos + n * n]
        pos += n * n
        ineq = []
        for _ in range(k):
            r1, c1, r2, c2 = nums[pos:pos + 4]
            pos += 4
            ineq.append((r1 * n + c1, r2 * n + c2))
        sol = solve(n, giv, ineq)
        for r in range(n):
            lines.append(' '.join(map(str, sol[r * n:(r + 1) * n])))
    out = '\n'.join(lines) + '\n'
    if outpath:
        with open(outpath, 'w') as f:
            f.write(out)
    else:
        sys.stdout.write(out)

main()
