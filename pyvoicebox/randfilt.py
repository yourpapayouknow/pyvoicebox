
from ._bridge import call_matlab_function

def randfilt(*args, nout=1, **kwargs):
    return call_matlab_function('randfilt', *args, nout=nout, **kwargs)
