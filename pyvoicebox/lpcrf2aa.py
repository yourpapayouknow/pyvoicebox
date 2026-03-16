
from ._bridge import call_matlab_function

def lpcrf2aa(*args, nout=1, **kwargs):
    return call_matlab_function('lpcrf2aa', *args, nout=nout, **kwargs)
