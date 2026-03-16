
from ._bridge import call_matlab_function

def v_interval(*args, nout=1, **kwargs):
    return call_matlab_function('v_interval', *args, nout=nout, **kwargs)
