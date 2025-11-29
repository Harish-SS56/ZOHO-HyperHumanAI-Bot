#!/usr/bin/env python
import os
import sys

# Add current directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

if __name__ == "__main__":
    import uvicorn
    from main import app
    
    print(f"Starting server from: {current_dir}")
    uvicorn.run(app, host="127.0.0.1", port=8005, reload=False)