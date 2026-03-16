
from ._bridge import call_matlab_function

def v_lpcrf2la(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcrf2la', *args, nout=nout, **kwargs)
