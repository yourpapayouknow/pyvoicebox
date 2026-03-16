
from ._bridge import call_matlab_function

def v_atan2sc(*args, nout=1, **kwargs):
    return call_matlab_function('v_atan2sc', *args, nout=nout, **kwargs)
