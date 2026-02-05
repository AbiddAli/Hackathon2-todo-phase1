import sys
import os

# Add the parent directory to sys.path so 'src' can be imported
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.cli.menu import TodoCLI

if __name__ == "__main__":
    app = TodoCLI()
    try:
        app.run()
    except KeyboardInterrupt:
        print("\nExiting...")
