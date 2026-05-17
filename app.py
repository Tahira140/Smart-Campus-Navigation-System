"""
Smart Campus Navigation System - Flask Web Application
Backend API for pathfinding
"""

from flask import Flask, render_template, request, jsonify
import sys
import os

# Add src to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.graph_builder import CampusGraph
from src.pathfinding import (
    AStarPathfinder, UCSPathfinder, BFSPathfinder, 
    DFSPathfinder, DijkstraPathfinder
)
from src.time_predictor import get_time_estimate
from src.result_logger import log_pathfinding_result

app = Flask(__name__)

# Load campus data
campus = CampusGraph()
try:
    campus.load_from_json("data/campus_map.json")
except FileNotFoundError:
    print("⚠️ Campus data not found! Run graph_builder.py first.")

@app.route('/')
def index():
    """Main page"""
    buildings = list(campus.graph.nodes())
    return render_template('index.html', buildings=buildings)

@app.route('/api/buildings', methods=['GET'])
def get_buildings():
    """Get all buildings with coordinates"""
    buildings_data = []
    for node in campus.graph.nodes():
        # Get position from campus.positions dict
        pos = campus.positions.get(node, (0, 0))
        buildings_data.append({
            'name': node,
            'x': pos[0],
            'y': pos[1]
        })
    return jsonify(buildings_data)

@app.route('/api/paths', methods=['GET'])
def get_paths():
    """Get all paths/edges"""
    paths_data = []
    for edge in campus.graph.edges(data=True):
        paths_data.append({
            'from': edge[0],
            'to': edge[1],
            'weight': edge[2]['weight']
        })
    return jsonify(paths_data)

@app.route('/api/find-path-animated', methods=['POST'])
def find_path_animated():
    """Find path with step-by-step exploration data for animation"""
    data = request.json
    start = data.get('start')
    destination = data.get('destination')
    algo_name = data.get('algorithm', 'astar')
    
    # Validate inputs
    if not start or not destination:
        return jsonify({'error': 'Start and destination required'}), 400
    
    # Run selected algorithm
    if algo_name == 'ucs':
        pathfinder = UCSPathfinder(campus)
    elif algo_name == 'bfs':
        pathfinder = BFSPathfinder(campus)
    elif algo_name == 'dfs':
        pathfinder = DFSPathfinder(campus)
    elif algo_name == 'dijkstra':
        pathfinder = DijkstraPathfinder(campus)
    else:  # Default to A*
        pathfinder = AStarPathfinder(campus)
    
    result = pathfinder.find_path(start, destination)
    
    # Prepare response with step-by-step data
    response = {
        'success': result.success,
        'path': result.path if result.success else [],
        'distance': round(result.total_cost, 2) if result.success else 0,
        'nodes_explored': result.nodes_explored,
        'execution_time': round(result.execution_time, 4),
        'algorithm': result.algorithm_name,
        'steps': [(step[0], round(step[1], 2), round(step[2], 2)) for step in result.steps]  # (node, g_cost, f_cost)
    }
    
    return jsonify(response)

@app.route('/api/find-path', methods=['POST'])
def find_path():
    """Find path between two locations"""
    data = request.get_json()
    
    start = data.get('start')
    destination = data.get('destination')
    algorithm = data.get('algorithm', 'astar')
    
    # Validate inputs
    if not start or not destination:
        return jsonify({'error': 'Start and destination required'}), 400
    
    if start not in campus.graph.nodes() or destination not in campus.graph.nodes():
        return jsonify({'error': 'Invalid building name'}), 400
    
    # Select pathfinder based on algorithm
    algorithm_map = {
        'astar': (AStarPathfinder, 'A*'),
        'ucs': (UCSPathfinder, 'UCS'),
        'bfs': (BFSPathfinder, 'BFS'),
        'dfs': (DFSPathfinder, 'DFS'),
        'dijkstra': (DijkstraPathfinder, "Dijkstra's")
    }
    
    PathfinderClass, algo_name = algorithm_map.get(algorithm, (AStarPathfinder, 'A*'))
    pathfinder = PathfinderClass(campus)
    result = pathfinder.find_path(start, destination)
    
    # Get time estimate
    estimated_time = get_time_estimate(result.total_cost) if result.success else "N/A"
    
    # Prepare response
    response = {
        'success': result.success,
        'path': result.path if result.success else [],
        'distance': round(result.total_cost, 2) if result.success else 0,
        'nodes_explored': result.nodes_explored,
        'execution_time': round(result.execution_time, 4),
        'estimated_time': estimated_time,  # Already a formatted string like "12.5 minutes"
        'algorithm': algo_name
    }
    
    return jsonify(response)

