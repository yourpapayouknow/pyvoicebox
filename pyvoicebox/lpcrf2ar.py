
from ._bridge import call_matlab_function

def lpcrf2ar(*args, nout=1, **kwargs):
    return call_matlab_function('lpcrf2ar', *args, nout=nout, **kwargs)
