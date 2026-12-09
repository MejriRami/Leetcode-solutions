
"""class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        for i in range(n-m+1):
            var = s[i:i+m]
            for j in range(m):
                if var[j] == sub[j]:
                    continue
                else:
                    if [sub[j], var[j]] in mappings:
                        continue
                    else:
                        break
            else:
                return True
        return False
"""
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        mappings = set(map(tuple, mappings))

        for i in range(n-m+1):
            var = s[i:i+m]
            for j in range(m):
                if var[j] == sub[j]:
                    continue
                else:
                    if (sub[j], var[j]) in mappings:
                        continue
                    else:
                        break
            else:
                return True
        return False