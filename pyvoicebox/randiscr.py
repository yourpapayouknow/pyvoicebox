
from ._bridge import call_matlab_function

def randiscr(*args, nout=1, **kwargs):
    return call_matlab_function('randiscr', *args, nout=nout, **kwargs)
