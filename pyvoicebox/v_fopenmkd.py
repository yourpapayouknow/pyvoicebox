
from ._bridge import call_matlab_function

def v_fopenmkd(*args, nout=1, **kwargs):
    return call_matlab_function('v_fopenmkd', *args, nout=nout, **kwargs)
