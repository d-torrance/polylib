# Quick calls to cmake/python to build & install local files in a venv-test
#
# REQUIRES THE PYTHON BUILD MODULE:
# - run 'make venv && source venv-test/bin/activate' first
# or:
# - install it system-wide: pip install --break-system-packages build

.PHONY: all venv reinstall install check clean distclean

BUILD_DIR = build/polylib-local
VENV = ./venv-test

CMAKE = cmake
PYTHON = python3

# build the python module using the local polylib build in ../build
all: $(BUILD_DIR)
	$(CMAKE) --build $(BUILD_DIR)
	rm -f $(BUILD_DIR)/*.whl
	$(PYTHON) -m build --wheel --outdir=$(BUILD_DIR) \
		-Ccmake.define.POLYLIB_USE_UNINSTALLED=ON \
		-Ccmake.define.POLYLIB_DIR=../build .

$(VENV):
	$(PYTHON) -m venv $(VENV)
	$(VENV)/bin/pip install build

venv: $(VENV)

$(BUILD_DIR):
	# initial cmake to create the build tree
	$(CMAKE) -S . -B $(BUILD_DIR) -DPOLYLIB_DIR=../build \
		-DPOLYLIB_USE_UNINSTALLED=ON -DCMAKE_BUILD_TYPE=Debug

reinstall: all $(VENV)
	# update the pypolylib module, not all the standard ones:
	$(VENV)/bin/pip uninstall -y pypolylib
	$(VENV)/bin/pip install $(BUILD_DIR)/*.whl

# for now, always erase the previous install of pypolylib to update it
install: reinstall

check:
	$(VENV)/bin/python tests/run_all_tests.py

clean:
	/bin/rm -rf $(BUILD_DIR)

distclean: clean
	/bin/rm -rf $(VENV)
