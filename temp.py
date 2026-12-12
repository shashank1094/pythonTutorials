def gen(x):
    for i in range(x):
        yield i


ten = gen(10)
print(list(ten))