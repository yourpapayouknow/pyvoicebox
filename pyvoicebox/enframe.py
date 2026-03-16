
from ._bridge import call_matlab_function

def enframe(*args, nout=1, **kwargs):
    return call_matlab_function('enframe', *args, nout=nout, **kwargs)
