
from ._bridge import call_matlab_function

def rnsubset(*args, nout=1, **kwargs):
    return call_matlab_function('rnsubset', *args, nout=nout, **kwargs)
