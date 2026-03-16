
from ._bridge import call_matlab_function

def readsfs(*args, nout=1, **kwargs):
    return call_matlab_function('readsfs', *args, nout=nout, **kwargs)
