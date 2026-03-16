
from ._bridge import call_matlab_function

def specsub(*args, nout=1, **kwargs):
    return call_matlab_function('specsub', *args, nout=nout, **kwargs)
