
from ._bridge import call_matlab_function

def lpcrf2lo(*args, nout=1, **kwargs):
    return call_matlab_function('lpcrf2lo', *args, nout=nout, **kwargs)
