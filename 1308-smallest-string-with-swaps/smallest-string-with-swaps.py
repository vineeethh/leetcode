class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        root = [find(i) for i in range(n)]
        start = [0] * (n + 1)
        for r in root:
            start[r + 1] += 1
        for i in range(n):
            start[i + 1] += start[i]

        fill = start[:n]
        pos = [0] * n
        for i in range(n):
            pos[fill[root[i]]] = i
            fill[root[i]] += 1

        cnt = [0] * 27
        for ch in s:
            cnt[ord(ch) - 97 + 1] += 1
        for c in range(26):
            cnt[c + 1] += cnt[c]
        order = [0] * n
        for i in range(n):
            c = ord(s[i]) - 97
            order[cnt[c]] = i
            cnt[c] += 1

        nxt = start[:n]
        res = [''] * n
        for i in order:
            r = root[i]
            res[pos[nxt[r]]] = s[i]
            nxt[r] += 1
        return ''.join(res)