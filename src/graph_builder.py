"""
Smart Campus Navigation System - Graph Builder
Builds and manages the campus graph structure
"""

import networkx as nx
import json
import math
from typing import Dict, Tuple, List


class CampusGraph:
    """Represents the campus as a weighted graph"""
    
    def __init__(self):
        self.graph = nx.Graph()
        self.positions = {}  # Store (x, y) coordinates for each node
        
    def add_building(self, name: str, x: float, y: float, description: str = ""):
        """Add a building/location to the campus"""
        self.graph.add_node(name, description=description)
        self.positions[name] = (x, y)
        
    def add_path(self, building1: str, building2: str, distance: float = None):
        """Add a path between two buildings"""
        if distance is None:
            # Auto-calculate distance using Euclidean formula
            distance = self.calculate_distance(building1, building2)
        self.graph.add_edge(building1, building2, weight=distance)
        
    def calculate_distance(self, building1: str, building2: str) -> float:
        """Calculate Euclidean distance between two buildings"""
        x1, y1 = self.positions[building1]
        x2, y2 = self.positions[building2]
        return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    
    def heuristic(self, node: str, goal: str) -> float:
        """
        Heuristic function for A* algorithm
        Returns straight-line distance (Euclidean distance) to goal
        """
        return self.calculate_distance(node, goal)
    
    def get_neighbors(self, node: str) -> List[Tuple[str, float]]:
        """Get all neighbors of a node with edge weights"""
        neighbors = []
        for neighbor in self.graph.neighbors(node):
            weight = self.graph[node][neighbor]['weight']
            neighbors.append((neighbor, weight))
        return neighbors
    
    def get_all_buildings(self) -> List[str]:
        """Return list of all building names"""
        return list(self.graph.nodes())
    
    def save_to_json(self, filename: str):
        """Save graph to JSON file"""
        data = {
            'nodes': [
                {
                    'name': node,
                    'x': self.positions[node][0],
                    'y': self.positions[node][1],
                    'description': self.graph.nodes[node].get('description', '')
                }
                for node in self.graph.nodes()
            ],
            'edges': [
                {
                    'from': u,
                    'to': v,
                    'distance': self.graph[u][v]['weight']
                }
                for u, v in self.graph.edges()
            ]
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_from_json(self, filename: str):
        """Load graph from JSON file (supports legacy 'nodes' or current 'buildings' formats)"""
        with open(filename, 'r') as f:
            data = json.load(f)

        # Clear existing graph
        self.graph.clear()
        self.positions.clear()

        # Detect node format
        if 'nodes' in data:  # legacy format
            node_list = data['nodes']
            for node_data in node_list:
                self.add_building(
                    node_data['name'],
                    node_data['x'],
                    node_data['y'],
                    node_data.get('description', '')
                )
        elif 'buildings' in data:  # current admin format
            for name, coords in data['buildings'].items():
                self.add_building(name, coords['x'], coords['y'], '')
        else:
            raise KeyError("No 'nodes' or 'buildings' key found in campus JSON")

        # Detect edge format
        if 'edges' in data:
            for edge_data in data['edges']:
                # Some files use 'distance', some use 'weight'
                distance = edge_data.get('distance', edge_data.get('weight'))
                self.add_path(edge_data['from'], edge_data['to'], distance)
        else:
            # If edges are missing, keep graph nodes only
            pass


def create_sample_campus() -> CampusGraph:
    """Create a realistic sample campus with multiple buildings"""
    campus = CampusGraph()
    
    # Add buildings with coordinates (x, y in meters)
    campus.add_building("Main Gate", 0, 0, "Campus entrance")
    campus.add_building("Library", 150, 100, "Central library with study halls")
    campus.add_building("Cafeteria", 100, 200, "Student cafeteria and food court")
    campus.add_building("Admin Block", 300, 50, "Administrative offices")
    campus.add_building("Computer Lab", 250, 150, "Computer science lab")
    campus.add_building("Lecture Hall A", 200, 250, "Main lecture hall")
    campus.add_building("Lecture Hall B", 350, 200, "Secondary lecture hall")
    campus.add_building("Sports Complex", 400, 300, "Gymnasium and sports facilities")
    campus.add_building("Hostel Block", 50, 350, "Student accommodation")
    campus.add_building("Engineering Block", 300, 350, "Engineering departments")
    campus.add_building("Parking Area", 100, 50, "Main parking lot")
    campus.add_building("Medical Center", 450, 100, "Campus health center")
    
    # Add paths (connections between buildings)
    # From Main Gate
    campus.add_path("Main Gate", "Parking Area")
    campus.add_path("Main Gate", "Library")
    
    # From Library
    campus.add_path("Library", "Cafeteria")
    campus.add_path("Library", "Computer Lab")
    campus.add_path("Library", "Parking Area")
    
    # From Cafeteria
    campus.add_path("Cafeteria", "Lecture Hall A")
    campus.add_path("Cafeteria", "Hostel Block")
    
    # From Admin Block
    campus.add_path("Admin Block", "Computer Lab")
    campus.add_path("Admin Block", "Medical Center")
    campus.add_path("Admin Block", "Parking Area")
    
    # From Computer Lab
    campus.add_path("Computer Lab", "Lecture Hall A")
    campus.add_path("Computer Lab", "Lecture Hall B")
    
    # From Lecture Halls
    campus.add_path("Lecture Hall A", "Lecture Hall B")
    campus.add_path("Lecture Hall A", "Engineering Block")
    campus.add_path("Lecture Hall B", "Sports Complex")
    campus.add_path("Lecture Hall B", "Engineering Block")
    
    # From Sports Complex
    campus.add_path("Sports Complex", "Engineering Block")
    campus.add_path("Sports Complex", "Medical Center")
    
    # From Hostel Block
    campus.add_path("Hostel Block", "Engineering Block")
    
    # Additional connections for better connectivity
    campus.add_path("Medical Center", "Lecture Hall B")
    
    return campus


if __name__ == "__main__":
    # Create and save sample campus
    campus = create_sample_campus()
    campus.save_to_json("data/campus_map.json")
    print("✅ Campus graph created and saved to data/campus_map.json")
    print(f"📍 Buildings: {len(campus.get_all_buildings())}")
    print(f"🛤️  Paths: {campus.graph.number_of_edges()}")
