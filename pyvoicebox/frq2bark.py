
from ._bridge import call_matlab_function

def frq2bark(*args, nout=1, **kwargs):
    return call_matlab_function('frq2bark', *args, nout=nout, **kwargs)
