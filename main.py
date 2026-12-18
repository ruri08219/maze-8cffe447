import os

_T = bytearray(b"\x03" * 256)
_T[46] = 0
_T[83] = 0
_T[69] = 0
_T = bytes(_T)
_TW = bytearray(256)
_TW[3] = 1
_TW = bytes(_TW)


def _bfs1(grid, W, s, e):
    g = grid
    g[s] = 1
    q = [s]
    ap = q.append
    head = 0
    level_end = 1
    dist = 0
    while head < len(q):
        u = q[head]
        head += 1
        v = u - 1
        if g[v] == 0:
            if v == e:
                return dist + 1
            g[v] = 1
            ap(v)
        v = u + 1
        if g[v] == 0:
            if v == e:
                return dist + 1
            g[v] = 1
            ap(v)
        v = u - W
        if g[v] == 0:
            if v == e:
                return dist + 1
            g[v] = 1
            ap(v)
        v = u + W
        if g[v] == 0:
            if v == e:
                return dist + 1
            g[v] = 1
            ap(v)
        if head == level_end:
            dist += 1
            level_end = len(q)
    return -1


def _e_precheck(grid, W, s, e, cap):
    g = grid
    g[e] = 5
    seen = [e]
    frontier = [e]
    dist = 0
    while frontier:
        nxt = []
        ap = nxt.append
        dist += 1
        for u in frontier:
            v = u - 1
            if g[v] == 0:
                if v == s:
                    return dist
                g[v] = 5
                seen.append(v)
                ap(v)
            v = u + 1
            if g[v] == 0:
                if v == s:
                    return dist
                g[v] = 5
                seen.append(v)
                ap(v)
            v = u - W
            if g[v] == 0:
                if v == s:
                    return dist
                g[v] = 5
                seen.append(v)
                ap(v)
            v = u + W
            if g[v] == 0:
                if v == s:
                    return dist
                g[v] = 5
                seen.append(v)
                ap(v)
        if len(seen) > cap:
            for v in seen:
                g[v] = 0
            return None
        frontier = nxt
    return -1


