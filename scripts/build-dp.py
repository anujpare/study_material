"""Build one of the revised DP courses from its authoring module."""
import sys
from course_build import build_course

if __name__ == '__main__':
    build_course('approx' if '--approx' in sys.argv else 'dp')
