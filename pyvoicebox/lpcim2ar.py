
from ._bridge import call_matlab_function

def lpcim2ar(*args, nout=1, **kwargs):
    return call_matlab_function('lpcim2ar', *args, nout=nout, **kwargs)
