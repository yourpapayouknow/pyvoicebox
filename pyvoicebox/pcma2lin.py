
from ._bridge import call_matlab_function

def pcma2lin(*args, nout=1, **kwargs):
    return call_matlab_function('pcma2lin', *args, nout=nout, **kwargs)
