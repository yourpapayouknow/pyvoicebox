
from ._bridge import call_matlab_function

def midi2frq(*args, nout=1, **kwargs):
    return call_matlab_function('midi2frq', *args, nout=nout, **kwargs)
