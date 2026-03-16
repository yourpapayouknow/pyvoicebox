
from ._bridge import call_matlab_function

def v_lpcrf2lo(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcrf2lo', *args, nout=nout, **kwargs)
