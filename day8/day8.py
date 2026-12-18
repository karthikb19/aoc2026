from collections import defaultdict, deque
from dataclasses import dataclass
import copy
from itertools import permutations
import numpy as np

"""
topo sort 
"""

def main(inp, is_real):
    inp = inp.strip().splitlines()

    seed = inp[0]
    start = int(inp[1])
    length = int(inp[2])

    indices_to_look = [start + i for i in range(length)]
    print(indices_to_look)
    idx = 0
    N = len(seed)
    starts = []
    while N <= start + 1000:
        starts.append((N, idx + idx))
        N += idx + 1
        idx += 1
    starts.reverse()

    def lookup(index: int):
        while True:
            if index < len(seed):
                break
            print(index)
            for v in starts:
                if v[0] <= index:
                    index = v[1] - (index - v[0])
                    break
        return index

    res = "".join(seed[lookup(idx)] for idx in indices_to_look)
    print(res)
    






samp_inp = r"""
abcde
100000000000059
8
"""

real_inp=r"""
fbgqtsvj
100000000001386
16
"""

# print("Sample:")
# main(samp_inp, False)

print("Actual:")
main(real_inp, True)
