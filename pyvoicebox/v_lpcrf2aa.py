
from ._bridge import call_matlab_function

def v_lpcrf2aa(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcrf2aa', *args, nout=nout, **kwargs)
