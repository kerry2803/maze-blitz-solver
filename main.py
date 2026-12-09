#!/usr/bin/env python3
"""64-Maze Blitz — fastest Python solver. Reads a batch of mazes from
/input/<id>.in and writes one shortest 4-direction S-to-E distance per
maze to /output/<id>.out (-1 when E cannot be reached).

How it stays fast: the search runs from both ends at once, always
expanding the smaller frontier first, over one flat grid padded with
walls so no bounds check is ever needed. Walls and visited cells share
one byte mask built with bytes.translate, and each side keeps an exact
distance list so the first meeting found is the true shortest path.
Neighbours are written out by hand and the own-side visited check comes
first, because a cell can never be visited by both sides without the
meeting already having been caught. Python 3, standard library only.
No network, no clock, no randomness: two runs on the same input write
byte-identical output.
"""
import os
import sys

# '#' -> 1 (wall / visited), everything else -> 0.
TAB = bytes([0] * 35 + [1] + [0] * 220)


def bfs(grid, W, s, e):
    n = len(grid)
    vis_s = bytearray(grid.translate(TAB))
    vis_e = bytearray(grid.translate(TAB))
    ds = [-1] * n
    de = [-1] * n
    ds[s] = 0
    de[e] = 0
    vis_s[s] = 1
    vis_e[e] = 1
    cur_s = [s]
    cur_e = [e]
    d_s = 0
    d_e = 0
    while cur_s and cur_e:
        if len(cur_s) <= len(cur_e):
            d_s += 1
            nxt = []
            ap = nxt.append
            for p in cur_s:
                q = p - 1
                if not vis_s[q]:
                    if de[q] >= 0:
                        return d_s + de[q]
                    vis_s[q] = 1
                    ds[q] = d_s
                    ap(q)
                q = p + 1
                if not vis_s[q]:
                    if de[q] >= 0:
                        return d_s + de[q]
                    vis_s[q] = 1
                    ds[q] = d_s
                    ap(q)
                q = p - W
                if not vis_s[q]:
                    if de[q] >= 0:
                        return d_s + de[q]
                    vis_s[q] = 1
                    ds[q] = d_s
                    ap(q)
                q = p + W
                if not vis_s[q]:
                    if de[q] >= 0:
                        return d_s + de[q]
                    vis_s[q] = 1
                    ds[q] = d_s
                    ap(q)
            cur_s = nxt
        else:
            d_e += 1
            nxt = []
            ap = nxt.append
            for p in cur_e:
                q = p - 1
                if not vis_e[q]:
                    if ds[q] >= 0:
                        return d_e + ds[q]
                    vis_e[q] = 1
                    de[q] = d_e
                    ap(q)
                q = p + 1
                if not vis_e[q]:
                    if ds[q] >= 0:
                        return d_e + ds[q]
                    vis_e[q] = 1
                    de[q] = d_e
                    ap(q)
                q = p - W
                if not vis_e[q]:
                    if ds[q] >= 0:
                        return d_e + ds[q]
                    vis_e[q] = 1
                    de[q] = d_e
                    ap(q)
                q = p + W
                if not vis_e[q]:
                    if ds[q] >= 0:
                        return d_e + ds[q]
                    vis_e[q] = 1
                    de[q] = d_e
                    ap(q)
            cur_e = nxt
    return -1


def solve_all(data):
    toks = data.split()
    t = int(toks[0])
    i = 1
    out = []
    for _ in range(t):
        r = int(toks[i])
        c = int(toks[i + 1])
        i += 2
        rows = toks[i:i + r]
        i += r
        W = c + 2
        grid = bytearray(b"#" * (W * (r + 2)))
        s = e = -1
        for k, row in enumerate(rows):
            base = (k + 1) * W + 1
            grid[base:base + c] = row
            j = row.find(b"S")
            if j >= 0:
                s = base + j
            j = row.find(b"E")
            if j >= 0:
                e = base + j
        out.append(str(bfs(grid, W, s, e)))
    return ("\n".join(out) + "\n").encode()


def main():
    if len(sys.argv) >= 3:
        inp, outp = sys.argv[1], sys.argv[2]
    else:
        # The grader mounts the case at /input and expects /output; the
        # local process driver instead passes those directories through
        # MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR, which hold the same
        # paths in the grading container, so read them with the mount
        # paths as defaults.
        in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        names = os.listdir(in_dir)
        inp = os.path.join(in_dir, names[0])
        outp = os.path.join(out_dir, os.path.splitext(names[0])[0] + ".out")
        os.makedirs(out_dir, exist_ok=True)
    data = open(inp, "rb").read()
    result = solve_all(data)
    with open(outp, "wb") as f:
        f.write(result)
    # Read-back verification: the file on disk must be exactly what was
    # computed, and it must hold one answer per maze. Any mismatch is a
    # hard failure rather than a silently wrong submission.
    written = open(outp, "rb").read()
    if written != result:
        raise SystemExit("read-back mismatch: output file differs from "
                         "computed answers")
    if written.count(b"\n") != int(data.split()[0]):
        raise SystemExit("read-back mismatch: answer count differs from T")


main()
