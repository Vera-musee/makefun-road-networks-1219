import heapq
import os
import sys
from pathlib import Path


def read_input() -> tuple[bytes, str | None]:
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        return Path("/input", name).read_bytes(), name[:-3]
    return sys.stdin.buffer.read(), None


def solve_one(numbers, pos: int) -> tuple[str, int]:
    n, m, hub_count = numbers[pos], numbers[pos + 1], numbers[pos + 2]
    pos += 3
    hubs = numbers[pos:pos + hub_count]
    pos += hub_count
    edges = []
    shift = 0
    for _ in range(m):
        u, v, w = numbers[pos], numbers[pos + 1], numbers[pos + 2]
        pos += 3
        edges.append((u, v, w))
        if u == n or v == n:
            shift = 1
    if any(h == n for h in hubs):
        shift = 1

    graph: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u - shift].append((v - shift, w))

    inf = 10 ** 30
    dist = [inf] * n
    heap: list[tuple[int, int]] = []
    for hub in hubs:
        node = hub - shift
        if dist[node] > 0:
            dist[node] = 0
            heap.append((0, node))
    heapq.heapify(heap)
    push = heapq.heappush
    pop = heapq.heappop
    while heap:
        d, node = pop(heap)
        if d != dist[node]:
            continue
        for nxt, w in graph[node]:
            nd = d + w
            if nd < dist[nxt]:
                dist[nxt] = nd
                push(heap, (nd, nxt))

    count = 0
    total = 0
    for d in dist:
        if d != inf:
            count += 1
            total += d
    return f"{count} {total}", pos


def main() -> None:
    data, case_id = read_input()
    numbers = list(map(int, data.split()))
    if not numbers:
        result = ""
    else:
        answers = []
        pos = 1
        for _ in range(numbers[0]):
            answer, pos = solve_one(numbers, pos)
            answers.append(answer)
        result = "\n".join(answers) + "\n"
    if case_id is None:
        sys.stdout.write(result)
    else:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / f"{case_id}.out").write_text(result, encoding="utf-8")


if __name__ == "__main__":
    main()
