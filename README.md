# 🚀 Travel Itinerary Planner

A simple web app that helps you plan travel routes between Indian cities. Just enter your start and end cities, and get the shortest route with a visual map!

## ✨ What it does

- 🗺️ Find the shortest route between cities
- 📊 See alternative routes
- 📈 Visual graph showing all cities and connections
- 💰 Plan your budget
- 📝 Create a checklist of items you need
- 📅 Set your travel dates

## 🏙️ Available Cities

- Delhi, Mumbai, Chennai, Bangalore
- Hyderabad, Kolkata, Ahmedabad, Pune

## 🚀 Super Easy Setup (Choose Your Method!)

### Method 1: One-Click Setup (Recommended!)

**Windows Users:**
1. Download the project
2. Double-click `run_app.bat`
3. Wait for setup to complete
4. Open browser to http://localhost:5000

**Mac/Linux Users:**
1. Download the project
2. Open terminal in the project folder
3. Run: `chmod +x run_app.sh && ./run_app.sh`
4. Open browser to http://localhost:5000

### Method 2: Manual Setup

#### Step 1: Download Python
First, make sure you have Python installed:
- **Windows**: Download from [python.org](https://www.python.org/downloads/) (check "Add Python to PATH" during installation)
- **Mac**: Python usually comes pre-installed
- **Linux**: Run `sudo apt-get install python3 python3-pip` (Ubuntu/Debian)

#### Step 2: Download and Setup
```bash
# Download the project
git clone <your-repository-url>
cd travel-planner

# Install the required packages
pip install flask networkx matplotlib
```

#### Step 3: Run the App
```bash
python app.py
```

Then open your browser and go to: **http://localhost:5000**

### Method 3: Using Setup Script
```bash
python setup.py
```

That's it! 🎉

## 📁 What's in the folder?

```
travel-planner/
├── app.py              ← The main app (run this!)
├── planner.py          ← Route calculation logic
├── static/             ← CSS and images
├── templates/          ← Web pages
├── requirements.txt    ← Package list
├── setup.py            ← Automatic setup script
├── run_app.bat         ← Windows one-click launcher
├── run_app.sh          ← Mac/Linux one-click launcher
└── README.md          ← This file
```

## 🎯 How to use

1. **Start the app**: Run `python app.py`
2. **Open browser**: Go to http://localhost:5000
3. **Fill the form**:
   - Pick your start city
   - Pick your destination city
   - Set your travel dates
   - Enter your budget
   - List items you need (like "passport, camera, snacks")
4. **Click "Plan Trip"** and see your route!

## 🔧 If something goes wrong...

### "Python not found"
- **Windows**: Make sure you checked "Add Python to PATH" during installation
- **Mac/Linux**: Try `python3` instead of `python`

### "pip not found"
- **Windows**: Try `py -m pip install flask networkx matplotlib`
- **Mac/Linux**: Try `pip3` instead of `pip`

### "Port 5000 is busy"
- Change the last line in `app.py` to: `app.run(host="0.0.0.0", port=8080, debug=True)`
- Then go to http://localhost:8080

### "Module not found"
- Run this command: `pip install flask networkx matplotlib`

### "Permission denied"
- **Windows**: Run Command Prompt as Administrator
- **Mac/Linux**: Add `sudo` before the command

## 💡 Pro Tips

- **Keep the terminal open** while using the app
- **Press Ctrl+C** in the terminal to stop the app
- **Refresh the page** if the graph doesn't show up
- **Use commas** to separate items in the checklist

## 🆘 Still having trouble?

1. Make sure Python is installed: `python --version`
2. Make sure pip is installed: `pip --version`
3. Try installing packages one by one:
   ```bash
   pip install flask
   pip install networkx
   pip install matplotlib
   ```

## 📞 Need help?

Open an issue in the repository or contact the developer!

---

**Note**: This is a demo app for learning purposes. The distances are approximate.
