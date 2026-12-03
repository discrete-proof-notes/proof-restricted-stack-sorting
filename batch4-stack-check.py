from itertools import permutations


def sort_once(word):
    stack, output = [], []
    for x in word:
        while sum(y > x for y in stack) >= 2:
            output.append(stack.pop())
        stack.append(x)
    return tuple(output + stack[::-1])


def periodic(w):
    orbit = set()
    v = w
    while v not in orbit:
        orbit.add(v)
        v = sort_once(v)
    return w == v


for n, expected in [(2, (2, 0, 1)), (4, (18, 12, 0))]:
    words = list(permutations(range(1, n + 1)))
    counts = (
        sum(periodic(sort_once(w)) for w in words),
        sum(periodic(sort_once(w)) and not periodic(w) for w in words),
        sum(sort_once(w) == words[0] for w in words),
    )
    assert counts == expected, (n, counts)
    print(n, counts)
