
from ._bridge import call_matlab_function

def v_lpcim2ar(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcim2ar', *args, nout=nout, **kwargs)
