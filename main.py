from json import loads
from os import listdir

# Input format is fixed: "n m" then m lines "u v w", single spaces, LF line
# endings. Turning every space/LF into a comma makes the whole file a JSON
# array of integers, which the C scanner in json parses far faster than
# split()+int(). The trailing "0" absorbs the final comma; it lands past
# the last edge and is never read.
_TRANS = bytes.maketrans(b" \n", b",,")


def main():
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    suffix = b"0]" if data[-1:] == b"\n" else b",0]"
    nums = loads(b"[" + data.translate(_TRANS) + suffix)
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        del nums, data
        # Kruskal: visit edges in ascending weight order. Sorting indices
        # by weight beats sorting (w, u, v) tuples, especially when many
        # weights repeat. Exact big integers throughout: weights reach
        # 2^62 - 1 and the total can pass 2^63.
        order = sorted(range(m), key=ws.__getitem__)
        # Union-find: parent[root] is the negated component size, other
        # entries point at their parent. Iterative find with path halving
        # and union by size, so a long chain cannot degrade it.
        parent = [-1] * n
        total = 0
        taken = 0
        need = n - 1
        for i in order:
            ru = us[i]
            while parent[ru] >= 0:
                p = parent[ru]
                if parent[p] >= 0:
                    parent[ru] = parent[p]
                ru = p
            rv = vs[i]
            while parent[rv] >= 0:
                p = parent[rv]
                if parent[p] >= 0:
                    parent[rv] = parent[p]
                rv = p
            if ru != rv:
                if parent[ru] > parent[rv]:
                    ru, rv = rv, ru
                parent[ru] += parent[rv]
                parent[rv] = ru
                total += ws[i]
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write(str(ans))


main()
