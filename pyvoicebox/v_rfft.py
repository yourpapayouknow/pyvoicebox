
from ._bridge import call_matlab_function

def v_rfft(*args, nout=1, **kwargs):
    return call_matlab_function('v_rfft', *args, nout=nout, **kwargs)
