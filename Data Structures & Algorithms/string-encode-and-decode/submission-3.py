class Solution:

    def encode(self, strs: list[str]) -> str:
        return "".join([f"{len(s)}#{s}" for s in strs])
    def decode(self, s: str) -> list[str]:
        out = []
        idx = 0
        while idx < len(s):
            j = idx
            while s[j] != "#":
                j += 1

            len_word_str = s[idx:j]
            len_wrd = int(len_word_str)
            out.append(s[j+1:j+1+len_wrd])
            idx = j + 1 + len_wrd
        return out