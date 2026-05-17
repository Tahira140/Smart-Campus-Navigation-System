"""
Smart Campus Navigation System - Pathfinding Algorithms
Implements A* and UCS algorithms with performance tracking
"""

import heapq
import time
import sys
import os
from typing import List, Tuple, Dict, Optional

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.graph_builder import CampusGraph


class PathfindingResult:
    """Stores the result of a pathfinding algorithm"""
    
    def __init__(self, algorithm_name: str):
        self.algorithm_name = algorithm_name
        self.path: List[str] = []
        self.total_cost: float = 0.0
        self.nodes_explored: int = 0
        self.execution_time: float = 0.0
        self.steps: List[Tuple[str, float, float]] = []  # (node, g_cost, f_cost)
        self.success: bool = False
        
    def __str__(self):
        if not self.success:
            return f"{self.algorithm_name}: No path found"
        
        path_str = " → ".join(self.path)
        return (
            f"\n{'='*60}\n"
            f"🔍 Algorithm: {self.algorithm_name}\n"
            f"{'='*60}\n"
            f"📍 Path: {path_str}\n"
            f"📏 Total Distance: {self.total_cost:.2f} meters\n"
            f"🔢 Nodes Explored: {self.nodes_explored}\n"
            f"⏱️  Execution Time: {self.execution_time*1000:.4f} ms\n"
            f"{'='*60}\n"
        )


class AStarPathfinder:
    """A* Algorithm implementation"""
    
    def __init__(self, campus: CampusGraph):
        self.campus = campus
        
    def find_path(self, start: str, goal: str, blocked_nodes: list = None) -> PathfindingResult:
        """
        A* Algorithm: Uses heuristic (h) to guide search
        f(n) = g(n) + h(n)
        where:
            g(n) = cost from start to node n
            h(n) = heuristic estimate from n to goal
            blocked_nodes = list of nodes to avoid (optional)
        """
        if blocked_nodes is None:
            blocked_nodes = []
            
        result = PathfindingResult("A* (A-Star)")
        start_time = time.time()
        
        # Validate nodes
        if start not in self.campus.graph or goal not in self.campus.graph:
            result.execution_time = time.time() - start_time
            return result
        
        if start in blocked_nodes or goal in blocked_nodes:
            result.execution_time = time.time() - start_time
            return result
        
        # Priority queue: (f_cost, counter, node, g_cost, path)
        counter = 0
        pq = [(0, counter, start, 0, [start])]
        visited = set()
        
        while pq:
            f_cost, _, current, g_cost, path = heapq.heappop(pq)
            
            result.nodes_explored += 1
            result.steps.append((current, g_cost, f_cost))
            
            # Goal found!
            if current == goal:
                result.path = path
                result.total_cost = g_cost
                result.success = True
                result.execution_time = time.time() - start_time
                return result
            
            # Skip if already visited
            if current in visited:
                continue
            visited.add(current)
            
            # Explore neighbors
            for neighbor, edge_weight in self.campus.get_neighbors(current):
                if neighbor not in visited and neighbor not in blocked_nodes:
                    new_g_cost = g_cost + edge_weight
                    h_cost = self.campus.heuristic(neighbor, goal)
                    new_f_cost = new_g_cost + h_cost
                    
                    counter += 1
                    heapq.heappush(
                        pq,
                        (new_f_cost, counter, neighbor, new_g_cost, path + [neighbor])
                    )
        
        # No path found
        result.execution_time = time.time() - start_time
        return result


