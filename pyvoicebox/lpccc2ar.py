
from ._bridge import call_matlab_function

def lpccc2ar(*args, nout=1, **kwargs):
    return call_matlab_function('lpccc2ar', *args, nout=nout, **kwargs)
