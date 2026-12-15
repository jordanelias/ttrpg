import sys, lib
for m in sys.argv[1:]:
    exec(compile(open(m).read(), m, 'exec'), {'__name__': m})
for f in lib.FAIL: print(f)
print('fails', len(lib.FAIL), 'landed', len(lib.LAND))
