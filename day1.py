import numpy as np
from pprint import pp

np.set_printoptions(threshold=2000)

data = np.loadtxt("data/day1.txt", dtype=int)
# pp(data)

counts = dict()
for x in data:
  counts[x] = counts.get(x,0) + 1

sorted_counts = sorted(counts.items(), key=lambda kv: -kv[1])
# pp(sorted_counts)

values = [x[0] for x in list(sorted_counts)[0:3]]
pp(values)
result = values[0]*values[1]*values[2]
pp(result)

small_values = [x[0] for x in list(sorted_counts)[-3:]]
pp(small_values)
result2 = small_values[0]*small_values[1]*small_values[2]
pp(result2)