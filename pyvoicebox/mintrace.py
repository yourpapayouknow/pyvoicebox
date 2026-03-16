
from ._bridge import call_matlab_function

def mintrace(*args, nout=1, **kwargs):
    return call_matlab_function('mintrace', *args, nout=nout, **kwargs)
