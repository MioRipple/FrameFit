"""Protect a source rectangle under CSS object-fit: cover. Integer inputs, exact math."""
from fractions import Fraction as F
from math import ceil, floor
import json
import sys


def vector(seq, n):
    if not isinstance(seq, list) or len(seq) != n or any(
            type(x) is not int or not 0 <= x <= 10**8 for x in seq):
        raise ValueError(f"Expected {n} nonnegative integers up to 10^8")
    return seq


def interval(a, b, size, near, far, overflow):
    if not overflow:
        return (F(0), F(1)) if near <= a and b <= size - far else (F(1), F(0))
    return max(F(0), (b - size + far) / overflow), min(F(1), (a - near) / overflow)


def position(pair):
    ticks = []
    for lo, hi in pair:
        first, last = ceil(lo * 10000), floor(hi * 10000)
        if first > last:
            return None
        ticks.append((first + last) // 2)
    return " ".join(f"{n // 100}.{n % 100:02d}%" for n in ticks)


def plan(data):
    if not isinstance(data, dict) or set(data) != {"source", "protected", "views"}:
        raise ValueError("Expected source, protected and views")
    w, h = vector(data["source"], 2)
    x, y, u, v = vector(data["protected"], 4)
    if not (x < u <= w and y < v <= h):
        raise ValueError("Invalid protected rectangle")
    views = data["views"]
    if not isinstance(views, dict) or not views or len(views) > 1000:
        raise ValueError("Expected 1 to 1000 views")
    windows = {}
    failed = {}
    for name, spec in views.items():
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Missing view name")
        width, height, l, t, r, b = vector(spec, 6)
        if l + r >= width or t + b >= height:
            raise ValueError("Empty box or safe area")
        s = max(F(width, w), F(height, h))
        pair = (interval(x*s, u*s, width, l, r, w*s - width),
                interval(y*s, v*s, height, t, b, h*s - height))
        windows[name] = pair
        for axis, (lo, hi) in zip("xy", pair):
            if lo > hi:
                failed.setdefault(name, []).append(axis)
    if failed:
        return {"result": "change-layout", "blocked": failed}
    shared, bounds = [], {}
    for i, axis in enumerate("xy"):
        low = max(views, key=lambda k: windows[k][i][0])
        high = min(views, key=lambda k: windows[k][i][1])
        a, b = windows[low][i][0], windows[high][i][1]
        shared.append((a, b))
        bounds[axis] = {"minimum": [low, str(a)], "maximum": [high, str(b)]}
    common = position(shared)
    if common:
        return {"result": "shared", "position": common, "limits": bounds}
    local = {k: position(p) for k, p in windows.items()}
    if None in local.values():
        return {"result": "need-precision", "views": [k for k in local if local[k] is None]}
    return {"result": "per-view", "positions": local, "limits": bounds,
            "reason": "disjoint" if any(a > b for a, b in shared) else "grid"}


def unique(items):
    d = dict(items)
    if len(d) != len(items):
        raise ValueError("Duplicate key")
    return d


if __name__ == "__main__":
    try:
        print(json.dumps(plan(json.load(sys.stdin, object_pairs_hook=unique)), indent=2))
    except ValueError as e:
        sys.exit(f"Invalid brief: {e}")
