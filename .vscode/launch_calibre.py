import os
import sys

# runs debugpy setup
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import debugger  # the debugger connection scrip

from calibre.gui_launch import calibre
calibre(["calibre"])