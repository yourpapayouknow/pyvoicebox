
from ._bridge import call_matlab_function

def lpcpz2zz(*args, nout=1, **kwargs):
    return call_matlab_function('lpcpz2zz', *args, nout=nout, **kwargs)
