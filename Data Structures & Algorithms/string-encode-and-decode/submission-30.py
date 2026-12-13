class Solution:

    def encode(self, strs: List[str]) -> str:

        # length + "#" + s
        res = []
        for s in strs:
            length = str(len(s))
            res.append(length + "#" + s)

        return "".join(res)

    def decode(self, s: str) -> List[str]:

        # length + "#" + s
        res = []

        l = 0
        while l < len(s):
            r = l
            while s[r] != "#":
                r += 1

            length = int(s[l : r])
            res.append(s[r+ 1: r+ 1 + length])

            l = r + 1 + length

        return res







