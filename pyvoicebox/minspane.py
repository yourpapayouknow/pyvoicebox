
from ._bridge import call_matlab_function

def minspane(*args, nout=1, **kwargs):
    return call_matlab_function('minspane', *args, nout=nout, **kwargs)
