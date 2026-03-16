
from ._bridge import call_matlab_function

def v_resample(*args, nout=1, **kwargs):
    return call_matlab_function('v_resample', *args, nout=nout, **kwargs)