class UCSPathfinder:
    """Uniform Cost Search (UCS) implementation"""
    
    def __init__(self, campus: CampusGraph):
        self.campus = campus
        
    def find_path(self, start: str, goal: str, blocked_nodes: list = None) -> PathfindingResult:
        """
        UCS Algorithm: Expands nodes in order of path cost
        Only uses g(n), no heuristic
        Guaranteed to find optimal path but explores more nodes
        blocked_nodes = list of nodes to avoid (optional)
        """
        if blocked_nodes is None:
            blocked_nodes = []
            
        result = PathfindingResult("UCS (Uniform Cost Search)")
        start_time = time.time()
        
        # Validate nodes
        if start not in self.campus.graph or goal not in self.campus.graph:
            result.execution_time = time.time() - start_time
            return result
        
        if start in blocked_nodes or goal in blocked_nodes:
            result.execution_time = time.time() - start_time
            return result
        
        # Priority queue: (g_cost, counter, node, path)
        counter = 0
        pq = [(0, counter, start, [start])]
        visited = set()
        
        while pq:
            g_cost, _, current, path = heapq.heappop(pq)
            
            result.nodes_explored += 1
            result.steps.append((current, g_cost, g_cost))  # f=g for UCS
            
            # Goal found!
            if current == goal:
                result.path = path
                result.total_cost = g_cost
                result.success = True
                result.execution_time = time.time() - start_time
                return result
            
            # Skip if already visited
            if current in visited:
                continue
            visited.add(current)
            
            # Explore neighbors
            for neighbor, edge_weight in self.campus.get_neighbors(current):
                if neighbor not in visited and neighbor not in blocked_nodes:
                    new_g_cost = g_cost + edge_weight
                    
                    counter += 1
                    heapq.heappush(
                        pq,
                        (new_g_cost, counter, neighbor, path + [neighbor])
                    )
        
        # No path found
        result.execution_time = time.time() - start_time
        return result

class BFSPathfinder:
    """Breadth-First Search implementation (minimum hops)"""
    
    def __init__(self, campus: CampusGraph):
        self.campus = campus
    
    def find_path(self, start: str, goal: str, blocked_nodes: list = None):
        """
        BFS Algorithm: Finds path with minimum hops (minimum number of buildings)
        Uses Queue (FIFO) - level by level exploration
        """
        if blocked_nodes is None:
            blocked_nodes = []
        
        from collections import deque
        result = PathfindingResult("BFS (Breadth-First Search)")
        start_time = time.time()
        
        # Validate nodes
        if start not in self.campus.graph or goal not in self.campus.graph:
            result.execution_time = time.time() - start_time
            return result
        
        if start in blocked_nodes or goal in blocked_nodes:
            result.execution_time = time.time() - start_time
            return result
        
        # Queue: (node, path, total_cost)
        queue = deque([(start, [start], 0)])
        visited = set([start])
        
        while queue:
            current, path, cost = queue.popleft()
            result.nodes_explored += 1
            result.steps.append((current, cost, cost))  # For BFS: g_cost and f_cost same
            
            # Goal found!
            if current == goal:
                result.path = path
                result.total_cost = cost
                result.success = True
                result.execution_time = time.time() - start_time
                return result
            
            # Explore neighbors
            for neighbor, edge_weight in self.campus.get_neighbors(current):
                if neighbor not in visited and neighbor not in blocked_nodes:
                    visited.add(neighbor)
                    new_cost = cost + edge_weight
                    queue.append((neighbor, path + [neighbor], new_cost))
        
        # No path found
        result.execution_time = time.time() - start_time
        return result


class DFSPathfinder:
    """Depth-First Search implementation"""
    
    def __init__(self, campus: CampusGraph):
        self.campus = campus
    
    def find_path(self, start: str, goal: str, blocked_nodes: list = None):
        """
        DFS Algorithm: Deep path exploration using Stack (LIFO)
        Not guaranteed to find shortest path but memory efficient
        """
        if blocked_nodes is None:
            blocked_nodes = []
        
        result = PathfindingResult("DFS (Depth-First Search)")
        start_time = time.time()
        
        # Validate nodes
        if start not in self.campus.graph or goal not in self.campus.graph:
            result.execution_time = time.time() - start_time
            return result
        
        if start in blocked_nodes or goal in blocked_nodes:
            result.execution_time = time.time() - start_time
            return result
        
        visited = set()
        
        def dfs_recursive(node, goal, path, cost):
            """Recursive DFS implementation"""
            result.nodes_explored += 1
            result.steps.append((node, cost, cost))
            visited.add(node)
            
            # Goal found!
            if node == goal:
                result.path = path
                result.total_cost = cost
                result.success = True
                return True
            
            # Explore neighbors
            for neighbor, edge_weight in self.campus.get_neighbors(node):
                if neighbor not in visited and neighbor not in blocked_nodes:
                    new_cost = cost + edge_weight
                    if dfs_recursive(neighbor, goal, path + [neighbor], new_cost):
                        return True
            
            return False
        
        dfs_recursive(start, goal, [start], 0)
        result.execution_time = time.time() - start_time
        return result


