
from ._bridge import call_matlab_function

def v_lpcauto(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcauto', *args, nout=nout, **kwargs)
