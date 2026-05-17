# 🎓 Smart Campus Navigation - Setup Guide for Friends

## What Your Friend Needs to Download

### 1️⃣ **Python (Required)**
- Download: https://www.python.org/downloads/
- Download **Python 3.8 or higher** (Latest is 3.12)
- ⚠️ **IMPORTANT:** During installation, check the box: **"Add Python to PATH"**

### 2️⃣ **This Project**
- Get all project files (copy the entire folder or download as ZIP)

---

## 📦 Setup Steps (Easy)

### Step 1: Install Python Dependencies

Open **PowerShell** or **Command Prompt** in the project folder and run:

```bash
pip install -r requirements.txt
```

This will install:
- **Flask** - Web server
- **networkx** - Graph algorithms
- **matplotlib** - Visualization (optional)

**If that doesn't work, try:**
```bash
py -m pip install -r requirements.txt
```

---

### Step 2: Start the Web App

Run this command:
```bash
python app.py
```

Or if that doesn't work:
```bash
py app.py
```

**Expected output:**
```
🎓 Smart Campus Navigation System - Web Server
📍 Open browser: http://localhost:5000
==================================================
 * Running on http://127.0.0.1:5000
```

---

### Step 3: Open in Browser

Once the server is running, open your web browser and go to:
```
http://localhost:5000
```

You should see the **Smart Campus Navigation System** with:
- ✅ 12 Buildings
- ✅ 20 Paths
- ✅ Interactive Campus Map
- ✅ 5 Pathfinding Algorithms (A*, Dijkstra, UCS, BFS, DFS)
- ✅ Admin Panel for managing buildings

---

## 🛠️ Troubleshooting

### "Python not found" error
**Solution:**
1. Install Python from python.org
2. Make sure to check **"Add Python to PATH"**
3. Restart PowerShell/Command Prompt
4. Try `py --version` instead of `python --version`

### "ModuleNotFoundError" / Missing packages
**Solution:**
```bash
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

### Port 5000 already in use
**Solution:**
```bash
# Kill the process using port 5000
# On Windows PowerShell:
Get-Process | Where-Object { $_.Name -eq "python" } | Stop-Process -Force
```

Then restart the app.

### Can't open http://localhost:5000
**Solution:**
1. Make sure the Flask server is still running
2. Try `http://127.0.0.1:5000` instead
3. Check that no firewall is blocking port 5000

---

## 🎯 Features to Try

Once the app is running:

1. **Select Buildings**
   - Choose "Start Location" and "Destination" from dropdowns

2. **Pick an Algorithm**
   - A* Algorithm (Fastest)
   - Dijkstra (Optimal)
   - UCS (Guaranteed)
   - BFS (Simple)
   - DFS (Memory-Efficient)

3. **Find Path**
   - Click "Find Optimal Path" to get the shortest route
   - Click "Animate Pathfinding" to see step-by-step exploration
   - Click "Compare Algorithms" to compare A* vs UCS

4. **Admin Panel**
   - Click "Admin Panel" button to add/edit/delete buildings
   - Manage campus locations in real-time

---

## 📂 Project Structure

```
Smart Campus Navigation System/
├── app.py                    # Flask web server (RUN THIS)
├── requirements.txt          # Dependencies to install
├── data/
│   └── campus_map.json      # Buildings & paths data
├── src/
│   ├── graph_builder.py     # Graph management
│   ├── pathfinding.py       # 5 pathfinding algorithms
│   ├── time_predictor.py    # Walking time estimates
│   └── result_logger.py     # Logging
├── static/
│   ├── style.css            # Main styling
│   ├── script.js            # Canvas map & interactions
│   └── overrides.css        # Additional CSS
└── templates/
    ├── index.html           # Main page
    └── admin.html           # Admin panel
```

---

## ⚡ Quick Start Command

Copy-paste this entire block into PowerShell/Command Prompt:

```bash
# Navigate to project folder
cd "C:\path\to\Smart Campus Navigation System"

# Install dependencies
py -m pip install -r requirements.txt

# Run the web app
py app.py

# App will be at http://localhost:5000
```

---

## ❓ FAQ

**Q: Do I need to download anything else?**  
A: No! Just Python and the project files. Everything else is installed automatically.

**Q: Can I run this on my phone?**  
A: Yes! Once the server is running, other devices on the same WiFi can access:
   `http://<your-computer-ip>:5000`
   (Get your IP with `ipconfig` command)

**Q: Do I need to run a setup script?**  
A: No! Just install requirements.txt and run `app.py`

**Q: How do I stop the server?**  
A: Press `CTRL + C` in the terminal

---

## 📞 Still Having Issues?

1. Check Python is installed: `py --version`
2. Check pip works: `py -m pip --version`
3. Try installing one package at a time:
   ```bash
   py -m pip install Flask
   py -m pip install networkx
   ```
4. Make sure you're in the correct project folder

**Good luck! 🚀**
