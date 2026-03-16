
from ._bridge import call_matlab_function

def v_lpcstable(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcstable', *args, nout=nout, **kwargs)
