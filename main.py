import sys
sys.setrecursionlimit(10000)

def solve_one(U, masks):
    full = (1 << U) - 1
    # dedupe, drop empty
    masks = list({m for m in masks if m})
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    # drop dominated masks (subset of another)
    masks.sort(key=lambda m: -m.bit_count())
    kept = []
    for m in masks:
        dominated = False
        for k in kept:
            if m & ~k == 0:
                dominated = True
                break
        if not dominated:
            kept.append(m)
    masks = kept
    M = len(masks)
    coverers = [[] for _ in range(U)]
    for i, m in enumerate(masks):
        mm = m
        while mm:
            b = mm & -mm
            coverers[b.bit_length() - 1].append(i)
            mm ^= b
    # co-occurrence mask per element (elements sharing some set with e)
    co = [0] * U
    for e in range(U):
        c = 0
        for i in coverers[e]:
            c |= masks[i]
        co[e] = c

    # greedy upper bound (a few deterministic variants)
    def greedy(weight):
        uncovered = full
        cnt = 0
        while uncovered:
            best_i, best_score = -1, -1.0
            for i, m in enumerate(masks):
                gain = (m & uncovered).bit_count()
                if gain == 0:
                    continue
                score = gain * weight[i]
                if score > best_score:
                    best_score, best_i = score, i
            uncovered &= ~masks[best_i]
            cnt += 1
        return cnt

    best = greedy([1.0] * M)
    # variant favouring sets covering rare elements
    rarity = [sum(1.0 / len(coverers[e]) for e in range(U) if (m >> e) & 1) for m in masks]
    avg = sum(rarity) / M if M else 1.0
    best = min(best, greedy([r / avg if avg else 1.0 for r in rarity]))

    max_size = max(m.bit_count() for m in masks)

    def lower_bound(uncovered):
        # packing bound: greedily pick elements no single set covers two of
        rest = uncovered
        packing = 0
        while rest:
            # pick element whose co-occurrence removes least from rest
            b = rest & -rest
            e = b.bit_length() - 1
            packing += 1
            rest &= ~co[e]
        pc = uncovered.bit_count()
        ceil_bound = -(-pc // max_size)
        return packing if packing > ceil_bound else ceil_bound

    seen = {}
    def dfs(uncovered, chosen):
        nonlocal best
        prev = seen.get(uncovered)
        if prev is not None and prev <= chosen:
            return
        seen[uncovered] = chosen
        if uncovered == 0:
            if chosen < best:
                best = chosen
            return
        if chosen + lower_bound(uncovered) >= best:
            return
        # choose uncovered element with fewest covering sets
        rest = uncovered
        branch_sets = None
        while rest:
            b = rest & -rest
            e = b.bit_length() - 1
            rest ^= b
            cov = coverers[e]
            if branch_sets is None or len(cov) < len(branch_sets):
                branch_sets = cov
                if len(cov) <= 2:
                    break
        # try sets covering most of uncovered first
        ordered = sorted(branch_sets, key=lambda i: -bin(masks[i] & uncovered).count("1"))
        for i in ordered:
            dfs(uncovered & ~masks[i], chosen + 1)

    dfs(full, 0)
    return best

def solve_text(text):
    data = list(map(int, text.split()))
    if not data:
        return ""
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        try:
            U = next(it); M = next(it)
        except StopIteration:
            break
        masks = []
        for _ in range(M):
            k = next(it)
            mask = 0
            for _ in range(k):
                mask |= 1 << next(it)
            masks.append(mask)
        out.append(str(solve_one(U, masks)))
    return "\n".join(out) + ("\n" if out else "")



def main():
    import os
    if os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        for name in sorted(os.listdir("/input")):
            if name.endswith(".in"):
                with open(os.path.join("/input", name), "r", encoding="utf-8") as f:
                    result = solve_text(f.read())
                with open(os.path.join("/output", name[:-3] + ".out"), "w", encoding="utf-8") as f:
                    f.write(result)
        return
    sys.stdout.write(solve_text(sys.stdin.read()))

if __name__ == "__main__":
    main()
