
from ._bridge import call_matlab_function

def v_lpcaa2rf(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcaa2rf', *args, nout=nout, **kwargs)
