"""Fastest maze shortest-path solver (Python 3.13, stdlib only).

Reads the single input file from MAKEFUN_INPUT_DIR (fallback /input),
writes <stem>.out to MAKEFUN_OUTPUT_DIR (fallback /output): one integer
per maze, the 4-directional shortest-path length in moves, or -1.

Design: the maze bytes are padded with a wall row above and below, so
the newline at each row end plus the padding make every neighbour
offset (p-1, p+1, p-w, p+w) safe with no bounds or wrap checks.  A
bytes.translate table pre-marks walls and newlines in a list-of-ints
seen array, so the inner loop is a single truthiness test per
neighbour.  BFS runs level by level with the four neighbour checks
unrolled and the exit tested at discovery time.  When the frontier
shrinks to a single cell, the search walks the forced corridor chain
directly instead of building one-element frontier lists per step.
"""

import os

_t = bytearray(256)
_t[35] = 1  # '#'
_t[10] = 1  # '\n'
_TABLE = bytes(_t)


def solve(maze):
    """Return the shortest S->E distance in one maze (bytes), or -1."""
    nl = maze.find(10)
    cols = nl if nl >= 0 else len(maze)
    w = cols + 1
    wall = b"#" * cols + b"\n"
    grid = wall + maze + b"\n" + wall
    seen = list(grid.translate(_TABLE))
    start = grid.find(83)  # 'S'
    goal = grid.find(69)  # 'E'
    seen[start] = 1
    front = [start]
    dist = 0
    while front:
        if len(front) == 1:
            # Corridor walk: a lone frontier cell is the only cell at
            # this depth, so a single unseen neighbour is forced.
            p = front[0]
            while True:
                cnt = 0
                nxt_p = -1
                a = p - 1
                if a == goal:
                    return dist + 1
                if not seen[a]:
                    cnt = 1
                    nxt_p = a
                a = p + 1
                if a == goal:
                    return dist + 1
                if not seen[a]:
                    cnt += 1
                    nxt_p = a
                a = p - w
                if a == goal:
                    return dist + 1
                if not seen[a]:
                    cnt += 1
                    nxt_p = a
                a = p + w
                if a == goal:
                    return dist + 1
                if not seen[a]:
                    cnt += 1
                    nxt_p = a
                if cnt == 0:
                    return -1
                if cnt > 1:
                    front = [p]
                    break
                seen[nxt_p] = 1
                p = nxt_p
                dist += 1
        dist += 1
        nxt = []
        append = nxt.append
        for p in front:
            a = p - 1
            if not seen[a]:
                if a == goal:
                    return dist
                seen[a] = 1
                append(a)
            a = p + 1
            if not seen[a]:
                if a == goal:
                    return dist
                seen[a] = 1
                append(a)
            a = p - w
            if not seen[a]:
                if a == goal:
                    return dist
                seen[a] = 1
                append(a)
            a = p + w
            if not seen[a]:
                if a == goal:
                    return dist
                seen[a] = 1
                append(a)
        front = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = os.listdir(in_dir)
    name = names[0]
    for cand in names:
        if cand.endswith(".in"):
            name = cand
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    if data.endswith(b"\n"):
        data = data[:-1]
    answers = [str(solve(maze)) for maze in data.split(b"\n\n")]
    os.makedirs(out_dir, exist_ok=True)
    stem = name.rsplit(".", 1)[0] if "." in name else name
    with open(os.path.join(out_dir, stem + ".out"), "wb") as fh:
        fh.write(("\n".join(answers) + "\n").encode())


if __name__ == "__main__":
    main()
