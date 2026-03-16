
from ._bridge import call_matlab_function

def fopenmkd(*args, nout=1, **kwargs):
    return call_matlab_function('fopenmkd', *args, nout=nout, **kwargs)
