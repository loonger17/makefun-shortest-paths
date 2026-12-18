import heapq
import os


def solve(
    input_dir=os.environ.get("MAKEFUN_INPUT_DIR", "/input"),
    output_dir=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
):
    input_name = next(
        name for name in os.listdir(input_dir)
        if name.endswith(".in") and os.path.isfile(os.path.join(input_dir, name))
    )
    with open(os.path.join(input_dir, input_name), "rb") as f:
        data = iter(map(int, f.read().split()))

    tests = next(data)
    answers = []

    for _ in range(tests):
        n = next(data)
        m = next(data)
        hub_count = next(data)
        to = [[] for _ in range(n)]
        weights = [[] for _ in range(n)]
        hubs = []

        for _ in range(hub_count):
            hubs.append(next(data))

        for _ in range(m):
            u = next(data)
            to[u].append(next(data))
            weights[u].append(next(data))

        inf = 1 << 62
        dist = [inf] * n
        queue = []
        for hub in hubs:
            if dist[hub]:
                dist[hub] = 0
                queue.append((0, hub))
        heapq.heapify(queue)

        while queue:
            current, u = heapq.heappop(queue)
            if current != dist[u]:
                continue
            neighbors = to[u]
            edge_weights = weights[u]
            i = 0
            while i < len(neighbors):
                v = neighbors[i]
                candidate = current + edge_weights[i]
                if candidate < dist[v]:
                    dist[v] = candidate
                    heapq.heappush(queue, (candidate, v))
                i += 1

        reachable = 0
        total = 0
        for value in dist:
            if value != inf:
                reachable += 1
                total += value
        answers.append(f"{reachable} {total}")

    os.makedirs(output_dir, exist_ok=True)
    output_name = os.path.splitext(input_name)[0] + ".out"
    with open(os.path.join(output_dir, output_name), "w", encoding="ascii", newline="\n") as f:
        f.write("\n".join(answers))


if __name__ == "__main__":
    solve()
