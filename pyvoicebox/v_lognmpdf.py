
from ._bridge import call_matlab_function

def v_lognmpdf(*args, nout=1, **kwargs):
    return call_matlab_function('v_lognmpdf', *args, nout=nout, **kwargs)
