import os
from bisect import bisect_left

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = next(f for f in os.listdir(inp) if f.endswith(".in"))
tid = name[:-3]

with open(f"{inp}/{name}") as f:
    lines = f.read().splitlines()

i = 1
answers = []
while i < len(lines):
    nums = list(map(int, lines[i + 1].split()))
    tails = []
    for x in nums:
        j = bisect_left(tails, x)
        if j == len(tails):
            tails.append(x)
        else:
            tails[j] = x
    answers.append(str(len(tails)))
    i += 2

with open(f"{out}/{tid}.out", "w") as f:
    f.write("\n".join(answers))