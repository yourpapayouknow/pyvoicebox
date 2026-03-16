
from ._bridge import call_matlab_function

def v_ditherq(*args, nout=1, **kwargs):
    return call_matlab_function('v_ditherq', *args, nout=nout, **kwargs)
