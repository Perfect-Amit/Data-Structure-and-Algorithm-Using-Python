class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        masks=[0]*128
        allowed=[set() for _ in range(128)]

        for old,new in mappings:
            allowed[ord(old)].add(new)

        for i,ch in enumerate(sub):
            bit=1<<i
            masks[ord(ch)]|=bit

            for new in allowed[ord(ch)]:
                masks[ord(new)]|=bit

        state=0
        target=1<<(len(sub)-1)

        for ch in s:
            state=((state<<1)|1)&masks[ord(ch)]

            if state&target:
                return True

        return False