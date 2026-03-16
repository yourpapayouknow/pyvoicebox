
from ._bridge import call_matlab_function

def lpcstable(*args, nout=1, **kwargs):
    return call_matlab_function('lpcstable', *args, nout=nout, **kwargs)
