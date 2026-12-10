"""Compatibility entry point for the shared course content checks."""
import runpy
import sys
from pathlib import Path
sys.argv=[sys.argv[0],'approx']
runpy.run_path(str(Path(__file__).with_name("teaching_courses_content.py")),run_name="__main__")
