
from ._bridge import call_matlab_function

def v_fxrapt(*args, nout=1, **kwargs):
    return call_matlab_function('v_fxrapt', *args, nout=nout, **kwargs)
