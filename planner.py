import heapq
import networkx as nx
import matplotlib.pyplot as plt
import os

class TravelPlanner:
    def __init__(self, cities, graph):
        self.cities = cities
        self.graph = graph
    #PQ gives less time complexity as compaired to array

    def dijkstra(self, start):
        n = len(self.cities)
        dist = [float('inf')] * n
        prev = [-1] * n
        dist[start] = 0
        pq = [(0, start)]

        #calculating shortest dist b/w cities using PQ
        while pq:
            curr_dist, city = heapq.heappop(pq)
            for neighbor in range(n):
                if self.graph[city][neighbor] > 0:
                    new_dist = curr_dist + self.graph[city][neighbor]
                    if new_dist < dist[neighbor]:
                        dist[neighbor] = new_dist
                        prev[neighbor] = city
                        heapq.heappush(pq, (new_dist, neighbor))
        return dist, prev


    def reconstruct_path(self, start, end, prev):
        path = []
        while end != -1:
            path.append(self.cities[end])
            end = prev[end]
        return path[::-1]


    def calculate_path_distance(self, path):
        distance = 0
        for i in range(len(path) - 1):
            from_city = self.cities.index(path[i])
            to_city = self.cities.index(path[i + 1])
            distance += self.graph[from_city][to_city]
        return distance


    def visualize_routes(self, start, end):
        G = nx.Graph()

        for i, city in enumerate(self.cities):
            G.add_node(city)
            for j, cost in enumerate(self.graph[i]):
                if cost > 0:
                    G.add_edge(city, self.cities[j], weight=cost)

        dist, prev = self.dijkstra(start)
        best_path = self.reconstruct_path(start, end, prev)
        total_distance = self.calculate_path_distance(best_path)

        try:
            alt_paths = list(nx.shortest_simple_paths(G, self.cities[start], self.cities[end], weight='weight'))[:3]
        except:
            alt_paths = []

        pos = nx.spring_layout(G, seed=42)
        plt.figure(figsize=(10, 7))
        nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=1000)

        edge_labels = {(u, v): d['weight'] for u, v, d in G.edges(data=True)}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

        best_edges = [(best_path[i], best_path[i + 1]) for i in range(len(best_path) - 1)]
        nx.draw_networkx_edges(G, pos, edgelist=best_edges, edge_color='red', width=3, label="Best Path")

        colors = ['blue', 'green']
        for i, path in enumerate(alt_paths[1:], start=0):
            edges = [(path[j], path[j + 1]) for j in range(len(path) - 1)]
            nx.draw_networkx_edges(G, pos, edgelist=edges, edge_color=colors[i], width=2, alpha=0.6, label=f"Alt Path {i+1}")

        if not os.path.exists('static'):
            os.makedirs('static')
        plt.legend()
        plt.tight_layout()
        plt.savefig('static/route_graph.png')
        plt.close()

        return "route_graph.png", best_path, alt_paths, total_distance

# City names and distances (graph)
cities = ["Delhi", "Mumbai", "Chennai", "Bangalore", "Hyderabad", "Kolkata", "Ahmedabad", "Pune"]

graph = [
    [0, 1447, 2180, 2150, 1585, 1530, 950, 1417],
    [1447, 0, 1338, 980, 710, 2050, 524, 149],
    [2180, 1338, 0, 350, 630, 1650, 1820, 1190],
    [2150, 980, 350, 0, 570, 1550, 1220, 840],
    [1585, 710, 630, 570, 0, 1500, 1045, 560],
    [1530, 2050, 1650, 1550, 1500, 0, 1880, 2050],
    [950, 524, 1820, 1220, 1045, 1880, 0, 660],
    [1417, 149, 1190, 840, 560, 2050, 660, 0]
]
