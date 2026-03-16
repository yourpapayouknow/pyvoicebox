
from ._bridge import call_matlab_function

def v_rnsubset(*args, nout=1, **kwargs):
    return call_matlab_function('v_rnsubset', *args, nout=nout, **kwargs)
