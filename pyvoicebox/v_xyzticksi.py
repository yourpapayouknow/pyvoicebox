
from ._bridge import call_matlab_function

def v_xyzticksi(*args, nout=1, **kwargs):
    return call_matlab_function('v_xyzticksi', *args, nout=nout, **kwargs)
