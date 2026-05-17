# 🎓 Smart Campus Navigation System

An intelligent pathfinding system that helps navigate through a campus using advanced AI algorithms (A* and UCS).

## ✨ Features

### 🧠 Core Features
- **A* Algorithm** - Intelligent pathfinding using heuristic search
- **UCS (Uniform Cost Search)** - Guaranteed optimal path without heuristic
- **Live Algorithm Comparison** - See which algorithm performs better
- **Performance Metrics** - Track nodes explored, execution time, and efficiency

### 🎨 User Interface
- **Console Mode** - Quick text-based navigation
- **GUI Mode** - Professional Tkinter interface with:
  - Interactive campus map visualization
  - Dropdown location selection
  - Real-time path highlighting
  - Side-by-side algorithm comparison
  - Performance statistics display

### 🗺️ Campus Features
- **12 Realistic Buildings** - Library, Cafeteria, Labs, Hostels, etc.
- **Weighted Graph** - Actual distances between buildings
- **Flexible Design** - Easy to add/modify locations
- **JSON Storage** - Campus data stored in editable JSON format

---

## 🚀 Quick Start

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Run the Application
```bash
python main.py
```

Choose mode:
- **Option 1**: Console Mode (text-based)
- **Option 2**: GUI Mode (graphical interface)

---

## 📂 Project Structure

```
Smart Campus Navigation System/
├── src/
│   ├── graph_builder.py      # Campus graph creation & management
│   └── pathfinding.py         # A* and UCS algorithms
├── gui/
│   └── main_gui.py            # Tkinter GUI interface
├── data/
│   └── campus_map.json        # Campus graph data (auto-generated)
├── docs/
│   └── VIVA_GUIDE.md          # Viva preparation guide
├── main.py                    # Main entry point
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

---

## 🔍 Algorithm Explanation

### A* (A-Star) Algorithm
**Formula:** `f(n) = g(n) + h(n)`

- **g(n)** = Actual cost from start to node n
- **h(n)** = Heuristic estimate from n to goal (straight-line distance)
- **f(n)** = Total estimated cost

**Advantages:**
✅ Faster - explores fewer nodes  
✅ Uses heuristic to guide search  
✅ Still guarantees optimal path  

### UCS (Uniform Cost Search)
**Formula:** `f(n) = g(n)` (no heuristic)

- Only considers actual cost traveled
- Explores nodes in order of path cost
- No heuristic guidance

**Characteristics:**
⚠️ Slower - explores more nodes  
⚠️ Blind search - no goal awareness  
✅ Guaranteed optimal path  

---

## 📊 Sample Output

```
🎯 Finding path from 'Main Gate' to 'Sports Complex'...

============================================================
🔍 Algorithm: A* (A-Star)
============================================================
📍 Path: Main Gate → Library → Computer Lab → Lecture Hall B → Sports Complex
📏 Total Distance: 523.45 meters
🔢 Nodes Explored: 7
⏱️  Execution Time: 0.1234 ms
============================================================

============================================================
🔍 Algorithm: UCS (Uniform Cost Search)
============================================================
📍 Path: Main Gate → Library → Computer Lab → Lecture Hall B → Sports Complex
📏 Total Distance: 523.45 meters
🔢 Nodes Explored: 11
⏱️  Execution Time: 0.1890 ms
============================================================

📊 ALGORITHM COMPARISON
============================================================
Metric                         A*              UCS            
------------------------------------------------------------
Nodes Explored                 7               11             
Execution Time (ms)            0.1234          0.1890         

✨ A* explored 36.4% fewer nodes than UCS!
⚡ A* was 1.53x faster!
```

---

## 🎯 Campus Map

The system includes **12 interconnected buildings**:

| Building | Description |
|----------|-------------|
| Main Gate | Campus entrance |
| Library | Central library with study halls |
| Cafeteria | Student cafeteria and food court |
| Admin Block | Administrative offices |
| Computer Lab | Computer science lab |
| Lecture Hall A | Main lecture hall |
| Lecture Hall B | Secondary lecture hall |
| Sports Complex | Gymnasium and sports facilities |
| Hostel Block | Student accommodation |
| Engineering Block | Engineering departments |
| Parking Area | Main parking lot |
| Medical Center | Campus health center |

---

## 🛠️ Customization

### Add New Buildings
Edit `src/graph_builder.py`:

```python
campus.add_building("New Building", x=200, y=300, description="Description")
campus.add_path("New Building", "Existing Building")
```

### Modify Campus Layout
Edit `data/campus_map.json` directly or use the graph builder.

---

## 🎓 Viva Preparation

### Key Points:
1. **Why A* is better than UCS?**
   - A* uses heuristic (h) to intelligently guide search
   - Explores fewer nodes while maintaining optimality
   - Significantly faster for large graphs

2. **What is the heuristic?**
   - Straight-line distance (Euclidean distance) to goal
   - Admissible: never overestimates actual cost
   - Consistent: satisfies triangle inequality

3. **Time Complexity:**
   - A*: O(b^d) in worst case, but much better in practice
   - UCS: O(b^d)
   - Where b = branching factor, d = depth

4. **Space Complexity:**
   - Both: O(b^d) - must store visited nodes

### Viva Line:
> "A* is an **informed search algorithm** that uses a heuristic function to efficiently find the shortest path. By combining actual cost g(n) with estimated cost h(n), it explores fewer nodes than uninformed searches like UCS, making it both **faster and smarter** while still guaranteeing an optimal solution when using an admissible heuristic."

---

## 📝 Technical Details

### Technologies Used
- **Python 3.x** - Core language
- **NetworkX** - Graph data structure
- **heapq** - Priority queue for algorithms
- **Tkinter** - GUI framework
- **Matplotlib** - Graph visualization

### Performance
- Average execution time: < 1ms for typical campus
- Memory efficient: Stores only necessary nodes
- Scalable: Works with 100+ buildings

---

## 🤝 Contributing

Want to improve the project? Ideas:
- Add more buildings
- Implement Dijkstra's algorithm
- Add obstacles/blocked paths
- Real-time traffic simulation
- Mobile app version

---

## 📜 License

This project is created for educational purposes.

---

## 👨‍💻 Author

**Smart Campus Navigation System**  
AI/ML Project - Pathfinding & Graph Algorithms

---

## 🙏 Acknowledgments

- A* algorithm by Peter Hart, Nils Nilsson, and Bertram Raphael (1968)
- NetworkX library for graph operations
- Matplotlib for beautiful visualizations

---

**🎓 Perfect for:** Final Year Projects | AI Practicals | Algorithm Demonstrations | Viva Presentations

**⭐ Star this project if you found it helpful!**
