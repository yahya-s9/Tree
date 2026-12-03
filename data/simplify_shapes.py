# Shape simplification for the web map: Douglas-Peucker per ring, coordinates to 0.01 degrees.
TOL = 0.03
def _dp(pts, t):
    if len(pts) < 3: return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True; stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop(); (x1, y1), (x2, y2) = pts[a], pts[b]; dx, dy = x2 - x1, y2 - y1; n = (dx * dx + dy * dy) ** .5
        best, bi = -1, -1
        for i in range(a + 1, b):
            x, y = pts[i]
            d = abs(dy * x - dx * y + x2 * y1 - y2 * x1) / n if n else ((x - x1) ** 2 + (y - y1) ** 2) ** .5
            if d > best: best, bi = d, i
        if best > t: keep[bi] = True; stack += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]
def _ring(r):
    s = [[round(x, 2), round(y, 2)] for x, y in _dp(r, TOL)]
    s = [p for i, p in enumerate(s) if i == 0 or p != s[i - 1]]
    return s if len(s) >= 4 else None
def simplify_feature(g):
    """A Polygon or MultiPolygon geometry -> list of simplified polygons (MultiPolygon coordinates)."""
    if not g: return None
    polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    out = []
    for poly in polys:
        rs = [_ring(r) for r in poly]
        if rs[0]: out.append([r for r in rs if r])
    if not out:   # a tiny island region: keep its largest ring, rounded
        big = max((p[0] for p in polys), key=len); out = [[[[round(x, 2), round(y, 2)] for x, y in big]]]
    return out
