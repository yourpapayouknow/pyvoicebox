
from ._bridge import call_matlab_function

def dypsa(*args, nout=1, **kwargs):
    return call_matlab_function('dypsa', *args, nout=nout, **kwargs)
