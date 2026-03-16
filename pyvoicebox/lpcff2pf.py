
from ._bridge import call_matlab_function

def lpcff2pf(*args, nout=1, **kwargs):
    return call_matlab_function('lpcff2pf', *args, nout=nout, **kwargs)
