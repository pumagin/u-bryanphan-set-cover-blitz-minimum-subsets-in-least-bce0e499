import os
import sys


def solve_one(u, masks):
    if u == 0:
        return 0
    full = (1 << u) - 1
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1

    # Dedupe, drop empty subsets, and keep only maximal ones: a subset
    # contained in another is never needed in a minimum cover.
    uniq = sorted({m for m in masks if m}, key=lambda m: -m.bit_count())
    sets = []
    for m in uniq:
        for kept in sets:
            if m & ~kept == 0:
                break
        else:
            sets.append(m)
    max_size = sets[0].bit_count()
    lower = -(-u // max_size)

    # Greedy cover: an upper bound, and the answer when it meets the bound.
    uncovered = full
    upper = 0
    while uncovered:
        best = 0
        best_gain = -1
        for m in sets:
            gain = (m & uncovered).bit_count()
            if gain > best_gain:
                best_gain = gain
                best = m
        uncovered &= ~best
        upper += 1
    if lower >= upper:
        return upper

    # Subsets containing each element, largest first (sets is sorted).
    elem_sets = [[] for _ in range(u)]
    for m in sets:
        rest = m
        while rest:
            bit = rest & -rest
            elem_sets[bit.bit_length() - 1].append(m)
            rest ^= bit
    # Elements ordered by fewest containing subsets: the first uncovered
    # element in this order is the branching element with fewest choices.
    branch_order = sorted(range(u), key=lambda e: len(elem_sets[e]))
    # conflict[e]: elements sharing some subset with e. A set of elements
    # pairwise sharing no subset needs one chosen subset per element, so
    # any such packing is a lower bound on the cover size.
    conflict = [0] * u
    for e in range(u):
        c = 0
        for m in elem_sets[e]:
            c |= m
        conflict[e] = c
    # Root packing bound, taking elements with small conflicts first.
    rest = full
    packing = 0
    for e in sorted(range(u), key=lambda e: conflict[e].bit_count()):
        if rest >> e & 1:
            packing += 1
            rest &= ~conflict[e]
            if not rest:
                break
    if packing > lower:
        lower = packing
        if lower >= upper:
            return upper

    # Complements, so covering with m is uncovered & complement.
    elem_comps = [[full & ~m for m in elem_sets[e]] for e in range(u)]
    failed = {}

    # Iterative-deepening decision search: is there a cover with k subsets?
    # States pack the uncovered mask and the subsets still allowed.
    for k in range(lower, upper):
        stack = [full | (k << 40)]
        while stack:
            state = stack.pop()
            unc = state & full
            if unc == 0:
                return k
            left = state >> 40
            if left == 0:
                continue
            prev = failed.get(unc)
            if prev is not None and prev >= left:
                continue
            # Ceiling bound: even the largest subsets cannot finish.
            if unc.bit_count() > left * max_size:
                failed[unc] = left
                continue
            # Packing bound, stopping as soon as it exceeds the allowance.
            rest = unc
            count = 0
            while rest:
                bit = rest & -rest
                count += 1
                if count > left:
                    break
                rest &= ~conflict[bit.bit_length() - 1]
            if count > left:
                failed[unc] = left
                continue
            for e in branch_order:
                if unc >> e & 1:
                    break
            # Mark before expanding: a revisit of this state with no more
            # subsets allowed adds nothing, since these children are
            # already on the stack (or this search succeeds and stops).
            failed[unc] = left
            child_left = (left - 1) << 40
            for comp in reversed(elem_comps[e]):
                stack.append((unc & comp) | child_left)
    return upper


def solve_text(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    t = nums[0]
    pos = 1
    out = []
    for _ in range(t):
        if pos + 1 >= len(nums):
            break
        u = nums[pos]
        m = nums[pos + 1]
        pos += 2
        masks = []
        for _ in range(m):
            if pos >= len(nums):
                break
            k = nums[pos]
            pos += 1
            mask = 0
            for _ in range(k):
                mask |= 1 << nums[pos]
                pos += 1
            masks.append(mask)
        out.append(str(solve_one(u, masks)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    if os.path.isdir("/input"):
        names = sorted(n for n in os.listdir("/input") if n.endswith(".in"))
        if names:
            os.makedirs("/output", exist_ok=True)
            for name in names:
                with open(os.path.join("/input", name), "rb") as f:
                    data = f.read()
                with open(os.path.join("/output", name[:-3] + ".out"), "w") as f:
                    f.write(solve_text(data))
            return
    sys.stdout.write(solve_text(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
