
from ._bridge import call_matlab_function

def lpcls2ar(*args, nout=1, **kwargs):
    return call_matlab_function('lpcls2ar', *args, nout=nout, **kwargs)
