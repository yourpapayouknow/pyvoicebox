
from ._bridge import call_matlab_function

def v_horizdiff(*args, nout=1, **kwargs):
    return call_matlab_function('v_horizdiff', *args, nout=nout, **kwargs)
