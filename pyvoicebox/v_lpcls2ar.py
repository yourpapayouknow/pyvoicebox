
from ._bridge import call_matlab_function

def v_lpcls2ar(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcls2ar', *args, nout=nout, **kwargs)
