#!/usr/bin/env python3
"""Headless Matchering CLI Wrapper

This wrapper patches tkinter imports to allow matchering CLI to run
in headless environments without GUI dependencies.
"""

import sys
import os
from unittest.mock import MagicMock

# Mock tkinter modules before any imports
mock_tk = MagicMock()
mock_filedialog = MagicMock()

# Create mock objects for tkinter components
mock_tk.Tk = MagicMock()
mock_tk.PhotoImage = MagicMock()
mock_filedialog.askopenfilename = MagicMock(return_value="")
mock_filedialog.asksaveasfilename = MagicMock(return_value="")

# Patch the modules in sys.modules
sys.modules['tkinter'] = mock_tk
sys.modules['tkinter.filedialog'] = mock_filedialog

# Set the current directory to the matchering CLI directory
cli_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(cli_dir)

# Now safely import and execute the original CLI
if __name__ == "__main__":
    # Import the original CLI module
    import mg_cli