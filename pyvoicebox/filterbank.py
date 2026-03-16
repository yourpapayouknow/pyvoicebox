
from ._bridge import call_matlab_function

def filterbank(*args, nout=1, **kwargs):
    return call_matlab_function('filterbank', *args, nout=nout, **kwargs)
