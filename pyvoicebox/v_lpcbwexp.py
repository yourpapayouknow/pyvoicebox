
from ._bridge import call_matlab_function

def v_lpcbwexp(*args, nout=1, **kwargs):
    return call_matlab_function('v_lpcbwexp', *args, nout=nout, **kwargs)
