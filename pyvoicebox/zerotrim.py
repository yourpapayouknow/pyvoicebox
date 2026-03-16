
from ._bridge import call_matlab_function

def zerotrim(*args, nout=1, **kwargs):
    return call_matlab_function('zerotrim', *args, nout=nout, **kwargs)
