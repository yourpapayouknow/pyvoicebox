
from ._bridge import call_matlab_function

def lpcrf2rr(*args, nout=1, **kwargs):
    return call_matlab_function('lpcrf2rr', *args, nout=nout, **kwargs)
