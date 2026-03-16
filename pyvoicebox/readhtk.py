
from ._bridge import call_matlab_function

def readhtk(*args, nout=1, **kwargs):
    return call_matlab_function('readhtk', *args, nout=nout, **kwargs)
