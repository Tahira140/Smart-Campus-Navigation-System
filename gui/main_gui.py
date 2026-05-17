"""
Smart Campus Navigation System - Main GUI
Professional Tkinter interface with visualization
"""

import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import networkx as nx
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.graph_builder import CampusGraph
from src.pathfinding import AStarPathfinder, UCSPathfinder, PathfindingResult
from src.time_predictor import get_time_estimate
from src.result_logger import log_pathfinding_result


class CampusNavigationGUI:
    """Main GUI application"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🎓 Smart Campus Navigation System")
        self.root.geometry("1400x800")
        self.root.configure(bg='#f0f0f0')
        
        # Load campus data
        self.campus = CampusGraph()
        try:
            self.campus.load_from_json("data/campus_map.json")
        except FileNotFoundError:
            messagebox.showerror("Error", "Campus data not found! Run graph_builder.py first.")
            self.root.destroy()
            return
        
        # Results storage
        self.astar_result = None
        self.ucs_result = None
        
        self._create_widgets()
        
    def _create_widgets(self):
        """Create all GUI widgets"""
        
        # Title
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        title_frame.pack(fill='x')
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="🎓 Smart Campus Navigation System",
            font=('Arial', 24, 'bold'),
            bg='#2c3e50',
            fg='white'
        )
        title_label.pack(pady=20)
        
        # Main container
        main_container = tk.Frame(self.root, bg='#f0f0f0')
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left panel - Controls
        left_panel = tk.Frame(main_container, bg='white', width=350)
        left_panel.pack(side='left', fill='y', padx=(0, 10))
        left_panel.pack_propagate(False)
        
        # Right panel - Visualization
        right_panel = tk.Frame(main_container, bg='white')
        right_panel.pack(side='right', fill='both', expand=True)
        
        self._create_control_panel(left_panel)
        self._create_visualization_panel(right_panel)
        
    def _create_control_panel(self, parent):
        """Create the control panel"""
        
        # Input Section
        input_frame = tk.LabelFrame(parent, text="📍 Select Locations", font=('Arial', 12, 'bold'),
                                   bg='white', padx=20, pady=15)
        input_frame.pack(fill='x', padx=10, pady=10)
        
        # Start location
        tk.Label(input_frame, text="Start Location:", font=('Arial', 10),
                bg='white').grid(row=0, column=0, sticky='w', pady=5)
        
        self.start_var = tk.StringVar()
        self.start_combo = ttk.Combobox(input_frame, textvariable=self.start_var,
                                       values=self.campus.get_all_buildings(),
                                       state='readonly', width=25)
        self.start_combo.grid(row=0, column=1, pady=5)
        self.start_combo.set("Main Gate")
        
        # Destination
        tk.Label(input_frame, text="Destination:", font=('Arial', 10),
                bg='white').grid(row=1, column=0, sticky='w', pady=5)
        
        self.dest_var = tk.StringVar()
        self.dest_combo = ttk.Combobox(input_frame, textvariable=self.dest_var,
                                      values=self.campus.get_all_buildings(),
                                      state='readonly', width=25)
        self.dest_combo.grid(row=1, column=1, pady=5)
        self.dest_combo.set("Sports Complex")
        
        # Algorithm Selection
        algo_frame = tk.LabelFrame(parent, text="🤖 Algorithm", font=('Arial', 12, 'bold'),
                                  bg='white', padx=20, pady=15)
        algo_frame.pack(fill='x', padx=10, pady=10)
        
        self.algo_var = tk.StringVar(value="both")
        
        tk.Radiobutton(algo_frame, text="A* Algorithm", variable=self.algo_var,
                      value="astar", font=('Arial', 10), bg='white').pack(anchor='w', pady=3)
        tk.Radiobutton(algo_frame, text="UCS Algorithm", variable=self.algo_var,
                      value="ucs", font=('Arial', 10), bg='white').pack(anchor='w', pady=3)
        tk.Radiobutton(algo_frame, text="Compare Both", variable=self.algo_var,
                      value="both", font=('Arial', 10), bg='white').pack(anchor='w', pady=3)
        
        # Find Path Button
        find_btn = tk.Button(parent, text="🔍 Find Path", font=('Arial', 14, 'bold'),
                            bg='#27ae60', fg='white', command=self._find_path,
                            cursor='hand2', pady=10)
        find_btn.pack(fill='x', padx=10, pady=20)
        
        # Results Section
        results_frame = tk.LabelFrame(parent, text="📊 Results", font=('Arial', 12, 'bold'),
                                     bg='white', padx=15, pady=15)
        results_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Results text widget
        self.results_text = tk.Text(results_frame, font=('Consolas', 9),
                                   wrap='word', height=15)
        self.results_text.pack(fill='both', expand=True)
        
        scrollbar = tk.Scrollbar(results_frame, command=self.results_text.yview)
        scrollbar.pack(side='right', fill='y')
        self.results_text.config(yscrollcommand=scrollbar.set)
        
    def _create_visualization_panel(self, parent):
        """Create the visualization panel"""
        
        viz_label = tk.Label(parent, text="🗺️ Campus Map Visualization",
                           font=('Arial', 14, 'bold'), bg='white')
        viz_label.pack(pady=10)
        
        # Matplotlib figure
        self.figure = Figure(figsize=(10, 8), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.figure, parent)
        self.canvas.get_tk_widget().pack(fill='both', expand=True, padx=10, pady=10)
        
        # Draw initial campus map
        self._draw_campus_map()
        
    def _draw_campus_map(self, highlight_path=None, algorithm=""):
        """Draw the campus map with optional path highlighting"""
        
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        
        # Get positions
        pos = self.campus.positions
        
        # Draw all edges (paths)
        nx.draw_networkx_edges(
            self.campus.graph,
            pos,
            ax=ax,
            edge_color='#bdc3c7',
            width=2,
            alpha=0.6
        )
        
        # Draw all nodes
        nx.draw_networkx_nodes(
            self.campus.graph,
            pos,
            ax=ax,
            node_color='#3498db',
            node_size=700,
            alpha=0.9
        )
        
        # Highlight path if provided
        if highlight_path and len(highlight_path) > 1:
            # Draw path edges
            path_edges = [(highlight_path[i], highlight_path[i+1]) 
                         for i in range(len(highlight_path)-1)]
            nx.draw_networkx_edges(
                self.campus.graph,
                pos,
                ax=ax,
                edgelist=path_edges,
                edge_color='#e74c3c',
                width=4,
                alpha=1.0
            )
            
            # Highlight path nodes
            nx.draw_networkx_nodes(
                self.campus.graph,
                pos,
                ax=ax,
                nodelist=highlight_path,
                node_color='#e74c3c',
                node_size=800,
                alpha=1.0
            )
            
            # Highlight start and end
            nx.draw_networkx_nodes(
                self.campus.graph,
                pos,
                ax=ax,
                nodelist=[highlight_path[0]],
                node_color='#2ecc71',
                node_size=900,
                alpha=1.0
            )
            nx.draw_networkx_nodes(
                self.campus.graph,
                pos,
                ax=ax,
                nodelist=[highlight_path[-1]],
                node_color='#f39c12',
                node_size=900,
                alpha=1.0
            )
        
        # Draw labels with better visibility
        nx.draw_networkx_labels(
            self.campus.graph,
            pos,
            ax=ax,
            font_size=7,
            font_weight='bold',
            font_color='black',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='black', alpha=0.9)
        )
        
        # Add title
        title = "Campus Map"
        if algorithm:
            title += f" - {algorithm} Path"
        ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
        
        ax.axis('off')
        ax.margins(0.1)
        
        self.canvas.draw()
        
    def _find_path(self):
        """Execute pathfinding algorithm(s)"""
        
        start = self.start_var.get()
        dest = self.dest_var.get()
        
        if not start or not dest:
            messagebox.showwarning("Warning", "Please select both start and destination!")
            return
        
        if start == dest:
            messagebox.showinfo("Info", "Start and destination are the same!")
            return
        
        # Clear previous results
        self.results_text.delete(1.0, tk.END)
        
        algo_choice = self.algo_var.get()
        
        # Run algorithms
        if algo_choice in ["astar", "both"]:
            astar = AStarPathfinder(self.campus)
            self.astar_result = astar.find_path(start, dest)
            self._display_result(self.astar_result)
            
        if algo_choice in ["ucs", "both"]:
            ucs = UCSPathfinder(self.campus)
            self.ucs_result = ucs.find_path(start, dest)
            self._display_result(self.ucs_result)
        
        # Show comparison if both were run
        if algo_choice == "both" and self.astar_result.success and self.ucs_result.success:
            self._display_comparison()
        
        # Visualize path
        if algo_choice == "astar" and self.astar_result.success:
            self._draw_campus_map(self.astar_result.path, "A*")
        elif algo_choice == "ucs" and self.ucs_result.success:
            self._draw_campus_map(self.ucs_result.path, "UCS")
        elif algo_choice == "both" and self.astar_result.success:
            self._draw_campus_map(self.astar_result.path, "A*")
            
    def _display_result(self, result: PathfindingResult):
        """Display algorithm result in text widget"""
        
        self.results_text.insert(tk.END, "="*50 + "\n")
        self.results_text.insert(tk.END, f"🔍 {result.algorithm_name}\n")
        self.results_text.insert(tk.END, "="*50 + "\n\n")
        
        if result.success:
            path_str = " → ".join(result.path)
            self.results_text.insert(tk.END, f"📍 Path:\n{path_str}\n\n")
            self.results_text.insert(tk.END, f"📏 Total Distance: {result.total_cost:.2f} meters\n")
            self.results_text.insert(tk.END, f"🔢 Nodes Explored: {result.nodes_explored}\n")
            self.results_text.insert(tk.END, f"⏱️  Time: {result.execution_time*1000:.4f} ms\n\n")
        else:
            self.results_text.insert(tk.END, "❌ No path found!\n\n")
            
    def _display_comparison(self):
        """Display algorithm comparison"""
        
        self.results_text.insert(tk.END, "\n" + "="*50 + "\n")
        self.results_text.insert(tk.END, "📊 ALGORITHM COMPARISON\n")
        self.results_text.insert(tk.END, "="*50 + "\n\n")
        
        self.results_text.insert(tk.END, f"{'Metric':<25} {'A*':<12} {'UCS':<12}\n")
        self.results_text.insert(tk.END, "-"*50 + "\n")
        self.results_text.insert(tk.END, 
            f"{'Nodes Explored':<25} {self.astar_result.nodes_explored:<12} "
            f"{self.ucs_result.nodes_explored:<12}\n")
        self.results_text.insert(tk.END,
            f"{'Time (ms)':<25} {self.astar_result.execution_time*1000:<12.4f} "
            f"{self.ucs_result.execution_time*1000:<12.4f}\n\n")
        
        efficiency = ((self.ucs_result.nodes_explored - self.astar_result.nodes_explored) 
                     / self.ucs_result.nodes_explored) * 100
        speedup = self.ucs_result.execution_time / self.astar_result.execution_time
        
        self.results_text.insert(tk.END, f"✨ A* explored {efficiency:.1f}% fewer nodes!\n")
        self.results_text.insert(tk.END, f"⚡ A* was {speedup:.2f}x faster!\n")


def main():
    root = tk.Tk()
    app = CampusNavigationGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
