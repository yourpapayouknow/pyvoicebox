
from ._bridge import call_matlab_function

def lpcrf2ao(*args, nout=1, **kwargs):
    return call_matlab_function('lpcrf2ao', *args, nout=nout, **kwargs)
