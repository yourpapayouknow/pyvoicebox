
from ._bridge import call_matlab_function

def v_mel2frq(*args, nout=1, **kwargs):
    return call_matlab_function('v_mel2frq', *args, nout=nout, **kwargs)
