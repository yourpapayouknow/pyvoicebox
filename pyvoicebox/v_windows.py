
from ._bridge import call_matlab_function

def v_windows(*args, nout=1, **kwargs):
    return call_matlab_function('v_windows', *args, nout=nout, **kwargs)
