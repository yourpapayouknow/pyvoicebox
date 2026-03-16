
from ._bridge import call_matlab_function

def v_lpcff2pf(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcff2pf', *args, nout=nout, **kwargs)
