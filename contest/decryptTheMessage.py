class Solution:
    def decryptMessage(self, s: str) -> str:
        tokens = s.split()

        ans = []
        for token in tokens:
            st, d = token.split("#")
            d = int(d)%26
            decrypted = "".join(chr(97+((ord(c)-97-d)%26)) for c in st)
            ans.append(decrypted)

        return " ".join(ans)
