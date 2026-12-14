class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MAX = 2**31 - 1  # 2147483647
        INT_MIN = -2**31     # -2147483648
        HALF_INT_MIN = -2**30
        
        # 1. Handle the only 32-bit overflow edge case
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX
            
        # 2. Record the sign and convert both numbers to negative
        negative = (dividend < 0) ^ (divisor < 0)
        if dividend > 0:
            dividend = -dividend
        if divisor > 0:
            divisor = -divisor
            
        quotient = 0
        
        # 3. Subtract the largest doubled divisor repeatedly
        while dividend <= divisor:
            value = divisor
            power_of_two = -1
            
            # Ensure value >= HALF_INT_MIN to prevent 32-bit underflow on doubling
            while value >= HALF_INT_MIN and value + value >= dividend:
                value += value
                power_of_two += power_of_two
                
            quotient += power_of_two
            dividend -= value
            
        # 4. Apply sign (quotient is currently negative)
        return quotient if negative else -quotient
