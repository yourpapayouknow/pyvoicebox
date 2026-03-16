
from ._bridge import call_matlab_function

def v_correlogram(*args, nout=1, **kwargs):
    return call_matlab_function('v_correlogram', *args, nout=nout, **kwargs)
