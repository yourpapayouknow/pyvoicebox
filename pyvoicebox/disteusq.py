
from ._bridge import call_matlab_function

def disteusq(*args, nout=1, **kwargs):
    return call_matlab_function('disteusq', *args, nout=nout, **kwargs)
