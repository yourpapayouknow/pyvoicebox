
from ._bridge import call_matlab_function

def unixwhich(*args, nout=1, **kwargs):
    return call_matlab_function('unixwhich', *args, nout=nout, **kwargs)
