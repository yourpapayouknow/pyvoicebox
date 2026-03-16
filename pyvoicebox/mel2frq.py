
from ._bridge import call_matlab_function

def mel2frq(*args, nout=1, **kwargs):
    return call_matlab_function('mel2frq', *args, nout=nout, **kwargs)
