
from ._bridge import call_matlab_function

def v_xtickint(*args, nout=1, **kwargs):
    return call_matlab_function('v_xtickint', *args, nout=nout, **kwargs)