class DijkstraPathfinder:
    """Dijkstra's Algorithm implementation"""
    
    def __init__(self, campus: CampusGraph):
        self.campus = campus
    
    def find_path(self, start: str, goal: str, blocked_nodes: list = None):
        """
        Dijkstra's Algorithm: Guaranteed optimal path
        Similar to UCS but with clearer semantics
        Expands nodes by lowest cost (no heuristic)
        """
        if blocked_nodes is None:
            blocked_nodes = []
        
        result = PathfindingResult("Dijkstra's Algorithm")
        start_time = time.time()
        
        # Validate nodes
        if start not in self.campus.graph or goal not in self.campus.graph:
            result.execution_time = time.time() - start_time
            return result
        
        if start in blocked_nodes or goal in blocked_nodes:
            result.execution_time = time.time() - start_time
            return result
        
        # Priority queue: (cost, counter, node, path)
        counter = 0
        pq = [(0, counter, start, [start])]
        visited = set()
        
        while pq:
            g_cost, _, current, path = heapq.heappop(pq)
            
            result.nodes_explored += 1
            result.steps.append((current, g_cost, g_cost))  # Dijkstra: no heuristic, so f=g
            
            # Goal found!
            if current == goal:
                result.path = path
                result.total_cost = g_cost
                result.success = True
                result.execution_time = time.time() - start_time
                return result
            
            # Skip if already visited
            if current in visited:
                continue
            visited.add(current)
            
            # Explore neighbors
            for neighbor, edge_weight in self.campus.get_neighbors(current):
                if neighbor not in visited and neighbor not in blocked_nodes:
                    new_cost = g_cost + edge_weight
                    
                    counter += 1
                    heapq.heappush(
                        pq,
                        (new_cost, counter, neighbor, path + [neighbor])
                    )
        
        # No path found
        result.execution_time = time.time() - start_time
        return result

def compare_algorithms(campus: CampusGraph, start: str, goal: str) -> Dict[str, PathfindingResult]:
    """Compare A* and UCS algorithms"""
    
    print(f"\n🎯 Finding path from '{start}' to '{goal}'...\n")
    
    # Run A*
    astar = AStarPathfinder(campus)
    astar_result = astar.find_path(start, goal)
    
    # Run UCS
    ucs = UCSPathfinder(campus)
    ucs_result = ucs.find_path(start, goal)
    
    # Run BFS
    bfs = BFSPathfinder(campus)
    bfs_result = bfs.find_path(start, goal)
    
    # Run DFS
    dfs = DFSPathfinder(campus)
    dfs_result = dfs.find_path(start, goal)
    
    # Run Dijkstra
    dijkstra = DijkstraPathfinder(campus)
    dijkstra_result = dijkstra.find_path(start, goal)
    
    # Print results
    print(astar_result)
    print(ucs_result)
    print(bfs_result)
    print(dfs_result)
    print(dijkstra_result)
    
    # Comparison
    print("\n📊 ALL ALGORITHMS COMPARISON")
    print("="*80)
    print(f"{'Metric':<25} {'A*':<12} {'UCS':<12} {'Dijkstra':<12} {'BFS':<12} {'DFS':<12}")
    print("-"*80)
    
    algorithms = {
        'A*': astar_result,
        'UCS': ucs_result,
        'Dijkstra': dijkstra_result,
        'BFS': bfs_result,
        'DFS': dfs_result
    }
    
    for algo_name, result in algorithms.items():
        if result.success:
            print(f"{'Nodes Explored':<25} {result.nodes_explored:<12}", end="")
    print()
    
    for algo_name, result in algorithms.items():
        if result.success:
            print(f"{'Execution Time (ms)':<25} {result.execution_time*1000:<12.4f}", end="")
    print()
    
    for algo_name, result in algorithms.items():
        if result.success:
            print(f"{'Path Cost':<25} {result.total_cost:<12.2f}", end="")
    print()
    
    return algorithms


if __name__ == "__main__":
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    from src.graph_builder import CampusGraph
    
    # Load campus
    campus = CampusGraph()
    campus.load_from_json("data/campus_map.json")
    
    # Test pathfinding
    results = compare_algorithms(campus, "Main Gate", "Sports Complex")
