import subprocess
import sys

subprocess.run(
    [sys.executable, "-m", "streamlit", "run",
     "app/frontend/streamlit_app.py"],
    check=True,
)
