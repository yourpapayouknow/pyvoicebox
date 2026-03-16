
from ._bridge import call_matlab_function

def v_fxpefac(*args, nout=1, **kwargs):
    return call_matlab_function('v_fxpefac', *args, nout=nout, **kwargs)
