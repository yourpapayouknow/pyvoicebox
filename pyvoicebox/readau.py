
from ._bridge import call_matlab_function

def readau(*args, nout=1, **kwargs):
    return call_matlab_function('readau', *args, nout=nout, **kwargs)
