
from ._bridge import call_matlab_function

def lpcauto(*args, nout=1, **kwargs):
    return call_matlab_function('lpcauto', *args, nout=nout, **kwargs)
