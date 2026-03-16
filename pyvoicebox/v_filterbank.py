
from ._bridge import call_matlab_function

def v_filterbank(*args, nout=1, **kwargs):
    return call_matlab_function('v_filterbank', *args, nout=nout, **kwargs)
