"""All source performance and text keys stay on the original 24 fps clock."""
removed=[(round(a*24),round(b*24)) for a,b in [(38.2,41.6),(48,55.6)]]
def new(n):
 return n-sum(max(0,min(n,b)-a) for a,b in removed)
def source(k):
 for a,b in removed:
  if k>=a:k+=b-a
 return k
length=new(3480)
