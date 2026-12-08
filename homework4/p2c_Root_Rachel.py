from p1b_Root_Rachel import rnd_gen

number_1 = rnd_gen(1, -1)
number_2 = rnd_gen(2, -1)

tuples = ((a, b) for a, b in zip(number_1, number_2) if a <= b <= 100)

count = 0

for pair in tuples:

    print(pair)
    
    count = count + 1

    if count == 8:
        break