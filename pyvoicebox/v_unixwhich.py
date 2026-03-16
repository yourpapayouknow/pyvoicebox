
from ._bridge import call_matlab_function

def v_unixwhich(*args, nout=1, **kwargs):
    return call_matlab_function('v_unixwhich', *args, nout=nout, **kwargs)
