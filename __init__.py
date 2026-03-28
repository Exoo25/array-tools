# You are viewing the source code of array_tools
# contributions are open & it is completely open source
# thanks for seeing it
def to_2d(arr, rows=None, cols=None):
    if rows is None and cols is None:
        raise ValueError("rows or cols required")
    if rows is None:
        rows = len(arr) // cols
    if cols is None:
        cols = len(arr) // rows
    if rows * cols != len(arr):
        raise ValueError("invalid shape")
    return [arr[i:i+cols] for i in range(0, len(arr), cols)]

def to_3d(arr, layers, rows, cols):
    if layers * rows * cols != len(arr):
        raise ValueError("invalid shape")
    return [
        [
            arr[(l*rows*cols)+(r*cols):(l*rows*cols)+(r*cols)+cols]
            for r in range(rows)
        ]
        for l in range(layers)
    ]

def to_2d_auto(arr, cols):
    if len(arr) % cols != 0:
        raise ValueError("invalid shape")
    return [arr[i:i+cols] for i in range(0, len(arr), cols)]

def to_3d_auto(arr, layers):
    n = len(arr)
    if n % layers != 0:
        raise ValueError("invalid shape")
    per = n // layers
    side = int(per ** 0.5)
    if side * side != per:
        raise ValueError("not cube shape")
    return to_3d(arr, layers, side, side)

def flatten(arr):
    r = []
    def go(x):
        for i in x:
            if isinstance(i, list):
                go(i)
            else:
                r.append(i)
    go(arr)
    return r

def shape(arr):
    s = []
    while isinstance(arr, list):
        s.append(len(arr))
        arr = arr[0] if arr else []
    return tuple(s)

def transpose(arr):
    return [list(x) for x in zip(*arr)]

def rotate90(arr):
    return [list(x) for x in zip(*arr[::-1])]

def reverse(arr):
    return arr[::-1]

def chunk(arr, n):
    return [arr[i:i+n] for i in range(0, len(arr), n)]

def union(a, b):
    r = []
    for i in a + b:
        if i not in r:
            r.append(i)
    return r

def intersection(a, b):
    return [x for x in a if x in b]

def difference(a, b):
    return [x for x in a if x not in b]

def complement(a, b):
    return difference(a, b)

def symmetric_difference(a, b):
    return difference(a, b) + difference(b, a)

def subset(a, b):
    return all(x in b for x in a)

def superset(a, b):
    return all(x in a for x in b)

def cartesian(a, b):
    return [(x, y) for x in a for y in b]

def unique(a):
    r = []
    for i in a:
        if i not in r:
            r.append(i)
    return r

def contains(a, x):
    return x in a

def count(a, x):
    c = 0
    for i in a:
        if i == x:
            c += 1
    return c

def min_val(a):
    m = a[0]
    for i in a:
        if i < m:
            m = i
    return m

def max_val(a):
    m = a[0]
    for i in a:
        if i > m:
            m = i
    return m

def sum_val(a):
    s = 0
    for i in a:
        s += i
    return s
