
from ._bridge import call_matlab_function

def v_vadsohn(*args, nout=1, **kwargs):
    return call_matlab_function('v_vadsohn', *args, nout=nout, **kwargs)
