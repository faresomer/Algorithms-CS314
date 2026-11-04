from collections import deque


def bfs(adj, s):
  dist = {s: 0}
  parent = {s: None}
  q = deque([s])
  while q:
    u = q.popleft()
    for v in adj[u]:
      if v not in dist:
        dist[v] = dist[u] + 1
        parent[v] = u
        q.append(v)
  return dist, parent


def dfs(adj):
  color = {u: 0 for u in adj}
  d, f = {}, {}
  t = [0]

  def visit(u):
    t[0] += 1
    d[u] = t[0]
    color[u] = 1
    for v in adj[u]:
      if color[v] == 0:
        visit(v)
    color[u] = 2
    t[0] += 1
    f[u] = t[0]

  for u in adj:
    if color[u] == 0:
      visit(u)
  return d, f


# Test Cases
graph_adj = {1: [2, 3], 2: [1, 4], 3: [1, 4], 4: [2, 3, 5], 5: [4]}
print("\n--- BFS & DFS Test ---")
distances, parents = bfs(graph_adj, 1)
print("BFS Distances from vertex 1:", distances)
d_times, f_times = dfs(graph_adj)
print("DFS Discovery times (d):", d_times)
print("DFS Finish times (f):", f_times)