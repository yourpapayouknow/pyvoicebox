
from ._bridge import call_matlab_function

def fxpefac(*args, nout=1, **kwargs):
    return call_matlab_function('fxpefac', *args, nout=nout, **kwargs)
