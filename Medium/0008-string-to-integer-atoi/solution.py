class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX = 2**31 - 1  # 2147483647
        INT_MIN = -2**31     # -2147483648
        
        n = len(s)
        i = 0
        
        # 1. Ignore leading whitespace
        while i < n and s[i] == ' ':
            i += 1
            
        # 2. Check for optional sign
        sign = 1
        if i < n and (s[i] == '+' or s[i] == '-'):
            if s[i] == '-':
                sign = -1
            i += 1
            
        # 3. Convert digits and handle overflow
        result = 0
        while i < n and s[i].isdigit():
            digit = ord(s[i]) - ord('0')
            
            # Check overflow before multiplying by 10 (useful for 32-bit languages)
            if result > (INT_MAX - digit) // 10:
                return INT_MAX if sign == 1 else INT_MIN
                
            result = result * 10 + digit
            i += 1
            
        return sign * result
