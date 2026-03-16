
from ._bridge import call_matlab_function

def v_rotpl2ro(*args, nout=1, **kwargs):
    return call_matlab_function('v_rotpl2ro', *args, nout=nout, **kwargs)
