class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        res = []
        line = []
        line_length = 0

        for word in words:
            # Check if adding the next word + minimum required spaces (len(line)) exceeds maxWidth
            if line_length + len(line) + len(word) > maxWidth:
                # Distribute spaces across the gaps
                for i in range(maxWidth - line_length):
                    # Use modulo to distribute spaces evenly from left to right
                    # 'or 1' handles the edge case where there is only 1 word on the line
                    line[i % (len(line) - 1 or 1)] += ' '
                
                res.append(''.join(line))
                line = []
                line_length = 0

            line.append(word)
            line_length += len(word)

        # Handle the last line (left-justified)
        last_line = ' '.join(line)
        res.append(last_line + ' ' * (maxWidth - len(last_line)))

        return res
