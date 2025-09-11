"""
Modify the Python module search path to include the root project directory.

This script adjusts 'sys.path' to add the root directory (one level above the current
test directory). This allows tests to import project source modules directly without
installing the package.

This setup is common in testing environments to facilitate seamless relative imports
during local test runs.

By placing the root directory at the start of sys.path, it ensures the test modules
can correctly resolve imports of the project modules.
"""

import sys
import os

# Calculate the absolute path of the root directory (one level above tests/)
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Insert root_dir into the system path if not already present
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)
