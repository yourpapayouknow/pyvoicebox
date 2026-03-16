
from ._bridge import call_matlab_function

def activlevg(*args, nout=1, **kwargs):
    return call_matlab_function('activlevg', *args, nout=nout, **kwargs)
