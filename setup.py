#!/usr/bin/env python3
"""
Simple setup script for Travel Planner
This script will help you get everything ready to run the app!
"""

import sys
import subprocess
import os

def check_python():
    """Check if Python is installed and get version"""
    try:
        version = sys.version_info
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} is installed")
        return True
    except:
        print("❌ Python is not installed!")
        print("Please download Python from https://www.python.org/downloads/")
        return False

def install_package(package):
    """Install a Python package"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ {package} installed successfully")
        return True
    except subprocess.CalledProcessError:
        print(f"❌ Failed to install {package}")
        return False

def main():
    print("🚀 Travel Planner Setup")
    print("=" * 40)
    
    # Check Python
    if not check_python():
        return
    
    # List of required packages
    packages = ["flask", "networkx", "matplotlib"]
    
    print("\n📦 Installing required packages...")
    print("-" * 40)
    
    all_installed = True
    for package in packages:
        print(f"Installing {package}...")
        if not install_package(package):
            all_installed = False
    
    if all_installed:
        print("\n🎉 Setup complete!")
        print("=" * 40)
        print("To run the app:")
        print("1. Open terminal/command prompt")
        print("2. Navigate to this folder")
        print("3. Run: python app.py")
        print("4. Open browser and go to: http://localhost:5000")
        print("\nHappy traveling! ✈️")
    else:
        print("\n❌ Some packages failed to install.")
        print("Try running: pip install flask networkx matplotlib")

if __name__ == "__main__":
    main()
