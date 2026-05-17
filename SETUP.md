# 🚀 Quick Setup Instructions

## Installation Steps:

### 1️⃣ Install Python
If you don't have Python installed, download from: https://www.python.org/downloads/

Make sure to check "Add Python to PATH" during installation!

### 2️⃣ Install Dependencies

Open PowerShell or Command Prompt in project folder and run:

```bash
py -m pip install networkx matplotlib
```

OR if 'py' doesn't work, try:

```bash
python -m pip install networkx matplotlib
```

OR install individually:

```bash
py -m pip install networkx
py -m pip install matplotlib
```

### 3️⃣ Run the Project

```bash
py main.py
```

Then select:
- Option 1: Console Mode (no GUI dependencies needed)
- Option 2: GUI Mode (requires matplotlib)

---

## 🎯 First Time Setup (Complete Steps):

1. **Generate Campus Data:**
   ```bash
   py src/graph_builder.py
   ```
   This creates `data/campus_map.json`

2. **Test Console Mode:**
   ```bash
   py main.py
   ```
   Choose option 1, enter "Main Gate" and "Sports Complex"

3. **Test GUI Mode:**
   ```bash
   py main.py
   ```
   Choose option 2, click "Find Path"

---

## 🔧 Troubleshooting:

### Python not found?
- Install Python from python.org
- Restart your terminal after installation
- Try `py` instead of `python`

### Import errors?
- Run: `py -m pip install --upgrade networkx matplotlib`
- Check Python version: `py --version` (should be 3.7+)

### GUI not opening?
- Ensure tkinter is installed (comes with Python)
- Test: `py -c "import tkinter"`
- If error, reinstall Python with tkinter option

---

## ✅ Quick Test:

Run this to verify everything works:

```bash
py -c "import networkx; import matplotlib; print('✅ All dependencies installed!')"
```

---

## 📞 Need Help?

If you see errors, run:
```bash
py --version
py -m pip list
```

And check if networkx and matplotlib are listed!
