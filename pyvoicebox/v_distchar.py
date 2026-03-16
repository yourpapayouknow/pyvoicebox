
from ._bridge import call_matlab_function

def v_distchar(*args, nout=1, **kwargs):
    return call_matlab_function('v_distchar', *args, nout=nout, **kwargs)
