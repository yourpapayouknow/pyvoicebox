
from ._bridge import call_matlab_function

def pcmu2lin(*args, nout=1, **kwargs):
    return call_matlab_function('pcmu2lin', *args, nout=nout, **kwargs)
