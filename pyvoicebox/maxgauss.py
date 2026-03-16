
from ._bridge import call_matlab_function

def maxgauss(*args, nout=1, **kwargs):
    return call_matlab_function('maxgauss', *args, nout=nout, **kwargs)
