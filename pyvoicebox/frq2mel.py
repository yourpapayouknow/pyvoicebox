
from ._bridge import call_matlab_function

def frq2mel(*args, nout=1, **kwargs):
    return call_matlab_function('frq2mel', *args, nout=nout, **kwargs)
