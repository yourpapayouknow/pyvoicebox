
from ._bridge import call_matlab_function

def v_xticksi(*args, nout=1, **kwargs):
    return call_matlab_function('v_xticksi', *args, nout=nout, **kwargs)
