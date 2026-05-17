"""
Quick Demo Script - Direct Algorithm Comparison
"""
import sys
import os

# Setup paths
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.graph_builder import CampusGraph
from src.pathfinding import compare_algorithms

# Load campus
campus = CampusGraph()
campus.load_from_json("data/campus_map.json")

# Show available buildings
print("\n" + "="*60)
print("🎓 SMART CAMPUS NAVIGATION SYSTEM - DEMO")
print("="*60)
print(f"\n📍 Total Buildings: {len(campus.get_all_buildings())}")
print(f"🛤️  Total Paths: {campus.graph.number_of_edges()}")

# Run demo comparison
print("\n" + "="*60)
print("DEMO: Finding Optimal Path")
print("="*60)

results = compare_algorithms(campus, "Main Gate", "Sports Complex")

print("\n" + "="*60)
print("✅ Demo Complete!")
print("="*60)
print("\nKey Takeaway:")
print("A* algorithm is MORE EFFICIENT than UCS because it uses")
print("heuristic (h) to guide search toward the goal intelligently!")
print("="*60 + "\n")
