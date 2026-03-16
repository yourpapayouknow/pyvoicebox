
from ._bridge import call_matlab_function

def rdct(*args, nout=1, **kwargs):
    return call_matlab_function('rdct', *args, nout=nout, **kwargs)