@app.route('/api/compare', methods=['POST'])
def compare_algorithms():
    """Compare A* and UCS algorithms"""
    data = request.get_json()
    
    start = data.get('start')
    destination = data.get('destination')
    
    # Validate inputs
    if not start or not destination:
        return jsonify({'error': 'Start and destination required'}), 400
    
    # Run A*
    astar = AStarPathfinder(campus)
    astar_result = astar.find_path(start, destination)
    
    # Run UCS
    ucs = UCSPathfinder(campus)
    ucs_result = ucs.find_path(start, destination)
    
    # (Logging handled per-algorithm above)
    
    # Calculate improvement
    improvement = 0
    if ucs_result.nodes_explored > 0:
        improvement = ((ucs_result.nodes_explored - astar_result.nodes_explored) / 
                      ucs_result.nodes_explored * 100)
    
    response = {
        'astar': {
            'path': astar_result.path if astar_result.success else [],
            'distance': round(astar_result.total_cost, 2),
            'nodes_explored': astar_result.nodes_explored,
            'execution_time': round(astar_result.execution_time, 4)
        },
        'ucs': {
            'path': ucs_result.path if ucs_result.success else [],
            'distance': round(ucs_result.total_cost, 2),
            'nodes_explored': ucs_result.nodes_explored,
            'execution_time': round(ucs_result.execution_time, 4)
        },
        'improvement': round(improvement, 1)
    }
    
    return jsonify(response)

if __name__ == '__main__':
    print("🎓 Smart Campus Navigation System - Web Server")
    # Admin Panel Routes
    @app.route('/admin')
    def admin_panel():
        """Admin panel page"""
        return render_template('admin.html')

    @app.route('/api/admin/add-building', methods=['POST'])
    def add_building():
        """Add new building"""
        data = request.json
        name = data.get('name', '').strip()
        x = data.get('x')
        y = data.get('y')
    
        # Validate
        if not name or x is None or y is None:
            return jsonify({'success': False, 'error': 'All fields required'}), 400
    
        if name in campus.graph.nodes():
            return jsonify({'success': False, 'error': 'Building already exists'}), 400
    
        try:
            # Add to graph
            campus.graph.add_node(name)
            campus.positions[name] = (float(x), float(y))
        
            # Save to JSON
            import json
            buildings_data = {}
            for node in campus.graph.nodes():
                pos = campus.positions.get(node, (0, 0))
                buildings_data[node] = {'x': pos[0], 'y': pos[1]}
        
            with open('data/campus_map.json', 'r') as f:
                map_data = json.load(f)
        
            map_data['buildings'] = buildings_data
        
            with open('data/campus_map.json', 'w') as f:
                json.dump(map_data, f, indent=2)
        
            return jsonify({'success': True, 'message': 'Building added'})
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 500

    @app.route('/api/admin/delete-building', methods=['POST'])
    def delete_building():
        """Delete building"""
        data = request.json
        name = data.get('name', '').strip()
    
        if not name or name not in campus.graph.nodes():
            return jsonify({'success': False, 'error': 'Building not found'}), 400
    
        try:
            # Remove from graph
            campus.graph.remove_node(name)
            if name in campus.positions:
                del campus.positions[name]
        
            # Save to JSON
            import json
            buildings_data = {}
            for node in campus.graph.nodes():
                pos = campus.positions.get(node, (0, 0))
                buildings_data[node] = {'x': pos[0], 'y': pos[1]}
        
            # Get edges
            edges_data = []
            for edge in campus.graph.edges(data=True):
                edges_data.append({
                    'from': edge[0],
                    'to': edge[1],
                    'weight': edge[2]['weight']
                })
        
            with open('data/campus_map.json', 'w') as f:
                json.dump({
                    'buildings': buildings_data,
                    'edges': edges_data
                }, f, indent=2)
        
            return jsonify({'success': True, 'message': 'Building deleted'})
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 500

    @app.route('/api/admin/update-building', methods=['POST'])
    def update_building():
        """Update building coordinates"""
        data = request.json
        name = data.get('name', '').strip()
        x = data.get('x')
        y = data.get('y')
    
        if not name or x is None or y is None:
            return jsonify({'success': False, 'error': 'All fields required'}), 400
    
        if name not in campus.graph.nodes():
            return jsonify({'success': False, 'error': 'Building not found'}), 400
    
        try:
            # Update position
            campus.positions[name] = (float(x), float(y))
        
            # Save to JSON
            import json
            buildings_data = {}
            for node in campus.graph.nodes():
                pos = campus.positions.get(node, (0, 0))
                buildings_data[node] = {'x': pos[0], 'y': pos[1]}
        
            edges_data = []
            for edge in campus.graph.edges(data=True):
                edges_data.append({
                    'from': edge[0],
                    'to': edge[1],
                    'weight': edge[2]['weight']
                })
        
            with open('data/campus_map.json', 'w') as f:
                json.dump({
                    'buildings': buildings_data,
                    'edges': edges_data
                }, f, indent=2)
        
            return jsonify({'success': True, 'message': 'Building updated'})
        except Exception as e:
            return jsonify({'success': False, 'error': str(e)}), 500

    print("📍 Open browser: http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)
