
from ._bridge import call_matlab_function

def v_enframe(*args, nout=1, **kwargs):
    return call_matlab_function('v_enframe', *args, nout=nout, **kwargs)
