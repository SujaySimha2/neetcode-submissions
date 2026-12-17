class Solution:

    def encode(self, strs: List[str]) -> str:
        sol = ""
        for i in strs:
            sol += i + "ā"
        return sol

    def decode(self, s: str) -> List[str]:
        sol = s.split("ā")
        sol.pop()
        return sol