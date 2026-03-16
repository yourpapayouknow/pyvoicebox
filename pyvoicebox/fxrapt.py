
from ._bridge import call_matlab_function

def fxrapt(*args, nout=1, **kwargs):
    return call_matlab_function('fxrapt', *args, nout=nout, **kwargs)
