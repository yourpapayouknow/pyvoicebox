
from ._bridge import call_matlab_function

def dualdiag(*args, nout=1, **kwargs):
    return call_matlab_function('dualdiag', *args, nout=nout, **kwargs)
