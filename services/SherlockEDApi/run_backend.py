import os
import sys
import uvicorn

# Ensure the services/SherlockEDApi directory is on sys.path so the local
# `app` package can be imported as a top-level module when this script is run
# from the repository root.
services_dir = os.path.abspath(os.path.dirname(__file__))
if services_dir not in sys.path:
    sys.path.insert(0, services_dir)

from app.main import app

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8001))
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=port,
        reload=False  # Don't use reload in production
    )