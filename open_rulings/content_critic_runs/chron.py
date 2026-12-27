from engine.season.boot.realm import build_realm
from engine.season.harness import populated, chronicle
import inspect
print([n for n,o in vars(chronicle).items() if inspect.isfunction(o) and o.__module__==chronicle.__name__])
print(inspect.signature(populated.run))
