
from ._bridge import call_matlab_function

def bark2frq(*args, nout=1, **kwargs):
    return call_matlab_function('bark2frq', *args, nout=nout, **kwargs)
