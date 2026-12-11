
from itertools import zip_longest

class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s

        cycle = 2 * numRows - 2
        parts = [s[::cycle]]

        for row in range(1, numRows - 1):
            parts.extend(map(
                "".join,
                zip_longest(
                    s[row::cycle],
                    s[cycle - row::cycle],
                    fillvalue=""
                )
            ))

        parts.append(s[numRows - 1::cycle])
        return "".join(parts)

