from p1b_Root_Rachel import rnd_gen
def gen_rndtup(m):
    numbers = rnd_gen(1, -1)

    while True:

        a = next(numbers) % m
        b = next(numbers) % m
        
        if a > b:
            a, b = b, a

        yield (a, b)

tup = gen_rndtup(8)

for i in range(7):
    
    print(next(tup))