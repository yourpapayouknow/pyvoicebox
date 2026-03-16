
from ._bridge import call_matlab_function

def readaif(*args, nout=1, **kwargs):
    return call_matlab_function('readaif', *args, nout=nout, **kwargs)
