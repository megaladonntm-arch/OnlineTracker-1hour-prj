import webview
import threading
import uvicorn
import os
import sys
from pathlib import Path

current_dir = Path(__file__).parent.absolute()
sys.path.insert(0, str(current_dir.parent))

from app.backend.main import app as fastapi_app

def run_server():
    uvicorn.run(
        fastapi_app,
        host="127.0.0.1",
        port=8000,
        log_level="error"
    )

if __name__ == '__main__':
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
    import time
    time.sleep(2)
    
    webview.create_window(
        'Online Tracker',
        'http://localhost:8000',
        width=1000,
        height=800,
        resizable=True
    )
    webview.start()
