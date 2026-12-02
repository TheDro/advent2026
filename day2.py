import numpy as np
from pprint import pp
from pathlib import Path
np.set_printoptions(threshold=2000)
raw_data = Path("data/day2.txt").read_text()
colormap = dict(r=0,o=1,y=2,g=3,b=4,v=5)
data = [colormap[x] for x in list(raw_data)]

# data = [colormap[x] for x in list("vbgyor")]
def solve(data):
  distance = 0
  position = 0
  for next_position in data:
    # breakpoint()
    if next_position <= position:
      distance += next_position - position + 6
    else:
      distance += next_position - position
    position = next_position
    # print((position, distance))

  print(distance)

solve(data)

# PART 2
# data = [colormap[x] for x in list("roygbvroygbvroygbv")]
new_data = sorted(data, key=lambda x: -((x-1)%6))
print(new_data)
solve(new_data)



# counts = dict()
# for x in data:
#   counts[x] = counts.get(x,0) + 1

# sorted_counts = sorted(counts.items(), key=lambda kv: -kv[1])
# # pp(sorted_counts)

# values = [x[0] for x in list(sorted_counts)[0:3]]
# pp(values)
# result = values[0]*values[1]*values[2]
# pp(result)

# small_values = [x[0] for x in list(sorted_counts)[-3:]]
# pp(small_values)
# result2 = small_values[0]*small_values[1]*small_values[2]
# pp(result2)