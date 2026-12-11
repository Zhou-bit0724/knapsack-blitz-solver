# 0/1 Knapsack Blitz — exact solver, Python 3.13 stdlib only.
#
# Reads the batch from /input/<id>.in, writes answers to /output/<id>.out.
# (Standard input is closed and standard output is not read by the harness.)
#
# Per case, with n = usable items (weight <= W, value > 0), tw = their total
# weight, tv = their total value, the cheapest exact method is picked:
#   * tw <= W            -> they all fit: answer is tv.
#   * n*W <= 2,000,000   -> DP over capacities (list-comprehension inner loop).
#   * n*tv <= 2,000,000  -> DP over values (min weight per value).
#   * n <= 30            -> meet in the middle (2^(n/2) subsets per half).
#   * otherwise          -> Pareto frontier of (weight, value) pairs (fallback;
#                           the rules guarantee one of the four bounds holds).
# Zero-value items never change the answer and are dropped up front.
# The DP loops are slice/list-comprehension based so the inner work runs at
# C speed; only the per-item outer loop is Python.

import os
from bisect import bisect_right

INF = 10 ** 19


def dp_capacity(items, W):
    dp = [0] * (W + 1)
    for wi, vi in items:
        # dp[c] = max(dp[c], dp[c-wi] + vi) for c in wi..W.
        # dp[:W+1-wi] is a snapshot from before this item, so each item is
        # used at most once.
        cand = [x + vi for x in dp[:W + 1 - wi]]
        cur = dp[wi:]
        dp[wi:] = [a if a >= b else b for a, b in zip(cur, cand)]
    return dp[W]


def dp_value(items, W, tv):
    dp = [INF] * (tv + 1)
    dp[0] = 0
    for wi, vi in items:
        cand = [x + wi for x in dp[:tv + 1 - vi]]
        cur = dp[vi:]
        dp[vi:] = [a if a < b else b for a, b in zip(cur, cand)]
    for v in range(tv, -1, -1):
        if dp[v] <= W:
            return v
    return 0


def _subsets(items):
    res = [(0, 0)]
    for w, v in items:
        res += [(rw + w, rv + v) for rw, rv in res]
    return res


def meet_in_middle(items, W):
    h = len(items) // 2
    left = _subsets(items[:h])
    right = _subsets(items[h:])
    right.sort()
    # Pareto frontier of the right half: increasing weight, strictly
    # increasing best value.
    ws = []
    vs = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            ws.append(w)
            vs.append(v)
    ans = 0
    for w, v in left:
        if w > W:
            continue
        i = bisect_right(ws, W - w) - 1
        if i >= 0:
            tot = v + vs[i]
            if tot > ans:
                ans = tot
    return ans


def pareto(items, W):
    # Fallback: keep the nondominated (weight, value) states. Only reached
    # if a case met none of the four bounds, which the rules exclude.
    states = [(0, 0)]
    for w, v in items:
        new = [(sw + w, sv + v) for sw, sv in states if sw + w <= W]
        merged = sorted(states + new)
        pruned = []
        best = -1
        for sw, sv in merged:
            if sv > best:
                best = sv
                pruned.append((sw, sv))
        states = pruned
    return states[-1][1]


def solve_case(items, W, tw, tv):
    n = len(items)
    if n == 0:
        return 0
    if tw <= W:
        return tv
    c_cap = n * W
    c_val = n * tv
    if c_cap <= 2000000 and c_cap <= c_val:
        return dp_capacity(items, W)
    if c_val <= 2000000:
        return dp_value(items, W, tv)
    if n <= 30:
        return meet_in_middle(items, W)
    if c_cap <= 2000000:
        return dp_capacity(items, W)
    return pareto(items, W)


def main():
    names = os.listdir('/input')
    name = names[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read().split()
    it = iter(data)
    t = int(next(it))
    out = []
    for _ in range(t):
        n0 = int(next(it))
        W = int(next(it))
        items = []
        tw = 0
        tv = 0
        for _ in range(n0):
            w = int(next(it))
            v = int(next(it))
            if w <= W and v:
                items.append((w, v))
                tw += w
                tv += v
        out.append(str(solve_case(items, W, tw, tv)))
    os.makedirs('/output', exist_ok=True)
    stem = os.path.splitext(name)[0]
    with open('/output/' + stem + '.out', 'w') as f:
        f.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
