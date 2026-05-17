
"""
Smart Campus Navigation System - Result Logger
Logs each pathfinding run to CSV for analysis and credibility
"""

import csv
import os
from datetime import datetime


class ResultLogger:
    """Logs pathfinding results to CSV"""
    
    def __init__(self, log_file: str = "data/results_history.csv"):
        self.log_file = log_file
        self._ensure_csv_exists()
    
    def _ensure_csv_exists(self):
        """Create CSV file with headers if it doesn't exist"""
        if not os.path.exists(self.log_file):
            with open(self.log_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow([
                    'Timestamp',
                    'Start',
                    'Destination',
                    'Algorithm',
                    'Distance (m)',
                    'Time (ms)',
                    'Nodes Explored',
                    'Path Found',
                    'Blocked Nodes'
                ])
    
    def log_result(self, start: str, destination: str, algo_name: str, 
                   distance: float, exec_time_ms: float, nodes_explored: int,
                   path_found: bool, blocked_nodes: list = None):
        """Log a single pathfinding result"""
        try:
            blocked_str = ','.join(blocked_nodes) if blocked_nodes else "None"
            
            with open(self.log_file, 'a', newline='') as f:
                writer = csv.writer(f)
                writer.writerow([
                    datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    start,
                    destination,
                    algo_name,
                    f"{distance:.2f}",
                    f"{exec_time_ms:.4f}",
                    nodes_explored,
                    'Yes' if path_found else 'No',
                    blocked_str
                ])
        except Exception as e:
            print(f"Warning: Could not log result ({e})")


# Global logger instance
_logger = ResultLogger()


def log_pathfinding_result(start: str, destination: str, result):
    """Convenience function to log result from PathfindingResult object"""
    try:
        _logger.log_result(
            start,
            destination,
            result.algorithm_name,
            result.total_cost,
            result.execution_time * 1000,  # Convert to ms
            result.nodes_explored,
            result.success
        )
    except:
        pass  # Silently fail if logging fails
