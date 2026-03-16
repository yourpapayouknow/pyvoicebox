
from ._bridge import call_matlab_function

def gammalns(*args, nout=1, **kwargs):
    return call_matlab_function('gammalns', *args, nout=nout, **kwargs)
