from p1b_Root_Rachel import rnd_gen
from itertools import islice

numbers = rnd_gen(1, -1)

numbers = map(lambda x: x % 101, numbers)

numbers = filter(lambda x: x % 13 == 0, numbers)

count = 0

for number in numbers:
    
    print(number)
    count = count + 1

    if count == 10:
        break