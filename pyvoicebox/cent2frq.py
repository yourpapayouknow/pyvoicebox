
from ._bridge import call_matlab_function

def cent2frq(*args, nout=1, **kwargs):
    return call_matlab_function('cent2frq', *args, nout=nout, **kwargs)
