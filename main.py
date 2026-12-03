import os
import uvicorn
from api import app

port = int(os.getenv("PORT", "80"))
uvicorn.run(app, host="0.0.0.0", port=port)