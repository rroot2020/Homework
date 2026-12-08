from p1a_Root_Rachel import RndSeq

def rnd_gen(x0, n):

    count = 0

    while n < 0 or count < n:

        x0 = (22695477 * x0 + 1) % (2 ** 32)

        count = count + 1

        yield x0


def main():

    rnd = RndSeq(3, 7)

    numbers1 = [i for i in rnd]

    print(numbers1)

    numbers2 = list(rnd_gen(3, 7))
    
    print(numbers2)


main()

