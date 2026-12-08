
class RndSeq:

    def __init__(self, x0, n):

        self.x0 = x0
        
        self.n = n
        
        self.count = 0

    def __iter__(self):
        
        return self

    def __next__(self):
        
        if self.n >= 0 and self.count == self.n:
            raise StopIteration

        self.x0 = (22695477 * self.x0 + 1) % (2 ** 32)
        self.count = self.count + 1

        return self.x0

rnd = RndSeq(7, 3)

for number in rnd:
    print(number)
