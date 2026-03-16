
from ._bridge import call_matlab_function

def ditherq(*args, nout=1, **kwargs):
    return call_matlab_function('ditherq', *args, nout=nout, **kwargs)
