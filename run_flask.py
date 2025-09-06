#!/usr/bin/env python3
"""
Simple startup script for the Hate Speech Classification Flask App
"""

import webbrowser
import time
import threading

def open_browser():
    """Open browser after a short delay"""
    time.sleep(2)
    try:
        webbrowser.open('http://localhost:8080')
    except:
        pass

def main():
    print("🛡️  Hate Speech Classification - Flask Web Application")
    print("=" * 60)
    print("🚀 Starting Flask server...")
    print("📍 Server will be available at: http://localhost:8080")
    print("🔄 Press Ctrl+C to stop the server")
    print("-" * 60)
    
    # Open browser in background
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Import and run the Flask app
    from app_flask import app
    app.run(debug=True, host='0.0.0.0', port=8080)

if __name__ == "__main__":
    main() 