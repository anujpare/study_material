"""Build the revised MPC course and preserve the separate HW6 practice route."""
from pathlib import Path
import runpy
from course_build import build_course

if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).with_name('build-hw6.py')), run_name='__main__')
    build_course('mpc')
