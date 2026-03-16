
from ._bridge import call_matlab_function

def kmeanhar(*args, nout=1, **kwargs):
    return call_matlab_function('kmeanhar', *args, nout=nout, **kwargs)
