
from ._bridge import call_matlab_function

def lognmpdf(*args, nout=1, **kwargs):
    return call_matlab_function('lognmpdf', *args, nout=nout, **kwargs)
