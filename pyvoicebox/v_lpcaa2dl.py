
from ._bridge import call_matlab_function

def v_lpcaa2dl(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcaa2dl', *args, nout=nout, **kwargs)
