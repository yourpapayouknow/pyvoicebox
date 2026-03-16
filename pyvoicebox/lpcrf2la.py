
from ._bridge import call_matlab_function

def lpcrf2la(*args, nout=1, **kwargs):
    return call_matlab_function('lpcrf2la', *args, nout=nout, **kwargs)
