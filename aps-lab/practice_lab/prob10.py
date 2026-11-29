import math, itertools

n, k = 12, 5

# without replacement
# ordered and unordered
a1 = math.perm(n, k)
a2 = math.comb(n, k)

c1 = list(itertools.permutations("ABCDE",k))
c2 = list(itertools.combinations("ABCDE",k))

print(a1)
print(a2)
print(c1)
print(c2)

# with replacement
# ordered and unordered
b1 = n**k
b2 = math.comb(n+k-1, k)

d1 = list(itertools.product("ABCDE", repeat=k))
d2 = list(itertools.combinations_with_replacement("ABCDE", k))

print(b1)
print(b2)
print(d1)
print(d2)
