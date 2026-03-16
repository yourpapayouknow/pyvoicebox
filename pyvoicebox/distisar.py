
from ._bridge import call_matlab_function

def distisar(*args, nout=1, **kwargs):
    return call_matlab_function('distisar', *args, nout=nout, **kwargs)