def _astar(grid, W, s, e, er, ec, cap):
    g = grid
    N = len(g)
    garr = [-1] * N
    R = N // W
    C = W
    rowdist = [abs(r - er) for r in range(R)]
    coldist = [abs(c - ec) for c in range(C)]
    updelta = [0] * R
    downdelta = [0] * R
    for r in range(R):
        if r > 0:
            updelta[r] = rowdist[r - 1] - rowdist[r]
        if r < R - 1:
            downdelta[r] = rowdist[r + 1] - rowdist[r]
    leftdelta = [0] * C
    rightdelta = [0] * C
    for c in range(C):
        if c > 0:
            leftdelta[c] = coldist[c - 1] - coldist[c]
        if c < C - 1:
            rightdelta[c] = coldist[c + 1] - coldist[c]
    hs = rowdist[s // W] + coldist[s % W]
    buckets = [[] for _ in range(hs + 65)]
    buckets[hs].append(s)
    blen = hs + 65
    garr[s] = 0
    g[s] = 2
    f = hs
    fmax = hs
    expansions = 0
    while f <= fmax:
        lst = buckets[f]
        while lst:
            u = lst.pop()
            if g[u] == 1:
                continue
            r, c = divmod(u, W)
            hu = rowdist[r] + coldist[c]
            gu = garr[u]
            if gu + hu != f:
                continue
            g[u] = 1
            if u == e:
                return gu
            expansions += 1
            if cap >= 0 and expansions > cap:
                return None
            ng = gu + 1
            du_ = updelta[r]
            dd = downdelta[r]
            if du_ < dd:
                vt = u - W
                hv = hu + du_
                va = u + W
                av = hu + dd
            else:
                vt = u + W
                hv = hu + dd
                va = u - W
                av = hu + du_
            dl = leftdelta[c]
            dr = rightdelta[c]
            if dl < dr:
                ht = u - 1
                hh = hu + dl
                ha = u + 1
                ah = hu + dr
            else:
                ht = u + 1
                hh = hu + dr
                ha = u - 1
                ah = hu + dl
            gv = g[va]
            if gv == 0:
                garr[va] = ng
                g[va] = 2
                nf = ng + av
                if nf >= blen:
                    buckets.extend([[] for _ in range(nf - blen + 65)])
                    blen = nf + 65
                buckets[nf].append(va)
                if nf > fmax:
                    fmax = nf
            elif gv == 2 and ng < garr[va]:
                garr[va] = ng
                nf = ng + av
                if nf >= blen:
                    buckets.extend([[] for _ in range(nf - blen + 65)])
                    blen = nf + 65
                buckets[nf].append(va)
                if nf > fmax:
                    fmax = nf
            gv = g[ha]
            if gv == 0:
                garr[ha] = ng
                g[ha] = 2
                nf = ng + ah
                if nf >= blen:
                    buckets.extend([[] for _ in range(nf - blen + 65)])
                    blen = nf + 65
                buckets[nf].append(ha)
                if nf > fmax:
                    fmax = nf
            elif gv == 2 and ng < garr[ha]:
                garr[ha] = ng
                nf = ng + ah
                if nf >= blen:
                    buckets.extend([[] for _ in range(nf - blen + 65)])
                    blen = nf + 65
                buckets[nf].append(ha)
                if nf > fmax:
                    fmax = nf
            gv = g[ht]
            if gv == 0:
                garr[ht] = ng
                g[ht] = 2
                nf = ng + hh
                if nf >= blen:
                    buckets.extend([[] for _ in range(nf - blen + 65)])
                    blen = nf + 65
                buckets[nf].append(ht)
                if nf > fmax:
                    fmax = nf
            elif gv == 2 and ng < garr[ht]:
                garr[ht] = ng
                nf = ng + hh
                if nf >= blen:
                    buckets.extend([[] for _ in range(nf - blen + 65)])
                    blen = nf + 65
                buckets[nf].append(ht)
                if nf > fmax:
                    fmax = nf
            gv = g[vt]
            if gv == 0:
                garr[vt] = ng
                g[vt] = 2
                nf = ng + hv
                if nf >= blen:
                    buckets.extend([[] for _ in range(nf - blen + 65)])
                    blen = nf + 65
                buckets[nf].append(vt)
                if nf > fmax:
                    fmax = nf
            elif gv == 2 and ng < garr[vt]:
                garr[vt] = ng
                nf = ng + hv
                if nf >= blen:
                    buckets.extend([[] for _ in range(nf - blen + 65)])
                    blen = nf + 65
                buckets[nf].append(vt)
                if nf > fmax:
                    fmax = nf
        f += 1
    return -1


def _build(chunk, R, C, stride):
    W = C + 2
    grid = bytearray(b"\x03" * (W * (R + 2)))
    tr = chunk.translate(_T)
    base = W + 1
    for r in range(R):
        o = base + r * W
        so = r * stride
        grid[o:o + C] = tr[so:so + C]
    return grid, W, base


def _spanning(chunk, grid, W, base, R, C, stride):
    if C >= 16:
        need = C - 1
        cnt = chunk.count
        for r in range(1, R - 1):
            so = r * stride
            if cnt(b"#", so, so + C) >= need:
                return True
    if R >= 16:
        w = int.from_bytes(bytes(grid).translate(_TW))
        mask_row = b"\x00\x00" + b"\x01" * (C - 2) + b"\x00\x00"
        w &= int.from_bytes(mask_row * (R + 2))
        w8 = W << 3
        K = R - 1
        r = w & (w << w8)
        cur = 2
        step = w8 * 2
        while cur * 2 <= K:
            r &= r << step
            cur *= 2
            step *= 2
        if cur < K:
            r &= r << (w8 * (K - cur))
        if r:
            return True
    return False


def _solve(chunk):
    if chunk.endswith(b"\n"):
        chunk = chunk[:-1]
    nl = chunk.find(b"\n")
    if nl < 0:
        C = len(chunk)
        R = 1
    else:
        C = nl
        R = chunk.count(b"\n") + 1
    spos = chunk.find(b"S")
    epos = chunk.find(b"E")
    stride = C + 1
    sr, sc = divmod(spos, stride)
    er, ec = divmod(epos, stride)
    dman = abs(sr - er) + abs(sc - ec)
    walls = chunk.count(b"#")
    if walls == 0:
        return dman
    if R == 1 or C == 1:
        lo = spos if spos < epos else epos
        hi = epos if spos < epos else spos
        return dman if chunk.find(b"#", lo, hi) < 0 else -1
    if dman == 1:
        return 1
    grid, W, base = _build(chunk, R, C, stride)
    s = base + sr * W + sc
    e = base + er * W + ec
    cells = R * C
    if walls * 100 >= cells * 48:
        return _bfs1(grid, W, s, e)
    open_cells = cells - walls
    if open_cells >= 4000 and _spanning(chunk, grid, W, base, R, C, stride):
        return _bfs1(grid, W, s, e)
    pre = _e_precheck(grid, W, s, e, 1500)
    if pre is not None:
        return pre
    cap = open_cells * 30 // 100 if open_cells >= 4000 else -1
    ans = _astar(grid, W, s, e, er + 1, ec + 1, cap)
    if ans is None:
        grid, W, base = _build(chunk, R, C, stride)
        return _bfs1(grid, W, s, e)
    return ans


def main():
    outp = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    names = [n for n in names if n.endswith(".in")] or names
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        oid = name[:-3] if name.endswith(".in") else name
        outp = "/output/" + oid + ".out"
    else:
        import sys
        data = sys.stdin.buffer.read()
    ans = []
    ap = ans.append
    for chunk in data.split(b"\n\n"):
        if chunk:
            ap(str(_solve(chunk)))
    out = ("\n".join(ans) + "\n").encode() if ans else b""
    if outp is not None:
        os.makedirs("/output", exist_ok=True)
        with open(outp, "wb") as fh:
            fh.write(out)
    else:
        import sys
        sys.stdout.buffer.write(out)


main()
