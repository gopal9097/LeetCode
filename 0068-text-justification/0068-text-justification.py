class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        result = []
        i = 0
        n = len(words)

        while i < n:
            j = i
            line_length = 0

            # Find maximum words that fit in this line
            while j < n and line_length + len(words[j]) + (j - i) <= maxWidth:
                line_length += len(words[j])
                j += 1

            num_words = j - i
            is_last_line = j == n

            if num_words == 1 or is_last_line:
                line = " ".join(words[i:j])
                line += " " * (maxWidth - len(line))
            else:
                total_spaces = maxWidth - line_length
                gaps = num_words - 1
                space_each = total_spaces // gaps
                extra_spaces = total_spaces % gaps

                line = ""
                for k in range(gaps):
                    line += words[i + k]
                    line += " " * (space_each + (1 if k < extra_spaces else 0))

                line += words[j - 1]

            result.append(line)
            i = j

        return result