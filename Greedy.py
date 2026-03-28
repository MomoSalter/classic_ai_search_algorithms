#greedy search Algo
graph = {
  'S':[('A',1),('B',4)],
  'A':[('B',2),('C',5),('G',12)],
  'B':[('C',2)],
  'C':[('G',3)]
}
H_table={
    'S':7,
    'A':6,
    'B':4,
    'C':2,
    'G':0
    
    }
def path_H_cost (path):
    LastNode=path[-1][0]
    h_cost=H_table[LastNode]
    return h_cost

def Greedy(graph, start, goal):
  visited = []
  queue = [[(start,0)]]

  while queue: 
    queue.sort(key=path_H_cost)       
    path = queue.pop(0) 
    node = path[-1][0] 
    
    if node in visited:
        continue
    visited.append(node)
    if node == goal:
        return path
    else:
        adjacent_nodes = graph.get(node,[])
        for (node2,cost) in adjacent_nodes:
            newpath = path.copy() 
            newpath.append((node2,cost)) 
            queue.append(newpath)

# Driver Code
solution= Greedy(graph,'S','G')
print("solution is" , solution)    # function calling