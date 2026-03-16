
from ._bridge import call_matlab_function

def readcnx(*args, nout=1, **kwargs):
    return call_matlab_function('readcnx', *args, nout=nout, **kwargs)
