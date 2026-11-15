def find_missing_ranges(nums: list, lower: int, upper: int) -> list:
  l=[]
  curr = lower
  for i in nums:
    if i>curr:
      l.append([curr,i-1])
      #curr = i
    curr=i+1
  if curr < upper+1:
      l.append([curr,upper])
  return l
