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

def bfs(visited, start, goal): #function for BFS
  visited = []
  queue = [[start]]

  while queue:          # Creating loop to visit each node
    path = queue.pop(0) 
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
            queue.append(newpath)

# Driver Code
solution= bfs(graph,'A','J')
print("solution is" , solution)    # function calling