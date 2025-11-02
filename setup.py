#!/usr/bin/env python3
"""
Setup script for LinkedIn Engineering Manager Connections Finder
"""

import os
import shutil

def setup():
    print("Setting up LinkedIn Engineering Manager Connections Finder...")
    
    # Check if .env exists
    if not os.path.exists('.env'):
        if os.path.exists('.env.example'):
            shutil.copy('.env.example', '.env')
            print("✓ Created .env file from .env.example")
            print("⚠️  Please edit .env file and add your LinkedIn credentials")
        else:
            print("❌ .env.example not found")
    else:
        print("✓ .env file already exists")
    
    # Check if virtual environment is activated
    if os.environ.get('VIRTUAL_ENV'):
        print("✓ Virtual environment is activated")
    else:
        print("⚠️  Virtual environment not detected")
        print("   Run: source venv/bin/activate")
    
    print("\nNext steps:")
    print("1. Edit .env file with your LinkedIn credentials")
    print("2. Run: python main.py")
    print("\nNote: Use this tool responsibly and respect LinkedIn's terms of service")

if __name__ == "__main__":
    setup()