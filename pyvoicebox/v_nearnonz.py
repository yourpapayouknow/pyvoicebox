
from ._bridge import call_matlab_function

def v_nearnonz(*args, nout=1, **kwargs):
    return call_matlab_function('v_nearnonz', *args, nout=nout, **kwargs)
