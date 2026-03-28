#uniformed cost search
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
def path_F_cost (path):
    G_cost=0
    for (node,cost) in path:
        G_cost+=cost 
    LastNode=path[-1][0]
    h_cost=H_table[LastNode]
    f_cost=h_cost+G_cost
    return f_cost

def A_star(graph, start, goal): #function for BFS
  visited = []
  queue = [[(start,0)]]

  while queue: 
    queue.sort(key=path_F_cost)       
    path = queue.pop(0) 
    node = path[-1][0] 
    
    if node in visited:
        continue
    visited.append(node)
    if node == goal:
        return path
    else:
        adjacent_nodes = graph.get(node,[])
        for (node2,cost) in adjacent_nodes:#[(B,1),(G,2)]
            newpath = path.copy() #[(A,0)]
            newpath.append((node2,cost)) 
            queue.append(newpath)

# Driver Code
solution= A_star(graph,'S','G')
print("solution is" , solution)    # function calling