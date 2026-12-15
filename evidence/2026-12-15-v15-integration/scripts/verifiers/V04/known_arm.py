import sys, pytest
sys.path.insert(0,'/home/user/ttrpg')
from engine.season.data.fixtures import DEFAULT_FIXTURES as D
print('before', D._v.get('telling_hearers'))
D._v['telling_hearers']='known'
print('after', D._v.get('telling_hearers'))
sys.exit(pytest.main(['/home/user/ttrpg/engine/season/tests/test_cr27_lie.py','-q','-p','no:cacheprovider']))
