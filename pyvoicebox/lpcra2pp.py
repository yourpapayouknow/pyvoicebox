
from ._bridge import call_matlab_function

def lpcra2pp(*args, nout=1, **kwargs):
    return call_matlab_function('lpcra2pp', *args, nout=nout, **kwargs)
