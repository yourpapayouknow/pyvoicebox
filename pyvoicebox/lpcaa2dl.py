
from ._bridge import call_matlab_function

def lpcaa2dl(*args, nout=1, **kwargs):
    return call_matlab_function('lpcaa2dl', *args, nout=nout, **kwargs)
