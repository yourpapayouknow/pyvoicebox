
from ._bridge import call_matlab_function

def v_randvec(*args, nout=1, **kwargs):
    return call_matlab_function('v_randvec', *args, nout=nout, **kwargs)
