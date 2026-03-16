
from ._bridge import call_matlab_function

def lpcra2pf(*args, nout=1, **kwargs):
    return call_matlab_function('lpcra2pf', *args, nout=nout, **kwargs)
