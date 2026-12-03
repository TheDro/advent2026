import numpy as np
from pprint import pp
from pathlib import Path
np.set_printoptions(threshold=2000)
raw_data = Path("data/day3.txt").read_text()
data = raw_data.split("\n")
data = [list(row) for row in data]
nx = len(data)
ny = len(data[0])

points = []
for i, row in enumerate(data):
  for j, element in enumerate(row):
    if element == "#":
      points.append((i,j))

print(points)

squares = []
square_count = 0
# squares
for i in range(len(points)):
  point1 = points[i]
  for j in range(i+1,len(points)):
    point2 = points[j]
    if point2[0] == point1[0]:
      delta_y = point2[1] - point1[1]
      delta_x = delta_y
      x1 = point1[0]
      x2 = x1+delta_x
      y1 = point1[1]
      y2 = y1+delta_y
      if x2 > (nx-1):
        continue
      if data[x2][y1] == "#" and data[x2][y2] == "#":
        square_count += 1
    else:
      break

print(square_count)



def solve(raw_data):
  data = raw_data.split("\n")
  data = [list(row) for row in data]
  nx = len(data)
  ny = len(data[0])

  points = []
  for i, row in enumerate(data):
    for j, element in enumerate(row):
      if element == "#":
        points.append((i,j))

  # rotated squares :(
  squares = []
  square_count = 0
  for i in range(len(points)):
    point1 = points[i]
    for j in range(i+1,len(points)):
      point2 = points[j]
      delta_x = point2[0] - point1[0]
      delta_y = point2[1] - point1[1]
      if delta_y <= 0:
        continue
      point3 = (point1[0] + delta_y, point1[1] - delta_x)
      point4 = (point1[0] + delta_x + delta_y, point1[1] + delta_y - delta_x)
      # breakpoint()
      if (
        point3[0] >= nx 
        or point3[0] < 0
        or point3[1] >= ny
        or point3[1] < 0
        or point4[0] >= nx
        or point4[0] < 0
        or point4[1] >= ny
        or point4[1] < 0
      ):
        continue
      if data[point3[0]][point3[1]] == "#" and data[point4[0]][point4[1]] == "#":
        square_count += 1

  print(square_count)
  #2810 is too high

raw_data = Path("data/day3.txt").read_text()
# raw_data = """#.###
# .##.#
# ##.##
# .#.#.
# .##.#"""

solve(raw_data)