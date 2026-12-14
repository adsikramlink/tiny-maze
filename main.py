#!/usr/bin/env python3
"""Tiny Maze Shortest Path.

Reads T ASCII mazes and writes the shortest 4-direction step
count from S to E per maze, or -1 when E is unreachable.
Breadth-first search on flat cell indexes: the first time the
search reaches E, that distance is the shortest path.
"""

import glob
import os
import sys


def shortest(grid, rows, cols):
    """BFS over one maze given as a list of row strings."""
    start = -1
    goal = -1
    for r in range(rows):
        row = grid[r]
        for c in range(cols):
            if row[c] == "S":
                start = r * cols + c
            elif row[c] == "E":
                goal = r * cols + c
    if start < 0 or goal < 0:
        return -1
    dist = [-1] * (rows * cols)
    dist[start] = 0
    queue = [start]
    head = 0
    while head < len(queue):
        cell = queue[head]
        head += 1
        if cell == goal:
            return dist[cell]
        r, c = divmod(cell, cols)
        step = dist[cell] + 1
        neighbours = []
        if r > 0:
            neighbours.append(cell - cols)
        if r + 1 < rows:
            neighbours.append(cell + cols)
        if c > 0:
            neighbours.append(cell - 1)
        if c + 1 < cols:
            neighbours.append(cell + 1)
        for nxt in neighbours:
            nr, nc = divmod(nxt, cols)
            if dist[nxt] < 0 and grid[nr][nc] != "#":
                if nxt == goal:
                    # BFS discovers cells in distance order, so
                    # first discovery of E is already shortest.
                    return step
                dist[nxt] = step
                queue.append(nxt)
    return -1


def solve(text):
    """Parse the whole batch: T, then R C and R rows per maze."""
    tokens = text.split()
    if not tokens:
        return ""
    pos = 1
    answers = []
    for _ in range(int(tokens[0])):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        grid = tokens[pos:pos + rows]
        pos += rows
        answers.append(str(shortest(grid, rows, cols)))
    return "\n".join(answers) + "\n"


def main():
    """Harness files /input/*.in -> /output/*.out, else stdio."""
    inputs = sorted(glob.glob("/input/*.in"))
    if inputs:
        os.makedirs("/output", exist_ok=True)
        for path in inputs:
            with open(path, encoding="utf-8") as handle:
                result = solve(handle.read())
            name = os.path.basename(path)[:-3] + ".out"
            with open("/output/" + name, "w", encoding="utf-8") as out:
                out.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.read()))


if __name__ == "__main__":
    main()
