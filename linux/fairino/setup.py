# setup.py
# python3 setup.py build_ext --inplace
# python setup.py build_ext --inplace                   (python3.12之前的使用)
# python setup.py build_ext --inplace  --compiler=msvc  (python3.12使用)
from setuptools import setup
from setuptools.extension import Extension
import os

try:
	# Prefer Cython when available so .py -> .c conversion happens
	from Cython.Build import cythonize
	use_cython = True
except Exception:
	cythonize = lambda x, **kw: x
	use_cython = False

ext = '.pyx' if use_cython else '.c'
source_file = 'Robot.py' if use_cython else 'Robot.c'

# If Robot.py is present (Cython source), build from it. Otherwise fall back to
# any pre-generated C file named Robot.c delivered in the package.
if use_cython:
	sources = [source_file]
else:
	# Expect a pre-generated C source in the package
	sources = [source_file] if os.path.exists(source_file) else [
		# Try Robot.cpython-*.so won't be compiled here; raise helpful error
		'Robot.c'
	]

extensions = [Extension('Robot', sources)]

setup(
	name='Robot',
	ext_modules=cythonize(extensions) if use_cython else extensions,
)
