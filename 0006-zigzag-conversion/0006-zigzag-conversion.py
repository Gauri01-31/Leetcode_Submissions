class Solution:
    def convert(self, s: str, numRows: int) -> str:
        n = len(s)
        if numRows == 1 or numRows>=n:
            return s
        rows = [""]*numRows
        row =0
        st = 1
        for i in s:
            rows[row] += i
            if row==0:
                st =1
            elif row == numRows -1:
                st=-1
            row += st
        return "".join(rows)
