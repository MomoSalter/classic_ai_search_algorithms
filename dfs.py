#Depth first search
graph = {
  'A' : ['B','G'],
  'B' : ['C', 'F'],
  'C' : ['E'],
  'D' : ['E'],
  'E' : ['I'],
  'H' : ['I'],
  'I' : ['J','K'],
  'J' : [],
  'K' : [],
  'F' : ['G','J'],
  'G' : [],
}

def dfs(graph, start, goal): #function for BFS
  visited = []
  stack = [[start]]

  while stack:          # Creating loop to visit each node
    path = stack.pop() 
    node = path[-1] 
    
    if node in visited:
        continue
    visited.append(node)
    if node == goal:
        return path
    else:
        adjacent_nodes = graph.get(node,[])
        for node2 in adjacent_nodes:
            newpath = path.copy()
            newpath.append(node2)
            stack.append(newpath)

# Driver Code
solution= dfs(graph,'A','J')
print("solution is" , solution)    # function calling