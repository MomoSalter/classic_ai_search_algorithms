#uniformed cost search
graph = {
  'A' : [('B',1),('G',2)],
  'B' : [('C',1), ('F',3)],
  'C' : [('E',1)],
  'D' : [('E',1)],
  'E' : [('I',1)],
  'H' : [('I',1)],
  'I' : [('J',1),('K',1)],
  'J' : [],
  'K' : [],
  'F' : [('G',1),('J',3)],
  'G' : [],
}
def path_cost (path):#[(A,0),(B,1),(C,1)] [A,B,C] path[-1][0]
    totalcost=0
    for (node,cost) in path:
        totalcost+=cost #2
    return totalcost

def ucs(graph, start, goal): #function for BFS
  visited = []
  queue = [[(start,0)]]

  while queue: 
    queue.sort(key=path_cost)        # Creating loop to visit each node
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
solution= ucs(graph,'A','J')
print("solution is" , solution)    # function calling