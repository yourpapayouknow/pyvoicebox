
from ._bridge import call_matlab_function

def lpcra2ar(*args, nout=1, **kwargs):
    return call_matlab_function('lpcra2ar', *args, nout=nout, **kwargs)
