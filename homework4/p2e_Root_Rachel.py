from p2a_Root_Rachel import gen_rndtup
from itertools import islice
from functools import reduce

tupe = gen_rndtup(10)

tupe = filter(lambda x: x[0] + x[1] >= 5, tupe)

tupe = islice(tupe, 10)

tupe = map(lambda x: (x[0], x[1]), tupe)

answer_tup = reduce(lambda x, y: (x[0] + y[0], x[1] + y[1]), tupe)

print(answer_tup)