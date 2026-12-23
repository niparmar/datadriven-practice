def transpose(grid):
  l=[]
  row_len=0
  grid_len = len(grid)
  if grid_len!=0:
    row_len = len(grid[0])
  for i in range(row_len):
    k=[]
    for j in range(grid_len):
      k.append(grid[j][i])
    l.append(k)
  return l
