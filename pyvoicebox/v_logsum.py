
from ._bridge import call_matlab_function

def v_logsum(*args, nout=1, **kwargs):
    return call_matlab_function('v_logsum', *args, nout=nout, **kwargs)
