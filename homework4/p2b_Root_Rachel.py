from p2a_Root_Rachel import gen_rndtup
from itertools import islice, filterfalse

tup = gen_rndtup(7)

answer = filterfalse(lambda x: x[0] + x[1] < 6, tup)

answer = list(islice(answer, 8))

print(answer)