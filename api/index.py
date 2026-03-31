import sys
import os

# Ensure the parent directory is in the path to import main and agent
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import app
