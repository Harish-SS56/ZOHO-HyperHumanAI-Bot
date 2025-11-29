#!/usr/bin/env python
"""
Vercel deployment entry point for HyperHuman AI Backend
"""
import os
import sys

# Add current directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# Import the FastAPI app
from main import app

# Vercel expects the app to be available as 'app'
# This is already handled in main.py