
from ._bridge import call_matlab_function

def v_ytickint(*args, nout=1, **kwargs):
    return call_matlab_function('v_ytickint', *args, nout=nout, **kwargs)
