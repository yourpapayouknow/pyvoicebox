
from ._bridge import call_matlab_function

def lpcbwexp(*args, nout=1, **kwargs):
    return call_matlab_function('lpcbwexp', *args, nout=nout, **kwargs)
