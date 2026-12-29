def smallest_even_multiple(n):
    if n % 2 == 0:
        return n
    return n * 2


print(smallest_even_multiple(5))
