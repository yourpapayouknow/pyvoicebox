
from ._bridge import call_matlab_function

def nearnonz(*args, nout=1, **kwargs):
    return call_matlab_function('nearnonz', *args, nout=nout, **kwargs)
