
from ._bridge import call_matlab_function

def atan2sc(*args, nout=1, **kwargs):
    return call_matlab_function('atan2sc', *args, nout=nout, **kwargs)
