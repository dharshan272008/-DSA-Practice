class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        # Edge case: anything multiplied by "0" is "0"
        if num1 == "0" or num2 == "0":
            return "0"

        m, n = len(num1), len(num2)
        res = [0] * (m + n)

        # Multiply each digit from right to left
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                mul = (ord(num1[i]) - ord('0')) * (ord(num2[j]) - ord('0'))
                p1, p2 = i + j, i + j + 1
                total = mul + res[p2]

                res[p2] = total % 10
                res[p1] += total // 10

        # Skip leading zeros and convert digits to string
        start = 0
        while start < len(res) and res[start] == 0:
            start += 1

        return "".join(map(str, res[start:]))
