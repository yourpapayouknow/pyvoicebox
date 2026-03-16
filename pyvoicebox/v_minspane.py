
from ._bridge import call_matlab_function

def v_minspane(*args, nout=1, **kwargs):
    return call_matlab_function('v_minspane', *args, nout=nout, **kwargs)
