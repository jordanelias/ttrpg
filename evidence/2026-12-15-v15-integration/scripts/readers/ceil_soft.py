import sys
sys.path.insert(0,"/home/user/ttrpg")
import pytest
from engine.season.data import fixtures as F
orig = F.DEFAULT_FIXTURES
F.DEFAULT_FIXTURES = orig.sweep("ceiling_form", sys.argv[1])
sys.exit(pytest.main(["engine/season/tests/test_sc_calibration_targets.py","-q","-p","no:cacheprovider","-x" if False else "-q"]))
