
from ._bridge import call_matlab_function

def v_lpcra2pp(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcra2pp', *args, nout=nout, **kwargs)
