
from ._bridge import call_matlab_function

def randvec(*args, nout=1, **kwargs):
    return call_matlab_function('randvec', *args, nout=nout, **kwargs)
