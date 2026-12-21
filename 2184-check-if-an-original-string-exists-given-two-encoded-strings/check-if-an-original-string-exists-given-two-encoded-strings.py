class Solution(object):
    def possiblyEquals(self, s1, s2):
        offset = 999
        visited = set()

        def is_digit(c):
            return '0' <= c <= '9'

        def match(i, j, difference):
            if i == len(s1) and j == len(s2):
                return difference == 0

            state = (i, j, difference)
            if state in visited:
                return False

            visited.add(state)

            if difference <= 0 and i < len(s1) and is_digit(s1[i]):
                count = 0
                end = i
                while end < len(s1) and is_digit(s1[end]):
                    count = count * 10 + int(s1[end])
                    if match(end + 1, j, difference + count):
                        return True
                    end += 1

            if difference >= 0 and j < len(s2) and is_digit(s2[j]):
                count = 0
                end = j
                while end < len(s2) and is_digit(s2[end]):
                    count = count * 10 + int(s2[end])
                    if match(i, end + 1, difference - count):
                        return True
                    end += 1

            if difference < 0 and i < len(s1) and not is_digit(s1[i]):
                return match(i + 1, j, difference + 1)

            if difference > 0 and j < len(s2) and not is_digit(s2[j]):
                return match(i, j + 1, difference - 1)

            return (
                difference == 0
                and i < len(s1)
                and j < len(s2)
                and not is_digit(s1[i])
                and s1[i] == s2[j]
                and match(i + 1, j + 1, 0)
            )

        return match(0, 0, 0)